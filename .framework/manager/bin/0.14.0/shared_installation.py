"""DEC-071 source candidate: read-only new-layout inventory and activation planning.

Not the released Manager operator; do not use for real installation, recovery
or readiness. Reuse historical package validation without changing old paths.
Trust, Context and recovery integration are separate gates.
"""
from pathlib import Path
import importlib.util
import hashlib
import os
import tempfile
import types

import pilot
from platform_operations import rename_noreplace

SPEC = importlib.util.spec_from_file_location(
    "mfm_activation", Path(__file__).with_name("module_activation.py"))
activation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(activation)

LOCAL_ROOTS = ("releases", "packages", "staging", "recovery", "plans", "verification")
CONFIG = Path(".workspace/config/framework.json")


def layout_root(project):
    project = pilot.absolute(project)
    pilot.require(project.is_dir(), "Project directory required")
    framework = project / ".framework"
    pilot.safe_chain(framework)
    aliases = [p.name for p in project.iterdir() if p.name.casefold() == ".framework"]
    pilot.require(aliases in ([], [".framework"]), "Ambiguous Framework root casing")
    old_names = {"core", "modules", "infrastructure", pilot.MANIFEST, pilot.LOCK}
    if framework.exists():
        pilot.require(framework.is_dir(), "Invalid framework root")
        pilot.require(not any(p.name.casefold() in old_names for p in framework.iterdir()),
                      "Mixed historical and new installation layout")
    pilot.require(not any(p.name.casefold() == ".framework-manager" for p in project.iterdir()),
                  "Historical Manager resources require separate reconciliation")
    return framework


def inspect_payload(installed):
    """Check exact portable metadata and payload bytes, including staged trees."""
    installed = pilot.absolute(installed)
    pilot.require(installed.is_dir(), "New layout absent; no automatic transition")
    pilot.require({p.name for p in installed.iterdir()} <=
                  {"core", "modules", "infrastructure", pilot.MANIFEST, pilot.LOCK},
                  "Unexpected installed root entry")
    manifest = pilot.bounded_bytes(installed / pilot.MANIFEST, 4 * 1024 * 1024)
    lock = pilot.bounded_bytes(installed / pilot.LOCK, 4 * 1024 * 1024)
    data = pilot.parse_strict(lock)
    pilot.keys(data, ("formatVersion", "components"))
    pilot.require(data["formatVersion"] == pilot.PORTABLE_STATE, "Unsupported portable lock")
    comps = data["components"]
    pilot.require(isinstance(comps, dict) and "core" in comps, "Missing Core")
    for cid, entry in comps.items():
        pilot.require(isinstance(cid, str) and pilot.ID.fullmatch(cid) and cid != "manager",
                      "Invalid component ID")
        pilot.keys(entry, ("kind", "version", "release", "digest", "files"))
        kind = "core" if cid == "core" else "shared-infrastructure" if cid == pilot.PUBLISHER else "module"
        pilot.require(entry["kind"] == kind, "Locked kind mismatch")
        pilot.stable(entry["version"])
        pilot.release_identity(cid, entry["version"], entry["release"])
        pilot.require(isinstance(entry["files"], dict), "Invalid locked files")
        pilot.paths(list(entry["files"]))
        for checksum in entry["files"].values():
            pilot.checked_hash(checksum)
        pilot.require(pilot.digest(entry["files"]) == entry["digest"], "Lock digest mismatch")
        root = pilot.payload_root(installed, cid)
        pilot.actual_tree(root, entry["files"])
        pkg = pilot.package(root)
        pilot.require(all(pkg[k] == entry[k] for k in ("kind", "version", "files", "digest"))
                      and pkg["id"] == cid, "Installed descriptor mismatch")
        if cid != "core":
            pilot.require(pilot.compatible(comps["core"]["version"],
                                           pkg["manifest"]["compatibility"]["core"]),
                          "Installed Core incompatible")
    for name, expected in (
        ("modules", set(comps) - {"core", pilot.PUBLISHER}),
        ("infrastructure", {pilot.PUBLISHER} if pilot.PUBLISHER in comps else set())):
        parent = installed / name
        pilot.safe_chain(parent)
        pilot.require((not parent.exists() and not expected) or
                      (parent.is_dir() and {p.name for p in parent.iterdir()} == expected),
                      "Unexpected installed " + name)
    pilot.require(pilot.portable_metadata(comps) ==
                  {pilot.MANIFEST: manifest, pilot.LOCK: lock}, "Noncanonical or mismatched metadata")
    return comps, hashlib.sha256(manifest).hexdigest(), hashlib.sha256(lock).hexdigest()


