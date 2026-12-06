"""Legacy-to-DEC-071 layout rehearsal, explicitly disposable roots only.

This is not an actual migration operator or T06/T07/T08 acceptance. It rehearses
forward layout publication and byte-exact rollback with a separate copy. The
real Project needs an independent durable backup, exact reviewed new release,
customized handoff files, and separately approved migration/recovery plans.
"""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import types

import pilot
from platform_operations import rename_noreplace
from shared_workflow import readiness

HISTORICAL = {
    "commit": "e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2",
    "registry": "27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51",
    "catalog": "1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600",
    "verifier": "f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12",
    "historical": ["e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624",
                   "07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0"],
}
EDIT_FILES = ("AGENTS.md", ".gitignore", ".gitattributes")
CONTEXT = ("project-context/README.md", "project-context/context.json", "project-context/project.md")


def _hash(raw):
    return hashlib.sha256(raw).hexdigest()


def _root_id(path):
    v = pilot.trusted_helper("context_validator")
    ops = pilot.trusted_helper("context_operations")
    return ops.root_id(v, path)


def _tree(path, *, skip=()):
    path = pilot.absolute(path)
    pilot.require(path.is_dir(), "Expected directory inventory")
    result = {}
    folded = set()
    for directory, dirs, files in os.walk(path, followlinks=False):
        base = Path(directory)
        if base == path:
            dirs[:] = [d for d in dirs if d not in skip]
            files = [f for f in files if f not in skip]
        for name in dirs + files:
            p = base / name
            pilot.safe_chain(p)
            key = p.relative_to(path).as_posix()
            pilot.require(key.casefold() not in folded, "Case collision")
            folded.add(key.casefold())
            if name in dirs:
                pilot.require(p.is_dir(), "Unsafe directory")
                result[key + "/"] = "directory"
            else:
                pilot.require(p.is_file() and p.stat().st_nlink == 1, "Unsafe regular file")
                result[key] = pilot.file_hash(p)
            pilot.require(len(result) <= 20000, "Rehearsal inventory limit")
    return result


def legacy_status(project):
    """Authenticate the historical exact operator before read-only execution."""
    project = pilot.absolute(project)
    home = project / ".framework-manager"
    store = home / "releases/011"
    recovery = home / "recovery"
    verifier = home / "bin/release-verifier/0.11.0/git_distribution.py"
    raw = pilot.bounded_bytes(verifier, 2 * 1024 * 1024)
    h = HISTORICAL
    pilot.require(_hash(raw) == h["verifier"], "Historical verifier differs")
    v = types.ModuleType("mfm_historical_verifier")
    exec(compile(raw, str(verifier), "exec"), v.__dict__)
    _, payloads, count = v.verify(store / "repository", h["commit"], h["registry"], h["catalog"])
    manager = home / "bin/0.11.0"
    expected = {n: _hash(b) for n, b in payloads["manager", "0.11.0"].items()}
    pilot.actual_tree(manager, expected)
    args = [sys.executable, "-B", str(manager / "pilot.py"), "status",
            "--project", str(project), "--recovery-store", str(recovery)]
    for a in [h["registry"], *h["historical"]]:
        args.extend(["--registry-store", str(store), "--registry-sha256", a])
    env = {k: value for k, value in os.environ.items() if not k.upper().startswith("GIT_")}
    result = subprocess.run(args, capture_output=True, env=env, timeout=120)
    pilot.require(result.returncode == 0, "Historical status blocked: " + result.stderr.decode("utf-8", "replace"))
    status = pilot.parse_strict(result.stdout)
    pilot.require(status["readiness"] == "ready" and status["context"] == "pass"
                  and status["recovery"] == "none-observed" and
                  status["gitReleaseIntegrity"] == "verified", "Historical readiness not established")
    return {"stateDigest": status["stateDigest"], "components": status["components"],
            "contextGate": status["contextGate"], "distributionFiles": count}


def _fixture(parent, project, prepared):
    parent, project, prepared = map(pilot.absolute, (parent, project, prepared))
    pilot.require(parent.is_dir() and project.parent == parent and prepared.parent == parent
                  and project != prepared, "Explicit sibling disposable roots required")
    marker = pilot.parse_strict(pilot.bounded_bytes(parent / "mfm-transition-fixture.json", 4096))
    pilot.require(marker == {"scope": "source-disposable-only", "project": project.name,
                             "prepared": prepared.name}, "Disposable transition marker required")
    pilot.require(not (project / "candidates/mfm").exists(), "No development Project transition")
    return parent, project, prepared


