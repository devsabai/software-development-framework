"""Disposable upgrade and process-termination fixtures; no real Project writes."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from legacy_source_fixture import stage_legacy

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("upgrade_pilot",ROOT/"manager/pilot.py")
pilot=importlib.util.module_from_spec(spec); spec.loader.exec_module(pilot)
CID="document-publishing"

class RecoveryTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name); self.project=self.base/"project"; self.project.mkdir()
        self.fw=self.project/".framework"
        self.legacy=self.base/"legacy"
        for cid in ("core","publishing"):
            stage_legacy(self.legacy/(cid if cid in ("core","publishing") else "modules/"+cid),cid)
        self.install(self.legacy/"core")
        self.old=self.fixture("old","0.9.0")
        self.install(self.old)
        self.override=self.fw/"templates/style-override.json"
        self.override.parent.mkdir()
        self.override.write_bytes(b'{"profileId":"client","profileVersion":"1.0.0","branding":{"company":"Original"}}')
        self.doc=self.project/"documents/markdown/record.md"; self.doc.parent.mkdir(parents=True); self.doc.write_bytes(b"owned data")
        self.initial=pilot.state(self.project)[1]
        self.before=self.override.read_bytes()

    def fixture(self,name,version,migrate=False,direct=()):
        dest=self.base/name; p=pilot.package(self.legacy/"publishing")
        for n in p["files"]:
            path=dest/n; path.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(self.legacy/"publishing"/n,path)
        m=p["manifest"]; m["version"]=version
        m["update"]={"directFrom":list(direct),"migrations":[]}
        if migrate:
            n="migration.json"; m["payload"].append(n)
            m["update"]["migrations"]=[{"id":"rename-brand","fromVersion":"0.9.0","mode":"instructions","path":n,"dataImpact":"configuration","recovery":"backup-only"}]
            (dest/n).write_text(json.dumps({"operation":"rename-style-keys","path":".framework/templates/style-override.json",
                "renames":[{"object":"branding","from":"company","to":"organization"}]}),encoding="utf-8")
        (dest/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        # Synthetic package, not an authentic prior release.
        (dest/"INSTALLED.md").write_text("Test fixture "+version,encoding="utf-8")
        return dest

    def install(self,source):
        p=pilot.make_plan(self.project,source)[0]
        return pilot.apply(self.project,source,p["planDigest"])

    def crash(self,target,phase,after_replace=False):
        plan=pilot.make_plan(self.project,target)[0]
        code=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
project,source,approval,phase,after=Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[4],sys.argv[5],sys.argv[6]
if after=="yes":
    orig=pilot.os.replace
    def replace(src,dst):
        orig(src,dst)
        if Path(dst).name==phase: os._exit(77)
    pilot.os.replace=replace
else:
    orig=pilot.checkpoint
    def checkpoint(tx,j,state):
        orig(tx,j,state)
        if state==phase: os._exit(77)
    pilot.checkpoint=checkpoint
pilot.apply(project,source,approval)
"""
        result=subprocess.run([sys.executable,"-B","-c",code,str(ROOT/"manager"),str(self.project),
                               str(target),plan["planDigest"],phase,"yes" if after_replace else "no"],
                              capture_output=True,text=True,timeout=40)
        self.assertEqual(result.returncode,77,result.stderr)
        with self.assertRaises(pilot.PilotError): pilot.state(self.project)

    def recover(self):
        p=pilot.recovery_plan(self.project)
        with self.assertRaises(pilot.PilotError): pilot.recover(self.project,"wrong")
        return pilot.recover(self.project,p["recoveryDigest"])

    def assert_restored(self):
        self.assertEqual(pilot.state(self.project)[1],self.initial)
        self.assertEqual(self.override.read_bytes(),self.before)
        self.assertEqual(self.doc.read_bytes(),b"owned data")
        self.assertFalse((self.fw/pilot.MARKER).exists())

    def test_direct_skip_version_declared(self):
        target=self.fixture("direct","0.12.0",direct=["0.9.0"])
        self.override.write_bytes(b'{"profileId":"client","profileVersion":"1.0.0","branding":{"organization":"Original"}}')
        self.before=self.override.read_bytes()
        self.install(target)
        self.assertEqual(pilot.state(self.project)[0][CID]["version"],"0.12.0")
        self.assertEqual(self.override.read_bytes(),self.before)
        self.assertEqual(self.doc.read_bytes(),b"owned data")

    def test_migration_and_approved_input_drift(self):
        target=self.fixture("migration","0.10.0",migrate=True)
        plan=pilot.make_plan(self.project,target)[0]
        self.override.write_bytes(self.before+b" ")
        with self.assertRaises(pilot.PilotError): pilot.apply(self.project,target,plan["planDigest"])
        self.override.write_bytes(self.before)
        result=self.install(target)
        self.assertEqual(json.loads(self.override.read_text())["branding"],{"organization":"Original"})
        j=json.loads(Path(result["journal"]).read_text())
        self.assertEqual(j["phase"],"committed")
        slot=j["files"][".framework/templates/style-override.json"]["slot"]
        self.assertEqual((Path(result["journal"]).parent/"before"/slot).read_bytes(),self.before)
        self.assertEqual(self.doc.read_bytes(),b"owned data")

    def test_crash_checkpoints_and_mutations(self):
        target=self.fixture("migration","0.10.0",migrate=True)
        for phase,after in [("prepared",False),("old-live",True),(CID,True),
                            ("style-override.json",True),("manifest.json",True),
                            ("framework.lock.json",True),("verified",False)]:
            with self.subTest(phase=phase):
                self.crash(target,phase,after)
                self.assertEqual(self.recover()["result"],"rolled-back-verified")
                self.assert_restored()

    def test_committed_crash_finalizes(self):
        target=self.fixture("migration","0.10.0",migrate=True)
        self.crash(target,"committed")
        self.assertEqual(self.recover()["result"],"commit-verified")
        self.assertEqual(pilot.state(self.project)[0][CID]["version"],"0.10.0")
        self.assertEqual(json.loads(self.override.read_text())["branding"],{"organization":"Original"})

    def test_recovery_interrupted_then_replanned(self):
        target=self.fixture("migration","0.10.0",migrate=True)
        self.crash(target,"framework.lock.json",True)
        approval=pilot.recovery_plan(self.project)["recoveryDigest"]
        code=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
