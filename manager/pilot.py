"""Local-only deterministic helper for explicitly approved pilot installs/direct updates.

Not a production release verifier. No networking, scripts, migration, removal or Core upgrade.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
import uuid

VERSION = "0.1.0"
ID = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
STABLE = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\Z")
SEGMENT = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*\Z")
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {
    f"{p}{n}" for p in ("COM", "LPT") for n in range(1, 10)
}
MANIFEST = "manifest.json"
LOCK = "framework.lock.json"
MARKER = ".operation-in-progress"


class PilotError(Exception):
    pass


def require(ok, message):
    if not ok:
        raise PilotError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reject_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    safe_chain(path)
    require(path.is_file(), f"Not a regular file: {path}")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_pairs,
                      parse_constant=lambda value: require(False, f"Invalid JSON: {value}"))


def safe_chain(path):
    # Use lexical absolute paths; do not resolve symlinks before checking them.
    for item in reversed((path, *path.parents)):
        try:
            info = item.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and
                not (getattr(info, "st_file_attributes", 0) & 0x400),
                f"Symlink/reparse point not supported: {item}")


def absolute(path):
    result = Path(os.path.abspath(path))
    safe_chain(result)
    return result


def relative_path(value):
    require(isinstance(value, str) and bool(value), "Invalid relative path")
    for segment in value.split("/"):
        require(SEGMENT.fullmatch(segment) and not segment.endswith(".")
                and segment.split(".")[0].upper() not in RESERVED,
                f"Unsafe payload path: {value}")
    return value


def stable(value):
    require(isinstance(value, str) and STABLE.fullmatch(value),
            f"Unsupported version in local pilot (stable x.y.z only): {value}")
    return tuple(map(int, value.split(".")))


def compatible(version, constraint):
    v = stable(version)
    require(isinstance(constraint, str), "Version constraint must be string")
    if STABLE.fullmatch(constraint):
        return version == constraint
    match = re.fullmatch(r">=([^ ]+) <([^ ]+)", constraint)
    require(match is not None, f"Unsupported constraint: {constraint}")
    lo, hi = map(stable, match.groups())
    require(lo < hi, f"Invalid interval: {constraint}")
    return lo <= v < hi


def keys(value, required, optional=()):
    require(isinstance(value, dict), "Expected JSON object")
    require(set(required) <= value.keys() <= set(required) | set(optional),
            f"Missing/unsupported fields: {sorted(set(required)-value.keys())}; "
            f"{sorted(value.keys()-set(required)-set(optional))}")


def identifiers(values, label, nonempty=False):
    require(isinstance(values, list) and (not nonempty or values),
            f"{label} must be a list")
    require(all(isinstance(v, str) and ID.fullmatch(v) for v in values),
            f"Invalid {label}")
    require(len(set(values)) == len(values), f"Duplicate {label}")


def paths(values):
    require(isinstance(values, list) and values, "Payload must be nonempty")
    for value in values:
        relative_path(value)
    normalized = [v.casefold() for v in values]
    require(len(set(normalized)) == len(values), "Duplicate/case-colliding path")
    # Reject file/directory prefix collisions, including differing directory case.
    prefixes = {}
    for value in values:
        parts = value.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            prior = prefixes.setdefault(prefix.casefold(), prefix)
            require(prior == prefix, f"Case-colliding directory: {prefix}")
    for value in normalized:
        require(not any(value.startswith(other + "/") for other in normalized),
                f"File/directory collision: {value}")


def package(root):
    safe_chain(root)
    require(root.is_dir(), f"Package directory missing: {root}")
    core = (root / "core.json").exists()
    module = (root / "module.json").exists()
    require(core != module, "Expected exactly one core.json or module.json")
    filename = "core.json" if core else "module.json"
    m = read_json(root / filename)
    if core:
        keys(m, ("kind", "id", "version", "contractVersion", "entryPoint", "payload"))
        require(m["kind"] == m["id"] == "core", "Invalid Core identity")
        links = [filename, m["entryPoint"]]
    else:
        # Narrow profile of ARC-003: unsupported optional config/AI/checks/extensions
        # and nonempty migrations/shared schema dependencies fail closed.
        keys(m, ("contractVersion", "id", "name", "version", "description",
                 "classification", "capabilities", "documents", "compatibility",
                 "payload", "artifacts", "update"))
        require(isinstance(m["id"], str) and ID.fullmatch(m["id"]) and
                m["id"] not in ("core", "manager"), "Invalid/reserved module ID")
        for field in ("name", "description"):
            require(isinstance(m[field], str) and m[field].strip(), f"Invalid {field}")
        identifiers([m["classification"]], "classification")
        identifiers(m["capabilities"], "capabilities", True)
        d = m["documents"]
        keys(d, ("readme", "entryPoint", "changelog", "rules", "validation"))
        require(isinstance(d["rules"], list) and d["rules"], "Rules required")
        links = [filename, d["readme"], d["entryPoint"], d["changelog"],
                 d["validation"], *d["rules"]]
        c = m["compatibility"]
        keys(c, ("core",), ("schemas",))
        compatible("0.0.0", c["core"])  # validates grammar even if not compatible
        require(c.get("schemas", []) == [], "Shared schema installation unsupported")
        require(isinstance(m["artifacts"], list), "Artifacts must be list")
        types = set()
        for artifact in m["artifacts"]:
            keys(artifact, ("type", "definitionPath"), ("schemaPath",))
            t = artifact["type"]
            require(isinstance(t, str) and t.startswith(m["id"] + ".")
                    and ID.fullmatch(t.split(".", 1)[1]) and t not in types,
                    "Invalid or duplicate owned artifact type")
            types.add(t)
            links.append(artifact["definitionPath"])
            if "schemaPath" in artifact:
                links.append(artifact["schemaPath"])
        u = m["update"]
        keys(u, ("directFrom", "migrations"))
        require(u["migrations"] == [], "Migration unsupported in local pilot")
        require(isinstance(u["directFrom"], list), "directFrom must be list")
        require(all(isinstance(x, str) for x in u["directFrom"]), "Invalid directFrom")
        require(len(set(u["directFrom"])) == len(u["directFrom"]), "Duplicate directFrom")
        for constraint in u["directFrom"]:
            compatible("0.0.0", constraint)
    require(m["contractVersion"] == VERSION, "Unsupported contractVersion")
    stable(m["version"])
    paths(m["payload"])
    for link in links:
        relative_path(link)
        require(link in m["payload"], f"Undeclared payload reference: {link}")
    hashes = {}
    for name in m["payload"]:
        f = root / name
        safe_chain(f)
        require(f.is_file(), f"Missing/non-regular payload: {name}")
        hashes[name] = file_hash(f)
    return {"kind": "core" if core else "module", "id": m["id"],
            "version": m["version"], "manifest": m, "files": hashes,
            "digest": digest(hashes), "source": str(root)}


def payload_root(framework, component):
    return (framework / "core" if component == "core"
            else framework / "modules" / component)


def actual_tree(root, expected):
    safe_chain(root)
    require(root.is_dir(), f"Missing managed directory: {root}")
    files = set()
    allowed_dirs = {"/".join(p.split("/")[:i]) for p in expected
                    for i in range(1, len(p.split("/")))}
    for base, dirs, names in os.walk(root, followlinks=False):
        for name in dirs:
            path = Path(base) / name
            safe_chain(path)
            require(path.relative_to(root).as_posix() in allowed_dirs,
                    f"Unknown managed directory: {path}")
        for name in names:
            path = Path(base) / name
            safe_chain(path)
            require(path.is_file(), f"Non-regular file: {path}")
            files.add(path.relative_to(root).as_posix())
    require(files == set(expected), f"Managed file set drift: {root}")
    for name, checksum in expected.items():
        require(file_hash(root / name) == checksum, f"Managed file drift: {root / name}")


def state(project, allow_marker=False):
    safe_chain(project)
    require(project.is_dir(), "Target project must be existing directory")
    fw = project / ".framework"
    safe_chain(fw)
    if not fw.exists():
        return {}, None
    require(fw.is_dir(), ".framework is not directory")
    for name in ("core", "modules", "history", MANIFEST, LOCK, MARKER):
        safe_chain(fw / name)
    if not allow_marker:
        require(not (fw / MARKER).exists(), "Unfinished operation; inspect manually")
    mf, lf = fw / MANIFEST, fw / LOCK
    if not mf.exists() and not lf.exists():
        require(set(x.name for x in fw.iterdir()) <= ({MARKER} if allow_marker else set()),
                "Unrecognized .framework contents; refuse adoption")
        return {}, None
    require(mf.is_file() and lf.is_file(), "Manifest/lock pair incomplete")
    desired, locked = read_json(mf), read_json(lf)
    keys(desired, ("formatVersion", "components"))
    keys(locked, ("formatVersion", "components"))
    require(desired["formatVersion"] == locked["formatVersion"] == VERSION,
            "Unsupported project state")
    comps = locked["components"]
    require(isinstance(comps, dict) and "core" in comps, "Missing installed Core")
    require(isinstance(desired["components"], dict), "Invalid desired components")
    pins = {}
    for cid, entry in comps.items():
        require(cid == "core" or (ID.fullmatch(cid) and cid != "manager"), "Invalid locked ID")
        keys(entry, ("kind", "version", "source", "digest", "files"))
        require(entry["kind"] == ("core" if cid == "core" else "module"), "Locked kind mismatch")
        stable(entry["version"])
        require(isinstance(entry["files"], dict), "Invalid locked hashes")
        paths(list(entry["files"]))
        require(all(isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v)
                    for v in entry["files"].values()), "Invalid locked digest")
        require(digest(entry["files"]) == entry["digest"], "Lock digest mismatch")
        root = payload_root(fw, cid)
        actual_tree(root, entry["files"])
        installed = package(root)
        require(installed["id"] == cid and installed["version"] == entry["version"]
                and installed["files"] == entry["files"], "Installed manifest mismatch")
        if cid != "core":
            require(compatible(comps["core"]["version"], installed["manifest"]["compatibility"]["core"]),
                    f"Installed Core incompatible with {cid}")
        pins[cid] = entry["version"]
    require(desired["components"] == pins, "Desired state differs from verified lock")
    if (fw / "modules").exists():
        require((fw / "modules").is_dir(), "modules is not directory")
        require({p.name for p in (fw / "modules").iterdir()} == set(comps) - {"core"},
                "Unknown managed module directory")
    return comps, digest({"manifest": file_hash(mf), "lock": file_hash(lf)})


def make_plan(project, source, allow_marker=False):
    require(not (source == project or project in source.parents and
                 (project / ".framework") in (source, *source.parents)),
            "Source cannot be the target or its managed installation")
    comps, before = state(project, allow_marker)
    pkg = package(source)
    cid = pkg["id"]
    old = comps.get(cid)
    if pkg["kind"] == "module":
        require("core" in comps, "Install Core explicitly first")
        require(compatible(comps["core"]["version"], pkg["manifest"]["compatibility"]["core"]),
                "Installed Core incompatible")
    target = payload_root(project / ".framework", cid)
    safe_chain(target)
    if old is None:
        require(not target.exists(), "Unowned target already exists")
        action = "install"
    elif old["version"] == pkg["version"]:
        require(old["digest"] == pkg["digest"], "Same version has different payload")
        action = "no-op"
    else:
        require(cid != "core", "Core upgrade unsupported")
        require(stable(old["version"]) < stable(pkg["version"]), "Downgrade unsupported")
        matches = [r for r in pkg["manifest"]["update"]["directFrom"]
                   if compatible(old["version"], r)]
        require(len(matches) == 1, "Missing/ambiguous direct update path")
        action = "update"
    oldfiles = old["files"] if old else {}
    changes = {p: ("create" if p not in oldfiles else "remove" if p not in pkg["files"]
                   else "replace") for p in sorted(set(oldfiles) | set(pkg["files"]))
               if oldfiles.get(p) != pkg["files"].get(p)}
    plan = {"managerVersion": VERSION, "project": str(project), "source": str(source),
            "component": cid, "fromVersion": old["version"] if old else None,
            "toVersion": pkg["version"], "sourceDigest": pkg["digest"],
            "beforeStateDigest": before, "action": action, "payloadChanges": changes,
            "destination": target.relative_to(project).as_posix(),
            "directorySwap": action != "no-op", "payloadFiles": pkg["files"],
            "metadataWrites": [] if action == "no-op" else
            [MANIFEST, LOCK, "history/<operation-id>.json"],
            "limitations": "Local trusted source only; review source/content/criteria; "
                           "no scripts, project-data migration or crash recovery"}
    plan["planDigest"] = digest(plan)
    return plan, comps, pkg


def write_json(path, value):
    path.write_bytes(canonical(value) + b"\n")


def apply(project, source, approved):
    plan, comps, pkg = make_plan(project, source)
    require(plan["planDigest"] == approved, "Plan changed or approval digest incorrect")
    if plan["action"] == "no-op":
        return {"result": "no-op", "plan": plan}
    fw = project / ".framework"
    created_fw = not fw.exists()
    fw.mkdir(exist_ok=True)
    marker = fw / MARKER
    try:
        with marker.open("x", encoding="utf-8") as f:
            f.write(approved)
    except Exception:
        # Existing marker belongs to another operation; never remove it.
        raise
    stage = None
    target = payload_root(fw, pkg["id"])
    backup = None
    installed_new = False
    saved = {}
    metadata_started = False
    created_dirs = []
    journal = None
    keep_evidence = False
    try:
        # Recheck with marker acquired; no staged/managed writes yet.
        current, comps, pkg = make_plan(project, source, allow_marker=True)
        require(current["planDigest"] == approved, "State changed before apply")
        for n in (MANIFEST, LOCK):
            p = fw / n
            saved[n] = p.read_bytes() if p.exists() else None
        stage = Path(tempfile.mkdtemp(prefix=".pilot-stage-", dir=fw))
        new = stage / "new"
        new.mkdir()
        for name in pkg["files"]:
            src = source / name
            safe_chain(src)
            dst = new / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        actual_tree(new, pkg["files"])
        if not target.parent.exists():
            target.parent.mkdir()
            created_dirs.append(target.parent)
        safe_chain(target)
        if target.exists():
            backup = stage / "old"
            os.replace(target, backup)
        os.replace(new, target)
        installed_new = True
        comps[pkg["id"]] = {k: pkg[k] for k in ("kind", "version", "source", "digest", "files")}
        desired = {"formatVersion": VERSION, "components": {k: v["version"] for k, v in comps.items()}}
        locked = {"formatVersion": VERSION, "components": comps}
        write_json(stage / MANIFEST, desired)
        write_json(stage / LOCK, locked)
        metadata_started = True
        os.replace(stage / MANIFEST, fw / MANIFEST)
        os.replace(stage / LOCK, fw / LOCK)
        state(project, allow_marker=True)
        history = fw / "history"
        safe_chain(history)
        if not history.exists():
            history.mkdir()
            created_dirs.append(history)
        require(history.is_dir(), "Invalid history directory")
        journal = history / (uuid.uuid4().hex + ".json")
        with journal.open("x", encoding="utf-8") as f:
            json.dump({"result": "payload-and-state-verified",
                       "plan": plan, "domainCriteria": "not-run"}, f, indent=2)
        result = {"result": "payload-and-state-verified", "plan": plan,
                  "journal": str(journal), "domainCriteria": "not-run"}
    except Exception as exc:
        try:
            if journal is not None and journal.exists():
                journal.unlink()
            if installed_new:
                # Move only transaction-owned candidate into the private staging area.
                os.replace(target, stage / "failed-new")
            if backup is not None and backup.exists():
                os.replace(backup, target)
            if metadata_started:
                for n, data in saved.items():
                    p = fw / n
                    if data is None:
                        if p.exists():
                            p.unlink()
                    else:
                        temp = stage / ("restore-" + n)
                        temp.write_bytes(data)
                        os.replace(temp, p)
            for d in reversed(created_dirs):
                if d.exists():
                    d.rmdir()
        except Exception as recovery:
            keep_evidence = True
            raise PilotError(f"Recovery required; preserve {marker} and {stage}: "
                             f"{exc}; rollback error: {recovery}") from recovery
        raise PilotError(f"Apply failed; attempted rollback of transaction-owned changes: {exc}") from exc
    finally:
        if not keep_evidence:
            try:
                if stage is not None:
                    shutil.rmtree(stage)
                marker.unlink()
                if created_fw and not any(fw.iterdir()):
                    fw.rmdir()
            except Exception as cleanup:
                raise PilotError(f"Cleanup incomplete; inspect {fw}: {cleanup}") from cleanup
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("plan", "apply", "status"))
    parser.add_argument("--project", required=True)
    parser.add_argument("--package")
    parser.add_argument("--approve")
    args = parser.parse_args()
    try:
        project = absolute(args.project)
        if args.operation == "status":
            comps, stamp = state(project)
            result = {"result": "verified-managed-state" if comps else "not-installed",
                      "components": {k: v["version"] for k, v in comps.items()},
                      "stateDigest": stamp, "domainCriteria": "not-run"}
        else:
            require(args.package, "--package is required")
            source = absolute(args.package)
            if args.operation == "plan":
                result = make_plan(project, source)[0]
            else:
                require(args.approve, "--approve digest is required")
                result = apply(project, source, args.approve)
        print(json.dumps(result, indent=2, ensure_ascii=True))
        return 0
    except (PilotError, OSError, ValueError, TypeError, KeyError) as exc:
        print(f"Blocked/failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
