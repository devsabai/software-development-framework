"""Exact Git release installation, restricted primitives, tamper and staging recovery."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from git_distribution_fixture import ROOT,ANCHOR,distribution,git,fetch_bare,build_fixture
from test_context_trust import context_documents,validator

PINS={"core":"0.3.0","project-management":"0.1.2","requirement-engineering":"0.1.2",
      "document-publishing":"0.11.1"}
IGNORE=b"/.framework-manager/\n/.framework/transactions/\n/.framework/.operation-in-progress\n/.project-context-operation\n/.pc-marker-*.tmp\n/.workspace/\n"
DENY_LINKS="""import os,runpy,sys
def denied(*a,**k):
    raise AssertionError("LINK CREATION MUST NOT BE CALLED")
os.link=denied
os.symlink=denied
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name="__main__")
"""


class GitNativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory(prefix="aisdf-010-distribution-")
        cls.addClassCleanup(cls.temp.cleanup)
        cls.dist,cls.info=build_fixture(Path(cls.temp.name))
        cls.commit=cls.info["distributionCommit"]
        cls.catalog=cls.info["catalogSha256"]

    def setUp(self):
        temp=tempfile.TemporaryDirectory(prefix="aisdf-010-consumer-")
        self.addCleanup(temp.cleanup)
        self.base=Path(temp.name);self.project=self.base/"project"
        self.project.mkdir()
        self.home=self.project/".framework-manager"
        self.store=self.home/"releases/git-fixture"
        self.recovery=self.home/"recovery"
        self.operator=self.home/"bin/0.11.0"
        self.candidate=self.home/"staging/context"
        for p in (self.recovery,self.operator.parent,self.candidate):p.mkdir(parents=True)
        fetch_bare(self.dist,self.store/"repository",self.commit)
        git(self.project,"init","--initial-branch=main","--template=")
        (self.project/".gitignore").write_bytes(IGNORE)
        (self.project/".gitattributes").write_bytes(b"* text=auto eol=lf\n.framework/** -text !eol\n")
        (self.project/"app.txt").write_bytes(b"original application\n")
        git(self.project,"add","--",".gitignore",".gitattributes","app.txt")
        git(self.project,"commit","-m","Fixture baseline")
        distribution.materialize(self.project,self.store,self.commit,ANCHOR,self.catalog,"manager","0.11.0")
        self.packages={}
        for cid,ver in PINS.items():
            target=self.home/"packages"/cid/ver
            target.parent.mkdir(parents=True)
            distribution.materialize(self.project,self.store,self.commit,ANCHOR,self.catalog,cid,ver)
            self.packages[cid]=target
        rows=json.loads((ROOT/"releases/LOCAL_PILOT_090_REGISTRY.json").read_bytes())["components"]
        core=next(r for r in rows if r["id"]=="core" and r["version"]=="0.3.0")
        bundle=self.packages["core"]/"context/bundle.json"
        pin={"id":"core.project-context","version":"0.1.0",
             "bundleSha256":hashlib.sha256(bundle.read_bytes()).hexdigest(),
             "origin":{"coreVersion":"0.3.0","sourceCommit":core["commit"],
                       "registrySha256":ANCHOR,"packageSha256":core["archiveSha256"]}}
        for name,data in zip(validator.REQUIRED,context_documents(pin)):
            p=self.candidate/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)

    def args(self,op,*args):
        return [op,"--project",str(self.project),"--recovery-store",str(self.recovery),
                "--registry-store",str(self.store),"--registry-sha256",ANCHOR,*map(str,args)]

    def cli(self,op,*args,expected=0,wrapper=DENY_LINKS):
        p=subprocess.run([sys.executable,"-B","-c",wrapper,str(self.operator/"pilot.py"),*self.args(op,*args)],
                         cwd=self.project,capture_output=True,encoding="utf-8",timeout=240)
        self.assertEqual(p.returncode,expected,p.stdout+p.stderr)
        self.assertNotIn("LINK CREATION MUST NOT BE CALLED",p.stderr)
        return json.loads(p.stdout) if p.stdout.strip() else p.stderr

    def context_args(self):return ["--candidate",self.candidate,"--core-version","0.3.0"]
    def context(self):
        plan=self.cli("context-plan",*self.context_args())
        self.assertEqual(plan["trust"][0]["gitCommit"],self.commit)
        return self.cli("context-apply",*self.context_args(),"--approve",plan["planDigest"])

    def install(self,cid):
        args=["--package",self.packages[cid]]
        plan=self.cli("plan",*args)
        return self.cli("apply",*args,"--approve",plan["planDigest"])

    def test_no_links_no_zip_full_install_and_committed_drift(self):
        self.assertEqual(self.info["componentIdentities"],16)
        self.assertEqual(self.context()["result"],"context-verified")
        self.assertFalse((self.project/".framework").exists())
        self.assertFalse((self.project/"AGENTS.md").exists())
        for cid in PINS:
            self.assertEqual(self.install(cid)["readiness"],"ready")
        status=self.cli("status")
        self.assertEqual(status["components"],PINS)
        self.assertEqual(status["gitReleaseIntegrity"],"verified")
        self.assertEqual(status["distribution"]["commit"],self.commit)
        self.assertEqual(self.install("core")["result"],"no-op")
        self.assertEqual((self.project/"app.txt").read_bytes(),b"original application\n")
        self.assertEqual([p.name for p in self.base.iterdir()],["project"])
        self.assertFalse(list(self.project.rglob("*.zip")))
        for p in self.project.rglob("*"):
            distribution.safe(p)
        git(self.project,"add","--","AGENTS.md","project-context",".framework/core",".framework/modules",
            ".framework/infrastructure",".framework/manifest.json",".framework/framework.lock.json")
        git(self.project,"commit","-m","Fixture installation")
        self.assertEqual(self.cli("git-check")["result"],"shared-index-verified")
        p=self.project/".framework/core/README.md"
        p.write_bytes(p.read_bytes()+b"\nModified managed bytes\n")
        git(self.project,"add","--",".framework/core/README.md")
        git(self.project,"commit","-m","Fixture drift committed")
        self.assertEqual(git(self.project,"status","--porcelain"),b"")
        result=self.cli("status",expected=1)
        self.assertNotEqual(result["managedIntegrity"],"verified")
        self.assertNotEqual(result["gitReleaseIntegrity"],"verified")
        self.assertNotEqual(result["readiness"],"ready")

    def test_capability_failure_before_journal_and_staging_abort(self):
        plan=self.cli("context-plan",*self.context_args())
        denied=DENY_LINKS.replace("sys.argv=sys.argv[1:]","""def no_rename(*a,**k):
    raise PermissionError(5,"fixture rename denied")
