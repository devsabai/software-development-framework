"""DEC-071 new-layout candidate transaction for exact existing release fixtures.

Scope: fresh installed tree or explicit additive/update selection after trusted
operator/Context preparation. Never migrate a historical layout. This is not a
released operator. Retain before/aborted trees in machine-local recovery.
"""
from contextlib import contextmanager
from pathlib import Path
import os
import re
import tempfile
import uuid

import pilot
from platform_operations import rename_noreplace
from shared_installation import layout_root, inspect_payload, verify_operator

OP = re.compile(r"[0-9a-f]{32}\Z")
TERMINAL = {"committed", "aborted", "rolled-back"}
PHASES = TERMINAL | {"staging", "prepared", "applying", "rolling-back"}


def _root(project):
    return layout_root(project) / "manager/recovery/layout"


def _identity(project):
    v = pilot.trusted_helper("context_validator")
    ops = pilot.trusted_helper("context_operations")
    return ops.root_id(v, project)


def _tree(path):
    pilot.safe_chain(path)
    if not path.exists():
        return None
    comps, manifest, lock = inspect_payload(path)
    return {"components": comps, "manifestSha256": manifest, "lockSha256": lock}


def _stamp(comps):
    hashes = pilot.metadata_hashes(pilot.portable_metadata(comps))
    return {"components": comps, "manifestSha256": hashes[pilot.MANIFEST],
            "lockSha256": hashes[pilot.LOCK]}


def _journal(path, project):
    pilot.safe_chain(path)
    pilot.require(path.is_dir() and OP.fullmatch(path.name), "Unknown layout recovery entry")
    j = pilot.parse_strict(pilot.bounded_bytes(path / "journal.json", 4 * 1024 * 1024))
    pilot.keys(j, ("operationId", "phase", "plan", "journalDigest"))
    pilot.require(j["journalDigest"] == pilot.digest({k: v for k, v in j.items() if k != "journalDigest"}),
                  "Layout journal digest mismatch")
    p = j["plan"]
    pilot.require(j["operationId"] == path.name and j["phase"] in PHASES and
                  p["rootIdentity"] == _identity(project) and
                  p["planDigest"] == pilot.digest({k: v for k, v in p.items() if k != "planDigest"}),
                  "Foreign or invalid layout journal")
    pilot.require({x.name for x in path.iterdir()} <=
                  {"journal.json", "candidate", "before", "discarded"},
                  "Unknown transaction evidence; preserve for review")
    return j


def _write(path, j, phase):
    pilot.require(phase in PHASES, "Invalid phase")
    j["phase"] = phase
    j["journalDigest"] = pilot.digest({k: v for k, v in j.items() if k != "journalDigest"})
    pilot.durable(path / "journal.json", pilot.canonical(j) + b"\n")


def _guard(project, *, allow_pending=False):
    fw = layout_root(project)
    for parent, names in ((project, {".project-context-operation"}),
                          (fw, {pilot.MARKER, "transactions"})):
        if parent.exists():
            pilot.require(not any(x.name.casefold() in names or
                                  x.name.casefold().startswith(".pc-marker-")
                                  for x in parent.iterdir()),
                          "Historical or Context recovery evidence requires review")
    home = fw / "manager"
    recovery = home / "recovery"
    pilot.safe_chain(recovery)
    if recovery.exists():
        pilot.require(recovery.is_dir() and {p.name for p in recovery.iterdir()} <= {"layout"},
                      "Unrecognized recovery scope; do not bypass")
    staging = home / "staging"
    pilot.safe_chain(staging)
    pilot.require(not staging.exists() or (staging.is_dir() and not any(staging.iterdir())),
                  "Unresolved local staging")
    root = _root(project)
    pilot.safe_chain(root)
    pending = []
    if root.exists():
        pilot.require(root.is_dir(), "Invalid layout recovery root")
        for item in root.iterdir():
            if item.name == "writer.lock":
                pilot.safe_chain(item)
                pilot.require(item.is_file() and item.stat().st_size == 1,
                              "Invalid writer lock")
                continue
            j = _journal(item, project)
            if j["phase"] not in TERMINAL:
                pending.append((item, j))
    pilot.require(len(pending) <= 1, "Multiple unresolved layout transactions")
    pilot.require(allow_pending or not pending, "Layout recovery required")
    return pending


