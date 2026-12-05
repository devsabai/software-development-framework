"""UP-07.4 candidate acceptance; all mutations/commits confined to disposable fixtures.

Actual existing release bytes are verified/extracted, never changed. No real Project
migration or cross-machine/LLM acceptance. GIT-T16 is the separate combined regression.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from project_local_fixture import prepare_operator, local_args, stage

ROOT=Path(__file__).resolve().parents[1]
MGR=ROOT/"manager/pilot.py"
RELEASE=ROOT/"releases/local_release.py"
ANCHOR=(ROOT/"releases/LOCAL_PILOT_UP06_5_REGISTRY.sha256").read_text().strip()
PINS={"core":"0.2.2","project-management":"0.1.1","requirement-engineering":"0.1.1","document-publishing":"0.11.0"}
IGNORE=b"/.framework-manager/\n/.framework/transactions/\n/.framework/.operation-in-progress\n/.workspace/\n/documents/generated/\n/documents/versions/\n/documents/index.html\n/documents/version.html\n/documents/.portal-in-progress\n/.venv-publishing/\n"
ATTRS=b"* text=auto eol=lf\n.framework/** -text !eol\ndocuments/** -text !eol\n"

def hashes(path):
    return {p.relative_to(path).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob("*") if p.is_file()}

def canonical(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(",",":")).encode()+b"\n"

def metadata(project):
    return {n:(project/".framework"/n).read_bytes() for n in ("manifest.json","framework.lock.json")}

def payloads(project):
    return {k:v for k,v in hashes(project/".framework").items()
            if k.split("/")[0] in ("core","modules","infrastructure")}

class GitPortabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-git-portable-")
        cls.addClassCleanup(tmp.cleanup);cls.base=Path(tmp.name)
        external=os.environ.get("AISDF_TEST_UP065_RELEASE_STORE")
        cls.store=Path(external).absolute() if external else cls.base/"store"
        def release(*args):
            r=subprocess.run([sys.executable,"-B",str(RELEASE),*map(str,args)],cwd=ROOT,
                             capture_output=True,text=True,encoding="utf-8",timeout=120)
            if r.returncode:raise RuntimeError(r.stderr+r.stdout)
            return json.loads(r.stdout)
        if not external:
            release("build","--repo",ROOT,"--spec",ROOT/"releases/LOCAL_PILOT_UP06_5_INPUT.json","--store",cls.store)
        common=["--store",cls.store,"--registry-sha256",ANCHOR]
        assert len(release("verify",*common)["components"])==7
        cls.packages={}
        for cid,ver in [*PINS.items(),("core","0.2.1"),("manager","0.6.0")]:
            dst=cls.base/"packages"/(cid+"-"+ver)
            dst.parent.mkdir(exist_ok=True)
            release("extract",*common,"--component",cid,"--version",ver,"--destination",dst)
            cls.packages[cid,ver]=dst
        cls.legacy=cls.packages["manager","0.6.0"]/"pilot.py"

    def setUp(self):
        tmp=tempfile.TemporaryDirectory(dir=self.base,prefix="case-")
        self.addCleanup(tmp.cleanup);self.case=Path(tmp.name)
        self.trust=["--registry-store",str(self.store),"--registry-sha256",ANCHOR]
        self.recovery=self.case/"recovery";self.recovery.mkdir()

    def ensure_fixture(self,p):
        self.assertTrue(p==self.case or self.case in p.parents,p)

    def run_cli(self,p,op,*args,trust=True,ok=True,mgr=MGR,expected=None):
        self.ensure_fixture(p)
        actual,recovery=prepare_operator(p,mgr)
        combined=[*args,*(self.trust if trust else [])]
        if recovery is not None:combined=local_args(p,combined)
        cmd=[sys.executable,"-B",str(actual),op,"--project",str(p),*map(str,combined)]
        if mgr==MGR:cmd+=["--recovery-store",str(recovery or self.recovery)]
        r=subprocess.run(cmd,cwd=p,capture_output=True,text=True,encoding="utf-8",timeout=90)
        if ok:
            self.assertEqual(r.returncode,0 if expected is None else expected,r.stderr+r.stdout);return json.loads(r.stdout)
        self.assertNotEqual(r.returncode,0,r.stdout);return r.stderr+r.stdout

    def git(self,p,*args,ok=True):
        self.ensure_fixture(p)
        env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0",GIT_ALLOW_PROTOCOL="file")
        r=subprocess.run(["git","-c","commit.gpgsign=false","-c","core.hooksPath="+str(self.case/"empty-hooks"),
                          "-C",str(p),*map(str,args)],capture_output=True,env=env,timeout=60)
        if ok:self.assertEqual(r.returncode,0,r.stderr.decode("utf-8","replace"))
        else:self.assertNotEqual(r.returncode,0,r.stdout)
        return r.stdout.strip()

    def project(self,name,git=False):
        p=self.case/name;p.mkdir();(p/"app.py").write_bytes(b"# existing application\n")
        if git:
            self.git(p,"init","--initial-branch=main","--template=")
            (p/".gitignore").write_bytes(IGNORE);(p/".gitattributes").write_bytes(ATTRS)
            self.git(p,"config","user.name","Disposable Fixture")
            self.git(p,"config","user.email","fixture@example.invalid")
            self.git(p,"config","core.autocrlf","true")
            self.git(p,"add","--","app.py",".gitignore",".gitattributes")
            self.git(p,"commit","-m","fixture baseline")
        return p

    def install(self,p,cid="core",ver=None,trust=True,mgr=MGR,source=None):
        source=source or self.packages[cid,ver or PINS[cid]]
        plan=self.run_cli(p,"plan","--package",source,trust=trust,mgr=mgr)
        result=self.run_cli(p,"apply","--package",source,"--approve",plan["planDigest"],trust=trust,mgr=mgr)
        self.assertEqual(result["result"],"payload-and-state-verified")
        self.assertEqual(json.loads(Path(result["journal"]).read_bytes())["restoreRehearsal"]["status"],"pass")
        return plan,result

    def full(self,p,core="0.2.2",trust=True,mgr=MGR,order=None):
        for cid in order or tuple(PINS):self.install(p,cid,core if cid=="core" else None,trust,mgr)
        return self.run_cli(p,"status",trust=trust,mgr=mgr)

    def stage_commit(self,p,msg="fixture shared installation"):
        before=self.git(p,"rev-parse","HEAD").decode()
        paths=[".framework/core",".framework/manifest.json",".framework/framework.lock.json","AGENTS.md"]
        for n in (".framework/modules",".framework/infrastructure","documents/markdown"):
            if (p/n).exists():paths.append(n)
        self.git(p,"add","--",*paths)
        check=self.run_cli(p,"git-check")
        self.assertEqual(check["result"],"shared-index-verified")
        self.git(p,"commit","-m",msg)
        tip=self.git(p,"rev-parse","HEAD").decode()
        self.assertEqual(self.run_cli(p,"git-check","--history-base",before,"--history-tip",tip)["commitsChecked"],[tip])
        return tip

    def clone(self,p,name):
        q=self.case/name
        self.git(self.case,"clone","--no-local","--",p,q)
        self.git(q,"config","user.name","Disposable Fixture")
        self.git(q,"config","user.email","fixture@example.invalid")
        return q

    def records(self,p):
        for cid in ("project-management","requirement-engineering"):
            dst=p/"documents/markdown"/cid/"records"
            shutil.copytree(ROOT/"project-context/modules"/cid/"examples",dst)

    def test_git_t01_fresh_portable(self):
        p=self.project("core-only");self.install(p)
        self.assertEqual(self.run_cli(p,"status")["components"],{"core":"0.2.2"})
        q=self.project("all");r=self.full(q)
        self.assertEqual(r["components"],PINS)
        self.assertEqual(r["stateFormat"],"0.3.0")
        self.assertEqual(r["provenance"],"verified-local-release")
        self.assertEqual(len(payloads(q)),68)
        lock=json.loads(metadata(q)["framework.lock.json"])
        for e in lock["components"].values():self.assertEqual(set(e),{"kind","version","digest","files","release"})
        self.assertNotIn(str(q).encode(),metadata(q)["framework.lock.json"])
        self.assertFalse((q/"documents").exists())

    def test_git_t02_determinism_and_plan_binding(self):
        a=self.project("a");b=self.project("b")
        pa,_=self.install(a)
        self.run_cli(b,"apply","--package",self.packages["core","0.2.2"],"--approve",pa["planDigest"],ok=False)
        copy=self.case/"different-stage";shutil.copytree(self.packages["core","0.2.2"],copy)
        pb,_=self.install(b,source=copy)
        self.assertNotEqual(pa["planDigest"],pb["planDigest"])
        for cid in tuple(PINS)[1:]:self.install(a,cid)
        for cid in reversed(tuple(PINS)[1:]):self.install(b,cid)
        self.assertEqual(metadata(a),metadata(b))
        self.assertEqual(payloads(a),payloads(b))
        self.assertEqual(self.run_cli(a,"status")["stateDigest"],self.run_cli(b,"status")["stateDigest"])

    def test_git_t03_git_index_commit_exact_bytes(self):
        p=self.project("repo",True);self.full(p)
        (p/".workspace/work").mkdir(parents=True);(p/".workspace/work/local.md").write_bytes(b"local fixture")
        self.stage_commit(p)
        names=self.git(p,"ls-tree","-r","--name-only","HEAD").decode().splitlines()
        self.assertEqual(len([n for n in names if n.startswith(".framework/")]),70)
        self.assertFalse(any("/transactions/" in n or n.startswith(".workspace/") for n in names))
        self.assertEqual(self.run_cli(p,"git-check")["sharedFiles"],70)
        self.assertEqual(self.git(p,"status","--porcelain"),b"")

    def test_git_t04_clone_without_staging_or_journal(self):
        p=self.project("repo",True)
        with tempfile.TemporaryDirectory(dir=self.case) as d:
            stage=Path(d)/"package";shutil.copytree(self.packages["core","0.2.2"],stage)
            self.install(p,source=stage)
        self.assertFalse(stage.exists())
        self.stage_commit(p);q=self.clone(p,"clone")
        self.assertFalse((q/".framework-manager/transactions").exists())
        self.assertEqual(metadata(p),metadata(q))
        offline=self.run_cli(q,"status",trust=False,expected=2)
        self.assertEqual(offline["provenance"],"unverified")
        self.assertEqual(offline["integrity"],"verified")
        self.assertEqual(self.run_cli(q,"status")["stateDigest"],self.run_cli(p,"status")["stateDigest"])
        self.assertFalse((q/"documents").exists())
        self.assertFalse((q/".framework-manager/transactions").exists())
        self.assertEqual(self.run_cli(q,"git-check")["sharedFiles"],8)

    def test_git_t05_update_after_clone_preserves_records(self):
        p=self.project("repo",True);self.full(p,"0.2.1");self.records(p);self.stage_commit(p)
        q=self.clone(p,"clone");docs=hashes(q/"documents");agent=(q/"AGENTS.md").read_bytes()
        (q/".framework/templates").mkdir();override=q/".framework/templates/style-override.json"
        override.write_bytes(b'{"profileId":"fixture-only"}')
        old=payloads(q)
        plan,_=self.install(q,"core","0.2.2")
        self.assertEqual(plan["action"],"update")
        self.assertEqual(hashes(q/"documents"),docs);self.assertEqual((q/"AGENTS.md").read_bytes(),agent)
        self.assertEqual(override.read_bytes(),b'{"profileId":"fixture-only"}')
        self.assertEqual({k:v for k,v in old.items() if not k.startswith("core/")},
                         {k:v for k,v in payloads(q).items() if not k.startswith("core/")})
        self.assertEqual(self.run_cli(q,"status")["components"],PINS)

    def test_git_t06_coherent_git_integration_with_terminal_journal(self):
        p=self.project("repo",True);self.install(p,"core","0.2.1");base=self.stage_commit(p)
        old=hashes(p/".framework-manager/transactions")
        q=self.clone(p,"producer");self.install(q);tip=self.stage_commit(q,"fixture core update")
        self.run_cli(p,"status")
        self.git(p,"fetch","--no-tags",q,"main")
        self.git(p,"merge","--ff-only","FETCH_HEAD")
        self.assertEqual(self.git(p,"rev-parse","HEAD").decode(),tip)
        self.assertEqual(hashes(p/".framework-manager/transactions"),old)
        self.assertEqual(self.run_cli(p,"status")["components"],{"core":"0.2.2"})
        self.assertEqual(self.run_cli(p,"git-check","--history-base",base,"--history-tip",tip)["commitsChecked"],[tip])

    def crash(self,p,point,source=None,convert=False):
        if convert:
            plan=self.run_cli(p,"portable-plan")
        else:
            plan=self.run_cli(p,"plan","--package",source)
        # Isolated child; inject process termination after actual durable phase or first metadata replacement.
        script=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
p=Path(sys.argv[2]);src=Path(sys.argv[3]);digest=sys.argv[4];point=sys.argv[5];trust=[(Path(sys.argv[6]),sys.argv[7])]
pilot._OPERATOR_RELEASE_GATES=True
if point=="marker-published":
    old=pilot.exclusive_publish
    def link(src,dst):
        old(src,dst)
        if Path(dst)==p/".framework/.operation-in-progress":os._exit(77)
    pilot.exclusive_publish=link
elif point=="manifest-written":
    old=pilot.durable
    def durable(path,data,temp_root=None):
        old(path,data,temp_root)
        if path==p/".framework/manifest.json":os._exit(77)
    pilot.durable=durable
else:
    old=pilot.checkpoint
    def checkpoint(tx,j,phase):
        old(tx,j,phase)
        if phase==point:os._exit(77)
    pilot.checkpoint=checkpoint
store=Path(sys.argv[9])
from types import SimpleNamespace
e=SimpleNamespace(**vars(pilot))
v=pilot.trusted_helper("context_validator")
ops=pilot.trusted_helper("context_operations")
ct=pilot.trusted_helper("context_transaction")
mc=pilot.trusted_helper("managed_coordination")
if sys.argv[8]=="yes":mc.apply_transition(e,v,ops,ct,p,store,trust,digest)
else:mc.apply(e,v,ops,ct,p,src,store,trust,digest)
"""
        operator,recovery=prepare_operator(p,MGR)
        staged=stage(p,source,"packages") if source is not None else p
        registry=stage(p,self.store,"releases")
        r=subprocess.run([sys.executable,"-B","-c",script,str(operator.parent),str(p),str(staged),
                          plan["planDigest"],point,str(registry),ANCHOR,"yes" if convert else "no",str(recovery)],
                         cwd=p,capture_output=True,text=True,encoding="utf-8",timeout=90)
        self.assertEqual(r.returncode,77,r.stderr+r.stdout)
        return plan

    def recover(self,p):
        self.run_cli(p,"status",ok=False)
        rp=self.run_cli(p,"recover-plan",trust=False)
        self.run_cli(p,"recover","--approve","invalid",trust=False,ok=False)
        return self.run_cli(p,"recover","--approve",rp["recoveryDigest"])

    def test_git_t07_pending_and_foreign_journal(self):
        p=self.project("pending");self.install(p,"core","0.2.1")
        self.crash(p,"prepared",self.packages["core","0.2.2"])
        self.run_cli(p,"status",ok=False)
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        (p/".framework/.operation-in-progress").unlink() # fixture simulates lost marker, not repair
        self.assertEqual(self.recover(p)["result"],"rolled-back")
        q=self.project("foreign");self.install(q)
        foreign=next((p/".framework-manager/transactions").iterdir())
        shutil.copytree(foreign,q/".framework-manager/transactions"/foreign.name)
        snapshot=hashes(q/".framework")
        self.run_cli(q,"status",ok=False);self.run_cli(q,"recover-plan",ok=False)
        self.assertEqual(hashes(q/".framework"),snapshot)
        r=self.project("malformed");self.install(r)
        j=next((r/".framework-manager/transactions").rglob("journal.json"));j.write_bytes(b'{"broken":true}')
        self.run_cli(r,"status",ok=False)

    def test_git_t08_interrupt_and_recover(self):
        for point in ("prepared","displacing","installing","committing","manifest-written","verified","committed"):
            with self.subTest(operation="component",phase=point):
                p=self.project("component-"+point);self.install(p,"core","0.2.1")
                before=metadata(p);old=payloads(p)
                self.crash(p,point,self.packages["core","0.2.2"])
                result=self.recover(p)
                if point=="committed":self.assertEqual(result["result"],"committed")
                else:
                    self.assertEqual(result["result"],"rolled-back")
                    self.assertEqual(metadata(p),before);self.assertEqual(payloads(p),old)
                    self.install(p)
                self.assertEqual(self.run_cli(p,"status")["components"],{"core":"0.2.2"})
        for point in ("marker-published","prepared","committing","manifest-written","verified","committed"):
            with self.subTest(operation="metadata",phase=point):
                p=self.project("metadata-"+point);self.install(p,trust=False,mgr=self.legacy)
                before=metadata(p);old=payloads(p)
                self.crash(p,point,convert=True);result=self.recover(p)
                if point=="committed":self.assertEqual(result["result"],"committed")
                else:
                    self.assertEqual(result["result"],"aborted" if point=="marker-published" else "rolled-back")
                    self.assertEqual(metadata(p),before)
                    plan=self.run_cli(p,"portable-plan");self.run_cli(p,"portable-apply","--approve",plan["planDigest"])
                self.assertEqual(payloads(p),old)
                self.assertEqual(self.run_cli(p,"status")["stateFormat"],"0.3.0")

    def test_git_t09_legacy_compatibility(self):
        p=self.project("legacy");self.install(p,"core","0.2.1",False,self.legacy)
        self.assertEqual(self.run_cli(p,"status",trust=False)["components"],{"core":"0.2.1"})
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        self.install(p,"core","0.2.2",False)
        self.assertEqual(json.loads(metadata(p)["manifest.json"])["formatVersion"],"0.1.0")
        self.install(p,"document-publishing",trust=False)
        self.assertEqual(json.loads(metadata(p)["manifest.json"])["formatVersion"],"0.2.0")
        self.assertEqual(self.run_cli(p,"status",trust=False)["result"],"verified-managed-state")
        plan=self.run_cli(p,"portable-plan");self.run_cli(p,"portable-apply","--approve",plan["planDigest"])
        self.run_cli(p,"status",trust=False,mgr=self.legacy,ok=False)
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],trust=False,ok=False)

    def test_git_t10_full_legacy_metadata_transition(self):
        p=self.project("legacy",True);self.full(p,trust=False,mgr=self.legacy);self.records(p)
        (p/".framework/templates").mkdir();(p/".framework/templates/style-override.json").write_bytes(b'{"profileId":"fixture"}')
        prepare_operator(p,MGR)
        stage(p,self.store,"releases")
        before=hashes(p);backup=self.case/"backup";restore=self.case/"restore"
        shutil.copytree(p,backup);self.assertEqual(hashes(backup),before)
        shutil.copytree(backup,restore);self.assertEqual(hashes(restore),before)
        self.assertEqual(self.git(restore,"rev-parse","HEAD"),self.git(p,"rev-parse","HEAD"))
        plan=self.run_cli(p,"portable-plan")
        self.assertFalse(plan["directorySwap"]);self.assertIsNone(plan["migration"])
        self.assertEqual(plan["metadataHashesBefore"],{n:hashlib.sha256(b).hexdigest() for n,b in metadata(p).items()})
        self.run_cli(p,"portable-apply","--approve","wrong",ok=False)
        self.assertEqual(hashes(p),before)
        result=self.run_cli(p,"portable-apply","--approve",plan["planDigest"])
        self.assertEqual(result["result"],"portable-state-verified")
        self.assertEqual(self.run_cli(p,"status")["components"],PINS)
        self.assertEqual(len(payloads(p)),68)
        after=hashes(p)
        allowed={".framework/manifest.json",".framework/framework.lock.json"}
        self.assertTrue(all(after.get(n)==h for n,h in before.items() if n not in allowed))
        self.assertEqual(plan["metadataHashesAfter"],{n:hashlib.sha256(b).hexdigest() for n,b in metadata(p).items()})
        self.assertEqual(hashes(backup),before);self.assertEqual(hashes(restore),before)
        self.assertEqual(json.loads(Path(result["journal"]).read_bytes())["restoreRehearsal"]["status"],"pass")

    def test_git_t11_trust_tamper_and_unknown_release(self):
        p=self.project("tamper");self.install(p)
        src=self.case/"tampered-package";shutil.copytree(self.packages["core","0.2.2"],src)
        (src/"README.md").write_bytes(b"tampered")
        self.run_cli(p,"plan","--package",src,ok=False)
        unknown=self.case/"unknown-release";shutil.copytree(self.packages["core","0.2.2"],unknown)
        desc=unknown/"core.json";u=json.loads(desc.read_bytes());u["version"]="0.2.99";desc.write_bytes(canonical(u))
        self.run_cli(p,"plan","--package",unknown,ok=False)
        q=self.project("stale")
        valid=q/".framework-manager/packages/mutable-stage";shutil.copytree(self.packages["core","0.2.2"],valid)
        plan=self.run_cli(q,"plan","--package",valid)
        (valid/"README.md").write_bytes(b"tampered after approval")
        self.run_cli(q,"apply","--package",valid,"--approve",plan["planDigest"],ok=False)
        self.assertFalse((q/".framework").exists())
        store=p/".framework-manager/releases/tampered-store";shutil.copytree(self.store,store)
        self.run_cli(p,"status","--registry-store",store,"--registry-sha256","0"*64,trust=False,ok=False)
        archive=store/"core/0.2.2/package.zip";archive.write_bytes(archive.read_bytes()+b"tamper")
        self.run_cli(p,"status","--registry-store",store,"--registry-sha256",ANCHOR,trust=False,ok=False)
        lock=p/".framework/framework.lock.json";original=lock.read_bytes();d=json.loads(original)
        d["components"]["core"]["release"]["sourceCommit"]="0"*40;lock.write_bytes(canonical(d))
        self.assertEqual(self.run_cli(p,"status",trust=False,expected=2)["provenance"],"unverified")
        self.run_cli(p,"status",ok=False);lock.write_bytes(original)
        mf=p/".framework/manifest.json";original=mf.read_bytes();mf.write_bytes(original.replace(b"0.2.2",b"0.2.1"))
        self.run_cli(p,"status",ok=False);mf.write_bytes(original)
        path=p/".framework/core/README.md";original=path.read_bytes();path.write_bytes(b"bad")
        self.run_cli(p,"status",ok=False);path.write_bytes(original)
        self.assertEqual(self.run_cli(p,"status")["provenance"],"verified-local-release")

    def test_git_t12_concurrent_writer_staged_and_partial(self):
        p=self.project("repo",True);self.install(p,"core","0.2.1");self.stage_commit(p)
        (p/"app.py").write_bytes(b"changed");self.git(p,"add","--","app.py")
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        self.git(p,"commit","-m","fixture reviewed app change")
        old=(p/".framework/core/README.md").read_bytes()
        (p/".framework/core/README.md").write_bytes(b"dirty")
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        (p/".framework/core/README.md").write_bytes(old)
        prior=self.run_cli(p,"plan","--package",self.packages["core","0.2.2"])
        self.git(p,"switch","-c","other-branch")
        self.run_cli(p,"apply","--package",self.packages["core","0.2.2"],"--approve",prior["planDigest"],ok=False)
        self.git(p,"switch","main")
        # Create divergent cached upstream in the disposable repo only.
        self.git(p,"switch","other-branch")
        (p/"other.txt").write_bytes(b"other branch")
        self.git(p,"add","--","other.txt");self.git(p,"commit","-m","fixture other branch")
        self.git(p,"switch","main")
        (p/"main.txt").write_bytes(b"main branch")
        self.git(p,"add","--","main.txt");self.git(p,"commit","-m","fixture main branch")
        self.git(p,"branch","--set-upstream-to=other-branch","main")
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        self.git(p,"branch","--unset-upstream")
        self.crash(p,"prepared",self.packages["core","0.2.2"])
        recovery=self.run_cli(p,"recover-plan",trust=False)
        # Hold the actual OS writer lock while a second CLI attempts recovery.
        spec=importlib.util.spec_from_file_location("portable_lock_test",MGR)
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
        tx=p/".framework-manager/transactions"/recovery["operationId"]
        with mod.transaction_lock(tx):
            self.run_cli(p,"recover","--approve",recovery["recoveryDigest"],trust=False,ok=False)
            self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        self.recover(p)
        self.git(p,"update-index","--force-remove","--",".framework/core/README.md")
        self.run_cli(p,"git-check",ok=False)
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)

    def test_git_t13_path_filters_and_exact_bytes(self):
        p=self.project("repo",True);self.install(p);self.stage_commit(p)
        self.assertEqual(self.run_cli(p,"git-check")["sharedFiles"],8)
        (p/".gitattributes").write_bytes(ATTRS+b".framework/** filter=bad\n")
        self.run_cli(p,"git-check",ok=False)
        self.run_cli(p,"plan","--package",self.packages["core","0.2.2"],ok=False)
        (p/".gitattributes").write_bytes(ATTRS)
        self.run_cli(p,"git-check")
        (p/".framework/core/extra-runtime").mkdir()
        self.run_cli(p,"status",ok=False)
        (p/".framework/core/extra-runtime").rmdir()
        oid=self.git(p,"rev-parse","HEAD:.framework/core/README.md").decode()
        self.git(p,"update-index","--add","--cacheinfo","100644,"+oid+",.Framework/CORE/other.md")
        self.run_cli(p,"git-check",ok=False)
        q=self.project("bad-stage");src=self.case/"extra-stage";shutil.copytree(self.packages["core","0.2.2"],src)
        (src/"extra.txt").write_bytes(b"extra")
        self.run_cli(q,"plan","--package",src,ok=False)
        # On Windows use a disposable directory junction if symlink privileges are unavailable.
        linked=q/".framework-manager/packages/linked";target=self.packages["core","0.2.2"]
        try:linked.symlink_to(target,target_is_directory=True)
        except OSError:
            if os.name!="nt":raise
            r=subprocess.run(["cmd","/c","mklink","/J",str(linked),str(target)],capture_output=True)
            self.assertEqual(r.returncode,0,r.stderr)
        self.run_cli(q,"plan","--package",linked,ok=False)

    def test_git_t14_history_and_local_data(self):
        p=self.project("repo",True);self.install(p);base=self.stage_commit(p)
        # Deliberately malformed fixture-only commit via index, not real workspace data.
        oid=self.git(p,"rev-parse","HEAD:app.py").decode()
        self.git(p,"update-index","--add","--cacheinfo","100644,"+oid+",.workspace/work/synthetic.md")
        self.git(p,"commit","-m","negative fixture local data")
        self.git(p,"update-index","--force-remove","--",".workspace/work/synthetic.md")
        self.git(p,"commit","-m","negative fixture removal")
        tip=self.git(p,"rev-parse","HEAD").decode()
        self.run_cli(p,"git-check")
        self.run_cli(p,"git-check","--history-base",base,"--history-tip",tip,ok=False)
        q=self.clone(p,"clone")
        self.assertFalse((q/".framework-manager/transactions").exists())
        self.assertFalse((q/".workspace").exists())
        self.assertEqual(self.run_cli(q,"status")["stateDigest"],self.run_cli(p,"status")["stateDigest"])

    def test_git_t15_installed_draft_workflow_after_clone(self):
        p=self.project("repo",True);self.full(p);self.records(p);self.stage_commit(p)
        q=self.clone(p,"clone");before=hashes(q/"documents/markdown")
        pub=q/".framework/infrastructure/document-publishing"
        env=dict(os.environ);env.pop("AISDF_DIAGRAM_RUNTIME",None)
        def publish(op,cid,recipe,root):
            r=subprocess.run([sys.executable,"-B",str(pub/"publish.py"),op,"--records",
               str(q/"documents/markdown"/cid/"records"),"--mapping",str(pub/"mappings/compositions.json"),
               "--output",str(q/"documents"),"--recipe",recipe,"--root",root],cwd=q,env=env,
               capture_output=True,text=True,encoding="utf-8",timeout=90)
            self.assertIn(r.returncode,(0,2),r.stderr+r.stdout)
            return r.returncode,json.loads(r.stdout)
        for op in ("validate","publish","status"):
            code,data=publish(op,"project-management","pm-project-plan","PLN-001")
            self.assertEqual(code,0,data)
        code,data=publish("validate","requirement-engineering","re-specification","SRS-001")
        self.assertEqual(code,0,data)
        code,data=publish("publish","requirement-engineering","re-specification","SRS-001")
        self.assertEqual(code,2,data) # original RE example requires diagram; no compatible runtime provisioned
        self.assertEqual(data["overallStatus"],"incomplete-diagram")
        self.assertEqual(data["outputs"],{})
        code,status=publish("status","requirement-engineering","re-specification","SRS-001")
        self.assertEqual(status["status"],"not-generated")
        self.assertEqual(hashes(q/"documents/markdown"),before)
        self.assertEqual(self.run_cli(q,"status")["components"],PINS)
        self.run_cli(q,"git-check")

if __name__=="__main__":unittest.main()
