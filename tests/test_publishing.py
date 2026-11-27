"""Publishing draft MVP integration tests (temporary project data only)."""
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
if not all(importlib.util.find_spec(x) for x in ("openpyxl","docx")):
    raise unittest.SkipTest("Install publishing/requirements.txt in an isolated environment")
sys.path.insert(0,str(ROOT/"publishing"))
import model
import publish
from openpyxl import load_workbook


class PublishingTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name)
        self.records=self.base/"records"
        self.mapping=self.base/"mapping.json"
        self.style=self.base/"profile.json"
        self.out=self.base/"out"
        example=ROOT/"docs/architecture/examples/publishing"
        shutil.copyfile(example/"compositions.json",self.mapping)
        shutil.copyfile(example/"style-profile.json",self.style)
        self.domain("project-management")

    def domain(self, name):
        if self.records.exists(): shutil.rmtree(self.records)
        shutil.copytree(ROOT/"docs/modules"/name/"examples",self.records)

    def args(self, recipe="pm-project-plan", root="PLN-001"):
        return self.records,self.mapping,self.style,self.out,recipe,root

    def edit(self,id,fn,bump=True):
        path=self.records/(id+".md")
        s=path.read_text(encoding="utf-8")
        start=s.index("\x60\x60\x60json\n")+8
        end=s.index("\n\x60\x60\x60",start)
        e=json.loads(s[start:end]); fn(e)
        if bump: e["revision"]+=1
        path.write_text(s[:start]+json.dumps(e,ensure_ascii=False,indent=2)+s[end:],encoding="utf-8")

    def test_five_recipes_and_independence(self):
        for recipe in ("pm-project-plan","pm-roadmap","pm-task-register"):
            m=publish.publish(*self.args(recipe))
            self.assertEqual(m["overallStatus"],"data-verified-draft")
            self.assertEqual(set(m["outputs"]),set(model.FORMATS))
            self.assertEqual(publish.status(*self.args(recipe))["status"],"data-verified-draft")
        self.domain("requirement-engineering")
        for recipe in ("re-specification","re-requirement-register"):
            args=self.args(recipe,"SRS-001")
            m=publish.publish(*args)
            self.assertEqual(m["overallStatus"],"incomplete-diagram")
            self.assertEqual(len(m["outputs"]),3)
            self.assertEqual(publish.status(*args)["status"],"incomplete-diagram")

    def test_source_revision_and_old_generation_preserved(self):
        a=self.args(); old=publish.publish(*a)
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=12))
        self.assertEqual(publish.status(*a)["status"],"stale")
        new=publish.publish(*a)
        self.assertNotEqual(old["sourceDigest"],new["sourceDigest"])
        self.assertTrue((self.out/a[-2]/a[-1]/old["generationFolder"]/"generation.json").is_file())
        self.assertEqual(publish.status(*a)["status"],"data-verified-draft")

    def test_profile_change_and_tamper(self):
        a=self.args(); old=publish.publish(*a)
        p=json.loads(self.style.read_text(encoding="utf-8"))
        p["branding"]["header"]="Changed header"
        self.style.write_text(json.dumps(p),encoding="utf-8")
        self.assertEqual(publish.status(*a)["status"],"stale")
        new=publish.publish(*a)
        self.assertEqual(old["sourceDigest"],new["sourceDigest"])
        self.assertNotEqual(old["profileHash"],new["profileHash"])
        file=self.out/a[-2]/a[-1]/new["generationFolder"]/new["outputs"]["html"]["path"]
        file.write_text("manual edit",encoding="utf-8")
        self.assertEqual(publish.status(*a)["status"],"stale-or-conflict")
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.assertEqual(file.read_text(encoding="utf-8"),"manual edit")

    def test_failed_render_keeps_prior_pointer(self):
        a=self.args(); old=publish.publish(*a)
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=7))
        with patch.dict(publish.RENDER,{"docx":lambda *x:(_ for _ in ()).throw(OSError("injected"))}):
            with self.assertRaises(OSError): publish.publish(*a)
        self.assertEqual(publish.previous(self.out/a[-2]/a[-1])["generationId"],old["generationId"])
        self.assertEqual(publish.status(*a)["status"],"stale")

    def test_unsafe_source_and_formula_text(self):
        a=self.args()
        self.edit("TSK-001",lambda e:e["metadata"].update(owner="=1+1"))
        self.edit("TSK-001",lambda e:e["metadata"].update(blocker="<script>alert(1)</script>"))
        m=publish.publish(*a)
        directory=self.out/a[-2]/a[-1]/m["generationFolder"]
        html=(directory/m["outputs"]["html"]["path"]).read_text(encoding="utf-8")
        self.assertNotIn("<script>alert(1)</script>",html)
        self.assertIn("&lt;script&gt;",html)
        wb=load_workbook(directory/m["outputs"]["xlsx"]["path"])
        try:
            self.assertFalse(any(c.data_type=="f" for ws in wb for row in ws for c in row))
        finally: wb.close()

    def test_invalid_id_duplicate_missing_reference(self):
        a=self.args()
        self.edit("TSK-001",lambda e:e.update(references=["BR-001"]))
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.domain("project-management")
        sub=self.records/"copy"; sub.mkdir()
        shutil.copyfile(self.records/"TSK-001.md",sub/"TSK-001.md")
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.domain("project-management")
        self.edit("PLN-001",lambda e:e["metadata"].update(taskIds=["TSK-999"]))
        with self.assertRaises(model.PublishError): publish.publish(*a)

    def test_invalid_revision_and_approved_label(self):
        a=self.args(); publish.publish(*a)
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=8),bump=False)
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.domain("project-management")
        self.edit("PLN-001",lambda e:e["metadata"].update(status="approved"))
        with self.assertRaises(model.PublishError): publish.publish(*a)

    def test_dependency_cycle_and_unknown_profile(self):
        a=self.args()
        self.edit("TSK-001",lambda e:e["metadata"].update(dependsOn=["TSK-001"]))
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.domain("project-management")
        p=json.loads(self.style.read_text(encoding="utf-8")); p["customScript"]="alert(1)"
        self.style.write_text(json.dumps(p),encoding="utf-8")
        with self.assertRaises(model.PublishError): publish.publish(*a)

    def test_input_change_during_render(self):
        a=self.args(); original=publish.RENDER["docx"]
        def change(*args):
            original(*args)
            self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=9))
        with patch.dict(publish.RENDER,{"docx":change}):
            with self.assertRaises(model.PublishError): publish.publish(*a)
        self.assertEqual(publish.status(*a)["status"],"not-generated")

    def test_batch_refreshes_affected_outputs(self):
        a=self.args()
        result=publish.batch(*a[:4],a[-1],"publish-all")
        self.assertEqual(result["status"],"data-verified-draft")
        self.assertEqual(len(result["recipes"]),3)
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=9))
        stale=publish.batch(*a[:4],a[-1],"status-all")
        self.assertEqual(stale["status"],"incomplete-batch")
        self.assertTrue(all(v["status"]=="stale" for v in stale["recipes"].values()))
        fresh=publish.batch(*a[:4],a[-1],"publish-all")
        self.assertEqual(fresh["status"],"data-verified-draft")

    def test_readable_generation_and_legacy_pointer(self):
        a=self.args(); first=publish.publish(*a)
        dest=self.out/a[-2]/a[-1]
        self.assertRegex(first["generationFolder"],r"^GEN-001_\d{4}-\d{2}-\d{2}_\d{6}Z$")
        self.assertEqual(publish.status(*a)["generationFolder"],first["generationFolder"])
        # Recreate a v0.1.0 legacy UUID folder/pointer using the same actual document bytes.
        old=dest/first["generationFolder"]
        legacy=dest/first["generationId"]
        old.rename(legacy)
        first.pop("generationFolder")
        publish.write_json(legacy/"generation.json",first)
        publish.write_json(dest/"current.json",{"generationId":first["generationId"],
                           "manifestHash":model.sha(model.read(legacy/"generation.json"))})
        self.assertEqual(publish.status(*a)["status"],"data-verified-draft")
        second=publish.publish(*a)
        third=publish.publish(*a)
        self.assertTrue(second["generationFolder"].startswith("GEN-001_"))
        self.assertTrue(third["generationFolder"].startswith("GEN-002_"))
        self.assertTrue(legacy.is_dir())
        self.assertTrue((dest/second["generationFolder"]).is_dir())
        self.assertEqual(publish.status(*a)["generationFolder"],third["generationFolder"])
        pointer=model.json_file(dest/"current.json")
        pointer["generationFolder"]="../outside"
        publish.write_json(dest/"current.json",pointer)
        self.assertEqual(publish.status(*a)["status"],"stale-or-conflict")
        with self.assertRaises(model.PublishError): publish.publish(*a)

    def test_readonly_validate_and_invalid_output(self):
        a=self.args()
        ir,p=publish.inputs(*a[:3],*a[-2:])
        self.assertFalse(self.out.exists())
        self.assertTrue(ir["sourceSelection"])
        with self.assertRaises(model.PublishError):
            publish.publish(*a[:3],self.records/"exports",*a[-2:])


if __name__=="__main__":
    unittest.main()
