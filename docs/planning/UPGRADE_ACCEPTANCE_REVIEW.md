# UP-06 — ARC-008 Upgrade Acceptance Review

2026-11-30 | DEC-055 | Acceptance evidence against committed runtime e7015eb | Gate: BLOCKED

## Scope and method

All 17 scenarios in [ARC-008 §9](../architecture/UPGRADE_MIGRATION_POLICY.md) evaluated. No real Project writes. Runtime unchanged. Current actual Core 0.2.1, Manager 0.4.0, Publishing 0.10.0, PM/RE 0.1.0; actual previous Core 0.2.0 and Publishing 0.9.0 snapshots verified against retained package digests. Old Publishing 0.2.0 extracted from Git commit 2f155d685a3807e84ae9301053ab220aebd67a65 and actually run. Other later Module/migration transitions are synthetic fixtures, not releases. Approval digests used only in disposable tests, not Human approval of a real deployment. No new dependency.

Actual snapshot digests:
- Core 0.2.0: a3633715a4f822f25e5a2280d5cf17d57ceba34cf398cad6d13f9c25969386c2
- Core 0.2.1: aff2e0e37d1b41ea5824c77188260832b7340fbda2a3ce76cc5b6852f33e7e44
- Publishing 0.9.0: 83beada5d48bce37d45143ffe0393fcd1ff0bb2a95fe2b84372ceb52fc6157d7
- Publishing 0.10.0: 4fe73a5cb67c863909e7126a8d65f6493989f92857520705be6ddf1a1b727b89

## Acceptance matrix

Pass = observed required outcome within tested bounded local scope; fail = observed violation; unverified = assertions passed but acceptance evidence incomplete. Do not count unverified as passed. No not-run scenario; some required subconditions not-run. Final consolidated result 10 pass, 6 unverified, 1 fail; 40 automated executions (39 pass, 1 fail, 0 errors/skips), including reused existing checks, with T09 replaced by supplemental run. This is not a new full regression count or the earlier 61/61 combined result.

| ID | Status | Observed evidence / remaining gap |
|---|---|---|
| UPG-T01 | pass | Actual Core 0.2.0 installed in two disposable Projects; one upgraded to actual 0.2.1 with PM/RE/Publishing installed; all three consumer pins/hashes unchanged and second Project bytes/pin unchanged. |
| UPG-T02 | pass | Actual Publishing 0.9.0 -> 0.10.0; all five PM/RE recipes generated and verified before/after; stale before regeneration, 20 previous output/manifest files, canonical records and override preserved; 10 generations, 30 output links, Chrome current navigation/style 5/5 and history 2/2. Office file readback, not actual Office GUI/print. |
| UPG-T03 | unverified | PM-only, RE-only and both installed from actual 0.1.0; synthetic 0.1.1 direct updates isolate other components and records. No actual later PM/RE release to test. |
| UPG-T04 | unverified | Reject incompatible Core, unknown contract, unknown inputs and changed runtime declarations without writes; all consumer ranges checked. Manager runtime capability remains not-run; actual incompatible runtime not gated at preflight. |
| UPG-T05 | pass | Missing/ambiguous transition and same version/different payload rejected; identical version no-op. |
| UPG-T06 | unverified | Synthetic style key rename preserves value and backup; drift/invalid effective style rejected. Actual migration release and complete semantic acceptance absent. |
| UPG-T07 | unverified | Synthetic PM/RE alias transformations, revision/timestamp and rollback/approved guard tested; real schema-transition release, all unknown/evidence cases and full target semantic validation absent. |
| UPG-T08 | unverified | Synthetic canonical record-root move, collision rejection, interruption rollback and other-domain/archive preservation. Actual old flat archive reader proven in T09, but no full historical tree migration, automatic archive link integration or real migration release. |
| UPG-T09 | pass | Actual Git-retained 0.2.0 produced three flat PM generations (15 files including pointers); 0.10.0 read all three, generated catalogue with nine historical format links and two navigation links; old bytes unchanged. Tampered disposable HTML causes one generation omitted, two remain; UUID compatibility fixture also passed. Not a claim of universal manifest compatibility. |
| UPG-T10 | pass | Candidate bytes changed during staging and prior approval invalidated; before-state preserved. Approval drift and publishing render-input drift checks passed. |
| UPG-T11 | unverified | Insufficient disk and corrupted staged backup reject before live apply; damaged recovery backup blocked. Mandatory isolated restore rehearsal before each apply absent. |
| UPG-T12 | pass | Injected ordinary lock-write failure, config/payload/lock interruption and separate DOCX render failure restore/preserve previous scoped state. Publication separate, not global component/publication transaction. |
| UPG-T13 | pass | Actual Core checkpoint termination at prepared/displacing/installing/migrating/committing/verified/committed; pre-commit restored and committed finalized. Fresh Core early crashes, missing marker/corrupt journal, recovery interruption also exercised. Physical power loss not proven. |
| UPG-T14 | pass | Actual Windows junction rejected without external sentinel changes, traversal/collision and manual edit guards passed. |
| UPG-T15 | fail | Actual previous RE generation verified, actual Publisher upgraded; unavailable diagram runtime returns exit 2 / incomplete-diagram BUT current.json changes to incomplete candidate. Prior output bytes preserved; separate Office renderer exception correctly preserves prior pointer. Violates ARC-008 §8/§9. |
| UPG-T16 | pass | Actual old Publisher downgrade and synthetic irreversible migration descriptor rejected without writes. |
| UPG-T17 | pass | Negative scope only: approved-root publication and approved RE alias migration rejected; no issued support or approval claimed. This does not establish complete approved/issued or baseline lifecycle. |