def inspect(project):
    project = pilot.absolute(project)
    installed = layout_root(project) / "installed"
    comps, manifest_hash, lock_hash = inspect_payload(installed)
    domains = sorted(cid for cid, e in comps.items() if e["kind"] == "module")
    path = project / CONFIG
    pilot.safe_chain(path)
    raw = pilot.bounded_bytes(path, activation.MAX_BYTES) if path.exists() else None
    return {"components": {k: v["version"] for k, v in comps.items()},
            "domains": domains, "activation": activation.evaluate(raw, domains),
            "activationSha256": hashlib.sha256(raw).hexdigest() if raw is not None else None,
            "manifestSha256": manifest_hash,
            "lockSha256": lock_hash,
            "managedIntegrity": "verified-local-bytes-only",
            "readiness": "not-assessed", "provenance": "not-assessed",
            "recovery": "not-assessed"}


def activation_plan(project, selected, profile="custom"):
    """Read-only candidate plan, never apply; final operator must bind all gates."""
    project = pilot.absolute(project)
    snapshot = inspect(project)
    after = activation.candidate(snapshot["domains"], selected, profile)
    before_hash = snapshot["activationSha256"]
    after_hash = hashlib.sha256(after).hexdigest()
    plan = {"project": str(project), "path": CONFIG.as_posix(),
            "beforeSha256": before_hash, "afterSha256": after_hash,
            "manifestSha256": snapshot["manifestSha256"],
            "lockSha256": snapshot["lockSha256"],
            "candidate": activation.parse(after),
            "action": "no-op" if before_hash == after_hash else "configure",
            "applySupported": False, "readiness": "not-assessed"}
    return {**plan, "planDigest": pilot.digest(plan)}


def verify_operator(project, *, approved, store):
    """Authenticate the tracked portable operator and explicit local distribution.

    The expected mapping is independent reviewed evidence, not shared config.
    The function does not admit the installed components or Project readiness.
    """
    project = pilot.absolute(project)
    required = ("version", "sourceCommit", "manifestSha256", "payloadDigest",
                "verifierSha256", "distributionCommit", "registrySha256",
                "catalogSha256", "historicalRegistrySha256")
    pilot.keys(approved, required)
    pilot.stable(approved["version"])
    for key in ("sourceCommit", "distributionCommit"):
        pilot.require(isinstance(approved[key], str) and
                      len(approved[key]) == 40 and all(c in "0123456789abcdef" for c in approved[key]),
                      "Invalid approved Git commit")
    for key in ("manifestSha256", "payloadDigest", "verifierSha256",
                "registrySha256", "catalogSha256"):
        pilot.checked_hash(approved[key])
    historical = approved["historicalRegistrySha256"]
    pilot.require(isinstance(historical, list) and all(isinstance(x, str) for x in historical),
                  "Invalid historical anchor list")
    for anchor in historical:
        pilot.checked_hash(anchor)
    pilot.require(len(set([approved["registrySha256"], *historical])) == 1 + len(historical),
                  "Duplicate trust anchor")
    config = pilot.parse_strict(pilot.bounded_bytes(project / ".framework/project-config.json", 65536))
    pilot.keys(config, ("schemaVersion", "installationStrategy", "manager", "activationPolicy"))
    expected_config = {"schemaVersion": "0.1.0", "installationStrategy": "tracked",
                       "manager": approved,
                       "activationPolicy": {"scope": "workspace", "defaultEnabled": False,
                                            "allowPersonalActivation": True}}
    pilot.require(pilot.canonical(config) == pilot.canonical(expected_config),
                  "Shared configuration differs from independently approved baseline")
    home = project / ".framework/manager"
    version = approved["version"]
    store = pilot.absolute(store)
    pilot.require(store.parent == home / "releases" and store.is_dir(),
                  "Store must be a direct local Manager release-store child")
    pilot.require(pilot.git_release_pin(store) == approved["distributionCommit"],
                  "Distribution pin differs")
    verifier = home / "bin/release-verifier" / version / "git_distribution.py"
    pilot.actual_tree(verifier.parent, {"git_distribution.py": approved["verifierSha256"]})
    raw = pilot.bounded_bytes(verifier, 2 * 1024 * 1024)
    pilot.require(hashlib.sha256(raw).hexdigest() == approved["verifierSha256"],
                  "Tracked verifier bytes differ from independent anchor")
    # Execute only the independently digest-verified exact verifier bytes.
    verified = types.ModuleType("mfm_verified_release_verifier")
    verified.__file__ = str(verifier)
    exec(compile(raw, str(verifier), "exec"), verified.__dict__)
    catalogue, payloads, count = verified.verify(
        store / "repository", approved["distributionCommit"],
        approved["registrySha256"], approved["catalogSha256"])
    ref = catalogue["manager"]
    pilot.require(ref == {"id": "manager", **{k: approved[k] for k in
                         ("version", "sourceCommit", "manifestSha256", "payloadDigest")}},
                  "Tracked Manager identity differs")
    pilot.require(sorted(catalogue.get("historicalRegistrySha256", [])) == sorted(historical),
                  "Historical registry set differs")
    manager_payload = payloads["manager", version]
    pilot.actual_tree(home / "bin" / version,
                      {n: hashlib.sha256(b).hexdigest() for n, b in manager_payload.items()})
    pilot.require(pilot.canonical(pilot.parse_strict(pilot.bounded_bytes(
        project / ".framework/project-config.json", 65536))) == pilot.canonical(expected_config),
        "Shared config changed during verification")
    return {"managerVersion": version, "distributionFiles": count,
            "trust": [(store, anchor) for anchor in [approved["registrySha256"], *historical]],
            "payloads": payloads}


