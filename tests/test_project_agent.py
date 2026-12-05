"""UP-06.4 disposable CLI and process-crash tests; no live Project or LLM claim."""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile
from project_local_fixture import prepare_operator, local_args, stage

ROOT=Path(__file__).resolve().parents[1]
MGR=ROOT/"manager/pilot.py"
LEGACY_TEMPLATE_COMMIT="8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8"
RELEASE=ROOT/"releases/local_release.py"
ANCHOR=(ROOT/"releases/LOCAL_PILOT_REGISTRY.sha256").read_text().strip()


class AgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(prefix="aisdf-agent-")
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.base=Path(cls.tmp.name)
        store=cls.base/"store"
        def release(*args):
            r=subprocess.run([sys.executable,"-B",str(RELEASE),*map(str,args)],
                             cwd=ROOT,capture_output=True,text=True,timeout=120)
            if r.returncode: raise RuntimeError(r.stderr)
            return json.loads(r.stdout)
        actual=os.environ.get("AISDF_TEST_LOCAL_RELEASE_STORE")
        if actual: store=Path(actual).absolute()
        else: release("build","--repo",ROOT,"--spec",ROOT/"releases/LOCAL_PILOT_INPUT.json","--store",store)
        args=["--store",store,"--registry-sha256",ANCHOR]
        cls.registry=release("verify",*args)["components"]
        cls.packages={}
        for cid,version in [("core","0.2.1"),("project-management","0.1.1"),("requirement-engineering","0.1.1"),("document-publishing","0.11.0"),("manager","0.5.1")]:
            dst=cls.base/cid
            release("extract",*args,"--component",cid,"--version",version,"--destination",dst)
            cls.packages[cid]=dst
        # Optional later release-candidate smoke uses the verified extracted new Manager.
        cls.mgr=Path(os.environ.get("AISDF_TEST_AGENT_MANAGER",str(MGR))).absolute()

    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(dir=self.base)
        self.addCleanup(self.temp.cleanup)
        self.project=Path(self.temp.name)
        self.recovery=self.project.parent/(self.project.name+"-recovery")
        self.recovery.mkdir()
        self.addCleanup(__import__("shutil").rmtree,self.recovery)
        self.agent=self.project/"AGENTS.md"
        self.app=self.project/"app.py"; self.app.write_bytes(b"# original application\n")

    def cli(self,op,*args,ok=True,mgr=None):
        actual,recovery=prepare_operator(self.project,mgr or self.mgr)
        if recovery is not None:args=local_args(self.project,args)
        cmd=[sys.executable,"-B",str(actual),op,"--project",str(self.project),*map(str,args)]
        if mgr is None or mgr==self.mgr:cmd+=["--recovery-store",str(recovery or self.recovery)]
        r=subprocess.run(cmd,
                         cwd=self.project,capture_output=True,text=True,timeout=40)
        if ok:self.assertEqual(r.returncode,0,r.stderr+r.stdout)
        else:self.assertNotEqual(r.returncode,0,r.stdout)
        return json.loads(r.stdout) if ok else r.stderr

    def plan(self,cid="core"):
        return self.cli("plan","--package",self.packages[cid])

    def apply(self,p,cid="core",ok=True):
        return self.cli("apply","--package",self.packages[cid],"--approve",p["planDigest"],ok=ok)

    def install(self,cid="core"):
        p=self.plan(cid)
        return self.apply(p,cid)

    def crash(self,point):
        p=self.plan()
        # Process termination at an actual write/checkpoint, not an operator bypass.
        script=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
project,source,approval,point=Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[4],sys.argv[5]
pilot._OPERATOR_RELEASE_GATES=True
if point=="agent-linked":
    old=pilot.exclusive_publish
    def link(src,dst):
        old(src,dst)
        if Path(dst).name=="AGENTS.md": os._exit(77)
    pilot.exclusive_publish=link