# Intercept the actual native adapter on either host (not Linux os.rename).
import importlib.util
original_loader=importlib.util.spec_from_file_location
def patched_spec(name,*a,**k):
    spec=original_loader(name,*a,**k)
    if name=="aisdf_platform_operations":
        original=spec.loader.exec_module
        def load(module):
            original(module);module.rename_noreplace=no_rename
        spec.loader.exec_module=load
    return spec
importlib.util.spec_from_file_location=patched_spec
sys.argv=sys.argv[1:]""")
        raw=self.cli("context-apply",*self.context_args(),"--approve",plan["planDigest"],expected=1,wrapper=denied)
        self.assertEqual(json.loads(raw)["failedStep"],"capability-preflight")
        self.assertFalse(list(self.recovery.rglob("journal.json")))
        self.assertFalse((self.project/"project-context").exists())
        # Fail only at actual marker publication; the preflight still passes.
        marker_fail=DENY_LINKS.replace("sys.argv=sys.argv[1:]","""from pathlib import Path
import importlib.util
original_loader=importlib.util.spec_from_file_location
def patched_spec(name,*a,**k):
    spec=original_loader(name,*a,**k)
    if name=="aisdf_platform_operations":
        original=spec.loader.exec_module
        def load(module):
            original(module)
            old=module.rename_noreplace
            def rename(src,dst):
                if Path(dst).name==".project-context-operation":
                    raise PermissionError(5,"fixture marker denied")
                return old(src,dst)
            module.rename_noreplace=rename
        spec.loader.exec_module=load
    return spec