def verify_shared_baseline(project, *, approved, store):
    """Verify exact shared payloads without claiming Context/recovery readiness."""
    project = pilot.absolute(project)
    snap = inspect(project)
    operator = verify_operator(project, approved=approved, store=store)
    installed = project / ".framework/installed"
    locked = pilot.parse_strict(pilot.bounded_bytes(installed / pilot.LOCK, 4 * 1024 * 1024))
    pilot.trusted_components(locked["components"], operator["trust"])
    pilot.require(inspect(project) == snap, "Installed or personal state changed during verification")
    return {**snap, "managedIntegrity": "verified-exact-release-bytes",
            "provenance": "verified-local-release",
            "managerVersion": operator["managerVersion"],
            "distributionFiles": operator["distributionFiles"], "readiness": "not-assessed"}


def _git_local_policy(project):
    if pilot.git_root(project):
        records = pilot.git_records(project)
        pilot.require(not any(n.casefold().split("/")[0] == ".workspace" for n in records),
                      "Tracked workspace content; stop")
        result = pilot.git_bytes(project, "check-ignore", "--no-index", "--", CONFIG.as_posix(),
                                 allow_fail=True)
        pilot.require(result is not None and bool(result.strip()), "Workspace config must be ignored")


def _persist_personal_selection(project, plan, *, preflight):
    """Internal candidate primitive, not a supported CLI or trusted readiness gate.

    The eventual operator must supply fresh trusted Context/Manager/authority
    verification as preflight. Disposable tests supply a fixture-only check.
    A cooperating single-writer lock and before/after hashes bind this change.
    No claim of protection from arbitrary external file writers.
    """
    project = pilot.absolute(project)
    pilot.require(callable(preflight), "Explicit readiness preflight required")
    preflight(project)
    _git_local_policy(project)
    selected = plan["candidate"]["enabledModules"]
    profile = plan["candidate"]["profile"]
    pilot.require(activation_plan(project, selected, profile) == plan, "Stale or changed activation plan")
    if plan["action"] == "no-op":
        return {"result": "no-op", "activation": inspect(project)["activation"]}
    path = project / CONFIG
    for directory in (project / ".workspace", path.parent):
        pilot.safe_chain(directory)
        directory.mkdir(exist_ok=True)
        pilot.safe_chain(directory)
        pilot.require(directory.is_dir(), "Invalid workspace directory")
    lock = path.parent / ".activation-in-progress"
    pilot.safe_chain(lock)
    with lock.open("xb") as stream:
        stream.write(b"personal activation in progress\n")
    tmp = None
    try:
        preflight(project)
        _git_local_policy(project)
        pilot.require(activation_plan(project, selected, profile) == plan,
                      "Stale activation plan after local lock")
        raw = activation.candidate(inspect(project)["domains"], selected, profile)
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".activation-", suffix=".tmp",
                                         delete=False) as stream:
            tmp = Path(stream.name)
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        pilot.require(hashlib.sha256(tmp.read_bytes()).hexdigest() == plan["afterSha256"],
                      "Activation staging readback failed")
        pilot.require(activation_plan(project, selected, profile) == plan,
                      "Inputs changed before activation publication")
        pilot.safe_chain(path)
        if plan["beforeSha256"] is None:
            rename_noreplace(tmp, path)
        else:
            os.replace(tmp, path)
        tmp = None
        pilot.require(pilot.file_hash(path) == plan["afterSha256"], "Activation readback failed")
        return {"result": "configured", "activation": inspect(project)["activation"]}
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()
        lock.unlink()