else:
    old=pilot.checkpoint
    def checkpoint(tx,j,phase):
        old(tx,j,phase)
        if phase==point: os._exit(77)
    pilot.checkpoint=checkpoint
from types import SimpleNamespace
e=SimpleNamespace(**vars(pilot))
v=pilot.trusted_helper("context_validator")
ops=pilot.trusted_helper("context_operations")
ct=pilot.trusted_helper("context_transaction")
mc=pilot.trusted_helper("managed_coordination")
mc.apply(e,v,ops,ct,project,source,Path(sys.argv[6]),[],approval)
"""
        operator,recovery=prepare_operator(self.project,self.mgr)
        source=stage(self.project,self.packages["core"],"packages") if recovery is not None else self.packages["core"]
        r=subprocess.run([sys.executable,"-B","-c",script,str(operator.parent),str(self.project),
                          str(source),p["planDigest"],point,str(recovery or self.recovery)],capture_output=True,text=True,timeout=40)
        self.assertEqual(r.returncode,77,r.stderr)
        self.cli("status",ok=False)

    def recover(self):
        p=self.cli("recover-plan")
        self.cli("recover","--approve","wrong",ok=False)
        return self.cli("recover","--approve",p["recoveryDigest"])

    def test_create_and_manage_components(self):
        self.assertEqual(self.cli("status")["agentEntryPoint"]["status"],"absent")
        self.assertEqual(len(self.registry),5)
        p=self.plan()
        self.assertEqual(p["managerVersion"],json.loads((self.mgr.parent/"manager.json").read_bytes())["version"])
        a=p["agentEntryPoint"]
        self.assertEqual(a["action"],"create")
        self.assertIn("AGENTS.md",p["metadataWrites"])
        self.assertIsNone(a["beforeHash"])
        self.assertFalse(self.agent.exists())
        self.assertFalse((self.project/".framework").exists())
        self.cli("apply","--package",self.packages["core"],"--approve","wrong",ok=False)
        r=self.apply(p)
        expected=subprocess.check_output(["git","show",LEGACY_TEMPLATE_COMMIT+":docs/architecture/examples/agent/AGENTS.template.md"],cwd=ROOT)
        self.assertEqual(self.agent.read_bytes(),expected)
        self.assertEqual(hashlib.sha256(expected).hexdigest(),a["afterHash"])
        journal=json.loads(Path(r["journal"]).read_bytes())
        self.assertIsNone(journal["restoreRehearsal"]["fileHashes"]["AGENTS.md"])
        self.assertEqual(journal["files"]["AGENTS.md"]["after"],a["afterHash"])
        self.assertEqual(self.cli("status")["agentEntryPoint"]["status"],"present")
        self.agent.write_bytes(expected+b"\n# Local customization\n")
        custom=self.agent.read_bytes()
        self.assertEqual(self.plan()["action"],"no-op")
        self.install()
        for cid in ("requirement-engineering","project-management","document-publishing"):
            p=self.plan(cid)
            self.assertNotIn("agentEntryPoint",p)
            self.apply(p,cid)
            self.assertEqual(self.agent.read_bytes(),custom)
        self.assertEqual(len(self.cli("status")["components"]),4)
        self.assertEqual(self.app.read_bytes(),b"# original application\n")
        self.assertFalse((self.project/"documents").exists())
        self.assertFalse((self.project/".framework/manager").exists())
        self.assertEqual(self.cli("status",mgr=self.packages["manager"]/"pilot.py")["result"],"verified-managed-state")

    def test_direct_upgrade_preserves_custom_agent(self):
        self.install()
        custom=self.agent.read_bytes()+b"\n# Local upgrade policy\n"
        self.agent.write_bytes(custom)
        # Historical Git fixture, not a newly declared release; target is the verified ZIP.
        with tempfile.TemporaryDirectory(dir=self.base) as d:
            archive=subprocess.check_output(["git","archive","--format=zip","e7015eb",
                                             "modules/project-management"],cwd=ROOT)
            with zipfile.ZipFile(io.BytesIO(archive)) as z:
                z.extractall(d)
            prior=Path(d)/"modules/project-management"
            p=self.cli("plan","--package",prior)
            self.assertNotIn("agentEntryPoint",p)
            self.cli("apply","--package",prior,"--approve",p["planDigest"])
        self.assertEqual(self.cli("status")["components"]["project-management"],"0.1.0")
        p=self.plan("project-management")
        self.assertEqual(p["action"],"update")
        self.assertNotIn("agentEntryPoint",p)
        self.assertNotIn("AGENTS.md",p["metadataWrites"])
        self.apply(p,"project-management")
        self.assertEqual(self.cli("status")["components"]["project-management"],"0.1.1")
        self.assertEqual(self.agent.read_bytes(),custom)
        self.assertEqual(self.app.read_bytes(),b"# original application\n")

    def test_existing_instructions_preserved(self):
        for name in ("AGENTS.md","agent.md","Agents.MD"):
            with self.subTest(name=name), tempfile.TemporaryDirectory(dir=self.base) as d:
                prior=self.project; self.project=Path(d)
                try:
                    path=self.project/name; path.write_bytes(b"# Existing\r\n\x00")
                    p=self.plan()
                    self.assertEqual(p["agentEntryPoint"]["action"],"preserve-existing")
                    self.assertNotIn("AGENTS.md",p["metadataWrites"])
                    self.apply(p)
                    self.assertEqual(path.read_bytes(),b"# Existing\r\n\x00")
                    self.assertEqual([x.name for x in self.project.iterdir() if x.name.casefold() in ("agent.md","agents.md")],[name])
                finally: self.project=prior

    def test_drift_before_apply(self):
        p=self.plan(); self.agent.write_bytes(b"new user file")
        self.assertIn("approval",self.apply(p,ok=False))
        self.assertEqual(self.agent.read_bytes(),b"new user file")
        self.assertFalse((self.project/".framework").exists())
        self.agent.unlink()
        self.agent.mkdir()
        self.cli("plan","--package",self.packages["core"],ok=False)

    def test_crash_after_create_rollback(self):
        self.crash("agent-linked")
        self.assertTrue(self.agent.exists())
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertFalse(self.agent.exists())
        self.assertEqual(self.cli("status")["result"],"not-installed")
        self.assertEqual(self.app.read_bytes(),b"# original application\n")
        self.install()

    def test_crash_committed_finalize(self):
        self.crash("committed")
        before=self.agent.read_bytes()
        self.assertEqual(self.recover()["result"],"committed")
        self.assertEqual(self.agent.read_bytes(),before)
        self.assertEqual(self.cli("status")["components"],{"core":"0.2.1"})

    def test_recovery_preserves_manual_edit(self):
        self.crash("agent-linked")
        self.agent.write_bytes(b"human edit")
        self.assertIn("preserve",self.cli("recover-plan",ok=False))
        self.assertEqual(self.agent.read_bytes(),b"human edit")
        self.assertTrue((self.project/".framework/.operation-in-progress").exists())

    def test_prepared_recovery(self):
        self.crash("prepared")
        self.assertFalse(self.agent.exists())
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertFalse(self.agent.exists())

    def test_existing_install_no_implicit_adoption(self):
        old=self.packages["manager"]/"pilot.py"
        p=self.cli("plan","--package",self.packages["core"],mgr=old)
        self.cli("apply","--package",self.packages["core"],"--approve",p["planDigest"],mgr=old)
        self.assertFalse(self.agent.exists())
        self.assertEqual(self.cli("status")["agentEntryPoint"]["status"],"absent")
        self.assertEqual(self.plan()["action"],"no-op")
        self.install()
        self.install("project-management")
        self.assertFalse(self.agent.exists())
