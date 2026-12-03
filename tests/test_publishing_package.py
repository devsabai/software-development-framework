"""Shared infrastructure package, using disposable targets and explicit local runtime."""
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
spec=importlib.util.spec_from_file_location("shared_pilot",ROOT/"manager/pilot.py")
pilot=importlib.util.module_from_spec(spec); spec.loader.exec_module(pilot)
ID="document-publishing"

class PublishingPackageTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project=self.base/"project"; self.project.mkdir()
        self.documents=self.project/"documents"
        self.records=self.documents/"markdown"
        self.records.mkdir(parents=True)
        self.app=self.project/"app.txt"; self.app.write_bytes(b"keep application")
        self.target=self.project/".framework"/"infrastructure"/ID
        self.legacy=self.base/"legacy"
        for cid in ("core","publishing","project-management","requirement-engineering"):
            stage_legacy(self.legacy/(cid if cid in ("core","publishing") else "modules/"+cid),cid)

    def install(self,source):
        plan=pilot.make_plan(self.project,source)[0]
        return pilot.apply(self.project,source,plan["planDigest"])

    def setup_sources(self):
        for cid in ("project-management","requirement-engineering"):
            shutil.copytree(ROOT/"project-context/modules"/cid/"examples",self.records/cid/"records")
        return {p.relative_to(self.records):p.read_bytes() for p in self.records.rglob("*.md")}

    def test_descriptor_and_isolation(self):
        p=pilot.package(self.legacy/"publishing")
        self.assertEqual(p["kind"],"shared-infrastructure")
        self.assertEqual(p["manifest"]["compatibility"],{"core":">=0.2.0 <0.3.0"})
        self.assertEqual(p["manifest"]["update"],{"directFrom":["0.9.0","0.10.0"],"migrations":[]})
        self.assertFalse(any("node_modules" in name or "__pycache__" in name or name=="demo.py" for name in p["files"]))
        self.assertEqual(json.loads((self.legacy/"publishing"/"mappings/compositions.json").read_text(encoding="utf-8")),
                         json.loads((ROOT/"project-context/architecture/examples/publishing/compositions.json").read_text(encoding="utf-8")))
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project,self.legacy/"publishing")
        self.assertFalse((self.project/".framework").exists())
        self.install(self.legacy/"core")
        before=self.setup_sources()
        override=self.project/".framework"/"templates"/"style-override.json"
        override.parent.mkdir(); override.write_bytes(b'{"preserve":true}')
        self.assertEqual(json.loads((self.project/".framework"/"framework.lock.json").read_text())["formatVersion"],"0.1.0")
        result=self.install(self.legacy/"publishing")
        self.assertEqual(result["plan"]["runtime"]["status"],"not-run")
        self.assertEqual(set(pilot.state(self.project)[0]),{"core",ID})
        self.assertEqual(json.loads((self.project/".framework"/"framework.lock.json").read_text())["formatVersion"],"0.2.0")
        self.assertEqual(self.install(self.legacy/"publishing")["result"],"no-op")
        self.assertEqual(pilot.package(self.target)["files"],p["files"])
        self.assertEqual(before,{p.relative_to(self.records):p.read_bytes() for p in self.records.rglob("*.md")})
        self.assertEqual(override.read_bytes(),b'{"preserve":true}')
        self.assertEqual(self.app.read_bytes(),b"keep application")
        self.assertFalse((self.documents/"generated").exists())
        self.assertFalse((self.project/".framework"/"modules").exists())

    def test_module_then_publisher_then_other_module(self):
        self.install(self.legacy/"core")
        self.install(self.legacy/"modules/project-management")
        before=pilot.state(self.project)[0]
        self.install(self.legacy/"publishing")
        self.install(self.legacy/"modules/requirement-engineering")
        after=pilot.state(self.project)[0]
        self.assertEqual(set(after),{"core",ID,"project-management","requirement-engineering"})
        for k,v in before.items(): self.assertEqual(v,after[k])
        self.assertEqual(self.install(self.legacy/"publishing")["result"],"no-op")

    def test_unknown_and_conflicting_shared_state(self):
        self.install(self.legacy/"core")
        fake=self.base/"fake"
        p=pilot.package(self.legacy/"publishing")
        for name in p["files"]:
            dst=fake/name; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(self.legacy/"publishing"/name,dst)
        m=p["manifest"]; m["compatibility"]["core"]="9.0.0"
        (fake/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,fake)
        m["compatibility"]["core"]=">=0.2.0 <0.3.0"
        m["update"]["directFrom"]=["invalid-range"]
        (fake/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.package(fake)
        self.install(self.legacy/"publishing")
        m["update"]["directFrom"]=[]; m["version"]="0.12.0"
        (fake/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,fake)
        (self.target/"styles/default.json").write_text("tamper",encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.state(self.project)

    def test_installed_publisher_end_to_end(self):
        if not all(importlib.util.find_spec(x) for x in ("openpyxl","docx","markdown_it","PIL")):
            self.skipTest("Publishing dependencies not installed")
        before=self.setup_sources()
        self.install(self.legacy/"core"); self.install(self.legacy/"publishing")
        initial=pilot.state(self.project)[1]
        env=dict(os.environ,AISDF_DIAGRAM_RUNTIME=str(self.legacy/"publishing"/"diagram-runtime"))
        check=subprocess.run([sys.executable,"-B",str(self.target/"runtime_check.py")],
                             cwd=self.project,env=env,capture_output=True,text=True,encoding="utf-8")
        self.assertEqual(check.returncode,0,check.stderr+check.stdout)
        self.assertEqual(json.loads(check.stdout)["status"],"python-dependencies-present")
        successful=0
        for cid,root,recipes in [
            ("project-management","PLN-001",3),("requirement-engineering","SRS-001",2)]:
            args=[sys.executable,"-B",str(self.target/"publish.py"),"publish-all",
                  "--records",str(self.records/cid/"records"),"--mapping",str(self.target/"mappings/compositions.json"),
                  "--output",str(self.documents),"--root",root]
            result=subprocess.run(args,cwd=self.project,env=env,capture_output=True,text=True,encoding="utf-8",timeout=120)
            self.assertIn(result.returncode,(0,2),result.stderr)
            data=json.loads(result.stdout)
            self.assertEqual(len(data["recipes"]),recipes)
            for item in data["recipes"].values():
                self.assertIn(item["status"],("data-verified-draft","incomplete-diagram"))
                successful+=item["status"]=="data-verified-draft"
            if cid=="project-management": self.assertEqual(result.returncode,0)
            if cid=="requirement-engineering" and json.loads(check.stdout)["diagrams"]["status"]=="unverified":
                self.assertEqual(result.returncode,0,result.stdout)
            args[3]="status-all"
            status=subprocess.run(args,cwd=self.project,env=env,capture_output=True,text=True,encoding="utf-8",timeout=120)
            self.assertEqual(status.returncode,result.returncode,status.stderr)
        self.assertEqual(len(list((self.documents/"generated").rglob("generation.json"))),successful)
        self.assertTrue((self.documents/"index.html").is_file())
        self.assertTrue((self.documents/"version.html").is_file())
        self.assertEqual(initial,pilot.state(self.project)[1])
        self.assertEqual(before,{p.relative_to(self.records):p.read_bytes() for p in self.records.rglob("*.md")})
        self.assertFalse((self.target/"__pycache__").exists())
        self.assertFalse((self.target/"diagram-runtime/node_modules").exists())
