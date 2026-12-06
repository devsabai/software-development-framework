"""Narrow, read-only npm executable-link exception for transition inventories.

No change to pilot.safe_chain, managed payload, Context, Git, recovery,
handoff, config or arbitrary Project link policy. Only the exact ignored
source-repository Node dependency directory may contain relative .bin links.
Neither symlink directories nor chains are admitted. Record the link target
text as a typed inventory value; never follow it while hashing.
"""
import hashlib
import os
from pathlib import Path
import stat

import pilot

RUNTIME = "publishing/diagram-runtime/node_modules"
BIN = RUNTIME + "/.bin/"
LIMIT = 20000


def _node_link(project, p, key, *, node_allowed):
    pilot.require(node_allowed and key.startswith(BIN) and
                  "/" not in key[len(BIN):], "Symlink outside approved Node runtime: " + key)
    pilot.safe_chain(p.parent)
    info = p.lstat()
    pilot.require(stat.S_ISLNK(info.st_mode) and info.st_nlink == 1 and
                  not getattr(info, "st_file_attributes", 0) & 0x400,
                  "Only POSIX npm executable symlinks admitted")
    target = os.readlink(p)
    pilot.require(bool(target) and not os.path.isabs(target) and
                  "\\" not in target and ":" not in target and
                  not any(ord(ch) < 32 for ch in target),
                  "Unsafe Node link target")
    # Lexically normalize relative target without following any link.
    # npm .bin links use ../<package>/<file>. Reject embedded traversal
    # before normalization so a path cannot traverse a symlink and then '..'.
    parts = target.split("/")
    pilot.require(len(parts) >= 3 and parts[0] == ".." and
                  all(s not in ("", ".", "..") for s in parts[1:]),
                  "Only direct relative npm executable targets admitted")
    normalized = Path(os.path.abspath(p.parent / target))
    runtime = project / RUNTIME
    pilot.require(runtime in normalized.parents and
                  runtime / ".bin" not in normalized.parents,
                  "Node link must target an installed dependency regular file")
    pilot.safe_chain(normalized)
    pilot.require(normalized.is_file() and normalized.lstat().st_nlink == 1,
                  "Dangling or unsafe Node link target")
    # The regular target file is separately hashed in the same inventory.
    pilot.require(os.readlink(p) == target, "Node link changed while reading")
    return {"type": "nodejs-symlink", "target": target}


def node_policy(project):
    runtime = project / RUNTIME
    pilot.safe_chain(runtime)
    if not runtime.exists():
        return False
    pilot.require(runtime.is_dir(), "Unexpected Node runtime root")
    pilot.git_root(project, required=True)
    tracked = pilot.git_records(project)
    pilot.require(not any(n.casefold() == RUNTIME.casefold() or
                          n.casefold().startswith(RUNTIME.casefold()+"/") for n in tracked),
                  "Node runtime must be untracked")
    ignored = pilot.git_bytes(project, "check-ignore", "--no-index", "--",
                              RUNTIME + "/", allow_fail=True)
    pilot.require(ignored is not None and bool(ignored.strip()),
                  "Node runtime must be explicitly ignored")
    return True


def tree(project, *, skip=(), allow_node=False):
    project = pilot.absolute(project)
    pilot.require(project.is_dir(), "Expected directory inventory")
    allowed = node_policy(project) if allow_node else False
    result, folded = {}, set()
    def failed(error):
        raise error
    for directory, dirs, files in os.walk(project, followlinks=False, onerror=failed):
        base = Path(directory)
        pilot.safe_chain(base)
        if base == project:
            dirs[:] = [n for n in dirs if n not in skip]
            files = [n for n in files if n not in skip]
        for name in dirs + files:
            p = base / name
            key = p.relative_to(project).as_posix()
            pilot.require(key.casefold() not in folded, "Case collision")
            folded.add(key.casefold())
            info = p.lstat()
            if stat.S_ISLNK(info.st_mode):
                pilot.require(name not in dirs, "Directory symlink forbidden: " + key)
                value = _node_link(project, p, key, node_allowed=allowed)
            else:
                pilot.safe_chain(p)
                if name in dirs:
                    pilot.require(stat.S_ISDIR(info.st_mode), "Unsafe directory")
                    key += "/"
                    value = "directory"
                else:
                    pilot.require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                                  "Unsafe regular file")
                    value = pilot.file_hash(p)
            result[key] = value
            pilot.require(len(result) <= LIMIT, "Transition inventory limit")
    for key, value in result.items():
        if isinstance(value, dict):
            target = Path(os.path.abspath((project / key).parent / value["target"]))
            rel = target.relative_to(project).as_posix()
            pilot.require(isinstance(result.get(rel), str) and result[rel] != "directory",
                          "Node link target missing from regular inventory")
    return result


def inventory(project, *, marker=False):
    """Same scope as 0.12 transition, with explicit typed Node link evidence."""
    project = pilot.absolute(project)
    skip = (".workspace", ".project-context-operation") if marker else (".workspace",)
    result = tree(project, skip=skip, allow_node=True)
    config = project / ".workspace/config"
    pilot.safe_chain(config)
    if config.exists():
        result[".workspace/config/"] = "directory"
        result.update({".workspace/config/" + n: h for n, h in tree(config).items()})
    return result
