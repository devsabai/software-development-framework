"""DEC-072 deferred Python adapter, explicit Node backend and link policy.

All writes occur in disposable roots; actual inventory check is separate.
"""
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "candidates/dre"), str(ROOT / "manager")]
import node_inventory as ni
import pilot
import renderer_service as service
del sys.path[:2]


class LinkPolicyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="aisdf-node-link-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.runtime = self.root / ni.RUNTIME
        self.bin = self.runtime / ".bin"
        self.bin.mkdir(parents=True)
        self.target = self.runtime / "package" / "cli.js"
        self.target.parent.mkdir()
        self.target.write_bytes(b"fixture executable")
        self.link = self.bin / "cli"
        (self.root / ".gitignore").write_text("/" + ni.RUNTIME + "/\n", encoding="utf-8")
        self.git("init", "-q", "--template=")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args],
                              check=True, capture_output=True).stdout

    def symlink(self, target="../package/cli.js", link=None):
        if os.name == "nt":
            self.skipTest("POSIX npm link policy")
        (link or self.link).symlink_to(target)

    def test_exact_npm_link_inventory_and_backup(self):
        self.symlink()
        before = ni.inventory(self.root)
        self.assertEqual(before[ni.BIN + "cli"], {"type": "nodejs-symlink", "target": "../package/cli.js"})
        with tempfile.TemporaryDirectory() as t:
            backup = Path(t) / "backup"
            shutil.copytree(self.root, backup, symlinks=True)
            self.assertEqual(ni.inventory(backup), before)
        self.target.write_bytes(b"changed")
        self.assertNotEqual(ni.inventory(self.root), before)

    def test_strict_default_and_outside_runtime(self):
        self.symlink()
        with self.assertRaises(pilot.PilotError):
            ni.tree(self.root)
        p = self.root / ".framework"
        p.mkdir()
        self.symlink(str(self.target), p / "bad")
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)

    def test_escape_absolute_dangling_and_chain_blocked(self):
        for target in (str(self.target), "../../../outside", "../package/missing.js",
                       "../package/../package/cli.js"):
            with self.subTest(target=target):
                self.symlink(target)
                with self.assertRaises(pilot.PilotError):
                    ni.inventory(self.root)
                self.link.unlink()
        self.symlink("../package/cli.js", self.bin / "other")
        self.symlink("../.bin/other")
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)

    def test_directory_symlink_blocked(self):
        self.symlink("../package")
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)

    def test_node_link_must_be_ignored_and_untracked(self):
        self.symlink()
        self.git("add", "-f", str(self.link.relative_to(self.root)))
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)
        self.git("rm", "--cached", "-f", str(self.link.relative_to(self.root)))
        (self.root / ".gitignore").write_text("", encoding="utf-8")
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)

    def test_workspace_config_and_hardlinks_still_strict(self):
        self.symlink()
        cfg = self.root / ".workspace/config"
        cfg.mkdir(parents=True)
        self.symlink(str(self.target), cfg / "bad")
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)
        (cfg / "bad").unlink()
        os.link(self.target, self.runtime / "hardlink.js")
        with self.assertRaises(pilot.PilotError):
            ni.inventory(self.root)


class RendererContractTests(unittest.TestCase):
    def test_python_default_pending_no_fallback(self):
        blocks = lambda _: [{"id": "d1", "kind": "diagram", "source": "flowchart TD\nA --> B"}]
        import hashlib
        with service.selection():
            view = service.render({}, {}, blocks=blocks, allowed=lambda _: True,
                                  sha=lambda b: hashlib.sha256(b).hexdigest(),
                                  node_adapter=lambda *_: self.fail("Node backend unexpectedly invoked"))
            self.assertEqual(view["rendererProvenance"]["renderer"], "python")
            self.assertFalse(view["rendererProvenance"]["automaticFallback"])
            self.assertEqual(view["diagrams"][0]["status"], "pending")
            self.assertEqual(view["images"], {})

    def test_explicit_node_and_scope_reset(self):
        with service.selection("nodejs"):
            view = service.render({}, {}, blocks=None, allowed=None, sha=None,
                                  node_adapter=lambda *_: {"blocks": [], "diagrams": [], "images": {},
                                                            "browserVersion": "fixture"})
            self.assertEqual(view["rendererProvenance"]["renderer"], "nodejs")
        self.assertEqual(service.provenance()["renderer"], "python")
        with self.assertRaises(ValueError):
            service.select("other")

    @unittest.skipUnless(all(importlib.util.find_spec(n) for n in ("PIL","markdown_it","docx","openpyxl")),
                         "Publishing runtime required")
    def test_composed_publishing_default_and_provenance(self):
        # Import by explicit file identity to avoid collision with MFM compose.
        spec = importlib.util.spec_from_file_location("dre_candidate_compose", ROOT / "candidates/dre/compose.py")
        c = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(c)
        with tempfile.TemporaryDirectory(prefix="aisdf-dre-publishing-") as t:
            base = Path(t)
            c.compose(base / "candidate")
            script = """
import sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,sys.argv[1])
import narrative,publish,runtime_check,renderer_service as s
base=Path(sys.argv[2]); root=Path(sys.argv[3])
with patch.object(narrative,"_node_make",side_effect=AssertionError("unexpected Node call")):
    with patch.object(narrative,"blocks",return_value=[{"kind":"diagram","id":"d","source":"flowchart TD\\nA --> B"}]):
        v=narrative.make({}, {})
        assert v["diagrams"][0]["status"]=="pending"
        assert v["rendererProvenance"]["renderer"]=="python"
    with patch.object(runtime_check,"diagram_runtime",side_effect=AssertionError("unexpected Node probe")):
        assert runtime_check.inspect()["diagrams"]["status"]=="deferred"
    import shutil
    records=base/"records"
    shutil.copytree(root/"project-context/modules/project-management/examples",records)
    ex=root/"project-context/architecture/examples/publishing"
    a=(records,ex/"compositions.json",ex/"style-profile.json",base/"documents","pm-task-register","PLN-001")
    m=publish.publish(*a)
    assert m["overallStatus"]=="data-verified-draft",m
    assert m["rendererProvenance"]["renderer"]=="python"
    assert m["inputStamp"]["rendererProvenance"]==m["rendererProvenance"]
    assert publish.status(*a)["status"]=="data-verified-draft"
    with s.selection("nodejs"):
        assert publish.status(*a)["status"]=="stale"
    re_records=base/"re-records"
    shutil.copytree(root/"project-context/modules/requirement-engineering/examples",re_records)
    r=(re_records,ex/"compositions.json",ex/"style-profile.json",base/"re-documents","re-specification","SRS-001")
    pending=publish.publish(*r)
    assert pending["overallStatus"]=="incomplete-diagram",pending
    assert pending["mode"]=="not-promoted" and pending["diagrams"]
    assert all(d["status"]=="pending" for d in pending["diagrams"])
    assert not (publish.location(*r[3:])/"current.json").exists()
"""
            result = subprocess.run([sys.executable, "-I", "-B", "-c", script,
                                     str(base/"candidate/publishing"), str(base), str(ROOT)],
                                    capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