orig=pilot.os.replace
def replace(src,dst):
    orig(src,dst)
    if Path(dst).name=="rejected-new": os._exit(78)
pilot.os.replace=replace
pilot.recover(Path(sys.argv[2]),sys.argv[3])
"""
        result=subprocess.run([sys.executable,"-B","-c",code,str(ROOT/"manager"),str(self.project),approval],
                              capture_output=True,text=True,timeout=40)
        self.assertEqual(result.returncode,78,result.stderr)
        with self.assertRaises(pilot.PilotError): pilot.recover(self.project,approval)
        self.assertEqual(self.recover()["result"],"rolled-back-verified")
        self.assert_restored()

    def test_manual_edit_blocks_recovery(self):
        target=self.fixture("migration","0.10.0",migrate=True)
        self.crash(target,"style-override.json",True)
        self.override.write_bytes(b"manual edit")
        with self.assertRaises(pilot.PilotError): pilot.recovery_plan(self.project)
        self.assertEqual(self.override.read_bytes(),b"manual edit")
        self.assertTrue((self.fw/pilot.MARKER).exists())

    def test_backup_tamper_and_ambiguous_path_block(self):
        target=self.fixture("migration","0.10.0",migrate=True)
        m=json.loads((target/"publishing.json").read_text())
        m["update"]["directFrom"]=["0.9.0"]
        (target/"publishing.json").write_text(json.dumps(m))
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,target)
        m["update"]["directFrom"]=[]
        (target/"publishing.json").write_text(json.dumps(m))
        self.crash(target,"prepared")
        tx,j=pilot.read_transaction(self.project)
        (tx/"backup-payload/INSTALLED.md").write_text("bad backup")
        with self.assertRaises(pilot.PilotError): pilot.recovery_plan(self.project)
        self.assertTrue((self.fw/pilot.MARKER).exists())