def assert_idle(project):
    _guard(pilot.absolute(project))


def _git_policy(project):
    if not pilot.git_root(project):
        return
    forbidden = (".workspace/", ".framework-manager/", ".framework/manager/releases/",
                 ".framework/manager/packages/", ".framework/manager/staging/",
                 ".framework/manager/recovery/", ".framework/manager/plans/",
                 ".framework/manager/verification/")
    pilot.require(not any(any(n.casefold().startswith(p) or n.casefold() == p[:-1]
                              for p in forbidden) for n in pilot.git_records(project)),
                  "Tracked local operational state")
    for prefix in forbidden:
        if prefix == ".framework-manager/":
            continue
        ignored = pilot.git_bytes(project, "check-ignore", "--no-index", "--",
                                  prefix + "mfm-probe", allow_fail=True)
        pilot.require(ignored is not None and bool(ignored.strip()), "Missing local Git exclusion: " + prefix)


@contextmanager
def writer(project):
    root = _root(project)
    for p in (root.parent, root):
        pilot.safe_chain(p)
        p.mkdir(exist_ok=True)
        pilot.safe_chain(p)
        pilot.require(p.is_dir(), "Unsafe local recovery directory")
    lock = root / "writer.lock"
    pilot.safe_chain(lock)
    try:
        with lock.open("xb") as f:
            f.write(b"1")
            f.flush()
            os.fsync(f.fileno())
        pilot.sync_directory(root)
    except FileExistsError:
        pass
    pilot.require(lock.is_file() and lock.stat().st_size == 1, "Invalid writer lock")
    with pilot.transaction_lock(root):
        yield root


def _context(project, core, trust):
    gate = pilot.trusted_helper("context_gate")
    v = pilot.trusted_helper("context_validator")
    ops = pilot.trusted_helper("context_operations")
    api = pilot.trusted_helper("context_trust")
    return gate.snapshot(pilot, v, ops, api, project, core, trust)


def _admit(operator, selection):
    pilot.require(isinstance(selection, dict) and "core" in selection,
                  "Explicit selection must include Core")
    trust = operator["trust"]
    result = {}
    for cid, pin in selection.items():
        pilot.require(cid in pilot.RELEASE_KINDS and cid != "manager", "Unsupported component")
        pilot.keys(pin, ("version", "registrySha256"))
        ver, anchor = pin["version"], pin["registrySha256"]
        stores = [s for s, a in trust if a == anchor]
        pilot.require(len(stores) == 1, "Independent component anchor missing")
        row = pilot.trust_rows(stores[0], anchor).get((cid, ver))
        pilot.require(row is not None and (cid, ver) in operator["payloads"],
                      "Exact selected release unavailable")
        manifest = pilot.release_manifest(stores[0], row)
        result[cid] = pilot.trusted_entry(cid, {
            "kind": row["kind"], "version": ver, "digest": row["payloadDigest"],
            "files": manifest["files"]}, trust, anchor)
    for cid, entry in result.items():
        if cid == "core":
            continue
        descriptor = "publishing.json" if cid == pilot.PUBLISHER else "module.json"
        d = pilot.parse_strict(operator["payloads"][cid, entry["version"]][descriptor])
        pilot.require(pilot.compatible(result["core"]["version"], d["compatibility"]["core"]),
                      "Incompatible selected Core")
    return result