## Blocking defect UP06-B01 (UPG-T15)

Reproduce with tests/run_upgrade_acceptance.py --cases 15 and the verified prior snapshots. First publish re-specification via actual 0.9.0 (exit 0, data-verified-draft), install actual 0.10.0, explicitly select unavailable AISDF_DIAGRAM_RUNTIME and publish again (exit 2, incomplete-diagram). Assertion: UPG-T15: incomplete required diagram replaced current pointer. Current implementation in publishing/publish.py _publish marks pending, writes candidate manifest and unconditionally swaps current.json. Old output bytes intact, but current selection incorrectly promoted. Not an issue with Serena or unit test infrastructure.

Required remediation: keep previous verified current pointer when required diagram/output validation fails; if retaining candidate, isolate/label incomplete without treating as active. Define first-generation failure (no successful pointer), preserve diagnostics, status/portal/history semantics and test failed render and retry paths. Version changes and actual package upgrades require explicit new release/version; retest T15 and full relevant suite. Do not weaken the test to accept incomplete promotion. No runtime fix in this acceptance-only task.

## Remaining verification gates

- T03/T06/T07/T08: real reviewed target releases/transition descriptors; validate full source/target semantics, historical links and migration scope; synthetic success insufficient.
- T04: bind actual authorized runtime capability evidence to approved plan or define reviewed separate runtime activation gate satisfying ARC-008; reject incompatible affected operation.
- T11: verified isolated restore rehearsal and capacity/backup checks before mutation; retention/storage policy.
- Separate gates: physical power-loss/storage failure, actual Word/Excel GUI/print layout, formal approval/issued workflow, real PM/RE workflow acceptance and remote release trust. T17 negative result is not issued support.

UP-07 remains blocked until relevant defects/verification resolved and Owner explicitly approves supported scope. No public release or real Project operation authorized by these tests.

## Reproducibility

From trusted checkout with authorized isolated publishing runtime:
```bat
.venv-publishing\Scripts\python.exe -B tests\run_upgrade_acceptance.py --old-core "<verified 0.2.0 snapshot>" --old-publisher "<verified 0.9.0 snapshot>" --chrome "<Chrome executable>" --logs "<new log directory>"
```

Optional --cases 9 15 limits scenarios. The runner returns 2 if any case fails or remains unverified; it does not alter runtime or delete logs. It validates snapshot digests and writes per-case logs and incremental summary.json. The separate tests/verify_legacy_archive.py extracts exact Git-retained source and generates temporary outputs; no old source tree changes.

Actual local evidence: %TEMP%/aisdf-up06-20261130-r1/summary.json and UPG-T01–17.log; T09 supplemental %TEMP%/aisdf-up06-20261130-r2/summary.json and UPG-T09.log supersede T09 only. Initial Serena invocation returned duplicate log directory error while first run was executing; final complete persisted results independently checked. No claim of exact tool failure cause. See UPGRADE_ACCEPTANCE_EVIDENCE.json for observed case results, test names and log hashes. Raw logs remain local (include machine paths); no snapshot/log binaries added to Git. No runtime changes or version bump; no commit/push.
