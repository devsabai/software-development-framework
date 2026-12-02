"""Synthetic local packages only; no PM/RE domain specifications."""
import importlib.util
import json
from pathlib import Path
from legacy_source_fixture import stage_legacy
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("pilot", ROOT / "manager/pilot.py")
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.project = self.base / "project"
        self.project.mkdir()
        (self.project / "existing.txt").write_text("keep me", encoding="utf-8")
        self.core = self.base / "core-package"
        stage_legacy(self.core, "core")

    def module(self, cid, version="0.1.0", direct=(), core=">=0.2.0 <0.3.0"):
        path = self.base / (cid + "-" + version)
        path.mkdir()
        doc = "README.md"
        manifest = {
            "contractVersion": "0.1.0", "id": cid, "version": version,
            "name": cid, "description": "Synthetic test fixture",
            "classification": "test", "capabilities": ["example"],
            "documents": {"readme": doc, "entryPoint": doc, "changelog": doc,
                          "rules": [doc], "validation": doc},
            "compatibility": {"core": core}, "payload": ["module.json", doc],
            "artifacts": [], "update": {"directFrom": list(direct), "migrations": []},
        }
        (path / doc).write_text("synthetic " + version, encoding="utf-8")
        (path / "module.json").write_text(json.dumps(manifest), encoding="utf-8")
        return path

    def install(self, source):
        plan = pilot.make_plan(self.project, source)[0]
        return pilot.apply(self.project, source, plan["planDigest"])

    def test_core_and_independent_module(self):
        self.install(self.core)
        self.install(self.module("example-a"))
        components, _ = pilot.state(self.project)
        self.assertEqual(set(components), {"core", "example-a"})
        self.assertEqual((self.project / "existing.txt").read_text(), "keep me")

    def test_other_module_only(self):
        self.install(self.core)
        self.install(self.module("example-b"))
        self.assertEqual(set(pilot.state(self.project)[0]), {"core", "example-b"})

    def test_targeted_update_preserves_data(self):
        self.install(self.core)
        self.install(self.module("example-a"))
        self.install(self.module("example-b"))
        before = pilot.state(self.project)[0]
        records = self.project / "records"
        records.mkdir()
        (records / "example.md").write_text("Project-owned REFERENCE EXM-999")
        self.install(self.module("example-b", "0.2.0", ["0.1.0"]))
        after = pilot.state(self.project)[0]
        self.assertEqual(before["core"], after["core"])
        self.assertEqual(before["example-a"], after["example-a"])
        self.assertEqual(after["example-b"]["version"], "0.2.0")
        self.assertEqual((records / "example.md").read_text(), "Project-owned REFERENCE EXM-999")

    def test_noop(self):
        self.install(self.core)
        before = pilot.state(self.project)[1]
        self.assertEqual(self.install(self.core)["result"], "no-op")
        self.assertEqual(pilot.state(self.project)[1], before)

    def test_core_required_and_compatibility(self):
        source = self.module("example-a", core="2.0.0")
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, source)
        self.assertFalse((self.project / ".framework").exists())
        self.install(self.core)
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, source)

    def test_reject_dependency_and_traversal(self):
        source = self.module("example-a")
        f = source / "module.json"
        m = json.loads(f.read_text())
        m["dependencies"] = ["example-b"]
        f.write_text(json.dumps(m))
        with self.assertRaises(pilot.PilotError):
            pilot.package(source)
        del m["dependencies"]
        m["payload"].append("../outside")
        f.write_text(json.dumps(m))
        with self.assertRaises(pilot.PilotError):
            pilot.package(source)

    def test_unowned_root_and_drift(self):
        fw = self.project / ".framework"
        fw.mkdir()
        (fw / "unknown").write_text("preserve")
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, self.core)
        self.assertEqual((fw / "unknown").read_text(), "preserve")
        (fw / "unknown").unlink()
        fw.rmdir()
        self.install(self.core)
        (fw / "core/README.md").write_text("local modification")
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, self.module("example-a"))
        self.assertEqual((fw / "core/README.md").read_text(), "local modification")

    def test_changed_plan_and_bad_approval(self):
        plan = pilot.make_plan(self.project, self.core)[0]
        with self.assertRaises(pilot.PilotError):
            pilot.apply(self.project, self.core, "bad")
        (self.core / "README.md").write_text("changed source")
        with self.assertRaises(pilot.PilotError):
            pilot.apply(self.project, self.core, plan["planDigest"])
        self.assertFalse((self.project / ".framework").exists())

    def test_same_version_changed_payload(self):
        self.install(self.core)
        (self.core / "README.md").write_text("changed source")
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, self.core)

    def test_unsupported_and_ambiguous_update(self):
        self.install(self.core)
        self.install(self.module("example-a"))
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, self.module("example-a", "0.2.0"))
        with self.assertRaises(pilot.PilotError):
            pilot.make_plan(self.project, self.module("example-a", "0.3.0",
                                                     ["0.1.0", ">=0.1.0 <0.2.0"]))

    def test_ordinary_failure_rollback(self):
        self.install(self.core)
        self.install(self.module("example-a"))
        before, digest = pilot.state(self.project)
        target = self.module("example-a", "0.2.0", ["0.1.0"])
        plan = pilot.make_plan(self.project, target)[0]
        original = pilot.os.replace
        failed = False

        def injected(src, dst):
            nonlocal failed
            if not failed and Path(dst).name == pilot.LOCK:
                failed = True
                raise OSError("synthetic lock-write failure")
            return original(src, dst)

        with patch.object(pilot.os, "replace", side_effect=injected):
            with self.assertRaises(pilot.PilotError):
                pilot.apply(self.project, target, plan["planDigest"])
        after, new_digest = pilot.state(self.project)
        self.assertEqual(before, after)
        self.assertEqual(digest, new_digest)
        self.assertTrue(failed)

    def test_stale_marker_blocks(self):
        self.install(self.core)
        marker = self.project / ".framework" / pilot.MARKER
        marker.write_text("interrupted")
        with self.assertRaises(pilot.PilotError):
            pilot.state(self.project)
        self.assertTrue(marker.exists())


if __name__ == "__main__":
    unittest.main()
