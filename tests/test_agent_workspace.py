"""UP-06.5 policy scenarios with actual disposable Git/Manager operations.
Not an agent runtime or proof of live LLM adherence.
"""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
PY=sys.executable
RELEASE=ROOT/"releases/local_release.py"
CORE=ROOT/"core"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory(path):
    return {p.relative_to(path).as_posix():sha(p) for p in path.rglob("*") if p.is_file()}

def run(args,cwd,ok=True):
    r=subprocess.run([str(x) for x in args],cwd=cwd,capture_output=True,text=True,encoding="utf-8",timeout=120)
    if ok and r.returncode:
        raise AssertionError(str(args)+"\n"+r.stdout+r.stderr)
    return r

def git(path,*args,ok=True):
    return run(["git","-C",path,*args],path,ok)

def git_identity(path):
    git(path,"config","user.name","Fixture")
    git(path,"config","user.email","fixture@example.invalid")
    git(path,"config","commit.gpgsign","false")
    git(path,"config","core.autocrlf","false")

class GitWorkspaceTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-workspace-git-")
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.remote=self.root/"remote.git"
        self.a=self.root/"a"; self.b=self.root/"b"
        git(self.root,"init","--bare","--initial-branch=main",self.remote)
        git(self.root,"clone","-c","core.autocrlf=false",self.remote,self.a); git_identity(self.a)
        (self.a/".gitignore").write_bytes(b"/.workspace/\n")
        (self.a/"app.py").write_bytes(b"VALUE = 1\n")
        git(self.a,"add","."); git(self.a,"commit","-m","fixture baseline"); git(self.a,"push","-u","origin","main")
        git(self.root,"clone","-c","core.autocrlf=false",self.remote,self.b); git_identity(self.b)
        self.base=git(self.b,"rev-parse","HEAD").stdout.strip()
        self.work=self.b/".workspace/work/AWR-001.md"; self.work.parent.mkdir(parents=True)
        self.work.write_bytes(b"local checkpoint\n")

    def publish(self,name="app.py",content=b"VALUE = 2\n"):
        p=self.a/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(content)
        git(self.a,"add","-f","--",name); git(self.a,"commit","-m","collaborator change")
        git(self.a,"push","origin","main")
        return git(self.a,"rev-parse","HEAD").stdout.strip()

    def counts(self):
        return tuple(map(int,git(self.b,"rev-list","--left-right","--count","HEAD...@{upstream}").stdout.split()))

    def test_cached_equal_is_stale_then_approved_exact_fast_forward(self):
        before=self.work.read_bytes(); prior=sha(self.b/"app.py")
        target=self.publish()
        self.assertEqual(self.counts(),(0,0)) # cached, NOT fresh
        git(self.b,"fetch","origin")
        self.assertEqual(self.counts(),(0,1))
        self.assertEqual(git(self.b,"rev-parse","HEAD").stdout.strip(),self.base)
        self.assertEqual(git(self.b,"status","--porcelain").stdout,"")
        self.assertEqual(git(self.b,"rev-parse","@{upstream}").stdout.strip(),target)
        self.assertEqual(git(self.b,"diff","--name-only",self.base,target).stdout.strip(),"app.py")
        # Simulated explicit fixture approval, not an actual Human grant.
        git(self.b,"merge","--ff-only","--no-overwrite-ignore",target)
        self.assertEqual(self.counts(),(0,0))
        self.assertNotEqual(sha(self.b/"app.py"),prior)
        self.assertEqual(self.work.read_bytes(),before)
        # Baseline input changed; previous completed step requires revalidation.
        self.assertEqual(git(self.b,"diff","--name-only",self.base,"HEAD").stdout.strip(),"app.py")

    def test_dirty_overlap_preserved_and_fast_forward_rejected(self):
        target=self.publish()
        local=b"VALUE = 99\n"; (self.b/"app.py").write_bytes(local)
        git(self.b,"fetch","origin")
        self.assertIn("app.py",git(self.b,"status","--porcelain").stdout)
        r=git(self.b,"merge","--ff-only","--no-overwrite-ignore",target,ok=False)
        self.assertNotEqual(r.returncode,0)
        self.assertEqual((self.b/"app.py").read_bytes(),local)
        self.assertEqual(git(self.b,"rev-parse","HEAD").stdout.strip(),self.base)

    def test_ahead_diverged_and_no_push(self):
        (self.b/"local.py").write_bytes(b"# local\n")
        git(self.b,"add","local.py"); git(self.b,"commit","-m","local")
        self.assertEqual(self.counts(),(1,0))
        target=self.publish()
        git(self.b,"fetch","origin")
        self.assertEqual(self.counts(),(1,1))
        head=git(self.b,"rev-parse","HEAD").stdout.strip()
        self.assertNotEqual(git(self.b,"merge","--ff-only","--no-overwrite-ignore",target,ok=False).returncode,0)
        self.assertEqual(git(self.b,"rev-parse","HEAD").stdout.strip(),head)
        self.assertEqual(git(self.remote,"rev-parse","main").stdout.strip(),target)

    def test_ignored_collision_and_shared_history_detection(self):
        before=self.work.read_bytes()
        target=self.publish(".workspace/work/AWR-001.md",b"foreign workspace\n")
        git(self.b,"fetch","origin")
        self.assertIn(".workspace/work/AWR-001.md",git(self.b,"log","--format=","--name-only",self.base+".."+target,"--",".workspace").stdout)
        self.assertNotEqual(git(self.b,"merge","--ff-only","--no-overwrite-ignore",target,ok=False).returncode,0)
        self.assertEqual(self.work.read_bytes(),before)
        self.assertEqual(git(self.b,"rev-parse","HEAD").stdout.strip(),self.base)

    def test_ignore_and_personal_branch_history_isolation(self):
        self.assertEqual(git(self.b,"check-ignore",".workspace/work/AWR-001.md").returncode,0)
        git(self.b,"add",".")
        self.assertEqual(git(self.b,"diff","--cached","--name-only").stdout,"")
        self.assertEqual(git(self.b,"ls-files","--",".workspace").stdout,"")
        git(self.b,"switch","-c","personal/fixture")
        git(self.b,"add","-f","--",".workspace/work/AWR-001.md")
        git(self.b,"commit","-m","explicit private fixture exception")
        git(self.b,"rm","--",".workspace/work/AWR-001.md")
        git(self.b,"commit","-m","remove from tip only")
        self.assertEqual(git(self.b,"ls-files","--",".workspace").stdout,"")
        self.assertIn(".workspace/work/AWR-001.md",git(self.b,"log","--format=","--name-only",self.base+"..HEAD","--",".workspace").stdout)
        self.assertEqual(git(self.remote,"rev-parse","main").stdout.strip(),self.base)

    def test_missing_upstream_and_failed_fetch_are_not_fresh(self):
        git(self.b,"branch","--unset-upstream")
        self.assertNotEqual(git(self.b,"rev-parse","@{upstream}",ok=False).returncode,0)
        git(self.b,"remote","set-url","origin",self.root/"absent.git")
        self.assertNotEqual(git(self.b,"fetch","origin",ok=False).returncode,0)
        self.assertEqual(git(self.b,"rev-parse","HEAD").stdout.strip(),self.base)

class WorkspacePackageTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-workspace-package-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name); self.project=self.base/"project"; self.project.mkdir()
        self.stage=self.base/"stage"; self.stage.mkdir()
        self.store=Path(os.environ.get("AISDF_TEST_UP065_RELEASE_STORE",str(ROOT/"releases/storage/local-pilot-up06.5"))).absolute()
        self.anchor=(ROOT/"releases/LOCAL_PILOT_UP06_5_REGISTRY.sha256").read_text(encoding="utf-8").strip()
        if not self.store.exists():
            self.store=self.base/"release-store"
            result=self.release("build","--repo",ROOT,"--spec",ROOT/"releases/LOCAL_PILOT_UP06_5_INPUT.json","--store",self.store)
            self.assertEqual(result["registrySha256"],self.anchor)
        self.release("verify","--store",self.store,"--registry-sha256",self.anchor)
        self.mgr=self.extract("manager","0.6.0")/"pilot.py"
        self.target=self.extract("core","0.2.2")

    def release(self,*args):
        return json.loads(run([PY,"-B",RELEASE,*args],ROOT).stdout)

    def extract(self,cid,version):
        dest=self.stage/(cid+"-"+version)
        self.release("extract","--store",self.store,"--registry-sha256",self.anchor,"--component",cid,"--version",version,"--destination",dest)
        return dest

    def cli(self,*args):
        return json.loads(run([PY,"-B",self.mgr,*args,"--project",self.project],self.project).stdout)

    def apply(self,source):
        p=self.cli("plan","--package",source)
        self.cli("apply","--package",source,"--approve",p["planDigest"])
        return p

    def test_fresh_core_only_does_not_create_workspace(self):
        self.apply(self.target)
        self.assertFalse((self.project/".workspace").exists())
        self.assertEqual(self.cli("status")["components"],{"core":"0.2.2"})
        self.assertEqual(self.cli("status")["result"],"verified-managed-state")
        self.assertTrue((self.project/".framework/core/AGENT_WORKFLOW.md").is_file())
        self.assertIn("AGENT_WORKFLOW.md",(self.project/".framework/core/README.md").read_text(encoding="utf-8"))
        self.assertTrue((self.project/"AGENTS.md").is_file())

    def test_interrupted_core_update_recovery_preserves_workspace(self):
        self.apply(self.extract("core","0.2.1"))
        ws=self.project/".workspace"; (ws/"work").mkdir(parents=True)
        (ws/"work/AWR-001.md").write_bytes(b"local in-progress checkpoint\n")
        before=inventory(ws); original=self.cli("status")
        p=self.cli("plan","--package",self.target)
        script=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
