"""Read-only AISDF adoption preflight and proposed handoff.

Do not apply these files. They deliberately lack final approved release
identities until a controlled distribution is built. Actual backup, source
commit, release, migration and install require separate authorization.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "manager"))
import pilot
from transition_rehearsal import legacy_status, _tree

MARKER = b"## Consuming-Project workflow (UP-07.05)"
GENERATED_RULES = {
    b"/documents/generated/", b"/documents/versions/",
    b"/documents/index.html", b"/documents/version.html",
}
FILES = ("AGENTS.md", ".gitignore", ".gitattributes", "project-context/framework-profile.md")
NEW_PINS = {"core": "0.3.1", "project-management": "0.1.3",
            "requirement-engineering": "0.1.3", "document-publishing": "0.11.2"}

CONSUMING = b"""## Consuming-Project workflow (DEC-071, proposed)

For source development retain all preceding source-repository rules. For
consuming-Project work, classify the requested intent and read
[Project Context](project-context/README.md) and
[Framework profile](project-context/framework-profile.md). Verify actual
shared installation, exact release, Context and recovery via the independently
verified Manager launcher. Shared Git inventory must match before Domain work.
Do not substitute source packages or the latest version for installed bytes.

Read [installed Core](.framework/installed/core/README.md), the
[Context contract](.framework/installed/core/PROJECT_CONTEXT.md) and
[personal activation rules](.framework/installed/core/MODULE_ACTIVATION.md).
Load only relevant, enabled Domain entry points returned by the verified
Manager session gate. Missing or invalid personal setup is a stop condition,
not a default enable-all. Core and Project Context remain mandatory.
Personal choices are in ignored .workspace/config/framework.json and do not
change the shared installation. Publishing remains separately authorized.

Preserve canonical records, independent Module responsibilities, historical
release identities, original recovery evidence and Human authority.
No implicit install, migration, cross-Domain writes, publication or Git action.
"""

PROFILE = b"""# Framework Profile - proposed DEC-071 adoption

**Pre-install proposal only.** This file must not replace the live profile
until the exact controlled release, independent backup, migration and
installation approvals are recorded and verified. Final host-specific
independent trust inputs and recovery identity must be supplied at that gate.

## Shared installation

[Project configuration](../.framework/project-config.json) records the shared
Manager identity and activation policy. [Manifest](../.framework/installed/manifest.json)
is desired selection authority; [portable lock](../.framework/installed/framework.lock.json)
records exact Component identities. Manager 0.12.0 is the version target;
the final source commit, distribution commit and verifier/launcher digests
must be independently approved, not inferred from these files.

Portable Manager and verifier are tracked under .framework/manager/bin/.
Release stores, packages, plans, staging, verification and recovery stay local
under .framework/manager/. Do not carry old journals into the new recovery
identity. Keep the historical retirement/backup evidence recoverable.
The original Linux and Windows accepted paths and evidence remain documented
in their historical reviews.

Before executing any tracked Manager code, use the independently authenticated
launcher outside the Project with the reviewed trust JSON and SHA-256, exact
Project and release-store paths. Run status and git-check, then personal-plan
or session within the authorized scope. Do not run the legacy mutating CLI.
Production shared mutation and recovery must use the separately accepted
operation-specific plan. No automatic update, migration or publication.

## Personal setup and documents

Use explicit personal-plan and personal-apply approval for the local allowlist.
Read installed Core and only enabled Domain entry points returned by session.
New Modules are not automatically enabled. Shared config and team profiles
are project-owned; personal choices are ignored and not access control.
Canonical and validated generated documents are tracked, excluding operational
markers and temporary staging. No automatic issue, commit or push.

## Historical evidence

