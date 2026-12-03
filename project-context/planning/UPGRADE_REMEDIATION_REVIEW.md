# UP-06.1 — Upgrade remediation and re-acceptance

2026-11-30 | DEC-056 | Local candidate working tree based on e7015eb | UP-07 remains gated

Preserve [initial UP-06 report](UPGRADE_ACCEPTANCE_REVIEW.md) and its evidence unchanged. This follow-up implements remedies under Owner direction. Core 0.2.1 unchanged; Manager 0.5.0, Publishing 0.11.0, PM/RE 0.1.1. No real Project changes, public release, new dependency, commit or push.

## Changes and observed results

- UP06-B01 / T15: required diagram pending/failed means exit 2, mode not-promoted, diagnostic returned, output list empty; staged candidate discarded. Prior verified current.json and historical files unchanged; first failed attempt leaves no current, can retry. Status reflects actual prior generation freshness; batch reports attempted failure even if prior input stamp remains verified. Portal labels failed attempt during refresh and does not link legacy incomplete current. No automatic historical pointer repair; explicitly regenerate. Legacy history remains unchanged.
- T03: actual PM/RE 0.1.1 recovery-safe AI instructions (check Manager state before writes, stop on interrupted operation, reload installed instructions after approved recovery/update, distinguish failed publication from source validation). Explicit directFrom 0.1.0, no schema change, no migration or other Domain dependency. Installed exact old packages extracted from e7015eb, upgraded actual current packages in PM-only, RE-only and both; other pins and source hashes unchanged. AI workflow execution remains separate.
- T04: Manager Publishing update checks selected Python interpreter/version/hash and exact installed dependency version metadata against trusted manifest requirements without executing candidate code, binds to approved plan and rechecks during staging. Incompatible observation injected and rejected before writes. Initial install still payload-only; Publisher independently gates actual Python/dependency versions and Node 24/diagram rendering at publication. No automatic dependency installation. Metadata is not full runtime integrity/authentication, no universal runtime/security acceptance.
- T11: mandatory affected-state restore rehearsal in isolated temporary tree before prepared. Verified old payload package identity, prior metadata hashes and prior absent paths; copied saved config/record files and verified bytes. Journal restoreRehearsal records result, payload and file hashes, prior state digest. Failed rehearsal blocks before live writes. Rehearsal does not execute restored code, back up whole Project or prove physical storage durability.
- T06: both supported style aliases tested together, preserve unrelated values, validate effective profile, reject conflicting new key, backup rehearsal. No historical released alias profile contract or reviewed real migration target exists.
- T07: known draft aliases additionally validate explicit unknown gap and preserve its reason (only exact field locators rewritten), reject ambiguous compound gap, invalid evidence, priority/status/numeric/criterion fields; preserve other values, IDs, revision evidence, foreign references and narrative. Test null estimate with evidence and unrelated fields, reject null without gap; RE approval guard and rollback tested. Not a full domain validator; no actual incompatible earlier schema release with these aliases.
- T08: actual Git-retained 0.2.0 legacy records/archive used in synthetic declared record-root migration; canonical bytes unchanged, original 15 legacy files including manifests/pointers unchanged, all nine historical format links resolve, current 0.11.0 regenerates three PM recipes and explicitly selected legacy history catalogued. Collision/interruption and isolation tested. No actual released domain transition for that legacy root or automatic history discovery; keep unverified.

## Re-acceptance matrix