pilot._OPERATOR_RELEASE_GATES=True
old=pilot.checkpoint
def checkpoint(tx,j,phase):
    old(tx,j,phase)
    if phase=="prepared": os._exit(77)
pilot.checkpoint=checkpoint
pilot.apply(Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[4])
"""
        crash=run([PY,"-B","-c",script,self.mgr.parent,self.project,self.target,p["planDigest"]],self.project,ok=False)
        self.assertEqual(crash.returncode,77,crash.stderr)
        self.assertNotEqual(run([PY,"-B",self.mgr,"status","--project",self.project],self.project,ok=False).returncode,0)
        recovery=self.cli("recover-plan")
        self.assertEqual(self.cli("recover","--approve",recovery["recoveryDigest"])["result"],"rolled-back-verified")
        self.assertEqual(self.cli("status"),original)
        self.assertEqual(inventory(ws),before)
        self.apply(self.target)
        self.assertEqual(inventory(ws),before)

    def test_direct_update_preserves_workspace_agent_artifacts_and_deletion(self):
        self.apply(self.extract("core","0.2.1"))
        for cid,ver in (("project-management","0.1.1"),("requirement-engineering","0.1.1"),("document-publishing","0.11.0")):
            self.apply(self.extract(cid,ver))
        ws=self.project/".workspace"; (ws/"work").mkdir(parents=True)
        (ws/"work/AWR-001.md").write_bytes(b"private checkpoint\n")
        (ws/"temp").mkdir(); (ws/"temp/raw.log").write_bytes(b"local\n")
        (self.project/"app.py").write_bytes(b"assert 2+2==4\n")
        records=self.project/"documents/markdown/project-management/records"
        shutil.copytree(ROOT/"project-context/modules/project-management/examples",records)
        agent=(self.project/"AGENTS.md"); agent.write_bytes(agent.read_bytes()+b"\n# Local customization\n")
        preserved=inventory(ws); source=inventory(records); agent_hash=sha(agent)
        plan=self.apply(self.target)
        self.assertEqual(plan["action"],"update")
        self.assertIsNone(plan["migration"])
        self.assertNotIn("agentEntryPoint",plan)
        self.assertEqual(inventory(ws),preserved)
        self.assertEqual(inventory(records),source)
        self.assertEqual(sha(agent),agent_hash)
        fw=self.project/".framework"; managed=inventory(fw)
        status=self.cli("status")
        self.assertEqual(status["result"],"verified-managed-state")
        self.assertEqual(status["components"],{"core":"0.2.2","project-management":"0.1.1","requirement-engineering":"0.1.1","document-publishing":"0.11.0"})
        # Human disposal simulated ONLY in temporary fixture.
        shutil.rmtree(ws)
        self.assertEqual(inventory(fw),managed)
        self.assertEqual(self.cli("status"),status)
        self.assertEqual(inventory(records),source)
        run([PY,"-B",self.project/"app.py"],self.project)
        pub=fw/"infrastructure/document-publishing"
        args=["--records",records,"--mapping",pub/"mappings/compositions.json","--output",self.project/"documents","--recipe","pm-project-plan","--root","PLN-001"]
        for op in ("validate","publish","status"):
            run([PY,"-B",pub/"publish.py",op,*args],self.project)
        self.assertTrue((self.project/"documents/index.html").is_file())
        self.assertEqual(inventory(records),source)
        self.assertFalse(ws.exists())

class ContractTests(unittest.TestCase):
    def test_descriptor_and_links(self):
        descriptor=json.loads((CORE/"core.json").read_bytes())
        self.assertEqual(descriptor["version"],"0.3.0")
        self.assertEqual(descriptor["update"],{"directFrom":["0.2.2"],"migrations":[]})
        self.assertEqual(set(descriptor["payload"]),{
            p.relative_to(CORE).as_posix() for p in CORE.rglob("*") if p.is_file()})
        for name in descriptor["payload"]:
            self.assertNotIn(b"\r",(CORE/name).read_bytes())
        for name in ("AGENT_WORKFLOW.md","AGENT_WORK_RECORD.md","AGENT_WORKSPACE.md"):
            self.assertIn(name,(CORE/"README.md").read_text(encoding="utf-8"))
        self.assertIn("/.workspace/",(ROOT/".gitignore").read_text(encoding="utf-8"))

    def test_record_example_and_interrupted_checkpoint_reconciliation(self):
        raw=(CORE/"AGENT_WORK_RECORD.md").read_text(encoding="utf-8")
        data=json.loads(raw.split("```json\n",1)[1].split("\n```",1)[0])
        with tempfile.TemporaryDirectory(prefix="aisdf-record-") as folder:
            root=Path(folder); record=root/"AWR-001.md"; output=root/"result.txt"
            def encode(d):
                return ("# "+d["title"]+"\n\n```json\n"+json.dumps(d,indent=2)+"\n```\n").encode()
            def save(d,expected):
                if record.read_bytes()!=expected:
                    raise ValueError("stale record")
                d["revision"]+=1
                d["updatedAt"]=datetime.now(timezone.utc).isoformat()
                new=encode(d); tmp=root/"checkpoint.tmp"; tmp.write_bytes(new)
                if record.read_bytes()!=expected: raise ValueError("stale record")
                os.replace(tmp,record)
                return new
            record.write_bytes(encode(data)); before=record.read_bytes()
            data["metadata"]["status"]="in-progress"; data["metadata"]["steps"][0]["status"]="in-progress"
            checkpoint=save(data,before)
            output.write_bytes(b"actual step output\n") # interruption before completion save
            # New session reads persistent state and actual output instead of replaying.
            resumed=json.loads(record.read_text(encoding="utf-8").split("```json\n",1)[1].split("\n```",1)[0])
            self.assertEqual(resumed["metadata"]["steps"][0]["status"],"in-progress")
            self.assertEqual(output.read_bytes(),b"actual step output\n")
            resumed["metadata"]["steps"][0]["status"]="completed"
            resumed["metadata"]["steps"][0]["evidence"]=[sha(output)]
            committed=save(resumed,checkpoint)
            with self.assertRaises(ValueError): save(data,checkpoint)
            self.assertEqual(record.read_bytes(),committed)
            self.assertEqual(resumed["revision"],3)
