# DEC-071 MFM-02–06 source-candidate implementation and review

2026-12-05 | Owner-authorized design, source implementation and disposable tests.
Baseline: ff4aebc80f1dff0f18c9763318903fc0b20c9f55. Existing DEC-071 documentation edits retained. No live migration, release, commit or push.

## Detailed impact and next integration requirements

| Area | Observed current contract | Required integration |
|---|---|---|
| Core | Core 0.3.0 descriptor enumerates every source file; Context gate admits exact 0.3.0 capability. Workspace is disposable and optional. | Activation-aware Core candidate must explicitly version the new payload, retain Context contract identity where compatible, and distinguish personal workflow settings from canonical inputs. New agent entry point must call the trusted gate and load only enabled domains. |
| PM/RE/Publishing | Current descriptors require Core >=0.2.2 <0.3.1. | A Core change to 0.3.1 or beyond requires newly reviewed compatibility declarations/releases for each consumer (or an explicitly reviewed alternate contract/version strategy). Do not silently widen frozen release constraints. |
| Manager | pilot.py hardcodes managed root, metadata, payload roots, marker, portable Git checks, transactions, plan/apply/rollback/metadata transition and exact release identity. context_operations.py hardcodes local role paths; managed_coordination.py binds original journal roots; operator_identity admits exact 0.11.0 inventory. | Introduce explicit layout profile in all path/ownership checks, keep old profile/readers and original journal/recovery scopes. New layout must have complete transaction planning, durable writes and recovery; no legacy transaction redirected to new paths. Test fresh Mode 01/02, update/no-op, failed and interrupted operations. |
| Git-native distribution | git_distribution.py currently admits exact Manager 0.10/0.11 identities, and CLI fixes .framework-manager. | New exact release distribution profile, separate new materialization destinations and independent verifier/manager pins. Retain historical V1/V2 identities; never republish same version. |
| Shared policy | Current manifest/lock are tracked under .framework/; no personal activation. | Target .framework/installed manifest/lock are single authoritative shared selection; project-config holds exact Manager identity and activation policy; optional team profiles require strict schema and explicit selection. Actual Git history/index checks must include tracked operator and exclude operational roots. |
| Personal activation | No current supported CLI, no agent session gate. | Explicit plan and local apply after actual trusted readiness and Human authority. Recheck on resume; new/removed IDs handled without automatic activation. Isolate workspaces; do not claim filesystem authorization. |
| Publishing | Existing generated roots ignored in live consuming repo; Publishing verifies current pointer, semantic readback and freshness; history/portal have separate ownership checks. | Candidate Git patterns allow current/history/portal outputs and exclude exact markers/temp. Current generation review must be extended to history, portal, exact staged tree, privacy and conflict checks before real policy changes. No issue/approval inferred. |
| Migration / adoption | DEC-057 conditional T06–08, old journals and exact package identities. | Separate reviewed transition from old layout, independent backup/restore and actual Windows/Linux acceptance; no direct folder move, no implicit migration. |

Candidate code is in [candidates/mfm](../../candidates/mfm/README.md), outside existing component source inventories. The initial regression exposed extra files in Core inventory; moving only the new candidate files restored the frozen descriptor inventory without changing any release bytes. This is source-only integration work, not a new supported Core/Manager release.

## Observed source progress

| Item | Scope/result |
|---|---|
| MFM-02 | Impact inventory and contract decisions recorded. Exact future component version/transition matrix and complete transaction/Git path audit remain open. |
| MFM-03 | Pure strict activation validator, allowlist selection and fail-closed session policy; candidate plan and local persistence primitive with preflight callback, local lock, stale plan checks, Git ignore protection. Actual trusted operator/agent integration and team-profile parser/CLI still open. |
| MFM-04 | Candidate layout reads shared portable metadata, validates actual installed file inventory and compatibility, verifies exact approved portable Manager/verifier and historical registry identities in disposable layout. No Context/recovery readiness or supported install/update/recover in new layout yet. |
| MFM-05 | Prospective Git ignore rules and read-only review for selected complete current generated drafts. History, portal and staged-tree review remain open. Live .gitignore unchanged. |
| MFM-06 | Focused candidate/legacy Linux tests passed. Full combined regression, actual Git clone/cross-machine and Windows, new-layout transaction/recovery and browser acceptance remain open. |

## Observed validation

- 15 activation/layout tests passed, including explicitly supplied existing reviewed 0.11 distribution fixture. Test reconstructs four exact Component payloads and Manager/verifier in disposable new layout, verifies 229 Git distribution files and detects Manager drift. Two disposable workspaces with identical metadata hashes and different personal selections; this is not actual cross-host or Git-clone acceptance.
- 3 selected output review tests passed: complete draft with HTML/XLSX/DOCX plus metadata, edited output, pending marker/stale source/missing generation blocked.
- 24 existing focused regression cases passed: Agent Workspace 11, Domain Packages 5, platform operations 4, Publishing package 4. Initial Agent Workspace inventory failure resolved by candidate isolation; final selected runs passed 42/42, no skips. No full combined regression, Windows run or browser workaround.
- Existing source component descriptors, actual installed payload, current Manager/recovery state, canonical records and generated-output Git policy unchanged.

