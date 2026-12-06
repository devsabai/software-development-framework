"""Integrated DEC-071 source-only workflow: trusted readiness, personal setup,
and on-demand instruction selection. Requires explicit independently approved
release pins. Not a released operator or a security sandbox.
"""
from pathlib import Path

import pilot
from shared_installation import (CONFIG, activation, activation_plan, inspect,
                                 verify_shared_baseline, _persist_personal_selection)
from layout_transaction import assert_idle, writer, _context, _git_policy


def _activation_marker(project):
    p = project / CONFIG.parent / ".activation-in-progress"
    pilot.safe_chain(p)
    return p.exists()


def readiness(project, *, approved, store, own_activation=False):
    project = pilot.absolute(project)
    assert_idle(project)
    _git_policy(project)
    pilot.require(own_activation or not _activation_marker(project),
                  "Interrupted personal activation; reconcile local configuration")
    snap = verify_shared_baseline(project, approved=approved, store=store)
    locked = pilot.parse_strict(pilot.bounded_bytes(
        project / ".framework/installed" / pilot.LOCK, 4 * 1024 * 1024))
    trust = [(pilot.absolute(store), a) for a in
             [approved["registrySha256"], *approved["historicalRegistrySha256"]]]
    context = _context(project, locked["components"]["core"], trust)
    # Repeat local state check after Context validation; do not rely on Git cleanliness.
    pilot.require(inspect(project)["lockSha256"] == snap["lockSha256"] and
                  inspect(project)["activationSha256"] == snap["activationSha256"],
                  "Shared or local selection changed during readiness check")
    assert_idle(project)
    return {**snap, "contextGate": context, "context": "pass",
            "recovery": "none-observed", "readiness": "candidate-ready",
            "scope": "source-disposable-only"}


def shared_git_check(project, *, approved, store):
    """Read-only exact Git index and working-byte check for the new shared layout."""
    project = pilot.absolute(project)
    pilot.git_root(project, required=True)
    ready = readiness(project, approved=approved, store=store)
    lock = pilot.parse_strict(pilot.bounded_bytes(
        project / ".framework/installed" / pilot.LOCK, 4 * 1024 * 1024))
    fw = project / ".framework"
    installed = fw / "installed"
    expected = {}
    for cid, entry in lock["components"].items():
        component = pilot.payload_root(installed, cid)
        for name, digest in entry["files"].items():
            expected[(component / name).relative_to(project).as_posix()] = digest
    expected[".framework/installed/" + pilot.MANIFEST] = ready["manifestSha256"]
    expected[".framework/installed/" + pilot.LOCK] = ready["lockSha256"]
    operator = __import__("shared_installation").verify_operator(project, approved=approved, store=store)
    version = approved["version"]
    for name, raw in operator["payloads"]["manager", version].items():
        expected[".framework/manager/bin/" + version + "/" + name] = __import__("hashlib").sha256(raw).hexdigest()
    expected[".framework/manager/bin/release-verifier/" + version + "/git_distribution.py"] = approved["verifierSha256"]
    for name in ("project-config.json", "team-profiles.json"):
        path = fw / name
        pilot.safe_chain(path)
        if name == "project-config.json" or path.exists():
            expected[path.relative_to(project).as_posix()] = pilot.file_hash(path)
    profiles(project, ready["domains"])
    index = pilot.git_records(project)
    managed = {n for n in index if n.casefold().startswith(".framework/")}
    pilot.require(managed == set(expected), "Shared tracked Framework index inventory differs")
    pilot.check_git_attrs(project, sorted(expected))
    pilot.check_git_attrs(project, sorted(expected), cached=True)
    import hashlib
    for name, digest in expected.items():
        mode, oid = index[name]
        pilot.require(mode in ("100644", "100755"), "Unsafe tracked managed entry")
        pilot.require(hashlib.sha256(pilot.git_bytes(project, "cat-file", "blob", oid)).hexdigest() == digest
                      and pilot.file_hash(project / name) == digest, "Shared Git bytes differ: " + name)
    pilot.require(index == pilot.git_records(project) and
                  readiness(project, approved=approved, store=store) == ready,
                  "Shared state changed during index check")
    return {"result": "shared-index-verified", "files": len(expected),
            "lockSha256": ready["lockSha256"], "scope": "new-layout-candidate"}