def plan(project, *, approved, store, selection):
    project = pilot.absolute(project)
    assert_idle(project)
    marker = project / ".workspace/config/.activation-in-progress"
    pilot.safe_chain(marker)
    pilot.require(not marker.exists(), "Interrupted personal activation; reconcile before layout changes")
    _git_policy(project)
    operator = verify_operator(project, approved=approved, store=store)
    installed = layout_root(project) / "installed"
    before = _tree(installed)
    comps = _admit(operator, selection)
    if before is not None:
        prior = before["components"]
        pilot.trusted_components(prior, operator["trust"])
        pilot.require(set(prior) <= set(comps), "Uninstall is outside this candidate")
        for cid, entry in prior.items():
            target = comps[cid]
            if entry == target:
                continue
            pilot.require(pilot.stable(target["version"]) > pilot.stable(entry["version"]),
                          "Downgrade or changed same-version identity blocked")
            desc = "core.json" if cid == "core" else (
                "publishing.json" if cid == pilot.PUBLISHER else "module.json")
            d = pilot.parse_strict(operator["payloads"][cid, target["version"]][desc])
            pilot.require(any(pilot.compatible(entry["version"], c)
                              for c in d.get("update", {}).get("directFrom", [])),
                          "Unsupported transition; no implicit migration")
    context = _context(project, comps["core"], operator["trust"])
    after = _stamp(comps)
    p = {"schemaVersion": "0.1.0", "rootIdentity": _identity(project),
         "before": before, "after": after, "selection": selection,
         "operator": approved, "store": str(pilot.absolute(store)),
         "contextGate": context, "action": "no-op" if before == after else "install-tree"}
    return {**p, "planDigest": pilot.digest(p)}


def _rename(src, dst):
    pilot.safe_chain(src)
    pilot.safe_chain(dst)
    pilot.require(src.is_dir() and not dst.exists(), "Directory publication conflict")
    rename_noreplace(src, dst)
    pilot.sync_directory(src.parent)
    pilot.sync_directory(dst.parent)


