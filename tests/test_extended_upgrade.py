"""Remaining UP-05 capability tests in isolated disposable Projects."""
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from legacy_source_fixture import stage_legacy

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("extended_pilot",ROOT/"manager/pilot.py")
pilot=importlib.util.module_from_spec(spec); spec.loader.exec_module(pilot)
PM="project-management"; RE="requirement-engineering"

class ExtendedTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name); self.project=self.base/"project"; self.project.mkdir()
        self.fw=self.project/".framework"; self.app=self.project/"app.txt"; self.app.write_bytes(b"preserve")
        self.at=datetime.now(timezone.utc).isoformat().replace("+00:00","Z")
        self.legacy=self.base/"legacy"
        for cid in ("core","publishing",PM,RE):
            stage_legacy(self.legacy/(cid if cid in ("core","publishing") else "modules/"+cid),cid)

    def install(self,source,at=None):
        p=pilot.make_plan(self.project,source,migration_at=at)[0]
        return pilot.apply(self.project,source,p["planDigest"],at)

    def clone(self,source,name,version,update):
        dst=self.base/name; pkg=pilot.package(source)
        for n in pkg["files"]:
            p=dst/n; p.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(source/n,p)
        descriptor=next(dst/n for n in ("core.json","module.json","publishing.json") if (dst/n).exists())
        m=pkg["manifest"]; m["version"]=version; m["update"]=update
        descriptor.write_text(json.dumps(m),encoding="utf-8")
        return dst,descriptor,m

    def domain_target(self,cid,recipe):
        source=self.legacy/"modules"/cid
        desc={"id":"migrate-records","fromVersion":"0.1.1","mode":"instructions","path":"migration.json","dataImpact":"artifacts","recovery":"backup-only"}
        dst,descriptor,m=self.clone(source,"target-"+cid,"0.2.0",{"directFrom":[],"migrations":[desc]})
        m["payload"].append("migration.json"); descriptor.write_text(json.dumps(m),encoding="utf-8")
        (dst/"migration.json").write_text(json.dumps(recipe),encoding="utf-8")
        return dst

    def records(self,cid,root="documents"):
        path=self.project/root/"markdown"/cid/"records"
        shutil.copytree(ROOT/"project-context/modules"/cid/"examples",path)
        return path

    def crash(self,source,point,at=None):
        p=pilot.make_plan(self.project,source,migration_at=at)[0]
        code=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
project,source,approval,point,at=Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[4],sys.argv[5],sys.argv[6] or None
if point=="before-journal":
    orig=pilot.checkpoint
    def checkpoint(tx,j,phase):
        if phase=="staging": os._exit(79)
        orig(tx,j,phase)
    pilot.checkpoint=checkpoint
elif point=="marker":
    orig=pilot.exclusive_publish
    def link(src,dst):
        orig(src,dst)
        if Path(dst).name==pilot.MARKER: os._exit(79)
    pilot.exclusive_publish=link
elif point in ("prepared","committed"):
    orig=pilot.checkpoint
    def checkpoint(tx,j,phase):
        orig(tx,j,phase)
        if phase==point: os._exit(79)
    pilot.checkpoint=checkpoint
elif point=="source-delete":
    orig=Path.unlink
    def unlink(path,*a,**k):
        orig(path,*a,**k)
        if path.name=="MLS-001.md" and "docs" in path.parts: os._exit(79)
    Path.unlink=unlink
else:
    orig=pilot.os.replace
    def replace(src,dst):
        orig(src,dst)
        if Path(dst).name==point: os._exit(79)
    pilot.os.replace=replace
