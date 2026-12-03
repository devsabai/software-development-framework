"""PC-04.02 isolated structural validator tests; no installation or release."""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "project-context/architecture/examples/project-context/project-context"
spec = importlib.util.spec_from_file_location("pc_validator", ROOT / "core/context/validator.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


class StructuralTests(unittest.TestCase):
    def setUp(self):
        self.readme = (FIXTURE / "README.md").read_bytes()
        self.identity = (FIXTURE / "project.md").read_bytes()
        self.index = json.loads((FIXTURE / "context.json").read_bytes())

    def run_check(self, index=None, readme=None, identity=None):
        raw = json.dumps(self.index if index is None else index).encode() + b"\n"
        return v.validate_documents(self.readme if readme is None else readme, raw,
                                    self.identity if identity is None else identity)

    def invalid(self, change):
        index = copy.deepcopy(self.index)
        change(index)
        with self.assertRaises(v.ContextError):
            self.run_check(index=index)

    def test_fixture_passes_shape_not_trust(self):
        r = self.run_check()
        self.assertEqual(r["structural"], "pass")
        self.assertEqual(r["trust"], "not-checked")
        self.assertEqual(r["projectId"], "example-project")
        self.assertEqual(set(r["requiredFiles"]), set(v.REQUIRED))
        self.assertIn("optional targets", r["unchecked"])

    def test_versions_and_unknown_fields(self):
        for key, value in [("schemaVersion", "9.0.0"), ("extra", 1),
                           ("entryPoint", "other.md")]:
            with self.subTest(key=key):
                self.invalid(lambda x: x.update({key: value}))
        self.invalid(lambda x: x["contract"].update(version="1.0.0"))

    def test_identity_entry_required(self):
        for change in [
            lambda x: x["contexts"].pop(0),
            lambda x: x["contexts"][0].update(loading="explicit"),
            lambda x: x["contexts"][0].update(lifecycle="archived"),
            lambda x: x["contexts"].append(copy.deepcopy(x["contexts"][0])),
        ]:
            self.invalid(change)

    def test_duplicate_optional_id(self):
        self.invalid(lambda x: x["contexts"][1].update(id=x["contexts"][2]["id"]))

    def test_duplicate_path(self):
        self.invalid(lambda x: x["contexts"][1].update(path="Project.md"))
        self.invalid(lambda x: x["contexts"].append(
            {**x["contexts"][1], "id": "other", "path": "Architecture/other.md"}))
        self.invalid(lambda x: x["contexts"].append(
            {**x["contexts"][1], "id": "other", "path": "architecture/overview.md/x.md"}))

    def test_unsafe_paths(self):
        for path in ["../x.md", "/x.md", "x//y.md", "C:/x.md", "a\\x.md",
                     "COM1.md", "a/NUL.md", "a /x.md", "a./x.md", ".env/x.md",
                     "x.pem/a.md", "ไทย.md", "a\tb.md", "x.md\n"]:
            with self.subTest(path=path):
                self.invalid(lambda x: x["contexts"][1].update(path=path))

    def test_protected_sources(self):
        for path in [".framework/core/README.md", ".git/config",
                     "project-context/project.md", "documents/generated/x.md",
                     ".env.local", "private/id_rsa", "credentials.json"]:
            with self.subTest(path=path):
                self.invalid(lambda x: x["contexts"][2]["source"].update(path=path))

    def test_duplicate_normalized_observations(self):
        self.invalid(lambda x: x["contexts"][1]["sources"].append(
            {"source":{"kind":"repository-file","path":"readme.md"},
             "observedSha256":"a"*64,"observedAt":"2026-12-02T00:00:00Z"}))

    def test_observation_pair_and_verified(self):
        self.invalid(lambda x: x["contexts"][1]["sources"][0].update(
            observedSha256="a"*64))
        self.invalid(lambda x: x["contexts"][1]["verification"].update(
            state="verified", reviewedAt="2026-12-02T00:00:00Z"))
        self.invalid(lambda x: x["contexts"][1]["sources"][0].update(
            observedSha256="a"*64, observedAt="2026-02-30T00:00:00Z"))

    def test_invalid_id_and_hash_fullmatch(self):
        self.invalid(lambda x: x["contexts"][1].update(id="other\n"))
        self.invalid(lambda x: x["contract"].update(bundleSha256="a"*64+"\n"))
        self.invalid(lambda x: x["contexts"][3]["source"].update(artifactId="REQ-1"))

    def test_strict_json(self):
        for raw in [b'{"a":1,"a":2}\n', b'{"a":NaN}\n',
                    b'['*33+b']'*33+b'\n', b'\xff\n',
                    b'\xef\xbb\xbf{}\n', b'{}\r\n', b'{}',
                    b' '*v.MANIFEST_LIMIT+b'\n']:
            with self.subTest(length=len(raw)):
                with self.assertRaises(v.ContextError):
                    v.validate_documents(self.readme, raw, self.identity)

    def test_readme_links_outside_fence(self):
        with self.assertRaises(v.ContextError):
            self.run_check(readme=b"# Test\n\n"+b"\x60\x60\x60text\n"+self.readme+b"\x60\x60\x60\n")

    def test_identity_gaps_and_heading(self):
        for raw in [self.identity.replace(b"# Example Project", b"# Wrong"),
                    self.identity.replace(b'"scope": {', b'"extra": 1, "scope": {'),
                    self.identity.replace(b'"gap": null', b'"gap": "inconsistent"'),
                    self.identity.replace(b'"projectId": "example-project"', b'"projectId": "example-project\\n"')]:
            with self.assertRaises(v.ContextError):
                self.run_check(identity=raw)

    def test_unicode_identity_supported(self):
        raw = self.identity.decode().replace("Example Project", "โครงการตัวอย่าง").encode()
        self.assertEqual(self.run_check(identity=raw)["projectId"], "example-project")


class FilesystemTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="aisdf-context-validator-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.context = self.root / "project-context"
        shutil.copytree(FIXTURE, self.context)

    def test_reads_minimum_only(self):
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        (self.context / "architecture" / "overview.md").unlink()
        result = v.validate_minimum(self.root)
        self.assertEqual(result["structural"], "pass")
        self.assertFalse((self.root / ".framework").exists())
        self.assertFalse((self.root / "AGENTS.md").exists())
        for rel in v.REQUIRED:
            self.assertEqual((self.root / rel).read_bytes(), before[Path(rel)])

    def test_missing_required_file(self):
        (self.context / "project.md").unlink()
        with self.assertRaises(v.ContextError) as e:
            v.validate_minimum(self.root)
        self.assertEqual(e.exception.code, "PC-E01")

    def test_wrong_case(self):
        p = self.context / "project.md"
        tmp = self.context / "temp.md"
        p.rename(tmp)
        tmp.rename(self.context / "Project.md")
        with self.assertRaises(v.ContextError):
            v.validate_minimum(self.root)

    def test_hardlink_refused(self):
        p = self.context / "project.md"
        os.link(p, self.root / "alias.md")
        with self.assertRaises(v.ContextError) as e:
            v.validate_minimum(self.root)
        self.assertEqual(e.exception.code, "PC-E04")

    def test_directory_as_file(self):
        p = self.context / "project.md"
        p.unlink()
        p.mkdir()
        with self.assertRaises(v.ContextError):
            v.validate_minimum(self.root)

    def test_symlink_refused_if_supported(self):
        p = self.context / "project.md"
        external = self.root / "outside.md"
        p.rename(external)
        try:
            p.symlink_to(external)
        except OSError:
            self.skipTest("symlink creation not permitted on test host")
        with self.assertRaises(v.ContextError):
            v.validate_minimum(self.root)


class BundleSourceTests(unittest.TestCase):
    def test_exact_bundle_inventory(self):
        core = ROOT / "core"
        raw = (core / "context/bundle.json").read_bytes()
        bundle = json.loads(raw)
        self.assertEqual(set(bundle), {"formatVersion", "contractId", "contractVersion",
                                       "schemaVersion", "files"})
        self.assertEqual(bundle["contractId"], v.CONTRACT)
        self.assertEqual(bundle["contractVersion"], v.VERSION)
        self.assertEqual(bundle["schemaVersion"], v.VERSION)
        expected = {"PROJECT_CONTEXT.md"} | {
            p.relative_to(core).as_posix()
            for p in (core / "context").rglob("*")
            if p.is_file() and p.name != "bundle.json"
        }
        self.assertEqual(set(bundle["files"]), expected)
        for path, digest in bundle["files"].items():
            data = (core / path).read_bytes()
            self.assertNotIn(b"\r", data)
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
        self.assertEqual(raw, json.dumps(bundle, sort_keys=True, ensure_ascii=True,
                                         separators=(",", ":")).encode() + b"\n")

    def test_live_knowledge_root_and_native_entries(self):
        self.assertFalse((ROOT / "docs").exists())
        context = ROOT / "project-context"
        v.validate_minimum(ROOT)
        index = json.loads((context / "context.json").read_bytes())
        for entry in index["contexts"]:
            if entry["mode"] == "native":
                self.assertTrue((context / entry["path"]).is_file(), entry["id"])
            elif entry["mode"] == "referenced" and entry["source"]["kind"] == "repository-file":
                self.assertTrue((ROOT / entry["source"]["path"]).is_file(), entry["id"])
        for folder in ("foundation", "architecture", "modules", "planning", "standards"):
            self.assertTrue((context / folder).is_dir())

    def test_design_schema_copies_identical(self):
        for name in ["project-context.schema.json", "project-context-identity.schema.json"]:
            self.assertEqual((ROOT / "core/context/schemas" / name).read_bytes(),
                             (ROOT / "project-context/architecture/schemas" / name).read_bytes())

    def test_templates_require_real_identity_and_pin(self):
        root = ROOT / "core/context/templates"
        readme = (root / "README.md").read_bytes()
        index = (root / "context.json").read_bytes()
        identity = (root / "project.md").read_bytes()
        with self.assertRaises(v.ContextError):
            v.validate_documents(readme, index, identity)
        # Synthetic shape only, not evidence of trusted package provenance.
        data = json.loads(index)
        data["contract"]["bundleSha256"] = "a" * 64
        data["contract"]["origin"] = {"coreVersion": "0.3.0",
            "sourceCommit": "b"*40, "registrySha256": "c"*64, "packageSha256": "d"*64}
        prepared = identity.replace(b"<approved-project-id>", b"sample-project").replace(
            b"REPLACE WITH APPROVED PROJECT NAME", b"Sample Project")
        snapshot = v.validate_documents(readme, json.dumps(data).encode()+b"\n", prepared)
        self.assertEqual(snapshot["trust"], "not-checked")
        self.assertEqual(snapshot["projectId"], "sample-project")


if __name__ == "__main__":
    unittest.main()
