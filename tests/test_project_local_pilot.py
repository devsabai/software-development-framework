"""0.9 source or explicitly verified extracted operator in disposable Git Projects.

No working-source substitution in a real Project or real target approval.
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
import unittest

from test_context_trust import ROOT, context_documents, validator

spec=importlib.util.spec_from_file_location("local_release_pilot",ROOT/"releases/local_release.py")
release=importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)
ANCHOR=(ROOT/"releases/LOCAL_PILOT_PC05_REGISTRY.sha256").read_text().strip()
PINS={"core":"0.3.0","project-management":"0.1.2","requirement-engineering":"0.1.2",
      "document-publishing":"0.11.1"}
IGNORE=b"/.framework-manager/\n/.framework/transactions/\n/.framework/.operation-in-progress\n/.project-context-operation\n/.pc-marker-*.tmp\n/.workspace/\n"


class LocalPilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        configured=os.environ.get("AISDF_TEST_090_RELEASE_STORE")
        cls.extracted=bool(configured)
        cls.anchor=os.environ.get("AISDF_TEST_090_REGISTRY_SHA256") if configured else ANCHOR
        cls.store=Path(configured).absolute() if configured else ROOT/"releases/storage/local-pilot-pc05"
        if configured and (not cls.anchor or not cls.store.is_dir()):
            raise RuntimeError("Explicit extracted acceptance needs store and registry anchor")
        if not cls.store.is_dir():
            raise unittest.SkipTest("Exact PC-05 store unavailable; pilot evidence required separately")
        rows=release.registry(cls.store,cls.anchor)
        if cls.extracted:release.select(rows,"manager","0.9.0")
        checked={(r["id"],r["version"]):release.verify_entry(cls.store,r) for r in rows}
        release.verify_context_pair(checked)
        cls.rows=rows

    def setUp(self):
        temp=tempfile.TemporaryDirectory(prefix="aisdf-090-pilot-")
        self.addCleanup(temp.cleanup)
        self.base=Path(temp.name)
        self.project=self.base/"project"
        self.project.mkdir()
        self.home=self.project/".framework-manager"
        self.operator=self.home/"bin/0.9.0"
        self.recovery=self.home/"recovery"
        self.registry=self.home/"releases/pc05"
        self.candidate=self.home/"staging/context"
        self.recovery.mkdir(parents=True)
        shutil.copytree(self.store,self.registry)
        if self.extracted:
            self.operator.parent.mkdir(parents=True)
            release.extract(self.registry,release.select(self.rows,"manager","0.9.0"),self.operator)
        else:
            shutil.copytree(ROOT/"manager",self.operator,ignore=shutil.ignore_patterns("__pycache__"))
        self.git("init","--initial-branch=main","--template=")
        self.git("config","user.name","Disposable pilot")
        self.git("config","user.email","fixture@example.invalid")
        (self.project/".gitignore").write_bytes(IGNORE)
        (self.project/".gitattributes").write_bytes(b"* text=auto eol=lf\n.framework/** -text !eol\n")
        (self.project/"application.txt").write_bytes(b"existing project data\n")
        self.git("add","--",".gitignore",".gitattributes","application.txt")
        self.git("commit","-m","fixture baseline")
        self.packages={}
        for cid,version in PINS.items():
            dst=self.home/"packages"/cid/version
            dst.parent.mkdir(parents=True)
            release.extract(self.registry,release.select(self.rows,cid,version),dst)
            self.packages[cid]=dst
        row=release.select(self.rows,"core",PINS["core"])
        bundle=json.loads((self.packages["core"]/"context/bundle.json").read_bytes())
        pin={"id":"core.project-context","version":"0.1.0",
             "bundleSha256":hashlib.sha256((self.packages["core"]/"context/bundle.json").read_bytes()).hexdigest(),
             "origin":{"coreVersion":"0.3.0","sourceCommit":row["commit"],
                       "registrySha256":self.anchor,"packageSha256":row["archiveSha256"]}}
        # context_documents expects the complete Context contract pin.
        for name,data in zip(validator.REQUIRED,context_documents(pin)):
            p=self.candidate/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)

    def git(self,*args):
        env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0")
        r=subprocess.run(["git","-c","commit.gpgsign=false","-c","core.hooksPath="+str(self.base/"no-hooks"),
                          "-C",str(self.project),*args],capture_output=True,env=env,timeout=30)
        self.assertEqual(r.returncode,0,r.stderr)
        return r.stdout

    def arguments(self,op,*args):
        return [op,"--project",str(self.project),"--recovery-store",str(self.recovery),
                "--registry-store",str(self.registry),"--registry-sha256",self.anchor,*map(str,args)]

    def cli(self,op,*args,expected=0):
        r=subprocess.run([sys.executable,"-B",str(self.operator/"pilot.py"),*self.arguments(op,*args)],
                         cwd=self.project,capture_output=True,text=True,encoding="utf-8",timeout=90)
        self.assertEqual(r.returncode,expected,r.stdout+r.stderr)
        return json.loads(r.stdout) if r.stdout else r.stderr

    def context(self):
        args=["--candidate",self.candidate,"--core-version","0.3.0"]
        plan=self.cli("context-plan",*args)
        self.cli("context-apply",*args,"--approve",plan["planDigest"])
        return self.cli("context-validate","--core-version","0.3.0")

    def install(self,cid):
        args=["--package",self.packages[cid]]
        plan=self.cli("plan",*args)
        return self.cli("apply",*args,"--approve",plan["planDigest"])

    def test_two_modes_all_real_components_and_git_boundary(self):
        self.assertEqual(self.context()["trust"],"verified-local-release")
        self.assertFalse((self.project/".framework").exists())
        self.assertFalse((self.project/"AGENTS.md").exists())
        for cid in PINS:
            result=self.install(cid)
            self.assertEqual(result["readiness"],"ready")
            j=Path(result["journal"])
            self.assertTrue(self.home/"transactions" in j.parents)
            self.assertEqual(json.loads(j.read_bytes())["restoreRehearsal"]["status"],"pass")
        self.assertEqual(self.cli("status")["components"],PINS)
        self.assertEqual(self.install("core")["result"],"no-op")
        self.assertEqual((self.project/"application.txt").read_bytes(),b"existing project data\n")
        self.assertFalse((self.project/".framework/transactions").exists())
        self.git("add","--","AGENTS.md","project-context",".framework/core",".framework/modules",
                 ".framework/infrastructure",".framework/manifest.json",".framework/framework.lock.json")
        self.assertNotIn(b".framework-manager/",self.git("ls-files"))
        self.assertEqual(self.cli("git-check")["result"],"shared-index-verified")
        self.assertEqual([p.name for p in self.base.iterdir()],["project"])

    def test_prepared_crash_and_lost_markers_recover_locally(self):
        self.context()
        args=["--package",self.packages["core"]]
        plan=self.cli("plan",*args)
        script="""import os,sys
