"""Actual PM/RE package checks; disposable installations only."""
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
from legacy_source_fixture import stage_legacy

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("package_pilot",ROOT/"manager/pilot.py")
pilot=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)
DOMAINS={"project-management":14,"requirement-engineering":8}


class DomainPackageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project=Path(self.temp.name)/"project"
        self.project.mkdir()
        self.legacy=Path(self.temp.name)/"legacy"
        stage_legacy(self.legacy/"core","core")
        for cid in DOMAINS:
            stage_legacy(self.legacy/"modules"/cid,cid)
        self.records=self.project/"documents"/"markdown"/"existing.md"
        self.records.parent.mkdir(parents=True)
        self.records.write_bytes(b"Preserve project-owned source and REQ-999")
        self.application=self.project/"app.txt"
        self.application.write_bytes(b"Preserve application")

    def install(self,source):
        plan=pilot.make_plan(self.project,source)[0]
        result=pilot.apply(self.project,source,plan["planDigest"])
        return result

    def test_actual_package_contracts_and_templates(self):
        for cid,count in DOMAINS.items():
            with self.subTest(cid=cid):
                root=self.legacy/"modules"/cid
                pkg=pilot.package(root); m=pkg["manifest"]
                self.assertEqual(m["version"],"0.1.1")
                self.assertEqual(m["compatibility"],{"core":">=0.2.0 <0.3.0"})
                self.assertEqual(m["update"],{"directFrom":["0.1.0"],"migrations":[]})
                self.assertEqual(set(m["payload"]),{p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()})
                source=(ROOT/"project-context/modules"/cid/"ARTIFACT_SPECIFICATION.md").read_text(encoding="utf-8")
                rows=re.findall(r"^\| ([A-Z]{3}) / ([a-z-]+) \| ([^|]+) \|",source,re.M)
                self.assertEqual(len(rows),count)
                self.assertEqual({a["type"] for a in m["artifacts"]},{cid+"."+t for _,t,_ in rows})
                self.assertEqual(len(list((root/"templates").glob("*.template.md"))),count)
                for prefix,typ,fields in rows:
                    s=(root/"templates"/(typ+".template.md")).read_text(encoding="utf-8")
                    env=json.loads(s.split("```json\n",1)[1].split("\n```",1)[0])
                    self.assertEqual(env["type"],cid+"."+typ)
                    self.assertEqual(env["id"],prefix+"-<allocate>")
                    required={f.removesuffix("[]") for f in fields.strip().split(", ") if not f.endswith("?")}
                    self.assertTrue(required<=env["metadata"].keys())
                    self.assertEqual(env["createdAt"],"<UTC timestamp>")
                for f in root.rglob("*.md"):
                    for href in re.findall(r"\]\(([^)]+)\)",f.read_text(encoding="utf-8")):
                        self.assertTrue((f.parent/href).exists(),(f,href))

    def verify_install(self,ids):
        before=self.records.read_bytes(),self.application.read_bytes()
        self.install(self.legacy/"core")
        override=self.project/".framework"/"templates"/"style-override.json"
        override.parent.mkdir()
        override.write_bytes(b'{"project-owned":true}')
        for cid in ids:
            self.install(self.legacy/"modules"/cid)
        comps,_=pilot.state(self.project)
        self.assertEqual(set(comps),{"core",*ids})
        for cid in ids:
            root=self.project/".framework"/"modules"/cid
            self.assertEqual(pilot.package(root)["files"],pilot.package(self.legacy/"modules"/cid)["files"])
            self.assertEqual(self.install(self.legacy/"modules"/cid)["result"],"no-op")
        self.assertEqual((self.records.read_bytes(),self.application.read_bytes()),before)
        self.assertEqual(override.read_bytes(),b'{"project-owned":true}')
        self.assertEqual(list(self.records.parent.iterdir()),[self.records])
        self.assertFalse((self.project/"documents"/"generated").exists())
        self.assertFalse((self.project/".framework"/"publishing").exists())

    def test_pm_only(self):
        self.verify_install(["project-management"])

    def test_re_only(self):
        self.verify_install(["requirement-engineering"])

    def test_both_independent(self):
        self.verify_install(["requirement-engineering","project-management"])

    def test_requires_core_before_install(self):
        for cid in DOMAINS:
            with self.assertRaises(pilot.PilotError):
                pilot.make_plan(self.project,self.legacy/"modules"/cid)
        self.assertFalse((self.project/".framework").exists())
