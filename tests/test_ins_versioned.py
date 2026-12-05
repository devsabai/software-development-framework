"""Exact controlled V5 public bootstrap acceptance in disposable Linux Projects.

Explicit external release and independent launcher/trust digests required.
No live target, release mutation, network, or automatic recovery.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
ENV=("AISDF_INS_V5_RELEASE","AISDF_INS_V5_TRUST_SHA256","AISDF_INS_V5_BOOTSTRAP_SHA256",
     "AISDF_INS_V5_LAUNCHER_SHA256")


@unittest.skipUnless(all(os.environ.get(n) for n in ENV),"Exact reviewed V5 inputs required")
class VersionedInsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.release=Path(os.environ[ENV[0]])
        cls.trust_sha=os.environ[ENV[1]]
        for n,d in (("trust.json",cls.trust_sha),("bootstrap_launch.py",os.environ[ENV[2]]),
                    ("trusted_launch.py",os.environ[ENV[3]])):
            assert hashlib.sha256((cls.release/n).read_bytes()).hexdigest()==d
        cls.trust=json.loads((cls.release/"trust.json").read_bytes())
        assert cls.trust["version"]=="0.13.0"
        assert hashlib.sha256((cls.release/"git_distribution.py").read_bytes()).hexdigest()==cls.trust["verifierSha256"]

    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-ins-v5-test-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project=self.base/"project";self.project.mkdir()
        self.control=self.base/"control";self.control.mkdir(mode=0o700)
        self.docs=self.base/"context";self.docs.mkdir()
        for n in ("README.md","context.json","project.md"):
            (self.docs/n).write_bytes((ROOT/"project-context"/n).read_bytes())
        self.grant=self.base/"grant.json"
        self.planfile=self.base/"plan.json"

    def git(self,*args,project=None):
        return subprocess.check_output(["git","--no-optional-locks","-C",str(project or self.project),*args],
                                       stderr=subprocess.PIPE)

    def seed(self):
        self.git("init","-q","--template=")
        (self.project/"app.py").write_bytes(b"# existing application\n")
        (self.project/".gitignore").write_bytes(b"/cache/\n")
        (self.project/".gitignore").chmod(0o640)
        (self.project/".gitattributes").write_bytes(b"*.py text eol=lf\n")
        self.git("add","--",".")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@localhost","commit","-qm","application")

    def command(self,*args,project=None,control=None,trust_sha=None,ok=True):
        cmd=[sys.executable,"-I","-B",str(self.release/"bootstrap_launch.py"),
             "--project",str(project or self.project),"--control",str(control or self.control),
             "--store",str(self.release/"store"),"--verifier",str(self.release/"git_distribution.py"),
             "--trust-file",str(self.release/"trust.json"),"--trust-sha256",trust_sha or self.trust_sha,*args]
        r=subprocess.run(cmd,capture_output=True,text=True,encoding="utf-8",timeout=180)
        if not ok:
            self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
            return r.stderr
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        return json.loads(r.stdout)

    def installed(self,*args,project=None,ok=True):
        project=project or self.project
        cmd=[sys.executable,"-I","-B",str(self.release/"trusted_launch.py"),
             "--project",str(project),"--store",str(project/".framework/manager/releases/fixture"),
             "--trust-file",str(self.release/"trust.json"),"--trust-sha256",self.trust_sha,*args]
        r=subprocess.run(cmd,capture_output=True,text=True,encoding="utf-8",timeout=180)
        if not ok:
            self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
            return r.stderr
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        return json.loads(r.stdout)

    def make_plan(self,mode,shared,personal,stage):
        self.grant.write_text(json.dumps(dict(mode=mode,shared=shared,personal=personal,stageShared=stage)),encoding="utf-8")
        p=self.command("fresh-plan","--grant",str(self.grant),"--docs",str(self.docs))
        self.assertFalse(any(self.control.iterdir()))
        self.assertFalse((self.project/".framework").exists())
        self.planfile.write_text(json.dumps(p),encoding="utf-8")
        return p

    def apply(self,p):
        return self.command("fresh-apply","--plan",str(self.planfile),"--approve",p["planDigest"])

    def test_context_only_exact_release(self):
        self.seed()
        p=self.make_plan("context-only",[],[],True)
        r=self.apply(p)
        self.assertEqual(r["gitCheck"]["result"],"context-only-index-verified")
        self.assertEqual(self.installed("status")["mode"],"context-only")
        self.assertFalse((self.project/".framework/installed").exists())
        self.assertFalse((self.project/"AGENTS.md").exists())
        self.assertFalse((self.project/".workspace").exists())
        self.assertFalse((self.project/".framework/manager/plans/ins-in-progress.json").exists())
        self.assertEqual((self.project/".gitignore").stat().st_mode&0o777,0o640)
        self.assertEqual((self.project/"app.py").read_bytes(),b"# existing application\n")
        self.assertEqual(self.command("inspect-interruption")["phase"],"completed")

    def test_one_approval_all_shared_and_clone(self):
        self.seed()
        # Preserve existing reviewed Context and an additional canonical file.
        import shutil
        shutil.copytree(self.docs,self.project/"project-context")
        (self.project/"project-context/extra.md").write_bytes(b"existing context")
        self.git("add","--","project-context")
        self.git("-c","user.name=Fixture","-c","user.email=fixture@localhost","commit","-qm","context")
        head=self.git("rev-parse","HEAD")
        p=self.make_plan("framework",["core","project-management","requirement-engineering","document-publishing"],
                         ["project-management"],True)
        self.assertEqual(p["contextAction"],"reuse")
        r=self.apply(p)
        self.assertEqual(r["activation"]["enabled"],["project-management"])
        self.assertEqual(r["activation"]["disabled"],["requirement-engineering"])
        self.assertEqual(r["gitCheck"]["result"],"shared-index-verified")
        self.assertEqual(self.installed("status")["managerVersion"],"0.13.0")
        self.assertEqual(self.git("rev-parse","HEAD"),head)
        self.assertFalse(self.git("diff","--cached","--name-only","--","app.py","project-context",".workspace"))
        self.assertEqual((self.project/"project-context/extra.md").read_bytes(),b"existing context")
        self.assertEqual(self.installed("session","--domain","project-management","--authorized")["selected"],["project-management"])
        self.installed("session","--domain","requirement-engineering","--authorized",ok=False)
        self.git("-c","user.name=Fixture","-c","user.email=fixture@localhost","commit","-qm","installed")
        clone=self.base/"clone"
        subprocess.run(["git","clone","--no-local","-q",str(self.project),str(clone)],check=True)
        cc=self.base/"clone-control";cc.mkdir(mode=0o700)
        self.grant.write_text('{"personal":["requirement-engineering"]}',encoding="utf-8")
        q=self.command("clone-plan","--grant",str(self.grant),project=clone,control=cc)
        self.assertTrue(q["hydrate"])
        self.planfile.write_text(json.dumps(q),encoding="utf-8")
        rr=self.command("clone-apply","--plan",str(self.planfile),"--approve",q["planDigest"],project=clone,control=cc)
        self.assertEqual(rr["activation"]["enabled"],["requirement-engineering"])
        self.assertEqual(self.installed("git-check",project=clone)["result"],"shared-index-verified")
        self.assertFalse(self.git("status","--porcelain",project=clone))
        self.assertEqual((clone/".framework/installed/framework.lock.json").read_bytes(),
                         (self.project/".framework/installed/framework.lock.json").read_bytes())

    def test_trust_and_stale_scope_fail_closed(self):
        self.seed()
        p=self.make_plan("framework",["core"],[],False)
        err=self.command("fresh-apply","--plan",str(self.planfile),"--approve",p["planDigest"],
                         trust_sha="0"*64,ok=False)
        self.assertIn("trust digest",err)
        err=self.command("fresh-apply","--plan",str(self.planfile),"--approve","0"*64,ok=False)
        self.assertIn("approval",err)
        (self.project/"app.py").write_bytes(b"changed")
        self.command("fresh-apply","--plan",str(self.planfile),"--approve",p["planDigest"],ok=False)
        self.assertFalse(any(self.control.iterdir()))
        self.assertFalse((self.project/".framework").exists())

    def test_pending_marker_blocks_installed_operator(self):
        p=self.make_plan("framework",["core"],[],False)
        self.apply(p)
        marker=self.project/".framework/manager/plans/ins-in-progress.json"
        marker.write_text('{"test":"simulated unresolved marker"}',encoding="utf-8")
        self.assertIn("Pending INS setup",self.installed("status",ok=False))
        self.assertTrue(marker.is_file())