## Handoff

Continue within approved source/disposable scope: implement the real versioned Core/Manager profile and bootstrap/agent entry points, review consumer compatibility, integrate trusted Context/recovery/authority checks into activation and new-layout transaction engine, implement complete publication Git checks, and execute full acceptance. Do not call candidate persistence primitive on the actual Project. Candidate inspect intentionally reports readiness=not-assessed even after exact release verification. Preserve current PM task IDs/status and historical releases. No MFM-07 release or MFM-08 adoption authorization inferred.

## Continued integration — 2026-12-05

Owner requested completing the approved MFM-02–06 scope. Baseline ff4aebc unchanged; prior uncommitted design/candidate work preserved. [Version and integration plan](MFM_CANDIDATE_VERSION_PLAN.md) records proposed Core 0.3.1, PM/RE 0.1.3, Publishing 0.11.2 and Manager 0.12.0 engineering targets. No descriptor/release identity changed.

Implemented under candidates/mfm:
- Trusted exact operator verification split from installed tree inspection; strict new-layout root/case checks and verifier inventory. Context gate uses exact 0.3.0 trusted release and existing validator.
- Layout transaction plans and no-replace directory publication for prepared new-layout fixtures, explicit component selection, no-op/additive/direct-update policy, journal and separate rollback/abort plan. Three interruption scenarios tested: partial staging, after previous tree moved, and after fresh tree published. Local recovery data retained. No historical layout migration.
- Personal profile/allowlist workflow with exact plan, independently approved trust, Context snapshot, recovery guard and local writer coordination. Domain entry point selection rejects disabled/unauthorized requests. Candidate CLI explicitly limits target to designated disposable fixture; not installed agent enforcement.
- Actual local Git clone test in a temporary repo: identical shared manifest/lock and independently prepared release stores; PM and RE selections differ, both Git worktrees clean. Only a disposable fixture commit; no source commit/push.
- Generated tree review checks all explicitly selected current generations, retained history hashes, current/history portal markers and local link sets, generated-file inventory and exact reviewed source/output Git index bytes. Historical source freshness and human approval/privacy remain outside this check.

Final focused evidence: 15 activation/layout + 6 integrated transaction/workflow + 5 generated output review + 24 existing regression = 50 distinct passed cases, zero final failures/skips. Runs were grouped, not a combined full regression. Integrated cases include exact 0.11 distribution (229 files), prepared fresh installation, additive/no-op, no automatic activation, stale profile/Context rejection, three interruption recoveries, actual same-host Git clone and guarded CLI. CLI first run failed because operator.py shadowed the stdlib operator module; renamed mfm_operator.py and rerun passed. Linux only; no Windows or browser workaround. Source candidate remains outside frozen release inventories.

Current status: MFM-02 version/path design advanced; MFM-03/04/05 integrated candidate demonstrated; MFM-06 focused partial acceptance. MFM-02–06 NOT closed: actual versioned package descriptors and new trusted distribution profile, complete Bootstrap for empty Mode 01/02 and real agent entry point integration, comprehensive transaction/recovery boundaries and full regression/Windows/browser acceptance remain open. Do not present candidate readiness as production readiness. Existing installed payload, actual recovery state, canonical records, real .gitignore and release identities unchanged; no release/actual migration/commit/push. No further Owner approval required for remaining approved source/disposable work.

## Versioned pre-install preparation — 2026-12-05

See [MFM_PREINSTALL_REVIEW.md](MFM_PREINSTALL_REVIEW.md) for actual installed-state verification, exact uncommitted versioned composition inventory, V3 historical preservation, fresh Mode 01/02, disposable legacy transition/rollback and new Publishing validation. All 30 focused MFM cases passed in grouped runs. Historical regression: 18 successful suites, 193 passes and one Windows skip; five timeouts and historical Publishing browser/diagram failure remain. Current MFM-07 is preparation, not release/Install approval. Production operator and actual migration, final reviewed committed release, full acceptance and independent backup remain open. No installed payload, recovery, canonical document or actual Git policy changed.

## Exact-commit build and authenticated migration candidate — 2026-12-05

See [pre-install review section 6](MFM_PREINSTALL_REVIEW.md#6-exact-commit-build-trusted-execution-and-migration-candidate--2026-12-05) for the 101-file reviewed composition, exact-commit distribution builder, independent launcher, Git index and personal session checks, exact backup and layout-transition candidate, actual 79-path baseline and target handoff proposal. All 31 MFM cases passed; the five historical timeout suites passed on rerun (46 cases), for 239 historical successful-suite passes and 270 total with MFM. Historical Publishing failure, Windows/browser/cross-host acceptance, exact committed release and actual independent backup/transition approvals remain open. No actual adoption.
