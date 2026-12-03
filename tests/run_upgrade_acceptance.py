"""ARC-008 UP-06 acceptance evidence runner; disposable Projects only.

Run explicitly (not unittest discovery). Test assertions are separated from
acceptance disposition: synthetic transition evidence is not a released migration.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"manager"))
import pilot
import test_extended_upgrade as extended
import test_upgrade_recovery as recovery
import test_pilot
import test_publishing as publishing_tests
import test_publishing_package
from test_publishing import publish, model, narrative

PM="project-management"; RE="requirement-engineering"; PUB="document-publishing"
CORE_HASH="a3633715a4f822f25e5a2280d5cf17d57ceba34cf398cad6d13f9c25969386c2"
PUB_HASH="83beada5d48bce37d45143ffe0393fcd1ff0bb2a95fe2b84372ceb52fc6157d7"
OPTIONS=None

def hashes(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}

def install(project,source,at=None):
    p=pilot.make_plan(project,source,migration_at=at)[0]
    return pilot.apply(project,source,p["planDigest"],at)

def old_package(path,digest):
    p=pilot.package(path)
    if p["digest"]!=digest: raise AssertionError("Actual prior snapshot digest differs")
    return path

class Checks(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-up06-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project=self.base/"project"; self.project.mkdir()
        self.core=ROOT/"core"
        self.pub=ROOT/"publishing"

    def clone(self,source,name,version,update):
        dst=self.base/name; pkg=pilot.package(source)
        for n in pkg["files"]:
            p=dst/n; p.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(source/n,p)
        desc=next(dst/n for n in ("core.json","module.json","publishing.json") if (dst/n).exists())
        m=pkg["manifest"]; m["version"]=version; m["update"]=update
        desc.write_text(json.dumps(m),encoding="utf-8")
        return dst,desc,m

    def installed(self,project):
        return project/".framework/infrastructure/document-publishing"

    def cli(self,project,op,cid,root,expected=0,override=True,extra=(),runtime=True):
        p=self.installed(project)
        args=[sys.executable,"-B",str(p/"publish.py"),op,"--records",str(project/"documents/markdown"/cid/"records"),
              "--mapping",str(p/"mappings/compositions.json"),"--output",str(project/"documents"),"--root",root,*extra]
        if override: args+=["--override",str(project/".framework/templates/style-override.json")]
        env=dict(os.environ,AISDF_DIAGRAM_RUNTIME=str(self.pub/"diagram-runtime" if runtime else self.base/"missing-runtime"))
        result=subprocess.run(args,cwd=project,env=env,capture_output=True,text=True,encoding="utf-8",timeout=120)
        self.assertEqual(result.returncode,expected,result.stderr+result.stdout)
        data=json.loads(result.stdout)
        print("CLI",op,cid,root,"exit",result.returncode,"status",data.get("status",data.get("overallStatus")),flush=True)
        return data

    def browser(self,project,script):
        result=subprocess.run(["node",str(self.pub/"diagram-runtime"/script),str(OPTIONS.chrome),
                               str(project/"documents/index.html")],capture_output=True,text=True,timeout=120)
        self.assertEqual(result.returncode,0,result.stderr)
        print(result.stdout.strip(),flush=True)

    def test_T01_actual_pins_and_core_update(self):
        a=self.project; b=self.base/"other"; b.mkdir()
        old=old_package(OPTIONS.old_core,CORE_HASH)
        install(a,old); install(b,old)
        for cid in (PM,RE): install(a,ROOT/"modules"/cid)
        install(a,self.pub)
        b_before=hashes(b)
        before=pilot.state(a)[0]
        install(a,self.core)
        self.assertEqual(hashes(b),b_before)
        self.assertEqual(pilot.state(b)[0]["core"]["version"],"0.2.0")
        after=pilot.state(a)[0]
        self.assertEqual(after["core"]["version"],"0.2.1")
        self.assertEqual({k:v for k,v in before.items() if k!="core"},{k:v for k,v in after.items() if k!="core"})
        print("Actual Core snapshots",CORE_HASH,pilot.package(self.core)["digest"],flush=True)

    def test_T02_actual_publisher_upgrade(self):
        project=self.project
        old=old_package(OPTIONS.old_publisher,PUB_HASH)
        install(project,self.core); install(project,old)
        for cid in (PM,RE):
            dest=project/"documents/markdown"/cid/"records"
            shutil.copytree(ROOT/"project-context/modules"/cid/"examples",dest)
        override=project/".framework/templates/style-override.json"
        override.parent.mkdir(); shutil.copyfile(self.pub/"styles/override.example.json",override)
        source=hashes(project/"documents/markdown"); style=override.read_bytes()
        for cid,r in ((PM,"PLN-001"),(RE,"SRS-001")):
            self.cli(project,"publish-all",cid,r)
        generated=project/"documents/generated"
        before={k:v for k,v in hashes(generated).items() if not k.endswith("/current.json")}
        self.assertEqual(len(before),20)
        install(project,self.pub)
        for cid,r in ((PM,"PLN-001"),(RE,"SRS-001")):
            self.cli(project,"status-all",cid,r,expected=2)
            self.cli(project,"publish-all",cid,r)
            self.cli(project,"status-all",cid,r)
        self.assertEqual(source,hashes(project/"documents/markdown"))
        self.assertEqual(style,override.read_bytes())
        self.assertTrue(all(hashes(generated).get(k)==v for k,v in before.items()))
        self.assertEqual(len(list(generated.rglob("generation.json"))),10)
        self.assertEqual({p.parent.name for p in (project/"documents/versions").rglob("index.html")},{"v0.9.0","v0.11.0"})
        self.browser(project,"check-portal.mjs"); self.browser(project,"check-history.mjs")
        print("Actual old/new Publishing digests",PUB_HASH,pilot.package(self.pub)["digest"],"; preserved",len(before),"generation files",flush=True)

    def committed_packages(self):
        import io,zipfile
        dest=self.base/"committed"
        archive=subprocess.check_output(["git","archive","--format=zip","e7015eb","modules","publishing"],cwd=ROOT)
        with zipfile.ZipFile(io.BytesIO(archive)) as z: z.extractall(dest)
        return dest

    def test_T03_domain_update_isolation(self):
        old=self.committed_packages()
        for ids in ((PM,),(RE,),(PM,RE)):
            with self.subTest(ids=ids):
                project=self.base/("-".join(ids)); project.mkdir()
                install(project,self.core)
                for cid in ids:
                    install(project,old/"modules"/cid)
                    shutil.copytree(ROOT/"project-context/modules"/cid/"examples",project/"documents/markdown"/cid/"records")
                data=hashes(project/"documents")
                for cid in ids:
                    before=pilot.state(project)[0]
                    target=ROOT/"modules"/cid
                    self.assertNotEqual(pilot.package(old/"modules"/cid)["digest"],pilot.package(target)["digest"])
                    install(project,target)
                    after=pilot.state(project)[0]
                    self.assertEqual(after[cid]["version"],"0.1.1")
                    self.assertEqual({k:v for k,v in before.items() if k!=cid},{k:v for k,v in after.items() if k!=cid})
                    self.assertEqual(hashes(project/"documents"),data)

    def test_T04_reject_contracts(self):
        install(self.project,self.core); install(self.project,self.pub)
        before=hashes(self.project)
        update={"directFrom":["0.11.0"],"migrations":[]}
        for i,(field,value) in enumerate([
            ("contractVersion","9.0.0"),("compatibility",{"core":"9.0.0"}),
            ("inputs",{"unknown":True}),("runtime",{"python":"9.0.0"})]):
            dst,desc,m=self.clone(self.pub,"bad"+str(i),"0.12.0",update)
            m[field]=value; desc.write_text(json.dumps(m),encoding="utf-8")
            with self.assertRaises((pilot.PilotError,ValueError)): pilot.make_plan(self.project,dst)
            self.assertEqual(hashes(self.project),before)
        dst,desc,m=self.clone(self.pub,"runtime-check","0.12.0",update)
        p=pilot.make_plan(self.project,dst)[0]
        self.assertEqual(p["runtime"]["status"],"python-dependencies-present")
        with patch("importlib.metadata.version",return_value="0.0.0"):
            with self.assertRaisesRegex(pilot.PilotError,"dependency incompatible"): pilot.make_plan(self.project,dst)
            with self.assertRaises(pilot.PilotError): pilot.apply(self.project,dst,p["planDigest"])
        self.assertEqual(hashes(self.project),before)
        print("Actual interpreter/dependency versions checked; incompatible dependency observation blocks before writes.",flush=True)

    def test_T06_style_alias_value_and_conflicts(self):
        old=self.committed_packages()/"publishing"
        install(self.project,self.core); install(self.project,old)
        override=self.project/".framework/templates/style-override.json"; override.parent.mkdir()
        value={"profileId":"client-style","profileVersion":"1.0.0","branding":{"company":"Client","header":"Project header"},
               "colors":{"primary":"#123456","link":"#123ABC"},"page":{"orientation":"landscape"}}
        override.write_text(json.dumps(value),encoding="utf-8")
        dst,desc,m=self.clone(self.pub,"style-migration","0.12.0",{"directFrom":[],"migrations":[]})
        m["update"]["migrations"]=[{"id":"style-aliases","fromVersion":"0.10.0","mode":"instructions","path":"migration.json","dataImpact":"configuration","recovery":"backup-only"}]
        m["payload"].append("migration.json"); desc.write_text(json.dumps(m),encoding="utf-8")
        (dst/"migration.json").write_text(json.dumps({"operation":"rename-style-keys","path":".framework/templates/style-override.json",
            "renames":[{"object":"branding","from":"company","to":"organization"},{"object":"colors","from":"primary","to":"heading"}]}),encoding="utf-8")
        original=override.read_bytes()
        conflict=json.loads(original); conflict["branding"]["organization"]="Conflict"
        override.write_text(json.dumps(conflict),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,dst)
        self.assertEqual(json.loads(override.read_bytes()),conflict)
        override.write_bytes(original)
        result=install(self.project,dst)
        expected=json.loads(original)
        expected["branding"]["organization"]=expected["branding"].pop("company")
        expected["colors"]["heading"]=expected["colors"].pop("primary")
        self.assertEqual(json.loads(override.read_bytes()),expected)
        effective=pilot.validate_style(dst,expected)
        self.assertEqual(effective["branding"]["organization"],"Client")
        self.assertEqual(effective["colors"]["heading"],"#123456")
        self.assertEqual(effective["page"]["orientation"],"landscape")
        journal=pilot.read_json(Path(result["journal"]))
        self.assertEqual(journal["restoreRehearsal"]["status"],"pass")
        print("Both alias values, unrelated override keys, conflict and effective profile verified; synthetic transition.",flush=True)

    def test_T08_actual_archive_plus_record_move(self):
        result=subprocess.run([sys.executable,"-B",str(ROOT/"tests/verify_legacy_archive.py"),"--move-records"],
                              cwd=ROOT,capture_output=True,text=True,encoding="utf-8",timeout=180)
        self.assertEqual(result.returncode,0,result.stderr+result.stdout)
        print(result.stdout.strip(),flush=True)

    def test_T09_actual_legacy_archive(self):
        result=subprocess.run([sys.executable,"-B",str(ROOT/"tests/verify_legacy_archive.py")],
                              cwd=ROOT,capture_output=True,text=True,encoding="utf-8",timeout=120)
        self.assertEqual(result.returncode,0,result.stderr+result.stdout)
        print(result.stdout.strip(),flush=True)

    def test_T10_drift_during_staging(self):
        old=old_package(OPTIONS.old_core,CORE_HASH)
        install(self.project,old); before=pilot.state(self.project)[1]
        target,_,_=self.clone(self.core,"candidate","0.2.1",{"directFrom":["0.2.0"],"migrations":[]})
        p=pilot.make_plan(self.project,target)[0]
        original=pilot.durable
        triggered=False
        def write(path,data,*a,**k):
            nonlocal triggered
            original(path,data,*a,**k)
            if not triggered and "backup-payload" in path.parts:
                triggered=True
                (target/"README.md").write_bytes(b"changed after approval during staging")
        with patch.object(pilot,"durable",side_effect=write):
            with self.assertRaises(pilot.PilotError): pilot.apply(self.project,target,p["planDigest"])
        self.assertTrue(triggered)
        self.assertEqual(pilot.state(self.project)[1],before)

    def test_T11_insufficient_space_and_corrupt_staged_backup(self):
        old=old_package(OPTIONS.old_core,CORE_HASH)
        install(self.project,old); before=pilot.state(self.project)[1]
        p=pilot.make_plan(self.project,self.core)[0]
        with patch.object(pilot.shutil,"disk_usage",return_value=shutil._ntuple_diskusage(100,100,0)):
            with self.assertRaises(pilot.PilotError): pilot.apply(self.project,self.core,p["planDigest"])
        self.assertEqual(pilot.state(self.project)[1],before)
        original=pilot.durable
        triggered=False
        def write(path,data,*a,**k):
            nonlocal triggered
            original(path,data,*a,**k)
            if not triggered and "backup-payload" in path.parts:
                triggered=True
                path.write_bytes(b"corrupt staged backup")
        with patch.object(pilot,"durable",side_effect=write):
            with self.assertRaises(pilot.PilotError): pilot.apply(self.project,self.core,p["planDigest"])
        self.assertTrue(triggered)
        self.assertEqual(pilot.state(self.project)[1],before)
        with patch.object(pilot,"restore_rehearsal",side_effect=pilot.PilotError("injected restore failure")):
            with self.assertRaises(pilot.PilotError): pilot.apply(self.project,self.core,p["planDigest"])
        self.assertEqual(pilot.state(self.project)[1],before)
        result=install(self.project,self.core)
        journal=pilot.read_json(Path(result["journal"]))
        self.assertEqual(journal["restoreRehearsal"]["status"],"pass")
        self.assertEqual(journal["restoreRehearsal"]["stateDigest"],before)
        print("Restore rehearsal failure blocks; successful isolated affected-state restore recorded in journal.",flush=True)

    def test_T13_actual_core_checkpoints(self):
        old=old_package(OPTIONS.old_core,CORE_HASH)
        install(self.project,old); before=pilot.state(self.project)[1]
        code="""import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import pilot