Retain [DEC-070 Linux acceptance](planning/MANAGER_011_LINUX_RELEASE_REVIEW.md),
[PC-06 adoption](planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md),
and [DEC-071 pre-install review](planning/MFM_PREINSTALL_REVIEW.md).
"""


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def propose(project):
    project = pilot.absolute(project)
    old = {n: pilot.bounded_bytes(project / n, 2 * 1024 * 1024) for n in FILES}
    agents = old["AGENTS.md"]
    pilot.require(agents.count(MARKER) == 1, "Unexpected source/consuming handoff boundary")
    prefix = agents.split(MARKER)[0]
    pilot.require(b"# Agent Instructions" in prefix and b"Non-negotiable development boundaries" in prefix,
                  "Source-development guidance not recognized")
    rules = old[".gitignore"].splitlines()
    pilot.require(GENERATED_RULES <= set(rules), "Existing generated policy changed; review explicitly")
    merged = [line for line in rules if line not in GENERATED_RULES]
    merged.extend([b"", b"# DEC-071 shared Framework and local operational exclusions"])
    additions = (HERE / "shared_installation_gitignore.txt").read_bytes().splitlines()
    for line in additions:
        if line and not line.startswith(b"#") and line not in merged:
            merged.append(line)
    attrs = old[".gitattributes"]
    pilot.require(b".framework/** -text !eol" in attrs and b"documents/** -text !eol" in attrs,
                  "Exact-byte Git attributes require review")
    return old, {"AGENTS.md": prefix + CONSUMING,
                 ".gitignore": b"\n".join(merged) + b"\n",
                 ".gitattributes": attrs,
                 "project-context/framework-profile.md": PROFILE}


def inspect(project):
    project = pilot.absolute(project)
    old_status = legacy_status(project)
    pilot.require(set(old_status["components"]) == set(NEW_PINS),
                  "Actual Component selection differs from planned upgrade")
    pilot.git_root(project, required=True)
    index = pilot.git_records(project)
    # All old shared installed bytes must be tracked and equal to the index.
    fw = project / ".framework"
    old_files = _tree(fw, skip=("transactions",))
    managed = {".framework/" + n: h for n, h in old_files.items() if not n.endswith("/")}
    pilot.require({n for n in index if n.casefold().startswith(".framework/")} == set(managed),
                  "Historical managed index inventory differs")
    for name, digest in managed.items():
        mode, oid = index[name]
        pilot.require(mode in ("100644", "100755") and
                      sha(pilot.git_bytes(project, "cat-file", "blob", oid)) == digest,
                      "Historical index bytes differ: " + name)
    pilot.check_git_attrs(project, sorted(managed))
    pilot.check_git_attrs(project, sorted(managed), cached=True)
    original, proposed = propose(project)
    docs = _tree(project / "documents")
    ctx = _tree(project / "project-context")
    old_manager = _tree(project / ".framework-manager")
    # Record local paths/hashes only; no secret scanner or backup claim.
    plan = {"scope": "read-only-preinstall-review",
            "project": str(project), "head": pilot.git_bytes(project, "rev-parse", "HEAD").decode().strip(),
            "old": old_status, "targetVersions": NEW_PINS, "targetManager": "0.12.0",
            "managedIndexCount": len(managed),
            "oldFramework": old_files, "oldManager": old_manager,
            "documents": docs, "context": ctx,
            "handoffBefore": {n: sha(b) for n,b in original.items()},
            "handoffProposed": {n: sha(b) for n,b in proposed.items()},
            "backup": {"status": "required-not-created", "destination": None,
                       "scope": "Full Project including Git metadata, dirty source and untracked work, "
                                "canonical/generated documents, installed payload, historical Manager and recovery, "
                                "personal config; separately review local runtime/workspace retention"},
            "actualRelease": "not-approved", "install": "blocked",
            "notes": ["Proposed profile requires final exact independent trust anchors",
                      "No generated publication approval", "Do not overwrite source-development guidance",
                      "No T06/T07/T08 waiver"]}
    return {**plan, "reviewDigest": pilot.digest(plan)}, original, proposed


def prepare(project, output):
    project, output = pilot.absolute(project), pilot.absolute(output)
    work = project / ".workspace/work"
    pilot.require(work in output.parents and output.parent.is_dir() and not output.exists(),
                  "New ignored review directory required")
    pilot.require(pilot.git_bytes(project, "check-ignore", "--no-index", "--",
                                  output.relative_to(project).as_posix(), allow_fail=True),
                  "Review output must be ignored")
    plan, original, proposed = inspect(project)
    output.mkdir()
    for folder, mapping in (("before", original), ("proposed", proposed)):
        for n,b in mapping.items():
            path = output / folder / n
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as f:
                f.write(b)
    with (output / "review.json").open("xb") as f:
        f.write(pilot.canonical(plan) + b"\n")
    return {"result": "review-prepared-not-installable", "reviewDigest": plan["reviewDigest"],
            "managedIndexCount": plan["managedIndexCount"], "output": str(output),
            "backup": "required-not-created"}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", required=True)
    p.add_argument("--output", required=True)
    a = p.parse_args()
    print(json.dumps(prepare(a.project, a.output), indent=2))