pilot.apply(project,source,approval,at)
"""
        r=subprocess.run([sys.executable,"-B","-c",code,str(ROOT/"manager"),str(self.project),str(source),p["planDigest"],point,at or ""],capture_output=True,text=True,timeout=90)
        self.assertEqual(r.returncode,79,r.stderr)

    def recover(self):
        p=pilot.recovery_plan(self.project)
        return pilot.recover(self.project,p["recoveryDigest"])["result"]

    def test_fresh_core_crash_before_journal(self):
        self.crash(self.legacy/"core","before-journal")
        self.assertFalse((self.fw/pilot.MARKER).exists())
        self.assertEqual(pilot.state(self.project),({},None))
        self.install(self.legacy/"core")
        self.assertEqual(set(pilot.state(self.project)[0]),{"core"})

    def test_fresh_core_staging_and_commit_crashes(self):
        for point,expected in [("marker","staging-aborted-verified"),("prepared","rolled-back-verified"),
                               ("core","rolled-back-verified"),("manifest.json","rolled-back-verified"),
                               ("framework.lock.json","rolled-back-verified")]:
            with self.subTest(point=point):
                self.crash(self.legacy/"core",point)
                with self.assertRaises(pilot.PilotError): pilot.state(self.project)
                self.assertEqual(self.recover(),expected)
                self.assertEqual(pilot.state(self.project),({},None))
                self.assertEqual(self.app.read_bytes(),b"preserve")
        self.crash(self.legacy/"core","committed")
        self.assertEqual(self.recover(),"commit-verified")
        self.assertEqual(set(pilot.state(self.project)[0]),{"core"})

    def test_fresh_module_and_shared_install_rollback(self):
        self.install(self.legacy/"core")
        before=pilot.state(self.project)[1]
        for source in (self.legacy/"modules"/PM,self.legacy/"publishing"):
            self.crash(source,"framework.lock.json")
            self.assertEqual(self.recover(),"rolled-back-verified")
            self.assertEqual(pilot.state(self.project)[1],before)
        self.install(self.legacy/"modules"/PM); self.install(self.legacy/"publishing")
        self.assertEqual(set(pilot.state(self.project)[0]),{"core",PM,"document-publishing"})

    def test_core_update_consumer_compatibility_and_rollback(self):
        # Exercise an actual supported legacy version pair; arbitrary 0.2.3
        # is intentionally rejected by the new exact capability reader.
        previous,_,_=self.clone(self.legacy/"core","previous-core","0.2.1",{"directFrom":["0.2.0"],"migrations":[]})
        self.install(previous); self.install(self.legacy/"modules"/PM); self.install(self.legacy/"modules"/RE); self.install(self.legacy/"publishing")
        before,stamp=pilot.state(self.project)
        v=before["core"]["version"]
        target,_,_=self.clone(self.legacy/"core","next-core","0.2.2",{"directFrom":[v],"migrations":[]})
        unknown,_,_=self.clone(self.legacy/"core","unknown-core","0.2.3",{"directFrom":[v],"migrations":[]})
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,unknown)
        incompatible,_,_=self.clone(self.legacy/"core","bad-core","0.3.0",{"directFrom":[v],"migrations":[]})
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,incompatible)
        self.crash(target,"framework.lock.json")
        self.assertEqual(self.recover(),"rolled-back-verified")
        self.assertEqual(pilot.state(self.project)[1],stamp)
        self.install(target)
        after,_=pilot.state(self.project)
        self.assertEqual(after["core"]["version"],"0.2.2")
        self.assertEqual({k:v for k,v in before.items() if k!="core"},{k:v for k,v in after.items() if k!="core"})

    def test_move_record_root_preserves_history_and_other_domain(self):
        self.install(self.legacy/"core"); self.install(self.legacy/"modules"/PM); self.install(self.legacy/"modules"/RE)
        self.install(self.legacy/"publishing")
        records=self.records(PM,"docs")
        foreign=self.records(RE)
        old={p.name:p.read_bytes() for p in records.rglob("*.md")}
        foreign_before={p.name:p.read_bytes() for p in foreign.rglob("*.md")}
        portal=self.project/"docs/generated/index.html"; portal.parent.mkdir(); portal.write_bytes(b"archived portal")
        target=self.domain_target(PM,{"operation":"move-record-root","from":"docs/markdown/"+PM+"/records","to":"documents/markdown/"+PM+"/records"})
        stamp=pilot.state(self.project)[1]
        self.crash(target,"source-delete")
        self.assertEqual(self.recover(),"rolled-back-verified")
        self.assertEqual(pilot.state(self.project)[1],stamp)
        self.assertEqual({p.name:p.read_bytes() for p in records.rglob("*.md")},old)
        dst=self.project/"documents/markdown"/PM/"records"
        self.assertFalse(dst.exists())
        self.install(target)
        self.assertEqual({p.name:p.read_bytes() for p in dst.rglob("*.md")},old)
        self.assertFalse(list(records.rglob("*.md")))
        self.assertEqual(portal.read_bytes(),b"archived portal")
        self.assertEqual({p.name:p.read_bytes() for p in foreign.rglob("*.md")},foreign_before)

    def test_directory_collision_blocks(self):
        self.install(self.legacy/"core"); self.install(self.legacy/"modules"/PM)
        self.records(PM,"docs"); self.records(PM)
        target=self.domain_target(PM,{"operation":"move-record-root","from":"docs/markdown/"+PM+"/records","to":"documents/markdown/"+PM+"/records"})
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,target)

    def test_artifact_alias_migration_and_rollback(self):
        self.install(self.legacy/"core"); self.install(self.legacy/"modules"/PM)
        records=self.records(PM); task=records/"TSK-001.md"
        raw=task.read_bytes().replace(b'"estimateHours"',b'"estimatedHours"')
        task.write_bytes(raw)
        target=self.domain_target(PM,{"operation":"rename-artifact-field","type":PM+".task","from":"estimatedHours","to":"estimateHours"})
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,target)
        self.crash(target,"TSK-001.md",self.at)
        self.assertEqual(self.recover(),"rolled-back-verified")
        self.assertEqual(task.read_bytes(),raw)
        self.install(target,self.at)
        def env(b): return json.loads(b.split(b"```json",1)[1].split(b"```",1)[0])
        before=env(raw); after=env(task.read_bytes())
        self.assertEqual(after["revision"],before["revision"]+1)
        self.assertEqual(after["updatedAt"],self.at)
        before["metadata"]["estimateHours"]=before["metadata"].pop("estimatedHours")
        before["revision"]+=1; before["updatedAt"]=self.at
        self.assertEqual(before,after)
        self.assertEqual(raw.split(b"```",2)[-1],task.read_bytes().split(b"```",2)[-1])

    def test_alias_unknown_and_evidence_preserved(self):
        self.install(self.legacy/"core"); self.install(self.legacy/"modules"/PM)
        task=self.records(PM)/"TSK-001.md"
        raw=task.read_text(encoding="utf-8")
        start=raw.index("\x60\x60\x60json\n")+8; end=raw.index("\n\x60\x60\x60",start)
        env=json.loads(raw[start:end]); md=env["metadata"]
        md.pop("estimateHours"); md["estimatedHours"]=None
        md["gaps"].append({"field":"estimatedHours","reason":"No estimate supplied."})
        md["evidence"].append({"source":"fixture","locator":"review note","observedAt":"2026-11-27T00:00:00Z","note":"Illustration only."})
        task.write_text(raw[:start]+json.dumps(env,ensure_ascii=False,indent=2)+raw[end:],encoding="utf-8")
        target=self.domain_target(PM,{"operation":"rename-artifact-field","type":PM+".task","from":"estimatedHours","to":"estimateHours"})
        original=task.read_bytes()
        # Negative case: a null value without an explicit gap is not silently repaired.
        bad=json.loads(json.dumps(env)); bad["metadata"]["gaps"].pop()
        task.write_text(raw[:start]+json.dumps(bad)+raw[end:],encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,target,migration_at=self.at)
        task.write_bytes(original)
        self.install(target,self.at)
        after=json.loads(task.read_text(encoding="utf-8").split("\x60\x60\x60json\n",1)[1].split("\n\x60\x60\x60",1)[0])
        md["estimateHours"]=md.pop("estimatedHours"); md["gaps"][-1]["field"]="estimateHours"
        env["revision"]+=1; env["updatedAt"]=self.at
        self.assertEqual(after,env)

    def test_re_alias_migration_and_approved_guard(self):
        self.install(self.legacy/"core"); self.install(self.legacy/"modules"/RE)
        records=self.records(RE); req=records/"REQ-001.md"
        raw=req.read_bytes().replace(b'"needIds"',b'"needIDs"')
        req.write_bytes(raw.replace(b'"draft"',b'"approved"',1))
        target=self.domain_target(RE,{"operation":"rename-artifact-field","type":RE+".requirement","from":"needIDs","to":"needIds"})
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,target,migration_at=self.at)
        req.write_bytes(raw)
        self.install(target,self.at)
        self.assertIn(b'"needIds"',req.read_bytes())
        self.assertNotIn(b'"needIDs"',req.read_bytes())

    def test_missing_marker_reconciled_and_corrupt_journal_blocks(self):
        self.install(self.legacy/"core")
        before=pilot.state(self.project)[1]
        source=self.legacy/"modules"/PM
        self.crash(source,"framework.lock.json")
        marker=self.fw/pilot.MARKER
        tx,j=pilot.read_transaction(self.project)
        marker.unlink()  # simulated missing directory entry, not a power-cut test
        with self.assertRaises(pilot.PilotError): pilot.state(self.project)
        approval=pilot.recovery_plan(self.project)
        self.assertFalse(approval["markerPresent"])
        original=(tx/"journal.json").read_bytes()
        (tx/"journal.json").write_bytes(b'{"truncated":')
        with self.assertRaises((pilot.PilotError,ValueError)): pilot.recovery_plan(self.project)
        self.assertFalse(marker.exists())
        (tx/"journal.json").write_bytes(original)
        self.assertEqual(self.recover(),"rolled-back-verified")
        self.assertEqual(pilot.state(self.project)[1],before)

    def test_effective_style_preflight(self):
        self.install(self.legacy/"core"); self.install(self.legacy/"publishing")
        override=self.fw/"templates/style-override.json"; override.parent.mkdir()
        override.write_text('{"profileId":"client","profileVersion":"1.0.0","page":{"orientation":"nonsense"}}')
        current=pilot.package(self.legacy/"publishing")["version"]
        target,_,_=self.clone(self.legacy/"publishing","next-pub","0.12.0",{"directFrom":[current],"migrations":[]})
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,target)
        override.write_text('{"profileId":"client","profileVersion":"1.0.0","page":{"orientation":"portrait"}}')
        p=pilot.make_plan(self.project,target)[0]
        self.assertEqual(p["preflight"]["style"],"pass")
        override.write_text('{"profileId":"client","profileVersion":"1.0.0","page":{"orientation":"landscape"}}')
        with self.assertRaises(pilot.PilotError): pilot.apply(self.project,target,p["planDigest"])