def _stage(path, comps, payloads):
    path.mkdir()
    for cid, entry in comps.items():
        for name, data in payloads[cid, entry["version"]].items():
            p = pilot.payload_root(path, cid) / name
            p.parent.mkdir(parents=True, exist_ok=True)
            pilot.safe_chain(p)
            with p.open("xb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
    for name, data in pilot.portable_metadata(comps).items():
        with (path / name).open("xb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
    for directory, _, _ in os.walk(path, topdown=False):
        pilot.sync_directory(Path(directory))
    pilot.sync_directory(path.parent)


def apply(project, p, *, approved_digest):
    """Exact approved candidate plan. Never call on the real Project in MFM-02–06."""
    project = pilot.absolute(project)
    pilot.require(approved_digest == p["planDigest"], "Exact approval required")
    options = dict(approved=p["operator"], store=p["store"], selection=p["selection"])
    pilot.require(plan(project, **options) == p, "Stale layout plan")
    if p["action"] == "no-op":
        return {"result": "no-op", "state": p["after"]}
    with writer(project) as root:
        pilot.require(plan(project, **options) == p, "Layout plan changed under lock")
        # Probe native same-volume directory no-replace, before a journal or live rename.
        with tempfile.TemporaryDirectory(prefix=".mfm-probe-", dir=root) as probe:
            a, b = Path(probe) / "a", Path(probe) / "b"
            a.mkdir()
            b.mkdir()
            try:
                rename_noreplace(a, b)
            except FileExistsError:
                pass
            else:
                raise pilot.PilotError("No-replace conflict")
            pilot.require(a.is_dir() and b.is_dir(), "Directory probe altered conflict targets")
            c = Path(probe) / "c"
            _rename(a, c)
            pilot.require(c.is_dir(), "Directory capability probe failed")
        op = root / uuid.uuid4().hex
        op.mkdir()
        j = {"operationId": op.name, "phase": "staging", "plan": p}
        _write(op, j, "staging")
        operator = verify_operator(project, approved=p["operator"], store=p["store"])
        stage = op / "candidate"
        _stage(stage, p["after"]["components"], operator["payloads"])
        pilot.require(_tree(stage) == p["after"], "Staged exact payload mismatch")
        _write(op, j, "prepared")
        installed = layout_root(project) / "installed"
        pilot.require(_tree(installed) == p["before"], "Installed state changed")
        pilot.require(_context(project, p["after"]["components"]["core"], operator["trust"])
                      == p["contextGate"], "Context changed")
        _git_policy(project)
        _write(op, j, "applying")
        if p["before"] is not None:
            _rename(installed, op / "before")
        _rename(stage, installed)
        pilot.require(_tree(installed) == p["after"], "Installed readback failed")
        pilot.require(_context(project, p["after"]["components"]["core"], operator["trust"])
                      == p["contextGate"], "Context changed during installation")
        _write(op, j, "committed")
        return {"result": "committed", "operationId": op.name, "state": p["after"]}


def recover_plan(project, *, approved, store):
    """Only rollback/abort; preserve all observed staged and previous bytes."""
    project = pilot.absolute(project)
    pending = _guard(project, allow_pending=True)
    pilot.require(len(pending) == 1, "No unresolved layout transaction")
    op, j = pending[0]
    p = j["plan"]
    pilot.require(p["operator"] == approved and p["store"] == str(pilot.absolute(store)),
                  "Recovery operator/store differ from independent approval")
    operator = verify_operator(project, approved=approved, store=store)
    for state in (p["before"], p["after"]):
        if state is not None:
            pilot.trusted_components(state["components"], operator["trust"])
    installed = layout_root(project) / "installed"
    live = _tree(installed)
    backup = _tree(op / "before")
    discarded = _tree(op / "discarded")
    # Partial staging is allowed before any live changes; retain it for review.
    stage = None
    if (op / "candidate").exists() and j["phase"] != "staging":
        stage = _tree(op / "candidate")
        pilot.require(stage == p["after"], "Staged payload conflict")
    pilot.require(live is None or live in (p["before"], p["after"]),
                  "Live layout conflict; preserve manual changes")
    pilot.require(backup is None or backup == p["before"], "Backup conflict")
    pilot.require(discarded is None or discarded == p["after"], "Discarded tree conflict")
    if p["before"] is not None and live != p["before"]:
        pilot.require(backup == p["before"], "Exact previous layout unavailable")
    if j["phase"] == "staging":
        pilot.require(live == p["before"] and backup is None and discarded is None,
                      "Unexpected live writes during staging")
    q = {"operationId": op.name, "journalDigest": j["journalDigest"],
         "rootIdentity": _identity(project), "live": live, "backup": backup,
         "discarded": discarded, "stage": stage, "action": "rollback"}
    return {**q, "recoveryDigest": pilot.digest(q)}


def recover(project, q, *, approved, store, approved_digest):
    project = pilot.absolute(project)
    pilot.require(approved_digest == q["recoveryDigest"], "Separate recovery approval required")
    pilot.require(recover_plan(project, approved=approved, store=store) == q, "Stale recovery plan")
    with writer(project) as root:
        pilot.require(recover_plan(project, approved=approved, store=store) == q, "Recovery state changed under lock")
        op = root / q["operationId"]
        j = _journal(op, project)
        p = j["plan"]
        installed = layout_root(project) / "installed"
        if j["phase"] == "staging":
            # Partial staged bytes may be unreadable; preserve them as aborted evidence.
            _write(op, j, "aborted")
            return {"result": "aborted", "operationId": op.name}
        _write(op, j, "rolling-back")
        if q["live"] == p["after"] and q["live"] != p["before"]:
            pilot.require(q["discarded"] is None, "Unexpected rollback target")
            _rename(installed, op / "discarded")
        if p["before"] is not None and _tree(installed) is None:
            _rename(op / "before", installed)
        pilot.require(_tree(installed) == p["before"], "Rollback readback mismatch")
        _write(op, j, "rolled-back")
        return {"result": "rolled-back", "operationId": op.name}