| ID | Initial | After remediation | Evidence |
|---|---|---|---|
| UPG-T01 | pass | pass | Actual Core 0.2.0 -> 0.2.1 and independent Project pins |
| UPG-T02 | pass | pass | Actual Publishing 0.9.0 -> 0.11.0; 5 recipes before/after, 20 prior files preserved, 15 current and 30 historical format links, Chrome theme/navigation |
| UPG-T03 | unverified | pass | Actual committed 0.1.0 -> working 0.1.1 PM/RE in all three install configurations |
| UPG-T04 | unverified | pass | Bounded local contract and selected-runtime metadata preflight plus separate required publication gate; incompatible observation blocks |
| UPG-T05 | pass | pass | No-op and ambiguous/unsupported paths blocked |
| UPG-T06 | unverified | unverified | Both style aliases and effective-profile/negative tests pass; synthetic transition only |
| UPG-T07 | unverified | unverified | Known aliases, unknowns/evidence and negative tests pass; full semantics/actual migration release pending |
| UPG-T08 | unverified | unverified | Actual archive/records + synthetic move transition, verified regeneration and links; actual released migration pending |
| UPG-T09 | pass | pass | Actual prior archive and tamper exclusion, compatible UUID fixture |
| UPG-T10 | pass | pass | Drift blocks |
| UPG-T11 | unverified | pass | Affected-state byte restoration rehearsal required and tested, injected failure/space/backup checks block |
| UPG-T12 | pass | pass | Ordinary and interrupted update failure restores old scoped state; render failure preserves pointer |
| UPG-T13 | pass | pass | Actual Core upgrade checkpoint exits, early install and recovery interruption, missing marker |
| UPG-T14 | pass | pass | Real junction, traversal, collision and user-edit safeguards |
| UPG-T15 | fail | pass | Actual committed 0.10.0 -> 0.11.0, missing runtime leaves pointer/historical hashes unchanged, successful retry, Office exception retains pointer; additional batch/first failure tests |
| UPG-T16 | pass | pass | Downgrade/irreversible request blocked |
| UPG-T17 | pass | pass | Negative approved/issued scope guard, no formal lifecycle support |

Final consolidated result 14 pass / 3 unverified / 0 fail; 43/43 automated executions passed, no errors/skips. UPG-T06–08 automated assertions passed but no real incompatible release transitions; preserve original criteria, do not manufacture breaking changes to satisfy them. Actual older artifact/style examples use current aliases, so synthetic aliases are test fixtures, not an authentic historical schema.

## Execution provenance

- Combined regression 61/61 passed in 485.444s, EXIT 0 (before addition of one alias semantic test and final guide edits); updated extended suite 11/11, installed Publishing package 4/4 and Mermaid 2/2 after relevant changes. Do not describe as a new 62-case combined run.
- Full re-acceptance in %TEMP%/aisdf-up06-remediation-r2; final package guides updated afterwards and T02/T03/T15 rerun in %TEMP%/aisdf-up06-remediation-final. Consolidated machine-readable evidence [UPGRADE_REMEDIATION_EVIDENCE.json](UPGRADE_REMEDIATION_EVIDENCE.json) records latest cases and log hashes, final package digests. Prior T04 intermediate checkpoint test caught a private rehearsal-file write rather than live lock mutation; changed private rehearsal copies to exclusive writes without atomic replacement, then re-ran. No weakening of expected rollback. Tool occasionally returned duplicate log directory error; complete persisted logs verified. Earlier 61-case run logs %TEMP%/aisdf-remediation-regression-r1; extended log %TEMP%/aisdf-remediation-extended-r1.
- Additional current publisher tests: actual diagram verification then batch with unavailable browser preserves identical current pointer and reports incomplete-batch even with same stamp; missing/unsafe first attempt creates no current. Actual old/new package readback and Chrome navigation checked, not actual Word/Excel GUI/print visual inspection.
- Actual previous package snapshots used by runner retain verified original hashes. Old committed 0.10.0 and PM/RE 0.1.0 retrieved directly from e7015eb. Package snapshots/detailed logs are local and not committed; no version-only simulation used for direct update evidence.

## Remaining gate

UP06-B01 closed in tested scope. UP-06.1 remedies implemented and retested; UP-07 remains gated on T06/T07/T08 actual reviewed migration release evidence where needed and Owner-approved scope. Do not require a fictitious migration for a direct-update-only or fresh-install disposable pilot; a real incompatible transition must be separately reviewed/tested. No general schema/layout/issued migration, complete domain validator, actual Office visual layout, physical power-loss guarantee, release trust or real Project approval. Historical incomplete generation pointers from older versions require explicit regeneration. No automatic dependency install or archive modification.
