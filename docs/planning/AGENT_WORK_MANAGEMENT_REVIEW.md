# UP-06.5 — Agent Work Management & Session Continuity Review

DEC-063 | Owner-approved implementation | Core 0.2.2 development candidate | 2026-12-01

Owner approved UP-06.5.01–15 with subsequent requirements: root .workspace/ is local-first, disposable, never a required Project dependency, ignored by default; personal branch exception only, no shared workspace history. Inspect Git freshness before execution/resume, warn and obtain approval for synchronization, reconcile actual Project state against previous plan. Keep .framework/ for Framework-only data. No real Project installation, push, source commit or public release under this development approval.

## Implementation and work items

| Item | Evidence / status |
|---|---|
| UP-06.5.01 Intent Classification Policy | AWF-001 intent table and read-only/approval behavior. Implemented instruction contract, not a classifier runtime. |
| UP-06.5.02 Agent Work Record Contract | AWR v1 metadata, revision, evidence, local IDs, example and persistence rules. |
| UP-06.5.03 Work Lifecycle & Status Model | AWR v1 work, step, reconciliation states and transition rules. |
| UP-06.5.04 Execution Planning & Approval Workflow | AWF-001 plan-before-write, exact scope, approval and per-step gate. |
| UP-06.5.05 Continuous Progress & Checkpoint Persistence | Save before/after steps, compare bytes/revision, atomic replacement where supported; interrupted-step evidence review. |
| UP-06.5.06 Session Startup, Handoff & Resume Protocol | Current intent, installed state, baseline, relevant local bytes and next action; absent/ambiguous work behavior. |
| UP-06.5.07 Disposable Agent Workspace Architecture | AWS-001 root workspace, lazy creation, optional areas, separation from managed state. |
| UP-06.5.08 Core Integration & Agent Instructions | Core 0.2.2 README routes to three new managed Markdown rules; development root AGENTS.md updated. No Manager/template byte changes. |
| UP-06.5.09 Interruption, Continuation & Conflict Tests | 11/11 new fixture cases; 22/22 focused regression cases. Live AI behavior not verified. |
| UP-06.5.10 Local Release Candidate & Documentation | Development package identity prepared; guide/roadmap/decision status updated; separate source commit, tag, immutable ZIP/registry and released-Core acceptance pending. |
| UP-06.5.11 Git Repository Synchronization Policy | AWF-001 actual authorized fetch, ahead/behind/diverged/dirty/unknown, exact reviewed fast-forward, no implicit push or overwrite. |
| UP-06.5.12 Work State Reconciliation & Change Impact Analysis | Baseline full IDs, local input hashes/revisions, changed-path impact, invalidated approvals and revalidation. |
| UP-06.5.13 Multi-User & Multi-Agent Collaboration Policy | Local assignment, private records, no cross-user ID uniqueness or distributed locking; shared coordination via canonical task/issue policy. |
| UP-06.5.14 Workspace Isolation, Git Protection & Dependency Rules | AWS-001 no reverse data dependency, shared branch/history exclusion, root Git ignore, source normalizer excludes workspace. |
| UP-06.5.15 Workspace Data Promotion & Disposal Policy | AWS-001 independent durable Project evidence, Human disposal, no rollback or automatic recreation. |

Normative source: [Agent Workflow](../../core/AGENT_WORKFLOW.md), [AWR Contract](../../core/AGENT_WORK_RECORD.md), [Workspace Policy](../../core/AGENT_WORKSPACE.md), [Core entry](../../core/README.md). Work records are advisory and disposable, not canonical Domain artifacts. Optional workspace convention in instructions or Git protection is not a required data dependency. Core 0.2.2 is additive instruction-only: same contractVersion 0.1.0, directFrom 0.2.1, no migration. Existing PM, RE and Publishing compatibility ranges include 0.2.2; no changes to their payload or Manager 0.6.0 (which already routes fresh Project instructions to Core README). Existing Project-owned root instructions are not overwritten by update. Actual use requires an authorized AI/Human to follow instructions; there is no enforced runtime classifier, schema validator, distributed lock, Git hook or CI/branch protection. AWR persistence is single-writer best effort, not a hardware-loss or cross-host atomicity guarantee.