importlib.util.spec_from_file_location=patched_spec
sys.argv=sys.argv[1:]""")
        raw=self.cli("context-apply",*self.context_args(),"--approve",plan["planDigest"],expected=3,wrapper=marker_fail)
        self.assertEqual(json.loads(raw)["osError"],5)
        rec=self.cli("context-recover-plan")
        self.assertEqual(rec["action"],"abort-staging")
        self.assertEqual(rec["phase"],"staging")
        self.assertEqual(rec["markers"],{"marker":False,"temp":True})
        self.assertEqual(self.cli("context-recover","--approve",rec["recoveryDigest"],wrapper=marker_fail)["result"],"aborted")
        self.assertFalse((self.project/"project-context").exists())
        self.assertEqual(len(list(self.recovery.rglob("journal.json"))),1)
        self.assertEqual(self.context()["result"],"context-verified")

    def test_legacy_090_staging_abort_and_archive_not_new_primary(self):
        # Reproduce the actual historical protocol only in a disposable fixture.
        # Old archives are constructed as test input, never a 0.10 distribution.
        _,payloads,_=distribution.verify(self.store/"repository",self.commit,ANCHOR,self.catalog)
        legacy_operator=self.home/"bin/0.9.0"
        legacy_operator.mkdir()
        for n,b in payloads["manager","0.9.0"].items():
            p=legacy_operator/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        spec=importlib.util.spec_from_file_location("legacy_release_fixture_tool",ROOT/"releases/local_release.py")
        tool=importlib.util.module_from_spec(spec);spec.loader.exec_module(tool)
        legacy=self.home/"releases/legacy-090"
        built=tool.build(ROOT,ROOT/"releases/LOCAL_PILOT_090_INPUT.json",legacy)
        self.assertEqual(built["registrySha256"],ANCHOR)
        def old_cli(op,*args,expected=0,deny=False):
            wrapper=DENY_LINKS if not deny else DENY_LINKS.replace(
                'raise AssertionError("LINK CREATION MUST NOT BE CALLED")',
                'raise PermissionError(5,"fixture historical hard-link denied")')
            cmd=[sys.executable,"-B","-c",wrapper,str(legacy_operator/"pilot.py"),op,
                 "--project",str(self.project),"--recovery-store",str(self.recovery),
                 "--registry-store",str(legacy),"--registry-sha256",ANCHOR,*map(str,args)]
            p=subprocess.run(cmd,cwd=self.project,capture_output=True,encoding="utf-8",timeout=240)
            self.assertEqual(p.returncode,expected,p.stdout+p.stderr)
            return json.loads(p.stdout) if p.stdout.strip() else p.stderr
        plan=old_cli("context-plan",*self.context_args())
        old_cli("context-apply",*self.context_args(),"--approve",plan["planDigest"],expected=3,deny=True)
        original=old_cli("context-recover-plan")
        self.assertEqual(original["phase"],"staging")
        self.assertEqual(original["markers"],{"marker":False,"temp":True})
        fresh=self.cli("context-recover-plan")
        self.assertEqual(fresh["action"],"abort-staging")
        self.assertNotEqual(fresh["recoveryDigest"],original["recoveryDigest"])
        self.assertEqual(self.cli("context-recover","--approve",fresh["recoveryDigest"])["result"],"aborted")
        self.assertFalse((self.project/"project-context").exists())
        self.assertTrue(list(self.recovery.rglob("journal.json")))
        # New CLI cannot use the retained ZIP as primary for new Context.
        cmd=[sys.executable,"-B","-c",DENY_LINKS,str(self.operator/"pilot.py"),"context-plan",
             "--project",str(self.project),"--recovery-store",str(self.recovery),
             "--registry-store",str(legacy),"--registry-sha256",ANCHOR,*map(str,self.context_args())]
        r=subprocess.run(cmd,cwd=self.project,capture_output=True,encoding="utf-8",timeout=240)
        self.assertEqual(r.returncode,2,r.stdout+r.stderr)
        self.assertEqual(json.loads(r.stderr)["code"],"PC-E03")
        self.assertFalse((self.project/"project-context").exists())
        self.assertEqual(self.context()["result"],"context-verified")

    def test_git_tree_symlink_mode_rejected_without_creating_link(self):
        bad=self.home/"releases/bad/repository"
        fetch_bare(self.dist,bad,self.commit)
        git(bad,"read-tree",self.commit)
        oid=git(bad,"hash-object","-w","--stdin",data=b"outside-target").decode().strip()
        path="components/core/0.3.0/payload/README.md"
        git(bad,"update-index","--add","--cacheinfo","120000,"+oid+","+path)
        tree=git(bad,"write-tree").decode().strip()
        commit=git(bad,"commit-tree",tree,"-p",self.commit,"-m","Unsafe Git mode fixture").decode().strip()
        with self.assertRaises(distribution.DistributionError):
            distribution.verify(bad,commit,ANCHOR,self.catalog)
        self.assertFalse((self.project/"project-context").exists())

    def test_historical_pc05_pins_verify_without_rebinding(self):
        historical="e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624"
        # A frozen old-origin installation, using exact original registry bytes.
        original_args=self.args
        def historical_args(op,*args):
            values=original_args(op,*args)
            values[values.index("--registry-sha256")+1]=historical
            return values
        self.args=historical_args
        index=self.candidate/"project-context/context.json"
        value=json.loads(index.read_bytes())
        value["contract"]["origin"]["registrySha256"]=historical
        index.write_bytes(distribution.json_bytes(value))
        self.context()
        for cid in PINS:
            self.install(cid)
        lock=self.project/".framework/framework.lock.json"
        context=self.project/"project-context/context.json"
        before=(lock.read_bytes(),context.read_bytes())
        self.args=original_args
        self.assertEqual(self.cli("status",expected=2)["provenance"],"unverified")
        extra=("--registry-store",self.store,"--registry-sha256",historical)
        result=self.cli("status",*extra)
        self.assertEqual(result["gitReleaseIntegrity"],"verified")
        self.assertEqual(result["provenance"],"verified-local-release")
        self.assertEqual(result["context"],"pass")
        self.assertEqual(result["readiness"],"ready")
        self.assertEqual(self.cli("context-validate","--core-version","0.3.0",*extra)["trust"],"verified-local-release")
        # A same-version request from the new primary is a no-op, never a rebind.
        for cid in PINS:
            args=("--package",self.packages[cid],*extra)
            plan=self.cli("plan",*args)
            self.assertEqual(plan["action"],"no-op")
            self.assertEqual(plan["metadataWrites"],[])
            self.assertEqual(plan["portableEntry"]["release"]["registrySha256"],historical)
            self.assertEqual(self.cli("apply",*args,"--approve",plan["planDigest"])["result"],"no-op")
        self.assertEqual((lock.read_bytes(),context.read_bytes()),before)

    def test_tampered_historical_registry_rejected(self):
        anchor="e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624"
        bad=self.home/"releases/bad-historical/repository"
        fetch_bare(self.dist,bad,self.commit)
        git(bad,"read-tree",self.commit)
        path="registries/"+anchor+"/registry.json"
        raw=git(bad,"show",self.commit+":"+path)+b" "
        oid=git(bad,"hash-object","-w","--stdin",data=raw).decode().strip()
        git(bad,"update-index","--cacheinfo","100644,"+oid+","+path)
        tree=git(bad,"write-tree").decode().strip()
        commit=git(bad,"commit-tree",tree,"-p",self.commit,"-m","Tampered historical registry fixture").decode().strip()
        with self.assertRaises(distribution.DistributionError):
            distribution.verify(bad,commit,ANCHOR,self.catalog)

    def test_exact_commit_and_catalog_mismatch(self):
        with self.assertRaises(distribution.DistributionError):
            distribution.verify(self.store/"repository",self.commit,ANCHOR,"0"*64)
        pin=self.store/"git-pin.json"
        pin.write_bytes(distribution.json_bytes({"commit":"0"*40}))
        self.cli("context-plan",*self.context_args(),expected=1)
        self.assertFalse((self.project/"project-context").exists())

if __name__=="__main__":unittest.main()
