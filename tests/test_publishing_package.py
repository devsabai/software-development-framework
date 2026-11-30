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

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("shared_pilot",ROOT/"manager/pilot.py")
pilot=importlib.util.module_from_spec(spec); spec.loader.exec_module(pilot)
PUB=ROOT/"publishing"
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

    def install(self,source):
        plan=pilot.make_plan(self.project,source)[0]
        return pilot.apply(self.project,source,plan["planDigest"])

    def setup_sources(self):
        for cid in ("project-management","requirement-engineering"):
            shutil.copytree(ROOT/"docs/modules"/cid/"examples",self.records/cid/"records")
        return {p.relative_to(self.records):p.read_bytes() for p in self.records.rglob("*.md")}

    def test_descriptor_and_isolation(self):
        p=pilot.package(PUB)
        self.assertEqual(p["kind"],"shared-infrastructure")
        self.assertEqual(p["manifest"]["compatibility"],{"core":">=0.2.0 <0.3.0"})
        self.assertEqual(p["manifest"]["update"],{"directFrom":["0.9.0","0.10.0"],"migrations":[]})
        self.assertFalse(any("node_modules" in name or "__pycache__" in name or name=="demo.py" for name in p["files"]))
        self.assertEqual(json.loads((PUB/"mappings/compositions.json").read_text(encoding="utf-8")),
                         json.loads((ROOT/"docs/architecture/examples/publishing/compositions.json").read_text(encoding="utf-8")))
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project,PUB)
        self.assertFalse((self.project/".framework").exists())
        self.install(ROOT/"core")
        before=self.setup_sources()
        override=self.project/".framework"/"templates"/"style-override.json"
        override.parent.mkdir(); override.write_bytes(b'{"preserve":true}')
        self.assertEqual(json.loads((self.project/".framework"/"framework.lock.json").read_text())["formatVersion"],"0.1.0")
        result=self.install(PUB)
        self.assertEqual(result["plan"]["runtime"]["status"],"not-run")
        self.assertEqual(set(pilot.state(self.project)[0]),{"core",ID})
        self.assertEqual(json.loads((self.project/".framework"/"framework.lock.json").read_text())["formatVersion"],"0.2.0")
        self.assertEqual(self.install(PUB)["result"],"no-op")
        self.assertEqual(pilot.package(self.target)["files"],p["files"])
        self.assertEqual(before,{p.relative_to(self.records):p.read_bytes() for p in self.records.rglob("*.md")})
        self.assertEqual(override.read_bytes(),b'{"preserve":true}')
        self.assertEqual(self.app.read_bytes(),b"keep application")
        self.assertFalse((self.documents/"generated").exists())
        self.assertFalse((self.project/".framework"/"modules").exists())

    def test_module_then_publisher_then_other_module(self):
        self.install(ROOT/"core")
        self.install(ROOT/"modules/project-management")
        before=pilot.state(self.project)[0]
        self.install(PUB)
        self.install(ROOT/"modules/requirement-engineering")
        after=pilot.state(self.project)[0]
        self.assertEqual(set(after),{"core",ID,"project-management","requirement-engineering"})
        for k,v in before.items(): self.assertEqual(v,after[k])
        self.assertEqual(self.install(PUB)["result"],"no-op")

    def test_unknown_and_conflicting_shared_state(self):
        self.install(ROOT/"core")
        fake=self.base/"fake"
        p=pilot.package(PUB)
        for name in p["files"]:
            dst=fake/name; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(PUB/name,dst)
        m=p["manifest"]; m["compatibility"]["core"]="9.0.0"
        (fake/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,fake)
        m["compatibility"]["core"]=">=0.2.0 <0.3.0"
        m["update"]["directFrom"]=["invalid-range"]
        (fake/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.package(fake)
        self.install(PUB)
        m["update"]["directFrom"]=[]; m["version"]="0.12.0"
        (fake/"publishing.json").write_text(json.dumps(m),encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.make_plan(self.project,fake)
        (self.target/"styles/default.json").write_text("tamper",encoding="utf-8")
        with self.assertRaises(pilot.PilotError): pilot.state(self.project)

    def test_installed_publisher_end_to_end(self):
        if not all(importlib.util.find_spec(x) for x in ("openpyxl","docx","markdown_it","PIL")):
            self.skipTest("Publishing dependencies not installed")
        before=self.setup_sources()
        self.install(ROOT/"core"); self.install(PUB)
        initial=pilot.state(self.project)[1]
        env=dict(os.environ,AISDF_DIAGRAM_RUNTIME=str(PUB/"diagram-runtime"))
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