## Observed validation

Windows, actual trusted Manager 0.6.0 from verified UP-06.4 snapshot, verified old Core/PM/RE/Publishing packages, **development Core 0.2.2 source** for target. All target repositories and projects in tests are temporary. Git collaborator push/fetch operations use a local bare fixture remote only.

- test_agent_workspace.py: **11/11 passed**, 19.068s. Six Git fixtures: stale cached equality, actual fetch/behind, exact fast-forward, dirty overlap refusal, ahead/diverged refusal, ignored-file collision, private branch history and missing upstream/failed fetch. Two contract fixtures: exact payload/LF/links and simulated interrupted record save/reconciliation/revision conflict. Three package fixtures: fresh Core-only install without workspace; actual direct Core 0.2.1 -> 0.2.2 with all three consumers retained, byte-identical local workspace, custom AGENTS.md and PM source records; after simulated Human workspace disposal, unchanged managed inventory/status, application execution and installed Publisher validate/publish/status for one draft PM recipe and portal. Process exit at prepared Core upgrade and approved rollback preserve local workspace; retry preserves it too.
- test_pilot.py: 12/12 passed (1.774s).
- test_conditional_release_gates.py: 2/2 passed (3.987s); T06/T07/T08 remain closed.
- test_upgrade_recovery.py: 7/7 passed (16.171s).
- test_extended_upgrade.py targeted test_core_update_consumer_compatibility_and_rollback: 1/1 passed (2.057s). Synthetic next Core fixture version advanced from 0.2.2 to 0.2.3 because actual development Core is now 0.2.2.
- Total: 33/33 targeted cases, no skips. Initial new-suite run had 3 failures (CRLF files from editor, two Git clones configured autocrlf after checkout); normalized new source files and set fixture clone autocrlf before checkout. Re-ran, added recovery test, final 11/11. No production/user project touched.
- Intent classification, natural-language routing, live session handoff, data promotion and multi-agent behavior are instruction contracts/scenario coverage; no live LLM evaluated, no full combined regression, no general cross-platform or arbitrary application build claim. Git commands tested against local fixture remotes, not actual hosted upstream.

## Release preparation (UP-06.5.10)

Development payload aggregate SHA-256:
`9820fcba6fc80785efe2f2b24b559efe1190275c21d83a253580e408f59c4061`

This is not committed-source or immutable release evidence. Current verified local baseline remains UP-06.4: Core 0.2.1, Manager 0.6.0, PM/RE 0.1.1, Publishing 0.11.0, historical Manager 0.5.1. No old input, registry, manifest, package payload or tag modified. Source root main at a13a35182d36ef8587c0fc40cabe9ecf23d554b6 initially matched cached upstream; actual remote freshness unverified (no live fetch). Development work local only, explicitly approved UP-06.5 scope. No pull.

After separate explicit source commit authorization, verify exact LF Git blobs against payload digest, annotated local tag core/v0.2.2 on that commit. Retain all six entries from [UP-06.4 input](../../releases/LOCAL_PILOT_UP06_4_INPUT.json) unchanged. Add seventh entry id core, version 0.2.2, source core, descriptor core.json, full source commit, tag core/v0.2.2, expected digest above, lfPaths core.json, README.md, ARTIFACTS.md, AGENT_WORKFLOW.md, AGENT_WORK_RECORD.md, AGENT_WORKSPACE.md. New reviewed input LOCAL_PILOT_UP06_5_INPUT.json and new store releases/storage/local-pilot-up06.5; never overwrite previous snapshots. Build exact committed blobs, compare original six identities and ZIP/manifest bytes, independently review new registry anchor, verify all seven versions, record registry/input/anchor and manifest. Extract new Core and rerun workspace package fixtures against extracted release bytes (adapt fixture target selection without changing released Core); independently rebuild and compare registry. Update installation guide, prompts, bootstrap and README after verification, then record closure. Do not create package under historical identity, push or install into a real Project.

UP-07/07.1 pending immutable release review and separate actual target/scope/backup/plan approval. UP-08–10 unchanged.