orig=pilot.checkpoint
def checkpoint(tx,j,phase):
    orig(tx,j,phase)
    if phase==sys.argv[5]: os._exit(81)
pilot.checkpoint=checkpoint
pilot.apply(Path(sys.argv[2]),Path(sys.argv[3]),sys.argv[4])
"""
        for phase in ("prepared","displacing","installing","migrating","committing","verified","committed"):
            with self.subTest(phase=phase):
                p=pilot.make_plan(self.project,self.core)[0]
                r=subprocess.run([sys.executable,"-B","-c",code,str(ROOT/"manager"),str(self.project),str(self.core),p["planDigest"],phase],capture_output=True,text=True,timeout=60)
                self.assertEqual(r.returncode,81,r.stderr)
                with self.assertRaises(pilot.PilotError): pilot.state(self.project)
                rp=pilot.recovery_plan(self.project)
                result=pilot.recover(self.project,rp["recoveryDigest"])
                if phase=="committed":
                    self.assertEqual(result["result"],"commit-verified")
                    self.assertEqual(pilot.state(self.project)[0]["core"]["version"],"0.2.1")
                else:
                    self.assertEqual(result["result"],"rolled-back-verified")
                    self.assertEqual(pilot.state(self.project)[1],before)
                print("Actual Core checkpoint",phase,result["result"],flush=True)

    def test_T14_reparse_path_and_collision(self):
        install(self.project,self.core)
        outside=self.base/"outside"; outside.mkdir()
        sentinel=outside/"sentinel"; sentinel.write_bytes(b"untouched")
        # Windows junctions do not require developer-mode symbolic-link privileges.
        managed=self.project/".framework/modules"
        if os.name=="nt":
            r=subprocess.run(["cmd","/c","mklink","/J",str(managed),str(outside)],capture_output=True,text=True)
            self.assertEqual(r.returncode,0,r.stderr)
        else: managed.symlink_to(outside,target_is_directory=True)
        try:
            with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,ROOT/"modules"/PM)
            self.assertEqual(sentinel.read_bytes(),b"untouched")
        finally:
            if os.name=="nt": managed.rmdir()
            else: managed.unlink()

    def test_T15_required_diagram_failure_does_not_activate(self):
        # Exercise a real installed release upgrade, then explicitly unavailable
        # diagram runtime. A pending draft may be retained but must not be current.
        old=self.committed_packages()/"publishing"
        self.assertEqual(pilot.package(old)["digest"],"4fe73a5cb67c863909e7126a8d65f6493989f92857520705be6ddf1a1b727b89")
        install(self.project,self.core); install(self.project,old)
        records=self.project/"documents/markdown"/RE/"records"
        shutil.copytree(ROOT/"project-context/modules"/RE/"examples",records)
        args=("publish",RE,"SRS-001")
        extra=("--recipe","re-specification")
        self.cli(self.project,*args,override=False,extra=extra)
        generated=self.project/"documents/generated"
        pointer=next(generated.rglob("current.json")); before=pointer.read_bytes()
        oldfiles={k:v for k,v in hashes(generated).items() if not k.endswith("/current.json")}
        install(self.project,self.pub)
        self.cli(self.project,*args,expected=2,override=False,extra=extra,runtime=False)
        self.assertTrue(all(hashes(generated).get(k)==v for k,v in oldfiles.items()),"Historical bytes changed")
        self.assertEqual(pointer.read_bytes(),before,"UPG-T15: incomplete required diagram replaced current pointer")
        self.assertEqual(len(list(generated.rglob("generation.json"))),1)
        self.cli(self.project,"status",RE,"SRS-001",expected=2,override=False,extra=extra)
        self.cli(self.project,*args,override=False,extra=extra)
        self.assertNotEqual(pointer.read_bytes(),before)
        self.assertEqual(len(list(generated.rglob("generation.json"))),2)
        self.assertTrue(all(hashes(generated).get(k)==v for k,v in oldfiles.items()))

    def test_T16_unsupported_downgrade_and_irreversible(self):
        install(self.project,self.core); install(self.project,self.pub)
        before=hashes(self.project)
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,old_package(OPTIONS.old_publisher,PUB_HASH))
        dst,desc,m=self.clone(self.pub,"irreversible","0.12.0",{"directFrom":[],"migrations":[]})
        m["update"]["migrations"]=[{"id":"irreversible","fromVersion":"0.11.0","mode":"instructions","path":"migration.json","dataImpact":"configuration","recovery":"none"}]
        m["payload"].append("migration.json"); desc.write_text(json.dumps(m),encoding="utf-8")
        (dst/"migration.json").write_text("{}")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,dst)
        self.assertEqual(hashes(self.project),before)

# Explicit evidence mapping. An OK test run is not necessarily full acceptance.
P=publishing_tests.PublishingTests; E=extended.ExtendedTests; R=recovery.RecoveryTests
M=next(c for c in vars(test_pilot).values() if isinstance(c,type) and issubclass(c,unittest.TestCase) and hasattr(c,"test_noop"))
CASES={
 1:("pass",[ (Checks,"test_T01_actual_pins_and_core_update") ],"Actual previous Core; two Projects and all three consumers."),
 2:("pass",[ (Checks,"test_T02_actual_publisher_upgrade") ],"Actual prior Publishing, five recipes, two versions, readback/browser; not Office GUI pagination."),
 3:("pass",[(Checks,"test_T03_domain_update_isolation")],"Git-retained 0.1.0 -> actual 0.1.1 recovery-safe instructions; isolated PM/RE/both."),
 4:("pass",[(Checks,"test_T04_reject_contracts"),(E,"test_core_update_consumer_compatibility_and_rollback")],"Declared contracts plus actual selected Python dependency checks, incompatible observation injection; required diagrams gated at publication (T15)."),
 5:("pass",[(M,"test_noop"),(M,"test_same_version_changed_payload"),(M,"test_unsupported_and_ambiguous_update")],"Negative fixtures and identical no-op."),
 6:("unverified",[(Checks,"test_T06_style_alias_value_and_conflicts"),(R,"test_migration_and_approved_input_drift"),(E,"test_effective_style_preflight")],"Both known aliases, preservation and effective style tested; no released legacy alias contract."),
 7:("unverified",[(E,"test_artifact_alias_migration_and_rollback"),(E,"test_re_alias_migration_and_approved_guard"),(E,"test_alias_unknown_and_evidence_preserved")],"Unknown, evidence, revision and criteria checks improved; no actual incompatible prior schema release/full semantic validator."),
 8:("unverified",[(Checks,"test_T08_actual_archive_plus_record_move"),(E,"test_move_record_root_preserves_history_and_other_domain"),(E,"test_directory_collision_blocks"),(P,"test_module_layout_and_legacy_flat_root_preserved")],"Actual legacy archive plus canonical move/new generation tested; migration transition synthetic and explicit archive selection required."),
 9:("pass",[(Checks,"test_T09_actual_legacy_archive"),(P,"test_readable_generation_and_legacy_pointer"),(P,"test_version_history_retains_versions_and_rejects_tamper")],"Actual Git-retained 0.2.0 flat archive and current history reader, tamper exclusion; UUID compatibility fixture."),
 10:("pass",[(Checks,"test_T10_drift_during_staging"),(M,"test_changed_plan_and_bad_approval"),(P,"test_input_change_during_render")],"Approval, source staging and render drift; prior state preserved."),
 11:("pass",[(Checks,"test_T11_insufficient_space_and_corrupt_staged_backup"),(R,"test_backup_tamper_and_ambiguous_path_block")],"Hash/space guards and mandatory isolated affected-state restore rehearsal; no restored code execution."),
 12:("pass",[(M,"test_ordinary_failure_rollback"),(R,"test_crash_checkpoints_and_mutations"),(P,"test_failed_render_keeps_prior_pointer")],"Scoped separate publication; ordinary failure and checkpoint rollback, not a multi-root atomic publish transaction."),
 13:("pass",[(Checks,"test_T13_actual_core_checkpoints"),(E,"test_fresh_core_crash_before_journal"),(E,"test_fresh_core_staging_and_commit_crashes"),(E,"test_missing_marker_reconciled_and_corrupt_journal_blocks"),(R,"test_recovery_interrupted_then_replanned")],"Actual process termination, not hardware power loss."),
 14:("pass",[(Checks,"test_T14_reparse_path_and_collision"),(M,"test_reject_dependency_and_traversal"),(R,"test_manual_edit_blocks_recovery"),(E,"test_directory_collision_blocks")],"Path and manual edit conflict guards."),
 15:("pass",[(Checks,"test_T15_required_diagram_failure_does_not_activate"),(P,"test_failed_render_keeps_prior_pointer")],"Required diagram failure must preserve prior current pointer; Office render exception tested."),
 16:("pass",[(Checks,"test_T16_unsupported_downgrade_and_irreversible")],"Actual prior package downgrade rejected; irreversible fixture rejected."),
 17:("pass",[(P,"test_invalid_revision_and_approved_label"),(E,"test_re_alias_migration_and_approved_guard")],"Negative acceptance only: unsupported approved migration/publication blocked; no issued workflow claim.")
}

def main():
    global OPTIONS
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--old-core",required=True,type=Path)
    ap.add_argument("--old-publisher",required=True,type=Path)
    ap.add_argument("--chrome",required=True,type=Path)
    ap.add_argument("--logs",required=True,type=Path)
    ap.add_argument("--cases",nargs="+",type=int,choices=range(1,18))
    OPTIONS=ap.parse_args()
    old_package(OPTIONS.old_core,CORE_HASH); old_package(OPTIONS.old_publisher,PUB_HASH)
    logs=OPTIONS.logs; logs.mkdir(parents=True,exist_ok=False)
    report=[]
    for n in OPTIONS.cases or range(1,18):
        name=f"UPG-T{n:02d}"
        disposition,tests,limit=CASES[n]
        with (logs/(name+".log")).open("x",encoding="utf-8") as stream:
            from contextlib import redirect_stdout,redirect_stderr
            with redirect_stdout(stream),redirect_stderr(stream):
                suite=unittest.TestSuite(cls(method) for cls,method in tests)
                r=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
        status="fail" if not r.wasSuccessful() else "unverified" if r.skipped else disposition
        item={"id":name,"status":status,"checks":r.testsRun,"failures":len(r.failures),"errors":len(r.errors),
              "skips":len(r.skipped),"limitation":limit,"log":name+".log",
              "tests":[cls.__name__+"."+method for cls,method in tests]}
        report.append(item)
        tmp=logs/"summary.tmp"; tmp.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8"); tmp.replace(logs/"summary.json")
        print(name,status,r.testsRun,flush=True)
    return 0 if all(x["status"]=="pass" for x in report) else 2

if __name__=="__main__":
    sys.exit(main())
