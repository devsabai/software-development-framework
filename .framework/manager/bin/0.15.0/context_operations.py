"""Read-only source-development Context planner.

Used by the source candidate CLI with separate durable apply/recovery and
coordination. No write authority, release, or actual installation is implied.
"""
import hashlib
import os
from pathlib import Path
import stat

# These are explicitly supplied trusted modules from the Manager distribution,
# never dynamically loaded from the candidate or the Project.
MARKER = ".project-context-operation"
MAX_FILES = 1000
MAX_BYTES = 32 * 1024 * 1024
TERMINAL = {"committed", "rolled-back", "aborted"}
OPERATOR_FILES = (
    "pilot.py", "manager.json", "README.md", "migrations.py", "style_contract.py",
    "context_validator.py", "context_trust.py", "context_operations.py",
    "context_transaction.py", "context_gate.py", "managed_coordination.py",
    "platform_operations.py",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def directory(v, value):
    root = Path(os.path.abspath(value))
    for p in reversed((root, *root.parents)):
        require(stat.S_ISDIR(v.safe_stat(p).st_mode), "PC-E04: Unsafe directory")
    return root


def root_id(v, root):
    info = v.safe_stat(root)
    require(stat.S_ISDIR(info.st_mode) and info.st_ino != 0,
            "PC-E04: Root identity unavailable")
    return {"path": str(root), "device": info.st_dev, "inode": info.st_ino}


def disjoint(*roots):
    for i, a in enumerate(roots):
        for b in roots[i+1:]:
            # Windows Path equality/parent comparison is case insensitive;
            # also conservatively reject casefold aliases on other hosts.
            aa, bb = a.as_posix().casefold(), b.as_posix().casefold()
            require(aa != bb and not aa.startswith(bb.rstrip("/") + "/")
                    and not bb.startswith(aa.rstrip("/") + "/"),
                    "PC-E04: Operation roots must be disjoint")


def project_local_path(v, project, path, role):
    """Existing safe local directory, under the exact role-specific root."""
    project = directory(v, project)
    path = directory(v, path)
    home = project / ".framework-manager"
    expected = home / role
    require(path == expected or expected in path.parents,
            "PC-E04: Manager resource must be within its Project-local role")
    # Check the actual names of every descendant, not only the role root.
    # Path comparisons on Windows alone accept wrong-case aliases.
    parts = path.relative_to(project).parts
    require(parts[:2] == (".framework-manager", role),
            "PC-E04: Manager resource has a noncanonical path")
    v.path_segments("/".join(parts))
    current = project
    for name in parts:
        current = optional_child(v, current, name)
        require(current is not None and stat.S_ISDIR(v.safe_stat(current).st_mode),
                "PC-E04: Missing or aliased Manager directory")
    return current


def operation_roots(project, *roots):
    """Disjoint resource roots; the Project may contain local Manager resources.

    Historical internal fixtures use wholly disjoint roots. Public 0.9 CLI
    separately requires exact local roles and never admits external paths.
    """
    disjoint(*roots)
    home = project / ".framework-manager"
    for root in roots:
        if home in root.parents:
            continue
        disjoint(project, root)


def optional_child(v, parent, name):
    matches = [p.name for p in parent.iterdir() if p.name.casefold() == name.casefold()]
    require(matches in ([], [name]), "PC-E04: Ambiguous path or wrong case")
    return parent / name if matches else None


def locate(v, root, relative):
    path = root
    missing = []
    parts = v.path_segments(relative)
    for i, part in enumerate(parts):
        if missing:
            path = path / part
            if i < len(parts)-1:
                missing.append(path.relative_to(root).as_posix())
            continue
        child = optional_child(v, path, part)
        if child is None:
            path = path / part
            if i < len(parts)-1:
                missing.append(path.relative_to(root).as_posix())
            continue
        path = child
        info = v.safe_stat(path)
        if i < len(parts)-1:
            require(stat.S_ISDIR(info.st_mode), "PC-E04: Unsafe parent")
        else:
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                    "PC-E04: Unsafe mutable file")
    # A final absent file does not appear in directory creation list.
    present = not missing and optional_child(v, path.parent, path.name) is not None
    return present, missing


def read_optional(v, root, relative, limit):
    exists, missing = locate(v, root, relative)
    return (v.bounded_read(root, relative, limit, allow_empty=True) if exists else None), missing