def profiles(project, installed):
    path = project / ".framework/team-profiles.json"
    pilot.safe_chain(path)
    if not path.exists():
        return {}, None
    raw = pilot.bounded_bytes(path, activation.MAX_BYTES)
    value = activation.parse(raw)
    activation.require(isinstance(value, dict) and set(value) == {"schemaVersion", "profiles"}
                       and value["schemaVersion"] == "0.1.0"
                       and isinstance(value["profiles"], dict), "Invalid team profiles")
    result = {}
    for key, entry in value["profiles"].items():
        activation.require(isinstance(key, str) and activation.ID.fullmatch(key)
                           and key != "custom", "Invalid profile ID")
        activation.require(isinstance(entry, dict) and set(entry) == {"enabledModules"},
                           "Invalid team profile fields")
        selected = activation.domain_ids(entry["enabledModules"])
        activation.require(selected <= activation.domain_ids(installed),
                           "Profile references a non-installed Domain")
        result[key] = sorted(selected)
    import hashlib
    return result, hashlib.sha256(raw).hexdigest()


def personal_plan(project, *, approved, store, selected=None, profile="custom"):
    project = pilot.absolute(project)
    ready = readiness(project, approved=approved, store=store)
    if profile != "custom":
        choices, profile_hash = profiles(project, ready["domains"])
        pilot.require(profile in choices and selected is None,
                      "Select an existing profile or explicit custom allowlist")
        selected = choices[profile]
    else:
        profile_hash = None
        pilot.require(selected is not None, "Explicit custom selection required")
    local = activation_plan(project, selected, profile)
    p = {"local": local, "requestedProfile": profile, "profileSha256": profile_hash,
         "contextGate": ready["contextGate"], "operator": approved,
         "store": str(pilot.absolute(store)), "scope": "source-disposable-only"}
    return {**p, "planDigest": pilot.digest(p)}


def apply_personal(project, p, *, approved_digest):
    project = pilot.absolute(project)
    pilot.require(approved_digest == p["planDigest"], "Explicit personal setup approval required")
    profile = p["requestedProfile"]
    selected = p["local"]["candidate"]["enabledModules"] if profile == "custom" else None
    options = dict(approved=p["operator"], store=p["store"], selected=selected, profile=profile)
    pilot.require(personal_plan(project, **options) == p, "Stale personal setup plan")
    with writer(project):
        pilot.require(personal_plan(project, **options) == p, "Personal setup changed under lock")
        def preflight(root):
            ready = readiness(root, approved=p["operator"], store=p["store"], own_activation=True)
            pilot.require(ready["contextGate"] == p["contextGate"], "Context changed")
            if profile != "custom":
                choices, stamp = profiles(root, ready["domains"])
                pilot.require(stamp == p["profileSha256"] and
                              choices.get(profile) == p["local"]["candidate"]["enabledModules"],
                              "Team profile changed")
        return _persist_personal_selection(project, p["local"], preflight=preflight)


def domain_session(project, *, approved, store, requested, authorized):
    """Return only enabled Domain entry points after current verified gates."""
    project = pilot.absolute(project)
    ready = readiness(project, approved=approved, store=store)
    path = project / CONFIG
    raw = pilot.bounded_bytes(path, activation.MAX_BYTES) if path.exists() else None
    selected = activation.session_selection(raw, ready["domains"], requested,
                                            trusted_ready=ready["readiness"] == "candidate-ready",
                                            authorized=authorized)
    entry_points = {}
    for cid in selected:
        root = project / ".framework/installed/modules" / cid
        pkg = pilot.package(root)
        name = pkg["manifest"]["documents"]["entryPoint"]
        entry_points[cid] = (root / name).relative_to(project).as_posix()
    again = readiness(project, approved=approved, store=store)
    pilot.require(ready == again, "Project or activation changed during selection")
    return {"selected": selected, "entryPoints": entry_points,
            "contextGate": ready["contextGate"], "activationSha256": ready["activationSha256"],
            "lockSha256": ready["lockSha256"], "scope": "source-disposable-only"}
