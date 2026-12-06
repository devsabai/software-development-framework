"""GSM full protected setup backup and restore rehearsal (fresh/clone)."""
import os
from pathlib import Path
import shutil
import stat
import tempfile

import pilot
import git_state
import node_inventory


def need(ok, msg):
    pilot.require(ok, msg)


def private(path):
    p = pilot.absolute(path)
    need(p.is_dir() and p.stat().st_uid == os.getuid() and
         stat.S_IMODE(p.stat().st_mode) == 0o700, "Protected owner-only parent required")
    return p


def roles(project, control, backup, rehearsal):
    project, control, backup, rehearsal = map(pilot.absolute,
        (project, control, backup, rehearsal))
    private(control)
    private(backup.parent)
    private(rehearsal.parent)
    need(project.is_dir() and not any(control.iterdir()), "Existing target and empty control required")
    for i, a in enumerate((project, control, backup, rehearsal)):
        for b in (project, control, backup, rehearsal)[i+1:]:
            need(a != b and a not in b.parents and b not in a.parents,
                 "Disjoint backup roles required")
    need(project.stat().st_dev == control.stat().st_dev, "Same-filesystem control required")
    need(not (project / ".workspace").exists(), "Existing personal workspace requires review")
    return project, control, backup, rehearsal


def snapshot(project):
    inv = node_inventory.tree(project, allow_node=True)
    return {n: {"value": v, "mode": stat.S_IMODE((project / n.rstrip("/")).lstat().st_mode)}
            for n, v in inv.items()}


def state(project):
    return git_state.inspect(project) if pilot.git_root(project) else None


def copy(src, dst):
    need(not dst.exists(), "New backup/rehearsal destination required")
    shutil.copytree(src, dst, symlinks=True)
    for base, dirs, files in os.walk(dst, topdown=False, followlinks=False):
        for n in files:
            p = Path(base) / n
            if not p.is_symlink():
                with p.open("rb") as f:
                    os.fsync(f.fileno())
        pilot.sync_directory(Path(base))
    pilot.sync_directory(dst.parent)


def backup(project, control, backup, rehearsal):
    project, control, backup, rehearsal = roles(project, control, backup, rehearsal)
    before = snapshot(project)
    git = state(project)
    need(not backup.exists() and not rehearsal.exists(), "New backup/rehearsal required")
    total = sum((project/n).stat().st_size for n,v in before.items()
                if isinstance(v["value"], str) and v["value"] != "directory")
    for parent in {backup.parent, rehearsal.parent}:
        need(shutil.disk_usage(parent).free > total*3 + 64*1024*1024,
             "Insufficient protected backup space")
    copy(project, backup)
    need(snapshot(backup)==before and state(backup)==git, "Backup differs")
    copy(backup, rehearsal)
    return verify(project, control, backup, rehearsal)


def verify(project, control, backup, rehearsal):
    project, control, backup, rehearsal = roles(project, control, backup, rehearsal)
    need(backup.is_dir() and rehearsal.is_dir(), "Verified backup and rehearsal required")
    before = snapshot(project)
    git = state(project)
    need(snapshot(backup)==before==snapshot(rehearsal) and
         state(backup)==git==state(rehearsal) and snapshot(project)==before,
         "Protected backup/rehearsal or source drift")
    return {"backup": str(backup), "rehearsal": str(rehearsal),
            "inventoryDigest": pilot.digest(before), "filesAndDirectories": len(before),
            "gitState": git, "physicalDiskIndependence": False}


def check_policy_effect(rehearsal, policy, before):
    """Rehearse append-only policies in a separate disposable copy."""
    if before is None:
        return
    rehearsal = pilot.absolute(rehearsal)
    private(rehearsal.parent)
    with tempfile.TemporaryDirectory(prefix="gsm-policy-", dir=rehearsal.parent) as td:
        shadow = Path(td)/"project"
        shutil.copytree(rehearsal, shadow, symlinks=True)
        need(git_state.inspect(shadow)==before, "Policy rehearsal source differs")
        for name, raw in policy.items():
            path = shadow/name
            pilot.safe_chain(path)
            path.write_bytes(raw)
        git_state.verify(shadow, before, allowed=tuple(policy), staged=False)
