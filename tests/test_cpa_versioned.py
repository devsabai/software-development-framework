"""Exact V8 disposable cross-platform installation acceptance.

Runs only when an explicitly built test-local distribution is supplied.
No live Project, release or remote ref mutation.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
import csv
import copy

ROOT=Path(__file__).resolve().parents[1]
ENV="AISDF_CPA_V8_FIXTURE"
SHA_ENV="AISDF_CPA_V8_TRUST_SHA256"


def sha(raw):return hashlib.sha256(raw).hexdigest()


@unittest.skipUnless(os.environ.get(ENV) and os.environ.get(SHA_ENV),"Exact V8 disposable composition required")
class CpaExactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.release=Path(os.environ[ENV]).absolute()
        cls.trust=json.loads((cls.release/"trust.json").read_bytes())
        cls.result=json.loads((cls.release/"fixture-result.json").read_bytes())
        cls.anchor=os.environ[SHA_ENV]
        assert cls.anchor==sha((cls.release/"trust.json").read_bytes())==cls.result["trustSha256"]
        assert cls.trust["version"]=="0.16.0" and cls.result["scope"]=="disposable-not-release"
        assert sha((cls.release/"bootstrap_launch.py").read_bytes())==cls.result["bootstrapSha256"]
        assert sha((cls.release/"trusted_launch.py").read_bytes())==cls.result["launcherSha256"]
        raw=(cls.release/"git_distribution.py").read_bytes()
        assert sha(raw)==cls.trust["verifierSha256"]
        v=types.ModuleType("cpa_test_verifier")
        exec(compile(raw,"<cpa-test-verifier>","exec"),v.__dict__)
        cat,payloads,count=v.verify(cls.release/"store/repository",cls.trust["distributionCommit"],
                                   cls.trust["registrySha256"],cls.trust["catalogSha256"])
        assert count==cls.result["distributionFiles"] and len(payloads)==27
        assert cat["manager"]["version"]=="0.16.0"
        cls.payloads=payloads
        temp=tempfile.TemporaryDirectory(prefix="cpa authenticated runtime ")
        cls.addClassCleanup(temp.cleanup);cls.runtime=Path(temp.name)
        for n,b in payloads["manager","0.16.0"].items():
            path=cls.runtime/n;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)

    def win_acl(self,path,*,private=False,recursive=False):
        if os.name!="nt":return
        tool=Path(os.environ["SystemRoot"])/"System32/icacls.exe"
        args=[str(tool),str(path),"/setowner","*"+self.sid]
        if recursive:args.append("/T")
        subprocess.run(args,check=True,capture_output=True)
        if private:
            subprocess.run([str(tool),str(path),"/inheritance:r","/grant:r","*"+self.sid+":(OI)(CI)F"],
                           check=True,capture_output=True)

    def setUp(self):
        t=tempfile.TemporaryDirectory(prefix="cpa exact project ");self.addCleanup(t.cleanup)
        self.base=Path(t.name).resolve()
        if os.name=="nt":
            who=subprocess.check_output([str(Path(os.environ["SystemRoot"])/"System32/whoami.exe"),
                                         "/user","/fo","csv","/nh"],text=True)
            self.sid=next(csv.reader(who.splitlines()))[1]
            self.win_acl(self.base,private=True)
        else:self.base.chmod(0o700)
        self.project=self.base/"Project ข้อมูล";self.project.mkdir()
        self.control=self.base/"control";self.control.mkdir(mode=0o700);self.win_acl(self.control,private=True)
        self.backup=self.base/"backup";self.rehearsal=self.base/"rehearsal"
        self.docs=self.base/"docs";self.docs.mkdir()
        for n in ("README.md","context.json","project.md"):
            (self.docs/n).write_bytes((ROOT/"project-context"/n).read_bytes())
        self.planfile=self.base/"plan.json";self.grant=self.base/"grant.json"

    def git(self,*args,project=None):
        env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_AUTHOR_NAME="CPA Fixture",GIT_AUTHOR_EMAIL="fixture@example.invalid",
                   GIT_COMMITTER_NAME="CPA Fixture",GIT_COMMITTER_EMAIL="fixture@example.invalid")
        r=subprocess.run(["git","--no-optional-locks","-c","core.hooksPath="+os.devnull,
                         "-c","commit.gpgsign=false","-C",str(project or self.project),*args],
                         env=env,capture_output=True,timeout=120)
        self.assertEqual(r.returncode,0,r.stderr.decode("utf-8","replace"))
        return r.stdout

    def run_cmd(self,cmd,ok=True):
        r=subprocess.run(cmd,capture_output=True,encoding="utf-8",errors="replace",timeout=900)
        if not ok:
            self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
            return r.stderr
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        return json.loads(r.stdout)

    def boot(self,*args,project=None,control=None,ok=True):
        return self.run_cmd([sys.executable,"-I","-B","-X","utf8",str(self.release/"bootstrap_launch.py"),
                 "--project",str(project or self.project),"--control",str(control or self.control),
                 "--store",str(self.release/"store"),"--verifier",str(self.release/"git_distribution.py"),
                 "--trust-file",str(self.release/"trust.json"),"--trust-sha256",self.anchor,*args],ok=ok)

    def installed(self,*args,project=None,store_name="fixture"):
        project=project or self.project
        return self.run_cmd([sys.executable,"-I","-B","-X","utf8",str(self.release/"trusted_launch.py"),
                 "--project",str(project),"--store",str(project/".framework/manager/releases"/store_name),
                 "--trust-file",str(self.release/"trust.json"),"--trust-sha256",self.anchor,*args])

    def baseline(self,*,lfs=False,dirty=False,partial_context=False):
        self.git("init","-q","--template=")
        # Explicit fixture config only. Real project config is never changed.
        self.git("config","core.autocrlf","false")
        (self.project/"app.txt").write_bytes(b"application\n")
        self.git("add","--","app.txt");self.git("commit","-qm","baseline")
        if lfs:
            content=b"application binary data\x00\xff";oid=sha(content)
            pointer=("version https://git-lfs.github.com/spec/v1\noid sha256:"+oid+"\nsize "+str(len(content))+"\n").encode()
            (self.project/"asset.bin").write_bytes(pointer)
            self.git("add","--","asset.bin");self.git("commit","-qm","LFS pointer")
            for key,val in {"filter.lfs.clean":"git-lfs clean -- %f","filter.lfs.smudge":"git-lfs smudge -- %f",
                            "filter.lfs.process":"git-lfs filter-process","filter.lfs.required":"true"}.items():
                self.git("config","--local",key,val)
            (self.project/"asset.bin").write_bytes(content)
            obj=self.project/".git/lfs/objects"/oid[:2]/oid[2:4]/oid
            obj.parent.mkdir(parents=True);obj.write_bytes(content)
            (self.project/".gitattributes").write_bytes(b"*.bin filter=lfs diff=lfs merge=lfs -text\r\n")
        if dirty:
            (self.project/"app.txt").write_bytes(b"staged version\n");self.git("add","--","app.txt")
            (self.project/"app.txt").write_bytes(b"working version\n")
            (self.project/".serena").mkdir();(self.project/".serena/project.yml").write_bytes(b"fixture\n")
            (self.project/".gitignore").write_bytes(b"/ignored-local/\r\n")
            (self.project/"ignored-local").mkdir();(self.project/"ignored-local/settings").write_bytes(b"keep")
        if partial_context:
            context=self.project/"project-context";context.mkdir()
            (context/"README.md").write_bytes((self.docs/"README.md").read_bytes())
            (context/"owner-notes.md").write_bytes(b"preserve project notes\n")
        self.win_acl(self.project,recursive=True)

    def fresh(self,*,mode="framework",stage=False,policies=(),context=()):
        grant={"mode":mode,"shared":["core","project-management","requirement-engineering"] if mode=="framework" else [],
               "personal":["project-management"] if mode=="framework" else [],
               "stageShared":stage,"stagePolicies":list(policies),"stageContext":list(context)}
        self.grant.write_text(json.dumps(grant),encoding="utf-8")
        self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal))
        plan=self.boot("fresh-plan","--grant",str(self.grant),"--docs",str(self.docs),
                       "--backup",str(self.backup),"--rehearsal",str(self.rehearsal))
        self.planfile.write_text(json.dumps(plan),encoding="utf-8")
        # Exact plan approval negative gate before live writes.
        self.boot("fresh-apply","--plan",str(self.planfile),"--approve","0"*64,ok=False)
        self.assertFalse((self.project/".framework").exists())
        r=self.boot("fresh-apply","--plan",str(self.planfile),"--approve",plan["planDigest"])
        return plan,r

    def test_mode01_active_lfs_partial_context_no_staging(self):
        self.baseline(lfs=True,dirty=True,partial_context=True)
        index=(self.project/".git/index").read_bytes()
        lfs_before={p.relative_to(self.project).as_posix():p.read_bytes() for p in (self.project/".git/lfs").rglob("*") if p.is_file()}
        original_policy={n:(self.project/n).read_bytes() for n in (".gitignore",".gitattributes")}
        discovered=self.boot("git-discover")
        self.assertEqual(discovered["classification"],"review-required")
        self.assertEqual(discovered["activeLfsPaths"],["asset.bin"])
        plan,result=self.fresh(mode="context-only")
        self.assertEqual(plan["adoptionReview"]["context"]["README.md"]["action"],"reuse")
        self.assertEqual(plan["adoptionReview"]["context"]["context.json"]["action"],"add")
        self.assertEqual((self.project/".git/index").read_bytes(),index)
        self.assertEqual((self.project/"app.txt").read_bytes(),b"working version\n")
        self.assertEqual((self.project/"project-context/owner-notes.md").read_bytes(),b"preserve project notes\n")
        self.assertEqual(lfs_before,{p.relative_to(self.project).as_posix():p.read_bytes() for p in (self.project/".git/lfs").rglob("*") if p.is_file()})
        for n,raw in original_policy.items():
            self.assertTrue((self.project/n).read_bytes().startswith(raw))
        self.assertEqual(self.installed("status")["context"],"pass")

    def test_mode02_staging_and_clone_onboarding(self):
        self.baseline()
        names=("project-context/README.md","project-context/context.json","project-context/project.md")
        plan,result=self.fresh(stage=True,policies=(".gitignore",".gitattributes"),context=names)
        ready=self.installed("status")
        self.assertEqual(ready["managerVersion"],"0.16.0")
        self.assertEqual(ready["activation"]["enabled"],["project-management"])
        self.assertEqual(self.installed("git-check")["result"],"shared-index-verified")
        self.git("commit","-qm","Disposable shared installation")
        clone=self.base/"clone";self.git("-c","core.autocrlf=false","clone","--no-local",str(self.project),str(clone))
        self.win_acl(clone,recursive=True)
        control=self.base/"clone-control";control.mkdir(mode=0o700);self.win_acl(control,private=True)
        backup=self.base/"clone-backup";rehearsal=self.base/"clone-rehearsal"
        grant=self.base/"clone-grant.json";grant.write_text(json.dumps({"personal":["requirement-engineering"]}),encoding="utf-8")
        index=(clone/".git/index").read_bytes()
        self.boot("setup-backup","--backup",str(backup),"--rehearsal",str(rehearsal),project=clone,control=control)
        plan=self.boot("clone-plan","--grant",str(grant),"--backup",str(backup),"--rehearsal",str(rehearsal),project=clone,control=control)
        path=self.base/"clone-plan.json";path.write_text(json.dumps(plan),encoding="utf-8")
        self.boot("clone-apply","--plan",str(path),"--approve",plan["planDigest"],project=clone,control=control)
        self.assertEqual((clone/".git/index").read_bytes(),index)
        self.assertEqual(self.installed("status",project=clone)["activation"]["enabled"],["requirement-engineering"])
        self.assertEqual(self.installed("git-check",project=clone)["result"],"shared-index-verified")

    def test_adoption_mode02_dirty_active_lfs_explicit_stage(self):
        self.baseline(lfs=True,dirty=True,partial_context=True)
        before_index=self.git("ls-files","--stage","-z")
        before_lfs={p.relative_to(self.project).as_posix():p.read_bytes()
                    for p in (self.project/".git/lfs").rglob("*") if p.is_file()}
        old_policy={n:(self.project/n).read_bytes() for n in (".gitignore",".gitattributes")}
        paths=("app.txt","asset.bin",".serena/project.yml","ignored-local/settings","project-context/owner-notes.md")
        before_files={n:(self.project/n).read_bytes() for n in paths}
        selected=("project-context/README.md","project-context/context.json","project-context/project.md")
        plan,result=self.fresh(stage=True,policies=(".gitignore",".gitattributes"),context=selected)
        self.assertEqual(plan["adoptionReview"]["context"]["README.md"]["action"],"reuse")
        self.assertEqual(self.installed("status")["activation"]["enabled"],["project-management"])
        self.assertEqual(self.installed("git-check")["result"],"shared-index-verified")
        after_index=self.git("ls-files","--stage","-z")
        before={row.split(b"\t",1)[1]:row for row in before_index.split(b"\0") if row}
        after={row.split(b"\t",1)[1]:row for row in after_index.split(b"\0") if row}
        self.assertEqual({n:after[n] for n in before},before)
        self.assertNotIn(b".serena/project.yml",after)
        self.assertNotIn(b"ignored-local/settings",after)
        self.assertNotIn(b"project-context/owner-notes.md",after)
        self.assertEqual({n:(self.project/n).read_bytes() for n in paths},before_files)
        self.assertEqual({p.relative_to(self.project).as_posix():p.read_bytes()
                         for p in (self.project/".git/lfs").rglob("*") if p.is_file()},before_lfs)
        for n,raw in old_policy.items():
            self.assertTrue((self.project/n).read_bytes().startswith(raw))

    def test_adoption_mode02_autocrlf_no_stage(self):
        self.baseline(lfs=True,dirty=True,partial_context=True)
        self.git("config","core.autocrlf","true")
        # Git rewrites the config atomically; the elevated disposable runner
        # may assign Administrators as default owner. Reestablish the admitted
        # fixture profile on this one newly written config, not a real target.
        self.win_acl(self.project/".git/config")
        index=(self.project/".git/index").read_bytes()
        config=(self.project/".git/config").read_bytes()
        paths=("app.txt","asset.bin",".serena/project.yml","ignored-local/settings","project-context/README.md","project-context/owner-notes.md")
        before={n:(self.project/n).read_bytes() for n in paths}
        self.fresh(stage=False)
        self.assertEqual(self.installed("status")["managerVersion"],"0.16.0")
        self.assertEqual((self.project/".git/index").read_bytes(),index)
        self.assertEqual((self.project/".git/config").read_bytes(),config)
        self.assertEqual({n:(self.project/n).read_bytes() for n in paths},before)

    def test_conflicting_protected_path_blocks_before_backup(self):
        self.baseline()
        (self.project/".framework").mkdir();(self.project/".framework/foreign").write_bytes(b"unapproved")
        self.win_acl(self.project,recursive=True)
        discovered=self.boot("git-discover")
        self.assertEqual(discovered["classification"],"blocked")
        self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal),ok=False)
        self.assertFalse(self.backup.exists())

    def safety_grant(self,mode="framework"):
        self.grant.write_text(json.dumps({"mode":mode,
            "shared":["core"] if mode=="framework" else [],"personal":[],
            "stageShared":False,"stagePolicies":[],"stageContext":[]}),encoding="utf-8")

    def test_safety_reparse_or_symlink_blocks_backup(self):
        self.baseline()
        outside=self.base/"outside";outside.mkdir()
        (outside/"keep").write_bytes(b"external must not be traversed")
        link=self.project/"linked"
        if os.name=="nt":
            # Junction creation does not require the symlink privilege.
            cmd=Path(os.environ["SystemRoot"])/"System32/cmd.exe"
            subprocess.run([str(cmd),"/d","/c","mklink","/J",str(link),str(outside)],
                           capture_output=True,check=True)
        else:link.symlink_to(outside,target_is_directory=True)
        try:
            self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal),ok=False)
            self.assertFalse(self.backup.exists())
            self.assertFalse((self.project/".framework").exists())
            self.assertEqual((outside/"keep").read_bytes(),b"external must not be traversed")
        finally:
            if os.name=="nt":link.rmdir()
            else:link.unlink()

    def test_safety_managed_lfs_filter_blocks_plan(self):
        self.baseline(lfs=True)
        p=self.project/".gitattributes";p.write_bytes(p.read_bytes()+b"*.py filter=lfs\r\n")
        self.safety_grant()
        index=(self.project/".git/index").read_bytes()
        self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal))
        error=self.boot("fresh-plan","--grant",str(self.grant),"--docs",str(self.docs),
                        "--backup",str(self.backup),"--rehearsal",str(self.rehearsal),ok=False)
        self.assertIn("transformation",error.lower())
        self.assertFalse((self.project/".framework").exists())
        self.assertEqual((self.project/".git/index").read_bytes(),index)

    def test_safety_stale_plan_blocks_before_live_write(self):
        self.baseline()
        self.safety_grant()
        self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal))
        plan=self.boot("fresh-plan","--grant",str(self.grant),"--docs",str(self.docs),
                       "--backup",str(self.backup),"--rehearsal",str(self.rehearsal))
        self.planfile.write_text(json.dumps(plan),encoding="utf-8")
        index=(self.project/".git/index").read_bytes()
        (self.project/"app.txt").write_bytes(b"changed after approval")
        self.boot("fresh-apply","--plan",str(self.planfile),"--approve",plan["planDigest"],ok=False)
        self.assertFalse((self.project/".framework").exists())
        self.assertEqual((self.project/"app.txt").read_bytes(),b"changed after approval")
        self.assertEqual((self.project/".git/index").read_bytes(),index)

    def test_safety_unknown_filter_blocks_discovery(self):
        self.baseline()
        self.git("config","filter.custom.clean","untrusted-cpa-fixture-command")
        self.win_acl(self.project/".git/config")
        index=(self.project/".git/index").read_bytes()
        self.boot("git-discover",ok=False)
        self.assertEqual((self.project/".git/index").read_bytes(),index)
        self.assertFalse((self.project/".framework").exists())

    def test_safety_staged_policy_not_adopted(self):
        self.baseline()
        (self.project/".gitignore").write_bytes(b"unapproved staged policy\n")
        self.git("add","--",".gitignore")
        self.win_acl(self.project,recursive=True)
        index=(self.project/".git/index").read_bytes()
        self.assertEqual(self.boot("git-discover")["classification"],"blocked")
        self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal),ok=False)
        self.assertFalse(self.backup.exists())
        self.assertEqual((self.project/".git/index").read_bytes(),index)

    def test_safety_non_git_context_only_preserves_application(self):
        (self.project/"app.txt").write_bytes(b"original non-git application")
        self.win_acl(self.project,recursive=True)
        self.fresh(mode="context-only")
        self.assertEqual(self.installed("status")["context"],"pass")
        self.assertFalse((self.project/".git").exists())
        self.assertEqual((self.project/"app.txt").read_bytes(),b"original non-git application")

    def old_release(self,version):
        # Historical verifier inputs are independently pinned. V4 is the
        # exact prefix of V5 plus its original entry point, verified by hash.
        names={"0.13.0":"ins-v5","0.14.0":"mup-v6","0.15.0":"gsm-v7"}
        anchors={"0.12.1":"d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7",
                 "0.13.0":"a8af3cd857d55abd9182c828d6656acc8363b2e1b8756f45553ca40b4277c21c",
                 "0.14.0":"8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a",
                 "0.15.0":"b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59"}
        if version=="0.12.1":
            # Use the exact, public V4 trust profile, reconstructed from
            # historical pins and checked against the independent SHA.
            old={"version":"0.12.1","distributionCommit":"388c18644a4da94bd70c3051ac4e5f8b258d522f",
                 "catalogSha256":"9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e",
                 "sourceCommit":"67b0b62676b834f442d8db34f1fee614b55a0ff1",
                 "manifestSha256":"b6fb5ad36f22b0ed6beaf505d24ab54bd3f325c0476360839e9b650f1d0e3803",
                 "payloadDigest":"95eb38129b8418dd42acb7f4f21c486259d35590ce5e21da30c6842aba811e41",
                 "verifierSha256":"aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb",
                 "registrySha256":self.trust["registrySha256"],
                 "historicalRegistrySha256":self.trust["historicalRegistrySha256"]}
            raw=(json.dumps(old,sort_keys=True,separators=(",",":"))+"\n").encode()
            source=(ROOT/"releases/ins-v5/git_distribution.py").read_bytes()
            prefix=source.split(b'"""V5 adds only the INS Manager to the exact V4 distribution."""')[0]
            verifier=prefix[:-1]+b'if __name__ == "__main__":\n    try:\n        main_v4()\n    except (DistributionError, OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:\n        print("Git distribution blocked: " + str(exc), file=sys.stderr)\n        sys.exit(1)\n'
        else:
            delivery=ROOT/"releases"/names[version]
            raw=(delivery/"trust.json").read_bytes()
            verifier=(delivery/"git_distribution.py").read_bytes()
            old=json.loads(raw)
        self.assertEqual(sha(raw),anchors[version])
        self.assertEqual(sha(verifier),old["verifierSha256"])
        path=self.base/"historical-trust.json";path.write_bytes(raw)
        return old,verifier,path,anchors[version]

    def seed_old_layout(self,version):
        # This is a synthesized exact predecessor shared checkout, not
        # historical native Windows installation. No V7 platform gate bypass.
        self.baseline(lfs=True,dirty=False)
        old,verifier,path,anchor=self.old_release(version)
        self.old=old;self.old_path=path;self.old_anchor=anchor
        fw=self.project/".framework";manager=fw/"manager"
        store=manager/"releases/fixture";store.mkdir(parents=True)
        self.old_store=store
        shutil.copytree(self.release/"store/repository",store/"repository",symlinks=False)
        (store/"git-pin.json").write_text(json.dumps({"commit":old["distributionCommit"]}),encoding="utf-8")
        module=types.ModuleType("exact_historical_fixture")
        exec(compile(verifier,"<historical-fixture>","exec"),module.__dict__)
        cat,payloads,_=module.verify(store/"repository",old["distributionCommit"],
                                    old["registrySha256"],old["catalogSha256"])
        self.assertEqual(cat["manager"]["version"],version)
        self.assertTrue(all(self.payloads[k]==b for k,b in payloads.items()))
        for name,data in payloads["manager",version].items():
            p=manager/"bin"/version/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
        vpath=manager/"bin/release-verifier"/version/"git_distribution.py"
        vpath.parent.mkdir(parents=True);vpath.write_bytes(verifier)
        # Use authenticated V8 helper to construct the identical shared
        # component layout and personal selection in a disposable fixture.
        script=r"""
import sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot,fresh_setup
from layout_transaction import _admit,_stage
from shared_workflow import personal_plan,apply_personal
project,docs,store,trust_file=map(Path,sys.argv[2:])
assert project.parent.name.startswith("cpa exact project ")
approved=json.loads(trust_file.read_bytes())
fw=project/".framework"
verifier=fw/"manager/bin/release-verifier"/approved["version"]/"git_distribution.py"
raw,payloads,count=fresh_setup._load_verified(verifier,approved,store)
selection={cid:{"version":v,"registrySha256":approved["registrySha256"]} for cid,v in
    {"core":"0.3.1","project-management":"0.1.3","requirement-engineering":"0.1.3","document-publishing":"0.12.0"}.items()}
trust=[(store,h) for h in [approved["registrySha256"],*approved["historicalRegistrySha256"]]]
comps=_admit({"trust":trust,"payloads":payloads},selection)
_stage(fw/"installed",comps,payloads)
config={"schemaVersion":"0.1.0","installationStrategy":"tracked","manager":approved,
        "activationPolicy":{"scope":"workspace","defaultEnabled":False,"allowPersonalActivation":True}}
(fw/"project-config.json").write_bytes(pilot.canonical(config))
context=project/"project-context";context.mkdir()
for n,b in fresh_setup._documents(docs).items():(context/n).write_bytes(b)
(project/"AGENTS.md").write_bytes(fresh_setup.AGENT)
(project/".gitignore").write_bytes((Path(sys.argv[1])/"shared_installation_gitignore.txt").read_bytes())
policy=project/".gitattributes";old=policy.read_bytes()
policy.write_bytes(old+b".framework/** -text !eol\r\n")
pp=personal_plan(project,approved=approved,store=store,selected=["project-management"])
apply_personal(project,pp,approved_digest=pp["planDigest"])
print(json.dumps({"result":"fixture"}))
"""
        self.run_cmd([sys.executable,"-I","-B","-X","utf8","-c",script,str(self.runtime),
                      str(self.project),str(self.docs),str(store),str(path)])
        self.git("add","--",".framework/project-config.json",".framework/installed",
                 ".framework/manager/bin","project-context","AGENTS.md",".gitignore",".gitattributes")
        self.git("commit","-qm","Exact historical shared checkout fixture")
        (self.project/"app.txt").write_bytes(b"staged version\n");self.git("add","--","app.txt")
        (self.project/"app.txt").write_bytes(b"working version\n")
        (self.project/".serena").mkdir();(self.project/".serena/project.yml").write_bytes(b"preserve")
        self.win_acl(self.project,recursive=True)
        # Verify old shared bytes/Context/activation using authenticated
        # target runtime, which explicitly supports independent source pin.
        script="""
import sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from manager_upgrade import verify_old
p,store,t=map(Path,sys.argv[2:])
ready,index=verify_old(p,json.loads(t.read_bytes()),store)
print(json.dumps({"ready":ready,"index":index},ensure_ascii=False))
"""
        checked=self.run_cmd([sys.executable,"-I","-B","-X","utf8","-c",script,str(self.runtime),
                              str(self.project),str(store),str(path)])
        self.assertEqual(checked["ready"]["managerVersion"],version)
        self.assertEqual(checked["ready"]["activation"]["enabled"],["project-management"])
        self.assertEqual(checked["index"]["result"],"shared-index-verified")
        return checked["ready"]

    def upgrade(self,op,*args,ok=True):
        return self.boot(op,"--source-trust-file",str(self.old_path),"--source-trust-sha256",self.old_anchor,
                         "--source-store",str(self.old_store),"--backup",str(self.backup),
                         "--rehearsal",str(self.rehearsal),*args,ok=ok)

    def upgrade_case(self,version,interrupt=False):
        ready=self.seed_old_layout(version)
        raw_index=(self.project/".git/index").read_bytes()
        config=(self.project/".framework/project-config.json").read_bytes()
        self.upgrade("upgrade-backup")
        plan=self.upgrade("upgrade-plan")
        self.planfile.write_text(json.dumps(plan),encoding="utf-8")
        self.assertEqual(plan["personal"],"preserve")
        if interrupt:
            script="""
import sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import manager_upgrade as u
p=json.loads(Path(sys.argv[2]).read_bytes())
assert Path(p["project"]).parent.name.startswith("cpa exact project ")
original=u.move
def move(src,dst):
    original(src,dst)
    if dst==Path(p["control"])/"retired/5":
        raise OSError("injected CPA config retirement")
u.move=move
u.apply(p,approved_digest=p["planDigest"])
"""
            r=subprocess.run([sys.executable,"-I","-B","-X","utf8","-c",script,str(self.runtime),str(self.planfile)],
                             capture_output=True,encoding="utf-8",timeout=900)
            self.assertNotEqual(r.returncode,0);self.assertIn("injected CPA config retirement",r.stderr)
            q=self.upgrade("upgrade-recover-plan","--plan",str(self.planfile))
            recovery=self.base/"recovery.json";recovery.write_text(json.dumps(q),encoding="utf-8")
            r=self.upgrade("upgrade-recover","--plan",str(self.planfile),"--recovery",str(recovery),
                           "--approve",q["recoveryDigest"])
            self.assertEqual(r["managerVersion"],version)
            self.assertEqual((self.project/".framework/project-config.json").read_bytes(),config)
        else:
            r=self.upgrade("upgrade-apply","--plan",str(self.planfile),"--approve",plan["planDigest"])
            self.assertEqual(r["managerVersion"],"0.16.0")
            result=self.installed("status",store_name="upgrade-0.16.0")
            self.assertEqual(result["lockSha256"],ready["lockSha256"])
            self.assertEqual(result["activationSha256"],ready["activationSha256"])
        self.assertEqual((self.project/".git/index").read_bytes(),raw_index)
        self.assertEqual((self.project/"app.txt").read_bytes(),b"working version\n")
        self.assertEqual((self.project/".serena/project.yml").read_bytes(),b"preserve")
        self.assertTrue(self.old_store.exists())

    def test_upgrade_v4(self):self.upgrade_case("0.12.1")
    def test_upgrade_v5(self):self.upgrade_case("0.13.0")
    def test_upgrade_v6(self):self.upgrade_case("0.14.0")
    def test_upgrade_v7(self):self.upgrade_case("0.15.0")
    def test_upgrade_v7_interrupted_rollback(self):self.upgrade_case("0.15.0",interrupt=True)
