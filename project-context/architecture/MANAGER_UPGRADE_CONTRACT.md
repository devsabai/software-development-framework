# Manager-only upgrade contract (MUP)

Status: Owner-approved direction, implementation and exact Linux acceptance pending.
Target: controlled Manager 0.14.0 (V6), exact V4 (0.12.1) and V5 (0.13.0) sources only.

## Boundary and approval

Owner approved a bounded grant for development, exact release/transition verification,
protected same-host full Project backup (exclude volatile workspace, retain config),
Linux acceptance, source/adoption commits, distribution/tag and push, actual AISDF
upgrade, preservation of personal setup, and bounded fixes/verified rollback.
The AI verifies exact release pins and plan digest against this grant; it is not
a claim that the Owner saw a future digest. Out-of-grant target, changed selection,
unrecognized state or conflict blocks execution. General migrations, downgrade,
other Project installs, production/Windows acceptance and dependency provisioning
are not admitted. No change to historical release bytes.

## Transition

Use an independently pinned external target bootstrap, not code in the target
Project. Verify both exact source and target distribution and tracked current
Manager, Context, recovery, and Git index. Target V6 must retain all V5 and V4
payload identities and byte maps; only Manager version changes. Declare explicit
source versions and release pins; no guessed transitions. Target component registry,
Core Context contract, installed manifest/lock, Core/PM/RE/Publishing, personal
allowlist (including absent config), canonical/generated records, application and
unrelated state remain byte-identical. T06/T07/T08 are not applicable to this
Manager-only transition if exact preservation is established; historical gaps
are not closed by that classification.

Plan exact root identity, source/target pins, observed Git and local state, private
backup and restore evidence, affected paths and expected hashes. No target writes
while planning. Use a protected disjoint same-filesystem control directory and
retain prior release store and before images. Stage target Manager and verifier,
new local store, and canonical shared project-config; preserve all other metadata.
Old version-specific tracked directories must be retired, not kept as active
tracked inventory. The old local release store remains intact; no old journal is
moved into the new release identity. Do not auto-stage arbitrary files or commit
from the upgrade operator; Git staging is a separately verified bounded step.

## Recovery and validation

Use a cooperating single-writer lock and a marker recognized by both historical
and new readiness gates before the first live mutation. Record durable before/after
checkpoints; preserve evidence even when interrupted. Require backup inventory
and restore rehearsal, recheck preconditions at apply, verify staged and actual
bytes. On failure allow only exact recognized states to be rolled back to the
verified old state, never overwrite unknown concurrent edits. Do not remove a
pending marker without matching journal and verified resulting state. A Git
index mismatch after shared writes is a gate for Domain work until exact staged
inventory is verified. No global atomicity or exhaustive power-loss claim.

Exact V4/V5 fixture upgrades, wrong pins/digest, stale plan, backup drift, collision,
no-op, interruption/rollback, preserved activation and Context, old identity
retention, fresh and clone regression are required before the V6 controlled
release and actual adoption. Post-install independent status, Git check, hashes
and explicit local/remote reconciliation are required before completion.