def inventory(v, candidate):
    """Only explicitly staged regular Markdown and the exact index are allowed."""
    require([p.name for p in candidate.iterdir()] == ["project-context"],
            "PC-E04: Candidate must contain only project-context")
    top = candidate / "project-context"
    require(stat.S_ISDIR(v.safe_stat(top).st_mode), "PC-E04: Unsafe candidate")
    result = {}
    stack = [top]
    total = 0
    visited = 0
    while stack:
        folder = stack.pop()
        for path in folder.iterdir():
            visited += 1
            require(visited <= 2 * MAX_FILES, "PC-E02: Candidate inventory limit")
            rel = path.relative_to(candidate).as_posix()
            parts = v.path_segments(rel)
            require(not v.protected_path(parts[1:]), "PC-E04: Protected candidate path")
            info = v.safe_stat(path)
            if stat.S_ISDIR(info.st_mode):
                stack.append(path)
                continue
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                    "PC-E04: Unsafe candidate file")
            require(rel in v.REQUIRED or rel.endswith(".md"),
                    "PC-E04: Unsupported candidate file")
            limit = v.REQUIRED.get(rel, 2 * 1024 * 1024)
            data = v.bounded_read(candidate, rel, limit)
            v.text_bytes(data, limit)
            total += len(data)
            require(len(result) < MAX_FILES and total <= MAX_BYTES,
                    "PC-E02: Candidate byte/file limit")
            result[rel] = data
    require(result, "PC-E02: Empty candidate")
    return result


def operator_identity(engine):
    root = Path(__file__).resolve().parent
    descriptor=engine.parse_strict(engine.bounded_bytes(root/"manager.json",256*1024))
    require(descriptor.get("kind")==descriptor.get("id")=="manager" and
            descriptor.get("version")==engine.VERSION=="0.11.0" and
            isinstance(descriptor.get("payload"),list) and
            len(descriptor["payload"])==len(OPERATOR_FILES) and
            set(descriptor["payload"])==set(OPERATOR_FILES),
            "PC-E03: Operator descriptor/inventory mismatch")
    return engine.digest({n: sha(engine.bounded_bytes(root/n, 2*1024*1024))
                          for n in OPERATOR_FILES})


def project_store(engine, v, root, store):
    identity = root_id(v, root)
    normalized = {**identity, "path": root.as_posix().casefold()}
    return store / engine.digest(normalized)


def assert_idle(engine, v, root, store):
    """Read-only preflight; recovery may inspect external evidence separately."""
    assert_external_idle(engine, v, root, store)
    engine.state(root)  # managed integrity and pending legacy journal checks


def assert_external_idle(engine, v, root, store):
    require(optional_child(v, root, MARKER) is None,
            "PC-E09: Context operation marker present")
    require(not any(p.name.casefold().startswith(".pc-marker-") for p in root.iterdir()),
            "PC-E09: Unresolved common marker staging")
    slot = project_store(engine, v, root, store)
    existing = optional_child(v, store, slot.name)
    if existing is None:
        return
    require(stat.S_ISDIR(v.safe_stat(slot).st_mode), "PC-E09: Unsafe recovery slot")
    for path in slot.iterdir():
        info = v.safe_stat(path)
        if path.name == "writer.lock":
            # Windows mandatory byte-range locking disallows reading the
            # locked byte even from this process's separate read handle.
            # The writer validates content before OS lock acquisition.
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                    and info.st_size == 1,
                    "PC-E09: Invalid coordination lock")
            continue
        require(stat.S_ISDIR(info.st_mode),
                "PC-E09: Unrecognized recovery evidence")
        j = engine.parse_strict(engine.bounded_bytes(path/"journal.json", 4*1024*1024))
        require(j.get("journalDigest") == engine.digest(
            {k: val for k, val in j.items() if k != "journalDigest"}),
            "PC-E09: Journal integrity mismatch")
        plan = j.get("plan", {})
        require(plan.get("project") == root_id(v, root) and
                plan.get("recoveryStore") == str(store) and
                plan.get("planDigest") == engine.digest(
                    {k: val for k, val in plan.items() if k != "planDigest"}) and
                j.get("operationId") == path.name and j.get("phase") in TERMINAL,
                "PC-E09: Unresolved or foreign recovery journal")
        temp = ".pc-marker-" + path.name + ".tmp"
        require(optional_child(v, root, temp) is None,
                "PC-E09: Terminal marker cleanup pending")


def validate_local_index(v, data):
    """Additional 0.9 operator policy; do not change the frozen Core validator."""
    index = v.strict_json(v.text_bytes(data, v.MANIFEST_LIMIT))
    for entry in index["contexts"]:
        paths = [entry["path"]] if entry["mode"] in ("native", "derived") else []
        sources = ([entry["source"]] if entry["mode"] == "referenced" else
                   [obs["source"] for obs in entry.get("sources", [])])
        paths.extend(s["path"] for s in sources if s["kind"] == "repository-file")
        for path in paths:
            v.require(not ({".framework-manager", ".workspace"} &
                           {part.casefold() for part in v.path_segments(path)}) and
                      not path.casefold().startswith(".framework/"),
                      "Local management resources are not Project knowledge", "PC-E04")


def validate_local_documents(v, *documents):
    snapshot = v.validate_documents(*documents)
    validate_local_index(v, documents[1])
    return snapshot


def validate_local_minimum(v, project):
    snapshot = v.validate_minimum(project)
    raw = v.bounded_read(project, "project-context/context.json", v.MANIFEST_LIMIT)
    v.require(sha(raw) == snapshot["requiredFiles"]["project-context/context.json"],
              "Context index changed during local policy validation", "PC-E07")
    validate_local_index(v, raw)
    return snapshot


