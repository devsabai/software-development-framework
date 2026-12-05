"""Explicit fresh Mode 01/02 bootstrap candidate for an absent disposable target.

Build complete tree beside the target, verify exact bytes and Context, publish
with a same-volume exclusive directory rename. Existing Projects and migration
are deliberately outside this entry point. Failed staging is retained.
"""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import types

import pilot
from platform_operations import rename_noreplace
from shared_installation import verify_operator, layout_root
from layout_transaction import _admit, _stage, _context, _identity
from shared_workflow import readiness

CONTEXT_NAMES = ("README.md", "context.json", "project.md")
HERE = Path(__file__).resolve().parent

AGENT = b"""# Project AI entry point

Use the exact independently verified portable Manager for this Project. Before
any Domain work, verify shared installation, Context and recovery; run the
Manager session gate with the Human-authorized Domain selection. Read installed
Core README.md and MODULE_ACTIVATION.md, the Project Context minimum and only
the enabled Domain entry points returned by the gate. Do not load disabled
Domain instructions or modify their artifacts under a disabled workflow.
Personal activation is in ignored .workspace/config/framework.json. A missing
or invalid selection requires personal setup; never auto-enable any Domain.
No implicit migration, release, publication or Git actions.
"""


def _fixture(parent, target):
    parent, target = pilot.absolute(parent), pilot.absolute(target)
    pilot.require(target.parent == parent and parent.is_dir(), "Explicit direct-child target required")
    marker = pilot.parse_strict(pilot.bounded_bytes(parent / "mfm-disposable.json", 4096))
    pilot.require(marker == {"scope": "source-disposable-only", "project": target.name},
                  "Disposable designation required")
    pilot.require(not target.exists(), "Fresh setup never replaces an existing Project")
    return parent, target


def _load_verified(verifier_path, approved, store):
    verifier_path, store = pilot.absolute(verifier_path), pilot.absolute(store)
    raw = pilot.bounded_bytes(verifier_path, 2 * 1024 * 1024)
    pilot.require(hashlib.sha256(raw).hexdigest() == approved["verifierSha256"],
                  "Independent verifier digest mismatch")
    pilot.require(pilot.git_release_pin(store) == approved["distributionCommit"],
                  "Independent distribution pin mismatch")
    verifier = types.ModuleType("verified_mfm_bootstrap")
    exec(compile(raw, str(verifier_path), "exec"), verifier.__dict__)
    cat, payloads, count = verifier.verify(store / "repository",
        approved["distributionCommit"], approved["registrySha256"], approved["catalogSha256"])
    pilot.require(cat["manager"] == {"id": "manager", **{k: approved[k] for k in
                  ("version", "sourceCommit", "manifestSha256", "payloadDigest")}},
                  "Independent Manager pin mismatch")
    pilot.require(sorted(cat.get("historicalRegistrySha256", [])) ==
                  sorted(approved["historicalRegistrySha256"]), "Historical registry mismatch")
    return raw, payloads, count


def _documents(docs):
    docs = pilot.absolute(docs)
    pilot.require(docs.is_dir() and {p.name for p in docs.iterdir()} == set(CONTEXT_NAMES),
                  "Exactly three approved minimum Context documents required")
    return {n: pilot.bounded_bytes(docs / n, 1024 * 1024) for n in CONTEXT_NAMES}


def plan(parent, target, *, mode, approved, store, verifier, docs, selection=None):
    parent, target = _fixture(parent, target)
    pilot.require(mode in ("context-only", "framework"), "Unsupported setup mode")
    if mode == "context-only":
        pilot.require(selection is None, "Context-only cannot select Components")
    else:
        pilot.require(isinstance(selection, dict) and "core" in selection, "Explicit Core selection required")
    raw, payloads, count = _load_verified(verifier, approved, store)
    documents = _documents(docs)
    validator = pilot.trusted_helper("context_validator")
    ops = pilot.trusted_helper("context_operations")
    api = pilot.trusted_helper("context_trust")
    snapshot = ops.validate_local_documents(validator, *[documents[n] for n in CONTEXT_NAMES])
    trust = [(pilot.absolute(store), a) for a in
             [approved["registrySha256"], *approved["historicalRegistrySha256"]]]
    origin = snapshot["contract"]["origin"]
    if mode == "framework":
        comps = _admit({"trust": trust, "payloads": payloads}, selection)
        core = comps["core"]
        pin = core["release"]
        context = api.verify_context(pilot, snapshot, trust, core["version"], pin["registrySha256"])
        pilot.require(context["targetCoreRelease"] == pin, "Context target identity differs")
    else:
        comps = None
        api.verify_context(pilot, snapshot, trust, origin["coreVersion"], origin["registrySha256"])
    p = {"schemaVersion": "0.1.0", "scope": "source-disposable-only",
         "parentIdentity": _identity(parent), "target": str(target), "mode": mode,
         "operator": approved, "store": str(pilot.absolute(store)),
         "verifier": str(pilot.absolute(verifier)), "docs": str(pilot.absolute(docs)),
         "contextFiles": {n: hashlib.sha256(b).hexdigest() for n, b in documents.items()},
         "selection": selection, "components": comps, "distributionFiles": count}
    return {**p, "planDigest": pilot.digest(p)}


