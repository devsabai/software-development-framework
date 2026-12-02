"""Trusted Context bundle admission, separate from structural validation.

Internal source helper; no Project mutation, package extraction, or script
execution. Callers must supply independently approved registry anchors.
"""
import hashlib
import io
import json
from pathlib import Path
import zipfile

PROFILE = {
    "contractId": "core.project-context",
    "contractVersion": "0.1.0",
    "schemaVersion": "0.1.0",
    "bundleManifest": "context/bundle.json",
}
CORE_VERSION = "0.3.0"
BUNDLE_ASSETS = {
    "PROJECT_CONTEXT.md",
    "context/validator.py",
    "context/schemas/project-context.schema.json",
    "context/schemas/project-context-identity.schema.json",
    "context/templates/README.md",
    "context/templates/context.json",
    "context/templates/project.md",
    "context/prompts/SETUP.md",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True,
                      separators=(",", ":")).encode() + b"\n"


def trusted_bundle(engine, trust, version, anchor):
    """Use the existing trusted archive admission, then check bundle bytes.

    This deliberately reads archive data rather than importing a candidate
    validator or trusting a caller-supplied extracted directory.
    """
    engine.require(version == CORE_VERSION, "PC-E03: Unsupported Context Core version")
    engine.checked_hash(anchor)
    stores = [store for store, key in trust if key == anchor]
    engine.require(len(stores) == 1, "PC-E03: Missing or ambiguous registry anchor")
    store = stores[0]
    row = engine.trust_rows(store, anchor).get(("core", version))
    engine.require(row is not None, "PC-E03: Core origin not trusted")
    root = store / "core" / version
    raw = engine.bounded_bytes(root / "release.json", 1024 * 1024)
    engine.require(sha(raw) == row["manifestSha256"], "PC-E03: Release manifest mismatch")
    manifest = engine.parse_strict(raw)
    entry = {"kind": "core", "version": version,
             "digest": row["payloadDigest"], "files": manifest["files"]}
    admitted = engine.trusted_entry("core", entry, trust, anchor)
    # Re-read archive under the same immutable approved digest; do not rely
    # on the previous read having remained unchanged.
    archive = engine.bounded_bytes(root / "package.zip", 34 * 1024 * 1024)
    engine.require(sha(archive) == admitted["release"]["packageSha256"],
                   "PC-E03: Archive changed after admission")
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        descriptor = engine.parse_strict(z.read("core.json"))
        engine.keys(descriptor, ("kind", "id", "version", "contractVersion",
                                 "entryPoint", "payload", "projectContext"), ("update",))
        engine.require(descriptor["projectContext"] == PROFILE and
                       descriptor["version"] == CORE_VERSION and
                       descriptor["kind"] == descriptor["id"] == "core" and
                       descriptor["contractVersion"] == engine.CONTRACT_VERSION and
                       descriptor["entryPoint"] == "README.md" and
                       "README.md" in admitted["files"],
                       "PC-E03: Unsupported Context capability")
        members = set(admitted["files"])
        expected = BUNDLE_ASSETS | {"context/bundle.json"}
        actual = {name for name in members
                  if name == "PROJECT_CONTEXT.md" or name.startswith("context/")}
        engine.require(actual == expected, "PC-E03: Bundle payload inventory mismatch")
        bundle_bytes = z.read("context/bundle.json")
        engine.require(len(bundle_bytes) <= 256 * 1024, "PC-E03: Bundle too large")
        bundle = engine.parse_strict(bundle_bytes)
        engine.keys(bundle, ("formatVersion", "contractId", "contractVersion",
                             "schemaVersion", "files"))
        engine.require(bundle_bytes == canonical(bundle) and
                       bundle["formatVersion"] == "0.1.0" and
                       all(bundle[k] == PROFILE[k] for k in
                           ("contractId", "contractVersion", "schemaVersion")) and
                       isinstance(bundle["files"], dict) and
                       set(bundle["files"]) == BUNDLE_ASSETS,
                       "PC-E03: Invalid canonical bundle inventory")
        for name, expected_hash in bundle["files"].items():
            engine.checked_hash(expected_hash)
            engine.require(expected_hash == admitted["files"][name] == sha(z.read(name)),
                           "PC-E03: Bundle member hash mismatch")
        # Compare against the trusted operator's own implementation bytes.
        # Never import/execute validator code from the candidate archive.
        local = engine.bounded_bytes(Path(__file__).resolve().with_name("context_validator.py"),
                                     1024 * 1024)
        engine.require(local == z.read("context/validator.py"),
                       "PC-E03: Operator and Core validator mismatch")
    return {"release": admitted["release"], "coreVersion": version,
            "bundleSha256": sha(bundle_bytes), "validatorSha256": sha(local)}


def verify_context(engine, snapshot, trust, target_version, target_anchor):
    """Compose structural snapshot with independent origin and target trust.

    A structural result is not authority or task readiness. The caller must
    additionally check the exact target root, operation coordination, plan
    approval, and live snapshot at its transaction checkpoints.
    """
    engine.require(snapshot.get("structural") == "pass",
                   "PC-E02: Structural validation required")
    pin = snapshot["contract"]
    origin = pin["origin"]
    admitted = trusted_bundle(engine, trust, origin["coreVersion"],
                              origin["registrySha256"])
    engine.require(all(origin[k] == admitted["release"][k] for k in
                       ("sourceCommit", "packageSha256", "registrySha256")) and
                   pin["bundleSha256"] == admitted["bundleSha256"],
                   "PC-E03: Context origin pin mismatch")
    target = trusted_bundle(engine, trust, target_version, target_anchor)
    engine.require(target["bundleSha256"] == admitted["bundleSha256"] and
                   target["validatorSha256"] == admitted["validatorSha256"],
                   "PC-E03: Incompatible target Context bundle")
    return {**snapshot, "trust": "verified-local-release",
            "bundleSha256": target["bundleSha256"],
            "validatorSha256": target["validatorSha256"],
            "targetCoreRelease": target["release"]}