def plan(parent, project, prepared, *, approved):
    parent, project, prepared = _fixture(parent, project, prepared)
    old = legacy_status(project)
    store = prepared / ".framework/manager/releases/fixture"
    new = readiness(prepared, approved=approved, store=store)
    pilot.require(new["activation"]["state"] == "setup-required" and
                  new["managerVersion"] == "0.12.0" and new["context"] == "pass",
                  "Prepared target not in expected unconfigured state")
    pilot.require(set(old["components"]) == set(new["components"]), "Unexpected module selection change")
    for n in CONTEXT:
        pilot.require(pilot.file_hash(project / n) == pilot.file_hash(prepared / n),
                      "Context differs between source and target")
    pilot.require(not (parent / "transition-evidence").exists(),
                  "Existing transition evidence must be reconciled")
    p = {"scope": "source-disposable-only", "rootIdentity": _root_id(project),
         "preparedIdentity": _root_id(prepared), "operator": approved,
         "before": old, "after": new["components"],
         "oldFramework": _tree(project / ".framework"),
         "oldManager": _tree(project / ".framework-manager"),
         "newFramework": _tree(prepared / ".framework"),
         "originalFiles": {n: pilot.file_hash(project / n) for n in EDIT_FILES},
         "replacementFiles": {n: pilot.file_hash(prepared / n) for n in EDIT_FILES},
         "preserved": _tree(project, skip=(".framework", ".framework-manager", ".git", ".workspace", *EDIT_FILES))}
    return {**p, "planDigest": pilot.digest(p)}


def _rename(source, destination):
    pilot.safe_chain(source)
    pilot.safe_chain(destination)
    rename_noreplace(source, destination)
    pilot.sync_directory(source.parent)
    pilot.sync_directory(destination.parent)


def _record(evidence, journal, phase):
    journal["phase"] = phase
    journal["journalDigest"] = pilot.digest({k: v for k, v in journal.items() if k != "journalDigest"})
    pilot.durable(evidence / "journal.json", pilot.canonical(journal) + b"\n")


def _preserved(project, p):
    pilot.require(_tree(project, skip=(".framework", ".framework-manager", ".git", ".workspace", *EDIT_FILES))
                  == p["preserved"], "Project-owned data changed")


def apply(parent, project, prepared, p, *, approved_digest):
    parent, project, prepared = _fixture(parent, project, prepared)
    pilot.require(approved_digest == p["planDigest"] and plan(parent, project, prepared, approved=p["operator"]) == p,
                  "Exact disposable transition plan required")
    evidence = parent / "transition-evidence"
    evidence.mkdir()
    journal = {"plan": p, "phase": "staging"}
    _record(evidence, journal, "staging")
    # A copy separate from the later retired live trees; still only same-host
    # fixture evidence, not a real independent backup acceptance.
    for name, expected in ((".framework", p["oldFramework"]), (".framework-manager", p["oldManager"])):
        copy = evidence / ("backup-framework" if name == ".framework" else "backup-manager")
        shutil.copytree(project / name, copy)
        pilot.require(_tree(copy) == expected, "Backup readback differs")
    for n in EDIT_FILES:
        pilot.durable(evidence / ("original-" + n.lstrip(".")), (project / n).read_bytes())
    stage = evidence / "candidate"
    shutil.copytree(prepared / ".framework", stage)
    pilot.require(_tree(stage) == p["newFramework"], "Prepared candidate copy differs")
    pilot.require(legacy_status(project) == p["before"] and
                  _tree(project / ".framework") == p["oldFramework"] and
                  _tree(project / ".framework-manager") == p["oldManager"], "Historical state changed")
    _preserved(project, p)
    _record(evidence, journal, "applying")
    _rename(project / ".framework", evidence / "retired-framework")
    _rename(project / ".framework-manager", evidence / "retired-manager")
    _rename(stage, project / ".framework")
    for n in EDIT_FILES:
        pilot.require(pilot.file_hash(project / n) == p["originalFiles"][n] and
                      pilot.file_hash(prepared / n) == p["replacementFiles"][n], "Handoff bytes changed")
        pilot.durable(project / n, (prepared / n).read_bytes())
    _preserved(project, p)
    pilot.require(_tree(project / ".framework") == p["newFramework"], "Published candidate differs")
    ready = readiness(project, approved=p["operator"], store=project / ".framework/manager/releases/fixture")
    pilot.require(ready["components"] == p["after"] and ready["activation"]["state"] == "setup-required",
                  "Post-transition readiness differs")
    _record(evidence, journal, "committed-fixture")
    return {"result": "rehearsal-verified", "state": ready["components"],
            "planDigest": p["planDigest"], "backup": str(evidence)}


