# Extended Upgrade and Recovery Review

DEC-054 | 2026-11-30 | Local candidate, not complete ARC-008 acceptance

## Implemented

Manager 0.4.0, Core 0.2.1 (declared directFrom 0.2.0; unchanged artifact semantics). Publishing 0.10.0 and PM/RE 0.1.0 unchanged by this step.

- Unified install/update transaction; durable staging journal before exclusive complete marker; no live writes before prepared. Fresh install rollback restores absent payload and metadata, removes transaction-created empty directories. Early marked staging aborts after before-state verification; recognized incomplete private staging without marker allows safe retry. Detect unique prepared nonterminal journal when marker missing; recover only on approved digest. Corrupt journal/backup, unknown evidence, drift and ambiguity block. File fsync/atomic replace, POSIX directory fsync, retained backups; same-filesystem hard link required. No proven physical power-loss durability, especially Windows directory metadata; no auto repair of legacy markers.
- Core update checks all installed consumers; no automatic other-component update. Publishing update validates recognized effective style contract without executing candidate code, binds override hash, checks unchanged dependency descriptors and input/runtime contracts. PM/RE updates with installed Publisher check declared artifact spec compatibility. Actual runtime and full domain semantics remain separately verified/not-run.
- Built-in configuration migration from DEC-053 retained. PM/RE-owned migration supports declared draft task estimatedHours -> estimateHours or draft requirement needIDs -> needIds, explicit UTC effective timestamp, revision increment, exact other fields/references and narrative preservation. Structural target catalog checks; no general schema transformer, approval or baseline rewrite. Block artifact-field transform with installed Publisher pending reviewed consumer compatibility.
- Owned record-root migration exact docs/markdown/<module>/records to documents/markdown/<module>/records, destination absent, complete selected scope inventory, move canonical Markdown bytes with backups and rollback. Old generated/archive/portal paths unchanged; no automatic history merge, no migration of arbitrary directories. Empty source dirs may remain. Synthetic transition fixtures, not actual PM/RE release transitions.

## Test evidence

Combined single-process suite 61/61 passed, no skips, 248.659 seconds, EXIT 0. Persistent log %TEMP%/aisdf-combined-20261130-extended-v040/combined.log, summary.json. Tool retried/returned duplicate directory error; completed first run verified from log. Do not infer specific tool failure cause. 12 Manager + 23 Publishing + 5 Domain package + 4 shared package + 7 recovery + 10 extended tests. Extended tests include fresh Core before-journal, marker, prepared, payload, manifest, lock and committed interruptions; fresh Module/Publishing rollback, Core compatibility and rollback, directory migration interruption/collision and preservation, both artifact aliases and approved guard, effective style validation/input drift, missing marker and corrupted journal. Process exits are real subprocess termination, not physical power-cut tests.

Actual Core prior package snapshot digest a3633715a4f822f25e5a2280d5cf17d57ceba34cf398cad6d13f9c25969386c2 (0.2.0), installed with actual PM, RE and Publishing packages in disposable Project. Approved direct upgrade to 0.2.1 committed; all three consumer pins and payload hashes unchanged. Previous actual Publishing 0.9.0 -> 0.10.0 test in UPGRADE_RECOVERY_REVIEW.md remains historical evidence.

## Remaining gates

Supported bounded local operations, not all arbitrary future migrations. New migration releases require explicit reviewed transformations, runtime/semantic verification, full UPG-T01–17 evidence, physical power-loss/storage testing, trust and retention policy. No real Project mutation, no public release, no dependency additions, no commit/push. UP-06 acceptance is next, UP-07 remains gated.