def _write(root, name, data):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    pilot.safe_chain(path)
    with path.open("xb") as f:
        f.write(data)
        f.flush()
        __import__("os").fsync(f.fileno())


def apply(parent, target, p, *, approved_digest):
    parent, target = _fixture(parent, target)
    pilot.require(approved_digest == p["planDigest"], "Explicit fresh setup approval required")
    opts = {k: p[k] for k in ("mode", "approved", "store", "verifier", "docs", "selection")
            if k != "approved"}
    opts["approved"] = p["operator"]
    pilot.require(plan(parent, target, **opts) == p, "Stale fresh setup plan")
    raw, payloads, _ = _load_verified(p["verifier"], p["operator"], p["store"])
    stage = Path(tempfile.mkdtemp(prefix=".mfm-fresh-", dir=parent))
    # Staged bytes retained on failure for fixture review, never silently removed.
    home = stage / ".framework/manager"
    version = p["operator"]["version"]
    for name, data in payloads["manager", version].items():
        _write(home / "bin" / version, name, data)
    _write(home / "bin/release-verifier" / version, "git_distribution.py", raw)
    store = home / "releases/fixture"
    # The independently verified bare repo contains no external object stores,
    # unsafe paths or remotes. Copy rather than sharing link-backed state.
    source = pilot.absolute(p["store"])
    shutil.copytree(source / "repository", store / "repository")
    _write(store, "git-pin.json", pilot.bounded_bytes(source / "git-pin.json", 4096))
    config = {"schemaVersion": "0.1.0", "installationStrategy": "tracked",
              "manager": p["operator"], "activationPolicy": {"scope": "workspace",
              "defaultEnabled": False, "allowPersonalActivation": True}}
    _write(stage / ".framework", "project-config.json", pilot.canonical(config))
    for name, data in _documents(p["docs"]).items():
        _write(stage / "project-context", name, data)
    _write(stage, ".gitignore", (HERE / "shared_installation_gitignore.txt").read_bytes())
    _write(stage, ".gitattributes", b".framework/** -text !eol\n")
    op = verify_operator(stage, approved=p["operator"], store=store)
    if p["mode"] == "framework":
        _stage(stage / ".framework/installed", p["components"], op["payloads"])
        _write(stage, "AGENTS.md", AGENT)
        check = readiness(stage, approved=p["operator"], store=store)
        pilot.require(check["activation"]["state"] == "setup-required", "Unexpected activation")
    else:
        validator = pilot.trusted_helper("context_validator")
        ops = pilot.trusted_helper("context_operations")
        api = pilot.trusted_helper("context_trust")
        snap = ops.validate_local_minimum(validator, stage)
        origin = snap["contract"]["origin"]
        api.verify_context(pilot, snap, op["trust"], origin["coreVersion"], origin["registrySha256"])
    # Check all approved inputs again before exposing the root.
    pilot.require(plan(parent, target, **opts) == p, "Fresh setup inputs changed during staging")
    for directory, _, _ in __import__("os").walk(stage, topdown=False):
        pilot.sync_directory(Path(directory))
    rename_noreplace(stage, target)
    pilot.sync_directory(parent)
    final_store = target / ".framework/manager/releases/fixture"
    if p["mode"] == "framework":
        ready = readiness(target, approved=p["operator"], store=final_store)
        pilot.require(ready["activation"]["state"] == "setup-required", "Unexpected activation readback")
    else:
        verify_operator(target, approved=p["operator"], store=final_store)
        pilot.require(not (target / ".framework/installed").exists() and not (target / "AGENTS.md").exists(),
                      "Context-only must not install Core or Agent instructions")
    return {"result": "fresh-setup-verified", "mode": p["mode"], "project": str(target),
            "scope": "source-disposable-only"}
