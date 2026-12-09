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
        r=subprocess.run(cmd,capture_output=True,encoding="utf-8",errors="replace",timeout=420)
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

    def test_conflicting_protected_path_blocks_before_backup(self):
        self.baseline()
        (self.project/".framework").mkdir();(self.project/".framework/foreign").write_bytes(b"unapproved")
        self.win_acl(self.project,recursive=True)
        discovered=self.boot("git-discover")
        self.assertEqual(discovered["classification"],"blocked")
        self.boot("setup-backup","--backup",str(self.backup),"--rehearsal",str(self.rehearsal),ok=False)
        self.assertFalse(self.backup.exists())