def rollback_plan(parent, project, prepared):
    parent, project, prepared = _fixture(parent, project, prepared)
    evidence = parent / "transition-evidence"
    j = pilot.parse_strict(pilot.bounded_bytes(evidence / "journal.json", 16 * 1024 * 1024))
    pilot.require(j["journalDigest"] == pilot.digest({k: v for k, v in j.items() if k != "journalDigest"})
                  and j["phase"] in ("applying", "committed-fixture", "rolling-back"),
                  "Unsupported or corrupted rehearsal journal")
    p = j["plan"]
    pilot.require(p["rootIdentity"] == _root_id(project) and p["planDigest"] ==
                  pilot.digest({k: v for k, v in p.items() if k != "planDigest"}), "Rehearsal plan changed")
    _preserved(project, p)
    for backup, expected in (("backup-framework", p["oldFramework"]), ("backup-manager", p["oldManager"])):
        pilot.require(_tree(evidence / backup) == expected, "Independent copy changed")
    observed = {}
    for label, path, allowed in (
        ("liveFramework", project / ".framework", (p["oldFramework"], p["newFramework"])),
        ("liveManager", project / ".framework-manager", (p["oldManager"],)),
        ("retiredFramework", evidence / "retired-framework", (p["oldFramework"],)),
        ("retiredManager", evidence / "retired-manager", (p["oldManager"],)),
        ("discarded", evidence / "discarded", (p["newFramework"],)),
        ("stage", evidence / "candidate", (p["newFramework"],))):
        pilot.safe_chain(path)
        value = _tree(path) if path.exists() else None
        pilot.require(value is None or value in allowed, "Unknown observed layout; preserve manual changes")
        observed[label] = pilot.digest(value) if value is not None else None
    for n in EDIT_FILES:
        before = evidence / ("original-" + n.lstrip("."))
        pilot.require(pilot.file_hash(before) == p["originalFiles"][n], "Handoff backup changed")
        digest = pilot.file_hash(project / n)
        pilot.require(digest in (p["originalFiles"][n], p["replacementFiles"][n]), "Unknown handoff edit")
        observed[n] = digest
    q = {"scope": p["scope"], "planDigest": p["planDigest"], "journalDigest": j["journalDigest"],
         "observed": observed, "action": "restore-historical-layout"}
    return {**q, "recoveryDigest": pilot.digest(q)}


def rollback(parent, project, prepared, q, *, approved_digest):
    parent, project, prepared = _fixture(parent, project, prepared)
    pilot.require(approved_digest == q["recoveryDigest"] and rollback_plan(parent, project, prepared) == q,
                  "Exact separate rollback approval required")
    evidence = parent / "transition-evidence"
    j = pilot.parse_strict(pilot.bounded_bytes(evidence / "journal.json", 16 * 1024 * 1024))
    p = j["plan"]
    _record(evidence, j, "rolling-back")
    live = project / ".framework"
    if live.exists() and _tree(live) == p["newFramework"]:
        _rename(live, evidence / "discarded")
    if not live.exists():
        _rename(evidence / "retired-framework", live)
    old_home = project / ".framework-manager"
    if not old_home.exists():
        _rename(evidence / "retired-manager", old_home)
    for n in EDIT_FILES:
        pilot.durable(project / n, (evidence / ("original-" + n.lstrip("."))).read_bytes())
    _preserved(project, p)
    pilot.require(_tree(live) == p["oldFramework"] and _tree(old_home) == p["oldManager"]
                  and legacy_status(project) == p["before"], "Historical restoration differs")
    _record(evidence, j, "rolled-back-fixture")
    return {"result": "historical-restoration-verified", "stateDigest": p["before"]["stateDigest"]}