def make_context_plan(engine, v, trust_api, project, candidate, recovery_store,
                      trust, target_version, repair=False):
    """Return deterministic plan and transient staged bytes; do not mutate.

    Repair is explicit and requires all three proposed minimum files. It binds
    original byte hashes/absences and preserves independently valid identity
    and contract pins; it never guesses an invalid prior identity.
    """
    project, candidate, store = (directory(v, x) for x in
                                  (project, candidate, recovery_store))
    source = Path(__file__).resolve().parent.parent
    # Trust stores may be reused as read-only inputs, never as a recovery store.
    trusted_roots = [directory(v, s) for s, _ in trust]
    operation_roots(project, candidate, store, source)
    for tr in trusted_roots:
        operation_roots(project, candidate, store, tr)
    require(bool(trust), "PC-E03: Explicit trusted registry required")
    assert_idle(engine, v, project, store)
    identity = root_id(v, project)
    staged = inventory(v, candidate)
    old = {}
    absent_dirs = set()
    prior_total = 0
    for name in sorted(set(staged) | set(v.REQUIRED)):
        prior, missing = read_optional(v, project, name,
                                       v.REQUIRED.get(name, 2*1024*1024))
        prior_total += len(prior) if prior is not None else 0
        require(prior_total <= MAX_BYTES, "PC-E02: Existing Context backup byte limit")
        old[name] = prior
        absent_dirs.update(missing)
    before = None
    repair_evidence = None
    existing = any(old[n] is not None for n in v.REQUIRED)
    if existing:
        try:
            require(all(old[n] is not None for n in v.REQUIRED),
                    "PC-E05: Existing minimum incomplete; reviewed repair required")
            before = validate_local_documents(v, *(old[n] for n in v.REQUIRED))
        except (ValueError, v.ContextError):
            require(repair and set(v.REQUIRED)<=set(staged),
                    "PC-E05: Explicit repair with complete proposed minimum required")
            prior_id, prior_pin = None, None
            try:
                prior_id=v.validate_identity(v.text_bytes(
                    old["project-context/project.md"],v.MARKDOWN_LIMIT))
            except v.ContextError:
                pass
            try:
                index=v.strict_json(v.text_bytes(
                    old["project-context/context.json"],v.MANIFEST_LIMIT))
                pin=index["contract"]
                v.verify_pin(pin)
                prior_pin=pin
            except (v.ContextError,KeyError,TypeError):
                pass
            repair_evidence={"priorProjectId":prior_id,"priorContract":prior_pin,
                "priorRequiredFiles":{n:sha(old[n]) if old[n] is not None else None
                                      for n in v.REQUIRED}}
    require(not repair or repair_evidence is not None,
            "PC-E05: Repair requires existing invalid or incomplete minimum")
    overlay = {n: staged.get(n, old[n]) for n in v.REQUIRED}
    snapshot = validate_local_documents(v, *(overlay[n] for n in v.REQUIRED))
    if repair_evidence is not None:
        require(repair_evidence["priorProjectId"] in (None,snapshot["projectId"]) and
                repair_evidence["priorContract"] in (None,snapshot["contract"]),
                "PC-E05: Repair cannot replace independently valid identity or pin")
    if before is not None:
        require(before["projectId"] == snapshot["projectId"],
                "PC-E05: Project identity change requires separate repair")
        require(before["contract"] == snapshot["contract"],
                "PC-E03: Contract pin change requires reviewed migration")
    verified = trust_api.verify_context(engine, snapshot, trust, target_version, trust[0][1])
    # Reject hidden candidate files not registered as native/derived entries.
    index = v.strict_json(overlay["project-context/context.json"].decode("utf-8"))
    allowed = set(v.REQUIRED) | {"project-context/" + e["path"] for e in index["contexts"]
                                if e["mode"] in ("native", "derived")}
    require(set(staged) <= allowed, "PC-E04: Candidate includes unindexed files")
    changes = {name: {"beforeSha256": sha(old[name]) if old[name] is not None else None,
                      "afterSha256": sha(data)}
               for name, data in sorted(staged.items()) if old[name] != data}
    dirs = sorted({d for d in absent_dirs if any(n.startswith(d+"/") for n in changes)},
                  key=lambda x: (x.count("/"), x))
    plan = {"formatVersion": "0.1.0",
            "operation": ("context-no-op" if not changes else
                          "context-create" if not existing else "context-update"),
            "project": identity, "candidate": str(candidate), "recoveryStore": str(store),
            "operatorIdentity": operator_identity(engine),
            "targetCoreRelease": verified["targetCoreRelease"],
            "contextContract": verified["contract"], "projectId": verified["projectId"],
            "fileChanges": changes, "requiredFilesAfter": verified["requiredFiles"],
            "createDirectories": dirs, "trust": engine.trust_binding(trust)}
    if repair_evidence is not None:plan["repair"]=repair_evidence
    plan["planDigest"] = engine.digest(plan)
    require(root_id(v, project) == identity, "PC-E07: Project root changed")
    return plan, {name: staged[name] for name in changes}
