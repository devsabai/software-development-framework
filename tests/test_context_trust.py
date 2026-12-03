"""Synthetic trusted-store fixtures only; no release build or actual install."""
import copy
import importlib.util
import io
import json
from pathlib import Path
import stat
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


engine = load("pc_test_engine", ROOT / "manager/pilot.py")
trust_api = load("pc_test_trust", ROOT / "manager/context_trust.py")
validator = load("pc_test_validator", ROOT / "manager/context_validator.py")


def synthetic_store(store, mutate=None, commit="a"*40):
    """Independently supplied test anchor, never a production release identity."""
    files = {n: (ROOT / "core" / n).read_bytes()
             for n in trust_api.BUNDLE_ASSETS | {"context/bundle.json", "README.md"}}
    descriptor = {"kind": "core", "id": "core", "version": "0.3.0",
                  "contractVersion": "0.1.0", "entryPoint": "README.md",
                  "payload": sorted(set(files) | {"core.json"}),
                  "projectContext": trust_api.PROFILE.copy()}
    files["core.json"] = trust_api.canonical(descriptor)
    if mutate:
        mutate(files)
    hashes = {n: trust_api.sha(data) for n, data in files.items()}
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_STORED) as z:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(info, data)
    archive = out.getvalue()
    row = {"id": "core", "version": "0.3.0", "kind": "core", "commit": commit,
           "tag": "core/v0.3.0", "payloadDigest": engine.digest(hashes),
           "archiveSha256": trust_api.sha(archive)}
    manifest = {"schema": "local-release-manifest-v1", "status": "local-pilot-candidate",
                **row, "source": "core", "profile": "utf8-explicit-eol-v1",
                "files": hashes, "archive": "package.zip", "lfPaths": sorted(files)}
    raw = trust_api.canonical(manifest)
    row["manifestSha256"] = trust_api.sha(raw)
    registry = trust_api.canonical({"schema": "local-release-registry-v1",
        "status": "local-pilot-candidate", "profile": "utf8-explicit-eol-v1",
        "components": [row]})
    dest = store / "core/0.3.0"
    dest.mkdir(parents=True)
    (dest / "release.json").write_bytes(raw)
    (dest / "package.zip").write_bytes(archive)
    (store / "registry.json").write_bytes(registry)
    anchor = trust_api.sha(registry)
    pin = {"id": "core.project-context", "version": "0.1.0",
           "bundleSha256": trust_api.sha(files["context/bundle.json"]),
           "origin": {"coreVersion": "0.3.0", "sourceCommit": commit,
                      "registrySha256": anchor, "packageSha256": row["archiveSha256"]}}
    return anchor, pin


def context_documents(pin):
    fixture = ROOT / "project-context/architecture/examples/project-context/project-context"
    index = json.loads((fixture / "context.json").read_bytes())
    index["contract"] = pin
    return ((fixture / "README.md").read_bytes(), trust_api.canonical(index),
            (fixture / "project.md").read_bytes())


class TrustTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aisdf-pc-trust-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.store = self.base / "store"
        self.anchor, self.pin = synthetic_store(self.store)
        self.trust = [(self.store, self.anchor)]
        self.snapshot = validator.validate_documents(*context_documents(self.pin))

    def verify(self, snapshot=None, trust=None, anchor=None):
        return trust_api.verify_context(engine, snapshot or self.snapshot,
            self.trust if trust is None else trust, "0.3.0", anchor or self.anchor)

    def test_shared_validator_byte_parity(self):
        self.assertEqual((ROOT/"core/context/validator.py").read_bytes(),
                         (ROOT/"manager/context_validator.py").read_bytes())

    def test_real_synthetic_archive_admission(self):
        result = self.verify()
        self.assertEqual(result["trust"], "verified-local-release")
        self.assertEqual(result["bundleSha256"], self.pin["bundleSha256"])
        self.assertEqual(result["targetCoreRelease"]["registrySha256"], self.anchor)
        self.assertEqual(self.snapshot["trust"], "not-checked")

    def test_missing_independent_anchor(self):
        with self.assertRaises(engine.PilotError):
            self.verify(trust=[])

    def test_wrong_origin_pin(self):
        for k, value in [("sourceCommit","b"*40), ("packageSha256","b"*64),
                         ("registrySha256","b"*64)]:
            snap = copy.deepcopy(self.snapshot)
            snap["contract"]["origin"][k] = value
            with self.assertRaises(engine.PilotError):
                self.verify(snapshot=snap)

    def test_wrong_bundle_pin(self):
        snap = copy.deepcopy(self.snapshot)
        snap["contract"]["bundleSha256"] = "0"*64
        with self.assertRaises(engine.PilotError):
            self.verify(snapshot=snap)

    def test_tampered_archive(self):
        path = self.store/"core/0.3.0/package.zip"
        path.write_bytes(path.read_bytes()+b"x")
        with self.assertRaises(engine.PilotError):
            self.verify()

    def test_tampered_registry(self):
        path = self.store/"registry.json"
        path.write_bytes(path.read_bytes()+b" ")
        with self.assertRaises(engine.PilotError):
            self.verify()

    def test_tampered_manifest(self):
        path = self.store/"core/0.3.0/release.json"
        path.write_bytes(path.read_bytes()+b" ")
        with self.assertRaises(engine.PilotError):
            self.verify()

    def test_equivalent_bundle_different_origin(self):
        store = self.base/"other"
        anchor, _ = synthetic_store(store, commit="b"*40)
        result = self.verify(trust=self.trust+[(store,anchor)], anchor=anchor)
        self.assertEqual(result["targetCoreRelease"]["sourceCommit"], "b"*40)
        self.assertEqual(result["contract"]["origin"]["sourceCommit"], "a"*40)

    def test_trusted_archive_without_capability(self):
        def change(files):
            d=json.loads(files["core.json"])
            del d["projectContext"]
            files["core.json"]=trust_api.canonical(d)
        store=self.base/"other"
        anchor,_=synthetic_store(store,change)
        with self.assertRaises(engine.PilotError):
            self.verify(trust=self.trust+[(store,anchor)],anchor=anchor)

    def test_trusted_archive_with_invalid_bundle(self):
        def change(files):
            files["context/bundle.json"] += b" "
        store=self.base/"other"
        anchor,_=synthetic_store(store,change)
        with self.assertRaises(engine.PilotError):
            self.verify(trust=self.trust+[(store,anchor)],anchor=anchor)

    def test_trusted_archive_with_other_validator(self):
        def change(files):
            name="context/validator.py"
            files[name]+=b"\n# not the operator validator\n"
            bundle=json.loads(files["context/bundle.json"])
            bundle["files"][name]=trust_api.sha(files[name])
            files["context/bundle.json"]=trust_api.canonical(bundle)
        store=self.base/"other"
        anchor,_=synthetic_store(store,change)
        with self.assertRaises(engine.PilotError):
            self.verify(trust=self.trust+[(store,anchor)],anchor=anchor)

    def test_trusted_but_different_bundle(self):
        def change(files):
            name="PROJECT_CONTEXT.md"
            files[name]+=b"\nOther contract bytes\n"
            bundle=json.loads(files["context/bundle.json"])
            bundle["files"][name]=trust_api.sha(files[name])
            files["context/bundle.json"]=trust_api.canonical(bundle)
        store=self.base/"other"
        anchor,_=synthetic_store(store,change)
        with self.assertRaises(engine.PilotError):
            self.verify(trust=self.trust+[(store,anchor)],anchor=anchor)


if __name__ == "__main__":
    unittest.main()
