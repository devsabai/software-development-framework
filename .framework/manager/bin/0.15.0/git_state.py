"""GSM: conservative Git state classification and preservation (Linux).

Read-only inspections use the exact repository and no ambient Git redirection.
A clean worktree is not required; a quiescent, verifiable one is.
"""
import os
from pathlib import Path

import pilot

RESERVED = (".framework", ".framework-manager", ".workspace",
            ".project-context-operation", "project-context", "AGENTS.md",
            ".gitignore", ".gitattributes")
PENDING = ("index.lock", "MERGE_HEAD", "MERGE_MSG", "CHERRY_PICK_HEAD",
           "REVERT_HEAD", "rebase-apply", "rebase-merge", "sequencer",
           "BISECT_START", "BISECT_LOG", "AUTO_MERGE", "commondir",
           "objects/info/alternates", "objects/info/http-alternates",
           "info/sparse-checkout", "worktrees")


def need(ok, msg):
    pilot.require(ok, msg)


def overlaps(name, roots):
    name = name.rstrip("/").casefold()
    return any(name == r.rstrip("/").casefold() or
               name.startswith(r.rstrip("/").casefold() + "/") or
               r.rstrip("/").casefold().startswith(name + "/") for r in roots)


def path_name(raw):
    name = raw.decode("utf-8", "strict")
    need(bool(name) and not any(c in name for c in "\0\r\n\\") and
         all(p not in ("", ".", "..") for p in name.split("/")) and
         name.split("/")[0].casefold() != ".git",
         "Unsupported Git path")
    return name


def paths(raw):
    need(not raw or raw.endswith(b"\0"), "Invalid Git path list")
    return [x for x in raw.split(b"\0") if x]


def index_records(project):
    records = pilot.git_records(project)
    need(all(mode in ("100644", "100755") and len(oid) == 40 and
             all(c in "0123456789abcdef" for c in oid)
             for mode, oid in records.values()), "Unsupported index entry")
    for name in records:
        path_name(name.encode("utf-8"))
    flags = {}
    for row in paths(pilot.git_bytes(project, "ls-files", "-v", "-z")):
        need(row[:2] == b"H ", "Unsupported index flag (assume-unchanged or skip-worktree)")
        name = path_name(row[2:])
        need(name not in flags, "Duplicate index flag entry")
        flags[name] = True
    need(set(flags) == set(records), "Index flags differ")
    return {n: list(v) for n, v in sorted(records.items())}


def status_records(project):
    raw = pilot.git_bytes(project, "status", "--porcelain=v1", "-z",
                          "--untracked-files=all", "--no-renames",
                          "--ignore-submodules=none")
    records = []
    for row in paths(raw):
        need(len(row) > 3 and row[2:3] == b" ", "Invalid porcelain output")
        xy = row[:2].decode("ascii")
        need(xy == "??" or (xy != "  " and xy != " A" and
             xy[0] in " MAD" and xy[1] in " MD"), "Unsupported Git status: " + xy)
        name = path_name(row[3:])
        records.append([name, xy])
    return sorted(records)


def preflight(project):
    project = pilot.absolute(project)
    need(pilot.git_root(project, required=True), "Exact Git root required")
    meta = project / ".git"
    pilot.safe_chain(meta)
    need(meta.is_dir(), "External or linked Git metadata requires review")
    for n in PENDING:
        p = meta / n
        pilot.safe_chain(p)
        need(not p.exists(), "Pending or unsupported Git metadata: " + n)
    need(not any(meta.glob("sharedindex.*")), "Split index requires review")
    # Reject external filters and fsmonitor rather than executing a configured
    # external program while collecting a supposedly read-only status.
    keys = pilot.git_bytes(project, "config", "--name-only", "--get-regexp",
        r"^(filter\.|core\.(fsmonitor|worktree|sparsecheckout|sparsecheckoutcone|splitindex)$|extensions\.)",
        allowed_codes=(0, 1))
    need(not keys.strip(), "Unsupported Git filter, fsmonitor or repository extension/config")
    head = pilot.git_bytes(project, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    branch = pilot.git_bytes(project, "symbolic-ref", "-q", "HEAD", allow_fail=True)
    need(branch is not None and branch.startswith(b"refs/heads/"), "Committed branch required")
    need(len(head) == 40 and all(c in "0123456789abcdef" for c in head),
         "Unsupported Git object format")
    return project, head, branch.decode().strip()


def inspect(project, *, reserved=RESERVED, enforce=True):
    project, head, branch = preflight(project)
    index_path = project / ".git/index"
    pilot.safe_chain(index_path)
    def raw_hash():
        return pilot.file_hash(index_path) if index_path.exists() else None
    digest = raw_hash()
    entries = index_records(project)
    committed = pilot.git_records(project, rev=head)
    need(all(mode in ("100644", "100755") for mode, oid in committed.values()),
         "Unsupported committed entry (symlink or submodule)")
    status = status_records(project)
    # ls-files -v does not expose intent-to-add; a staged zero-stage empty
    # blob with a worktree-only addition is excluded by status_records.
    need(raw_hash() == digest and index_records(project) == entries and
         preflight(project)[1:] == (head, branch), "Git state drift during inspection")
    conflicts = [[n, xy] for n, xy in status if overlaps(n, reserved) or
                 n.split("/")[0].casefold().startswith(".pc-marker-")]
    if enforce:
        need(not conflicts, "Dirty paths overlap protected operation scope: " +
             ", ".join(n for n, _ in conflicts[:10]))
    return {"head": head, "branch": branch, "index": entries, "indexSha256": digest,
            "status": status, "conflicts": conflicts,
            "classification": "blocked" if conflicts else "verified-safe" if status else "clean"}


def outside(records, allowed):
    return {n: v for n, v in records.items() if not overlaps(n, allowed)}


def verify(project, before, *, allowed=(), staged=False):
    """Check original unrelated index and worktree classifications.

    Content/mode preservation is independently verified by full inventory.
    Index raw bytes must stay identical whenever staging was not authorized.
    """
    current = inspect(project, reserved=(), enforce=False)
    need(current["head"] == before["head"] and current["branch"] == before["branch"],
         "Git HEAD or branch changed")
    need(outside(current["index"], allowed) == outside(before["index"], allowed),
         "Unrelated Git index changed")
    need([r for r in current["status"] if not overlaps(r[0], allowed)] ==
         [r for r in before["status"] if not overlaps(r[0], allowed)],
         "Unrelated Git status changed")
    if not staged:
        need(current["index"] == before["index"] and
             current["indexSha256"] == before["indexSha256"], "Git index changed")
    return current


def discovery(project):
    """Return classifications, not index object IDs or file contents."""
    state = inspect(project, enforce=False)
    return {"classification": state["classification"], "head": state["head"],
            "branch": state["branch"], "changes": state["status"],
            "conflicts": state["conflicts"], "indexSha256": state["indexSha256"],
            "stagedOrTrackedEntries": len(state["index"])}