sys.path.insert(0,sys.argv.pop(1))
import pilot
old=pilot.checkpoint
def checkpoint(tx,j,phase):
    old(tx,j,phase)
    if phase=='prepared':os._exit(77)
pilot.checkpoint=checkpoint
sys.exit(pilot.main())
"""
        r=subprocess.run([sys.executable,"-B","-c",script,str(self.operator),
                          *self.arguments("apply",*args,"--approve",plan["planDigest"])],
                         cwd=self.project,capture_output=True,timeout=90)
        self.assertEqual(r.returncode,77,r.stderr)
        # Fixture simulates loss of both markers, never a real repair.
        (self.project/".framework/.operation-in-progress").unlink()
        (self.project/".project-context-operation").unlink()
        self.assertEqual(self.cli("status",expected=3)["recovery"],"required")
        recovery=self.cli("recover-plan")
        self.cli("recover","--approve","0"*64,expected=3)
        self.assertEqual(self.cli("recover","--approve",recovery["recoveryDigest"])["result"],"rolled-back")
        self.assertFalse((self.project/".framework/core").exists())
        self.assertEqual(self.install("core")["readiness"],"ready")

    def test_wrong_role_case_and_git_ignore_rejected(self):
        self.cli("plan","--package",self.registry,expected=1)
        self.cli("plan","--package",self.packages["core"].with_name("0.3.0").parent.with_name("CORE")/"0.3.0",expected=1)
        (self.project/".gitignore").write_bytes(b"/.framework-manager/probe\n")
        self.cli("status",expected=1)
        (self.project/".gitignore").write_bytes(IGNORE)
        self.assertFalse((self.project/".framework").exists())

if __name__=="__main__":
    unittest.main()
