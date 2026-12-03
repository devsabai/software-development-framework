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
if not all(importlib.util.find_spec(x) for x in ("openpyxl","docx","markdown_it","PIL")):
    raise unittest.SkipTest("Install publishing/requirements.txt in an isolated environment")
sys.path.insert(0,str(ROOT/"publishing"))
import model
import publish
import narrative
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
        example=ROOT/"project-context/architecture/examples/publishing"
        shutil.copyfile(example/"compositions.json",self.mapping)
        shutil.copyfile(example/"style-profile.json",self.style)
        self.domain("project-management")

    def domain(self, name):
        if self.records.exists(): shutil.rmtree(self.records)
        shutil.copytree(ROOT/"project-context/modules"/name/"examples",self.records)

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
            self.assertIn(m["overallStatus"],("data-verified-draft","incomplete-diagram"))
            self.assertEqual(len(m["outputs"]),3 if m["overallStatus"]=="data-verified-draft" else 0)
            self.assertEqual(publish.status(*args)["status"],m["overallStatus"] if m["outputs"] else "not-generated")
            self.assertEqual(len(m["diagrams"]),1)

    def test_style_layers_and_portal_consistency(self):
        from theme import css
        from docx import Document
        from office_style import verify_doc_style, verify_sheet_style
        default=model.DEFAULT_STYLE
        original=default.read_bytes()
        override=self.base/"override.json"
        patch_data={"profileId":"client-style","profileVersion":"1.0.0",
                    "branding":{"organization":"Client A"},
                    "typography":{"fontFamily":"Arial","bodySizePt":10,"headingSizesPt":[24,18,15]},
                    "colors":{"heading":"#28513B","tableHeader":"#28513B","link":"#235F42","background":"#EDF5EF","alternateRow":"#E2F0E5"},
                    "page":{"orientation":"landscape","marginsMm":{"left":15}}}
        override.write_text(json.dumps(patch_data),encoding="utf-8")
        p=model.profile((None,override))
        self.assertEqual(p["page"]["marginsMm"]["top"],model.profile()["page"]["marginsMm"]["top"])
        self.assertEqual(p["branding"]["organization"],"Client A")
        self.assertEqual([l["role"] for l in p["profileLayers"]],["default","project-override"])
        a=self.args(); a=(*a[:2],(None,override),*a[3:])
        m=publish.publish(*a)
        self.assertEqual(m["portal"]["status"],"portal-refreshed")
        self.assertEqual(m["profileLayers"],p["profileLayers"])
        directory=publish.location(self.out,a[-2],a[-1])/m["generationFolder"]
        index=(self.out/"index.html").read_text(encoding="utf-8")
        document=(directory/m["outputs"]["html"]["path"]).read_text(encoding="utf-8")
        self.assertIn(css(p),index); self.assertIn(css(p),document)
        self.assertIn("Client A",index); self.assertIn("Client A",document)
        wb=load_workbook(directory/m["outputs"]["xlsx"]["path"])
        try: verify_sheet_style(wb,p)
        finally: wb.close()
        verify_doc_style(Document(directory/m["outputs"]["docx"]["path"]),p)
        self.assertEqual(default.read_bytes(),original)
        patch_data["colors"]["heading"]="#633366"
        override.write_text(json.dumps(patch_data),encoding="utf-8")
        self.assertEqual(publish.status(*a)["status"],"stale")
        publish.update_portal(self.out,style=(None,override))
        self.assertIn("style differs from portal",(self.out/"index.html").read_text(encoding="utf-8"))
        patch_data["colors"]["arbitraryCss"]="body{}"
        override.write_text(json.dumps(patch_data),encoding="utf-8")
        with self.assertRaises(model.PublishError): model.profile((None,override))
        self.assertEqual(default.read_bytes(),original)

    def test_document_portal_links_and_refresh(self):
        from html.parser import HTMLParser
        from docx import Document
        from docx.opc.constants import RELATIONSHIP_TYPE as RT
        from portal import BACK_LINK, BACK_LABEL

        class Links(HTMLParser):
            def __init__(self):
                super().__init__(); self.links=[]
            def handle_starttag(self,tag,attrs):
                if tag=="a": self.links.append(dict(attrs)["href"])

        a=self.args(); first=publish.publish(*a)
        self.assertEqual(first["portal"]["status"],"portal-refreshed")
        index=self.out/"index.html"
        reader=Links(); reader.feed(index.read_text(encoding="utf-8"))
        self.assertEqual(len(reader.links),4)
        self.assertIn("version.html",reader.links)
        for link in reader.links: self.assertTrue((self.out/link).is_file())
        folder=publish.location(self.out,a[-2],a[-1])/first["generationFolder"]
        self.assertEqual((folder/BACK_LINK).resolve(),index.resolve())
        html=Links(); html.feed((folder/first["outputs"]["html"]["path"]).read_text(encoding="utf-8"))
        self.assertEqual(html.links.count(BACK_LINK),2)
        wb=load_workbook(folder/first["outputs"]["xlsx"]["path"])
        try:
            link=[r[1] for r in wb["Publication"].iter_rows() if r[0].value=="Document portal"][0]
            self.assertEqual(link.value,BACK_LABEL); self.assertEqual(link.hyperlink.target,BACK_LINK)
        finally: wb.close()
        doc=Document(folder/first["outputs"]["docx"]["path"])
        self.assertIn(BACK_LINK,[r.target_ref for r in doc.part.rels.values() if r.reltype==RT.HYPERLINK])
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=6))
        check=publish.status(*a)
        self.assertEqual(check["status"],"stale")
        publish.update_portal(self.out,{(a[-2],a[-1]):check})
        self.assertIn("stale (source checked at refresh)",index.read_text(encoding="utf-8"))
        second=publish.publish(*a)
        self.assertTrue(folder.is_dir())
        reader=Links(); reader.feed(index.read_text(encoding="utf-8"))
        reader.links.remove("version.html")
        self.assertTrue(all(second["generationFolder"] in link for link in reader.links))
        self.assertTrue(all((self.out/link).is_file() for link in reader.links))
        target=self.out/reader.links[0]; target.write_text("modified",encoding="utf-8")
        result=publish.update_portal(self.out)
        self.assertEqual(result["blocked"],1); self.assertEqual(result["links"],0)

    def test_version_history_retains_versions_and_rejects_tamper(self):
        from history import collect
        from html.parser import HTMLParser
        a=self.args()
        first=publish.publish(*a)
        dest=publish.location(self.out,a[-2],a[-1])
        older=dest/first["generationFolder"]
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=6))
        second=publish.publish(*a)
        pointer=(dest/"current.json").read_bytes()
        # Simulate a retained previous publisher version in temporary fixture only.
        legacy=self.base/"legacy"
        past=legacy/a[-2]/a[-1]/older.name
        past.parent.mkdir(parents=True)
        shutil.copytree(older,past)
        mf=past/"generation.json"
        manifest=json.loads(mf.read_text(encoding="utf-8"))
        manifest["generatorVersion"]="0.1.0"
        mf.write_text(json.dumps(manifest),encoding="utf-8")
        original={p.name:p.read_bytes() for p in past.iterdir()}
        result=publish.update_portal(self.out,style=self.style,legacy_history=legacy)
        self.assertEqual(result["history"]["versions"],[model.VERSION,"0.1.0"])
        self.assertEqual(result["history"]["generations"],3)
        self.assertEqual(result["history"]["blocked"],0)
        catalog=(self.out/"version.html").read_text(encoding="utf-8")
        self.assertIn("versions/v0.1.0/index.html",catalog)
        self.assertIn("versions/v"+model.VERSION+"/index.html",catalog)
        for v,count in [("0.1.0",3),(model.VERSION,6)]:
            page=self.out/"versions"/("v"+v)/"index.html"
            class Links(HTMLParser):
                def __init__(self): super().__init__(); self.links=[]
                def handle_starttag(self,tag,attrs):
                    if tag=="a": self.links.append(dict(attrs)["href"])
            parser=Links(); parser.feed(page.read_text(encoding="utf-8"))
            self.assertEqual(len(parser.links),count+2)
            self.assertTrue(all((page.parent/l).is_file() for l in parser.links))
        self.assertEqual((dest/"current.json").read_bytes(),pointer)
        self.assertEqual({p.name:p.read_bytes() for p in past.iterdir()},original)
        (past/manifest["outputs"]["html"]["path"]).write_text("edited",encoding="utf-8")
        groups,blocked=collect(self.out,legacy)
        self.assertEqual(blocked,1)
        self.assertNotIn("0.1.0",groups)
        self.assertEqual(len(groups[model.VERSION]),2)
        index=self.out/"version.html"
        index.write_text("human catalogue",encoding="utf-8")
        self.assertEqual(publish.update_portal(self.out,style=self.style,legacy_history=legacy)["status"],"portal-blocked")
        self.assertEqual(index.read_text(encoding="utf-8"),"human catalogue")

    def test_clean_document_root_and_source_isolation(self):
        out=self.base/"documents"
        records=out/"markdown"/"project-management"/"records"
        shutil.copytree(self.records,records)
        before={p.relative_to(records):p.read_bytes() for p in records.rglob("*.md")}
        a=(records,self.mapping,self.style,out,"pm-project-plan","PLN-001")
        self.assertFalse((out/"generated").exists())
        first=publish.publish(*a)
        self.assertEqual(first["overallStatus"],"data-verified-draft")
        self.assertTrue(first["generationFolder"].startswith("GEN-001_"))
        self.assertEqual(first["portal"]["history"]["versions"],[model.VERSION])
        self.assertEqual(first["portal"]["history"]["generations"],1)
        self.assertTrue((out/"index.html").is_file())
        self.assertTrue((out/"version.html").is_file())
        self.assertTrue((out/"versions"/("v"+model.VERSION)/"index.html").is_file())
        self.assertFalse((out/"generated"/"index.html").exists())
        self.assertFalse((out/"generated"/"version.html").exists())
        self.assertEqual({p.relative_to(records):p.read_bytes() for p in records.rglob("*.md")},before)
        second=publish.publish(*a)
        self.assertTrue(second["generationFolder"].startswith("GEN-002_"))
        self.assertEqual(second["portal"]["history"]["generations"],2)
        self.assertEqual({p.relative_to(records):p.read_bytes() for p in records.rglob("*.md")},before)
        with self.assertRaises(model.PublishError):
            publish.publish(out/"generated",*a[1:])
        old=self.base/"old-docs"
        (old/"generated").mkdir(parents=True)
        sentinel=old/"generated"/"index.html"
        sentinel.write_text("legacy portal",encoding="utf-8")
        with self.assertRaises(model.PublishError): publish.publish(*a[:3],old,*a[-2:])
        self.assertEqual(sentinel.read_text(encoding="utf-8"),"legacy portal")
        self.assertFalse((old/"index.html").exists())

    def test_module_layout_and_legacy_flat_root_preserved(self):
        a=self.args()
        expected=self.out/"generated"/"project-management"/"project-plan"/"PLN-001"
        self.assertEqual(publish.location(self.out,a[-2],a[-1]),expected)
        self.assertEqual(publish.location(self.out,"re-specification","SRS-001"),
                         self.out/"generated"/"requirement-engineering"/"specification"/"SRS-001")
        with self.assertRaises(model.PublishError):
            publish.location(self.out,"pm-project-plan","SRS-001")
        legacy=self.out/"pm-project-plan"/"PLN-001"
        legacy.mkdir(parents=True)
        sentinel=legacy/"current.json"
        sentinel.write_text("legacy pointer",encoding="utf-8")
        index=self.out/"index.html"; index.write_text("legacy index",encoding="utf-8")
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.assertEqual(publish.status(*a)["status"],"stale-or-conflict")
        self.assertEqual(publish.update_portal(self.out)["status"],"portal-blocked")
        self.assertEqual(sentinel.read_text(encoding="utf-8"),"legacy pointer")
        self.assertEqual(index.read_text(encoding="utf-8"),"legacy index")
        self.assertFalse(expected.exists())
        newroot=self.base/"documents"
        m=publish.publish(*a[:3],newroot,*a[-2:])
        self.assertTrue((newroot/"generated"/"project-management"/"project-plan"/"PLN-001"/m["generationFolder"]).is_dir())
        self.assertEqual(m["portal"]["links"],3)

    def test_portal_preserves_unowned_or_edited_index(self):
        self.out.mkdir()
        index=self.out/"index.html"; index.write_text("Human index",encoding="utf-8")
        a=self.args(); m=publish.publish(*a)
        self.assertEqual(m["portal"]["status"],"portal-blocked")
        self.assertEqual(index.read_text(encoding="utf-8"),"Human index")
        self.assertEqual(publish.status(*a)["status"],"data-verified-draft")
        index.unlink()
        self.assertEqual(publish.update_portal(self.out)["status"],"portal-refreshed")
        with index.open("a",encoding="utf-8") as f: f.write("Manual change")
        self.assertEqual(publish.update_portal(self.out)["status"],"portal-blocked")
        self.assertTrue(index.read_text(encoding="utf-8").endswith("Manual change"))

    def test_document_specific_main_sections(self):
        from docx import Document
        expected=[
            ("project-management","pm-project-plan","PLN-001","Plan Overview","Quality and Version Control","Tasks"),
            ("project-management","pm-roadmap","PLN-001","Schedule","Summary","Plan Overview"),
            ("project-management","pm-task-register","PLN-001","Tasks","Summary","Schedule"),
            ("requirement-engineering","re-specification","SRS-001","Product Context","Functional Requirements","Requirements"),
            ("requirement-engineering","re-requirement-register","SRS-001","Requirements","Summary","Product Context")]
        for domain,recipe,root,first,required,excluded in expected:
            with self.subTest(recipe=recipe):
                self.domain(domain)
                a=self.args(recipe,root); ir,p=publish.inputs(*a[:3],*a[-2:])
                names=[t["name"] for t in ir["tables"]]
                self.assertEqual(names[0],first)
                self.assertIn(required,names); self.assertNotIn(excluded,names)
                self.assertEqual(names[-1],"Details")
                m=publish.publish(*a)
                folder=publish.location(self.out,recipe,root)/m["generationFolder"]
                wb=load_workbook(folder/m["outputs"]["xlsx"]["path"])
                try:
                    self.assertEqual(wb.sheetnames[0],first)
                    self.assertIn(required,wb.sheetnames); self.assertNotIn(excluded,wb.sheetnames)
                finally: wb.close()
                d=Document(folder/m["outputs"]["docx"]["path"])
                self.assertTrue(d.paragraphs[0].text.startswith(ir["title"]))
                html=(folder/m["outputs"]["html"]["path"]).read_text(encoding="utf-8")
                self.assertIn('<h2>'+first+'</h2>',html)
                self.assertIn("Source audit appendix",html)
                self.assertEqual('data-filterable' in html,recipe in ("pm-task-register","re-requirement-register"))
                if recipe=="pm-roadmap":
                    self.assertIn('data-timeline="schedule"',html)
                    self.assertIn('data-start="2026-12-15" data-end="2026-12-15"',html)
                    self.assertNotIn('aria-label="Narrative"',html)
                self.assertEqual(publish.status(*a)["status"],m["overallStatus"])

    def test_register_controls_in_real_browser(self):
        import subprocess
        browser=narrative.browser_path()
        node=shutil.which("node")
        if not browser or not node or not (narrative.RUNTIME/"node_modules/puppeteer-core").is_dir():
            self.skipTest("Local browser runtime unavailable")
        for domain,root,recipe,original,new,member in [
            ("project-management","PLN-001","pm-task-register","TSK-001","TSK-002","taskIds"),
            ("requirement-engineering","SRS-001","re-requirement-register","REQ-001","REQ-002","requirementIds")]:
            self.domain(domain)
            src=self.records/(original+".md")
            clone=self.records/(new+".md")
            clone.write_text(src.read_text(encoding="utf-8").replace('"id": "'+original+'"','"id": "'+new+'"'),encoding="utf-8")
            self.edit(new,lambda e:e["metadata"].update(status="blocked" if domain=="project-management" else "in-review"))
            self.edit(root,lambda e:e["metadata"].update({member:[new,original]}))
            a=self.args(recipe,root); m=publish.publish(*a)
            html=publish.location(self.out,recipe,root)/m["generationFolder"]/m["outputs"]["html"]["path"]
            result=subprocess.run([node,str(narrative.RUNTIME/"check-register.mjs"),browser,str(html)],
                                  capture_output=True,text=True,timeout=60)
            self.assertEqual(result.returncode,0,result.stderr)

    def test_mermaid_actual_images_and_readback(self):
        if not narrative.browser_path() or not shutil.which("node") or not (narrative.RUNTIME/"node_modules/mermaid/dist/mermaid.min.js").is_file():
            self.skipTest("Local Mermaid runtime/browser unavailable")
        self.domain("requirement-engineering")
        a=self.args("re-specification","SRS-001")
        m=publish.publish(*a)
        self.assertEqual(m["overallStatus"],"data-verified-draft")
        self.assertEqual(m["diagrams"][0]["status"],"rendered")
        self.assertRegex(m["diagrams"][0]["imageHash"],r"^[0-9a-f]{64}$")
        self.assertTrue(m["browserVersion"])
        self.assertEqual(publish.status(*a)["status"],"data-verified-draft")
        # Status verifies actual image bytes in all formats without re-rendering.
        with patch.object(publish,"make",side_effect=AssertionError("status must not render")):
            self.assertEqual(publish.status(*a)["status"],"data-verified-draft")
        pointer=publish.location(self.out,a[-2],a[-1])/"current.json"
        before=pointer.read_bytes()
        with patch.object(narrative,"browser_path",return_value=None):
            batch=publish.batch(*a[:4],a[-1],"publish-all")
        self.assertEqual(batch["status"],"incomplete-batch")
        self.assertEqual(batch["recipes"][a[-2]]["status"],"incomplete-diagram")
        self.assertEqual(pointer.read_bytes(),before)
        self.assertEqual(publish.status(*a)["status"],"data-verified-draft")

    def test_mermaid_missing_runtime_and_unsafe_source(self):
        self.domain("requirement-engineering")
        a=self.args("re-specification","SRS-001")
        with patch.object(narrative,"browser_path",return_value=None):
            m=publish.publish(*a)
        self.assertEqual(m["overallStatus"],"incomplete-diagram")
        self.assertEqual(m["diagrams"][0]["status"],"pending")
        self.assertEqual(publish.status(*a)["status"],"not-generated")
        self.assertFalse((publish.location(self.out,a[-2],a[-1])/"current.json").exists())
        self.assertEqual(m["mode"],"not-promoted")
        self.assertEqual(m["outputs"],{})
        p=self.records/"REQ-001.md"
        self.edit("REQ-001",lambda e:None)
        p.write_text(p.read_text(encoding="utf-8").replace("flowchart TD","flowchart TD\n  click A href \"https://example.invalid\""),encoding="utf-8")
        with patch.object(narrative.subprocess,"run",side_effect=AssertionError("unsafe syntax must never render")):
            m=publish.publish(*a)
        self.assertEqual(m["overallStatus"],"incomplete-diagram")
        self.assertIn("Unsupported or unsafe",m["diagrams"][0]["reason"])

    def test_rich_markdown_thai_and_tables(self):
        a=self.args()
        p=self.records/"PLN-001.md"
        self.edit("PLN-001",lambda e:None)
        p.write_text(p.read_text(encoding="utf-8")+"\n## การทดสอบ\n\n**สำคัญ** และ *ตัวอย่าง*\n\n- First\n- Second\n\n1. One\n2. Two\n\n| Key | Value |\n| --- | --- |\n| Example | ทดสอบ |\n\n[Reference](https://example.invalid)\n\n<script>alert(1)</script>\n",encoding="utf-8")
        m=publish.publish(*a)
        self.assertEqual(m["overallStatus"],"data-verified-draft")
        directory=publish.location(self.out,a[-2],a[-1])/m["generationFolder"]
        html=(directory/m["outputs"]["html"]["path"]).read_text(encoding="utf-8")
        self.assertIn("<strong>สำคัญ</strong>",html)
        self.assertIn("<em>ตัวอย่าง</em>",html)
        self.assertNotIn("<script>alert(1)</script>",html)
        self.assertNotIn('href="https://example.invalid"',html)
        self.assertEqual(publish.status(*a)["status"],"data-verified-draft")

    def test_source_revision_and_old_generation_preserved(self):
        a=self.args(); old=publish.publish(*a)
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=12))
        self.assertEqual(publish.status(*a)["status"],"stale")
        new=publish.publish(*a)
        self.assertNotEqual(old["sourceDigest"],new["sourceDigest"])
        self.assertTrue((publish.location(self.out,a[-2],a[-1])/old["generationFolder"]/"generation.json").is_file())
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
        file=publish.location(self.out,a[-2],a[-1])/new["generationFolder"]/new["outputs"]["html"]["path"]
        file.write_text("manual edit",encoding="utf-8")
        self.assertEqual(publish.status(*a)["status"],"stale-or-conflict")
        with self.assertRaises(model.PublishError): publish.publish(*a)
        self.assertEqual(file.read_text(encoding="utf-8"),"manual edit")

    def test_failed_render_keeps_prior_pointer(self):
        a=self.args(); old=publish.publish(*a)
        self.edit("TSK-001",lambda e:e["metadata"].update(estimateHours=7))
        with patch.dict(publish.RENDER,{"docx":lambda *x:(_ for _ in ()).throw(OSError("injected"))}):
            with self.assertRaises(OSError): publish.publish(*a)
        self.assertEqual(publish.previous(publish.location(self.out,a[-2],a[-1]))["generationId"],old["generationId"])
        self.assertEqual(publish.status(*a)["status"],"stale")

    def test_unsafe_source_and_formula_text(self):
        a=self.args()
        self.edit("TSK-001",lambda e:e["metadata"].update(owner="=1+1"))
        self.edit("TSK-001",lambda e:e["metadata"].update(blocker="<script>alert(1)</script>"))
        m=publish.publish(*a)
        directory=publish.location(self.out,a[-2],a[-1])/m["generationFolder"]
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
        dest=publish.location(self.out,a[-2],a[-1])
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
