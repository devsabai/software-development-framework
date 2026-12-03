# Git-first Project Backup Proposal

UP-08 follow-up | v0.1.0 | Proposed for review; not an approved contract or implemented feature

## Baseline and proposed levels

Retain [ARC-008](../architecture/UPGRADE_MIGRATION_POLICY.md), UPG-004/005/006 and UPG-T11. Current [Manager](../../manager/README.md) 0.8.0 uses a disjoint external recovery store and affected-state backup/restore, not full Project backup or a Git branch policy. [PC-06](PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) is historical acceptance evidence, not authority to waive existing gates.

| Level | Mechanism | Proposed use |
|---|---|---|
| 1 | Manager scoped transaction backup, restore verification and journal | Every supported mutating upgrade |
| 2 | Git checkpoint and dedicated backup branch at exact pre-upgrade commit | Default additional recovery point for routine supported Git-tracked upgrades |
| 3 | Independent restorable backup including necessary non-Git data | Existing mandatory gates and high-risk operations, especially migration and metadata/layout transitions |

A local branch is a ref in the same object database, not an independent copy. It covers committed tracked payload, manifest/lock, Context, canonical records and application files, not dirty/untracked/ignored data, external release stores, runtimes or recovery journals. Inventory and separately protect necessary uncovered data. A separately authorized private remote branch may protect tracked objects if its exact ref, access and retention are verified; no automatic push. An independently stored verified Git bundle plus necessary non-Git files or approved restorable snapshot is another option. No mandatory drive letter. Level 1 remains required even with Git; Level 2 alone cannot satisfy an independent-backup gate.

## Proposed workflow

1. Inspect exact target, branch/HEAD, index and raw worktree bytes, relevant ignored/untracked files, trusted Context, compatibility and recovery. Classify actual risk, not SemVer alone; stop on drift, pending recovery or unknown scope.
2. Establish an approved clean committed checkpoint; no unrelated commits, automatic stash or reset. Record exact HEAD, state digest and backup coverage.
3. With authority create a unique backup ref without switching branches, e.g. backup/framework-upgrade/<operation-id>. Verify full commit ID, target, timestamp and retention; reject collisions, never force-move/delete existing refs. Verify independent copy and restore rehearsal when required.
4. Review and approve exact upgrade plan/digest and scope. Recheck state and backup evidence; use verified Manager transaction backup, staging and restore checks.
5. Apply, validate actual after-state, preservation, Context, compatibility and required outputs; commit only verified approved changes. Retain backup ref and release/recovery evidence.
6. On failure resolve Manager recovery first. Never reset or delete markers to bypass it. Inspect the Git checkpoint in a disposable separate worktree/repository with its own recovery scope. Live restore or later downgrade requires separate review and approval; do not transplant journals.

Illustrative commands only (not executed):

    git branch backup/framework-upgrade/<operation-id> <exact-approved-commit>
    git rev-parse refs/heads/backup/framework-upgrade/<operation-id>

## UP-08 review and acceptance

Review risk tiers, non-Git fallback, retention/access, independent restore requirements and whether operator guidance suffices or future Manager plan binding is necessary. Review compatibility and version changes separately. Test exact refs, collisions, dirty state, EOL/raw-byte preservation, uncovered ignored data, drift, missing/unrestorable backup, interrupted transactions and unrelated edits. Verify local Git restore and independent restore as applicable. Revisit T06/T07/T08 only for actual reviewed transitions; review UPG-T11/12/13/14 and portability/regression under UP-08/09. No automatic migration or gate relaxation.

Documentation only. No new backup ref, implementation, contract change, push, migration, release or change to current backup policy authorized by retaining this proposal. Existing backup/restore and target approval gates remain in force. UP-07.06 remains the next separately authorized internal task.
