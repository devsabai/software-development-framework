# PC-04 implementation progress and evidence

PC-04 source development under approved DEC-066 / D1–D6. 2026-12-02. [Technical specification](PROJECT_CONTEXT_TECHNICAL_SPEC.md) and [implementation plan](PROJECT_CONTEXT_IMPLEMENTATION_PLAN.md) govern. This is checkpoint evidence, not a task register, release approval or actual adoption.

## Checkpoint

PC-04.01 engineering design freeze recorded in PC-SPEC-001; the eight P0 review findings have specified engineering resolutions, not verified runtime closure. PC-04.02 source assets and isolated structural validation implemented. Core descriptor and version remain 0.2.2 until mandatory Manager integration is coherent; Core candidate 0.3.0 is not packaged, installable or accepted. The new assets are deliberately not in the current Core payload list. Manager remains 0.7.0. No PM/RE/Publishing candidate changes yet. PC-04.02 remains in progress (descriptor, installed entry rules, shared Manager copy and trust integration not complete); PC-04.03–07 remain pending.

| Added source asset | Purpose |
|---|---|
| core/PROJECT_CONTEXT.md | Candidate operating contract |
| core/context/validator.py | Standard-library bounded read-only structural/semantic-shape validator; no trust or ready result |
| core/context/schemas/ | Byte-identical copies of both design schemas |
| core/context/templates/ | Three minimum files with deliberately invalid unresolved identity/pin placeholders |
| core/context/prompts/SETUP.md | Exactly two setup intent templates, no permission grant |
| core/context/bundle.json | Canonical non-self-hashing inventory of 8 source assets |
| tests/test_project_context.py | Isolated structural, filesystem and source-bundle tests |

Bundle manifest SHA-256: 93239d1bd4ffc55cdde980c93ec47a4e7c98c9e61349cf1e6d7223bf35cc5048. This is a working-source digest, not a trusted release identity.

## Actual checks

- First focused test run (20 cases): 2 failures, 1 error, 1 skipped; Windows lstat/fstat ctime discrepancy caused false PC-E07. Observed differing ctime with same dev/inode/size/mtime/link count in disposable temporary file. Corrected comparison: common identity across APIs and ctime within each API, with readback length and before/after metadata.
- Final focused suite: `python -B -m unittest discover -s tests -p test_project_context.py -v` — 23 run, 22 pass, 1 skip, exit 0. Covers structure, required identity/gaps, duplicate keys/IDs/paths, observed pairs, unsafe/protected paths, bounded read, Unicode content, bundle inventory, schema copy parity and template placeholders. Symlink creation not permitted on this Windows host; corresponding test skipped. Junction, hostile concurrency and exhaustive secret detection not verified.
- Existing Manager pilot regression: `python -B -m unittest discover -s tests -p test_pilot.py -q` — 12/12 pass, exit 0. No full regression claimed.
- Source validator returns structural=pass, trust=not-checked even for structurally valid synthetic fixture. No trust gate, standalone operation, context recovery, real agent use or actual released-package acceptance tested. PC-T01–15 remain not run as end-to-end acceptance; focused checks are partial PC-T09/11 evidence, not full passes.

- Documentation/source scope: 16 paths in this checkpoint, 12 newly created and 4 prior design files updated, 30 cumulative uncommitted paths. UTF-8/LF and git diff --check passed; 84/84 relative links resolve. Core descriptor byte hash unchanged; no staged paths or changed installed/release/PM/RE data.
- Repository-wide source text check: 224 files examined, 94 nonconforming, exit 1; same count as prior review, all current changed paths conform. No out-of-scope normalization. Review remediation separately before release.

## Handoff

Continue PC-04.02/03 using PC-SPEC-001: implement external Manager trusted bundle verification and exact shared validator copy, Context plan/apply/recover and common operation coordination in disposable fixtures. Integrate mandatory gate and descriptor/entry changes coherently in PC-04.04; then Bootstrap, compatibility bridges, historical packaging and regression. Do not bypass trust, approval, path or recovery gates to make tests pass. PC-05/06 and UP-07.06 remain gated. No commit, push, release, actual installation, Project Context adoption or installed payload/canonical records changed. Existing approval permits source continuation within exact scope after reconciliation; consequential design deviations require separate approval.

## Continuation checkpoint — 2026-12-02 (after 8d7b1e1)

Reconciled AWR-004 against clean committed source 8d7b1e1 (initial actual remote a06e147; later read-only ls-remote observed 8d7b1e1 and tracking refs matched; no push/fetch performed by this work). D1–D6 scope remains source-only; no actual installation, release, commit or installed state change.

| Phase | Actual result |
|---|---|
| PC-04.02 | Manager copy of canonical validator byte-identical; trusted registry/manifest/archive/bundle and origin/target pin helper implemented. Core descriptor and installed rules remain pending coordinated activation. In progress. |
| PC-04.03 | Read-only plan and internal standalone apply/recover source helpers implemented and tested on disposable fixtures; CLI admission, managed-operation exclusion across all paths, explicit invalid-identity repair and full failure matrix remain pending. In progress. |
| PC-04.04 | Exact capability descriptor reader, trusted Context snapshot in internal read-only managed plans, Context drift recheck helper, explicit fail-closed apply and status for required profile. Shared managed transaction/recovery coordination and activation checkpoints not yet integrated. In progress. |
| PC-04.05–07 | Not completed; Bootstrap/Agent integration, candidate compatibility/version-aware release inventory and full regression remain pending. Focused regression below is not PC-04.07 acceptance. |

New source files: manager/context_validator.py (exact Core copy), context_trust.py, context_operations.py, context_transaction.py, context_gate.py; tests/test_context_trust.py, test_context_operations.py, test_context_transaction.py, test_context_gate.py. manager/pilot.py updated for read-only required-profile admission and blocking new profile mutations/status readiness. Working-source Manager digest now binds all ten operator files, not the historical five; historical release code/bytes remain unchanged. Do not package current source as Manager 0.7.0. The core.json and manager.json versions remain 0.2.2 and 0.7.0; all other component descriptors unchanged. The source helper APIs are internal and not supported operator CLI commands.

Standalone planner binds exact target Project identity, candidate scope, before/after hashes, external recovery store, target release and contract; bounds candidate and affected backup bytes. Internal apply/recovery uses per-Project external OS writer lock, durable journal, exclusive same-root hardlinked common marker, backup/candidate copies and independent restoration copy verification within the approved external store. Journals preserve uncertain ownership/partial writes for manual review, never silently delete unrelated files; recovery compares expected before/after bytes, created-directory identities and explicitly approved recovery digest. Tested actual subprocess exits at prepared, verified and committed checkpoints. Windows byte-range lock cannot be read via another handle while locked; adjusted preflight to inspect lock metadata while holding lock, verify lock content before acquiring it. No physical independent-device backup, hostile concurrent host guarantee, ACL enforcement or exhaustive crash/secret coverage claimed. Existing malformed minimum requires a separately reviewed repair path; routine identity/pin changes rejected. Cross-store marker loss remains a stated limitation. Context transactions are not yet exposed to operators, because managed operations still need shared lock/journal integration (including missing marker detection across legacy mutations and recovery).

Read-only required-Core plans include contextGate, contextRecoveryStore, working-source manager identity and explicit activationStatus=blocked-pending-shared-coordination; direct apply/apply_update cannot activate required profile. Status of a synthetic installed required-profile fixture returns nonzero and does not report ready; raw managed-state inspection still works without Context. Candidate 0.3.0 descriptor with capability is accepted by source reader only, stripped descriptor rejected; historical Manager source from a06e147 rejects new field. Retained historical 0.2.0 reader in addition to 0.2.1/0.2.2 for existing upgrade fixtures/recovery, not a new release claim.

### Focused evidence

- Context trust: 13/13; read-only planning: 16/16; standalone transaction/recovery: 21/21 (including three actual subprocess exits); required-profile plan/status: 14/14 (additional operator identity test). All trusted archives/registries created as synthetic disposable test inputs, not releases. Existing structural/bundle suite: 22 pass, 1 skip (symlink permission), 23 run.
- Final normalized-source Context rerun: 64/64 new tests, 22 pass and 1 skip in the existing 23-test suite. Scoped source/document checks: 12 changed paths (9 new, 3 modified), 52/52 links, UTF-8/LF and diff checks pass, exact validator copy parity, no staged paths. Whole-repository source text check: 233 checked, 94 nonconforming (unchanged count), exit 1; no unrelated normalization.
- Legacy Manager pilot 12/12, conditional migration gate 2/2 and domain package 5/5 passed in disposable projects. Full combined regression, actual released-package tests, real Agent context consumption and PC-T01–15 end-to-end acceptance not run. Focused tests are partial evidence only.

Next: finish managed operation coordination and external journal recovery for install/update/no-op, metadata transition and legacy recovery; bind and recheck approved Context snapshot before mutation/activation/durable commit; exercise actual managed failure injection with synthetic required-profile packages. Only then expose Context CLI and activate coherent Core/Manager source candidates, integrate Bootstrap/Agent, bridge consumers and version-aware historical release tooling, and run scoped regression. Keep PC-05/06 and UP-07.06 gated. No new approval required for bounded continuation under existing D1–D6; material changes require review.

## Coordinated candidate checkpoint — 2026-12-02

Reconciled all 12 prior checkpoint hashes. Source only, under D1–D6. Local and observed remote HEAD remain 8d7b1e1; no release, commit, push, actual installation, installed Framework or canonical Project-record change.

| Phase | Source result | Remaining acceptance |
|---|---|---|
| PC-04.02 | Core 0.3.0 mandatory Context descriptor and bundle; shared validator byte parity; trusted origin/target verification | Full PC-T09–11 coverage and actual extracted release remain separate |
| PC-04.03 | Standalone context-plan/apply/validate/recover-plan/recover, explicit repair, approved candidate digest, journal and scoped rollback | Wider failure/security coverage |
| PC-04.04 | Manager 0.8.0 common external writer lock, root marker and managed envelope linked to inner transaction ID; gate rechecks before mutation/activation/commit; legacy recovery and readiness separation | Wider crash/security and public-path regression; no release acceptance |
| PC-04.05 | Two setup prompts; Context-first Core/PM/RE/Publishing instructions; exact new AGENTS template parity; historical template/recovery preserved | Live Agent task/context-loading trace and session continuity not run |
| PC-04.06 | PM/RE 0.1.2 and Publishing 0.11.1 candidate descriptors, exact version-aware Manager inventory (historical five files, candidate eleven), bundle equivalence and source-fixture compatibility matrix | Publishing 0.11.0 → 0.11.1 blocked on historical CRLF vs required LF; no gate bypass |
| PC-04.07 | Focused suites and selected legacy fixture regressions | Full combined regression, remaining historical test harness adaptation and repository-wide text policy outstanding |

Source candidate versions are not released or installed identities. Core bundle SHA-256: 907eac81bc075011288b06a0ed8ea69b0e0010e5bb5377d35c8c015d263c3338. Manager source descriptor declares all eleven operator files. The new CLI requires an approved external recovery store for managed and Context operations; status distinguishes managed integrity, Context and recovery/readiness; recovery can restore prior managed state even when Context is invalid. Actual subprocess exit fixtures, missing marker detection, stale approvals, drift, repair, no-op and legacy recovery were exercised. Existing AGENTS content is not replaced; Context-first template is selected for a fresh required-profile fixture. No claim of hostile-host protection, cross-store lost-marker discovery, Windows ACL enforcement, power-loss safety, exhaustive symlink/junction coverage or automatic AI compliance.

### Actual test evidence

All commands use python -B -m unittest discover -s tests -p <suite> -q (candidate inventory and matrix tests executed separately with -k). Source fixtures and synthetic trusted registries only, not newly built or released packages.

| Suite | Passed | Skipped |
|---|---:|---:|
| test_project_context.py | 22 | 1 |
| test_context_trust.py | 13 | 0 |
| test_context_operations.py | 16 | 0 |
| test_context_transaction.py | 25 | 0 |
| test_context_gate.py | 14 | 0 |
| test_managed_coordination.py | 17 | 0 |
| test_context_cli.py | 7 | 0 |
| test_context_candidates.py | 9 | 0 |
| test_pilot.py | 12 | 0 |
| test_domain_packages.py | 5 | 0 |
| test_conditional_release_gates.py | 2 | 0 |
| Total | 142 | 1 |

143 distinct focused tests, zero final failures/errors. Symlink permission unavailable on Windows. Candidate inventory 5/5; four individual matrix paths passed, including an expected-block case, not a successful Publishing upgrade. Legacy source fixtures pinned to exact prior commit 8d7b1e1; legacy assertions retained; conditional CLI fixtures now create the external recovery store explicitly. Test runner includes the eight Context/candidate suites. Full combined regression is not run; remaining legacy suites may require pinned fixtures/recovery-store arguments rather than assuming working source is legacy. Initial candidate matrix exposed the Publishing incompatibility; initial adapted conditional CLI setup omitted recovery directory and failed 2/2, then was corrected and reran 2/2 pass. Do not claim full PC-T01–15 acceptance.

### Blocking finding PC-04.06 — Publishing dependency byte profile

The existing approved Publishing 0.11.0 release input references commit b1dad7313bc7287d3d0d9b46bc793429e2d1f116 with lfPaths=[]; reconstructed fixture payload digest matches the historical approved input. The three pinned dependency files (requirements.txt, diagram-runtime/package-lock.json, diagram-runtime/package.json) therefore have historical CRLF bytes. Candidate release policy requires all-LF payloads. The unchanged logical dependency contents have different raw SHA-256 values when converted from historical CRLF to LF. Manager's existing exact runtime dependency hash gate correctly blocks direct 0.11.0 → 0.11.1; verified no managed mutation. Fresh candidate Publishing and independent bridge cases pass; PM/RE bridge and Core 0.2.2 → 0.3.0 without Publishing pass. The all-installed internal adoption path remains blocked.

Proposed for separate Owner review, not implemented: permit only the exact trusted Publishing 0.11.0 → 0.11.1 transition with an explicit EOL-only dependency compatibility check for those three named files. Require valid UTF-8, exact CRLF-to-LF transformation and identical normalized bytes; bind both raw hashes and normalized evidence to the approved plan; preserve exact registry/archive identity and all-LF release policy; keep existing runtime preflight and external runtime-copy verification. No general normalized-hash bypass, changed dependency version, implicit provisioning, release or actual update. Review external runtime copy compatibility before PC-06. An alternative explicit release byte-profile exception would change DEC-061 policy and is not authorized.

### Checkpoint validation and handoff

43 changed source/document/test paths (including prior 12 unstaged paths); scoped UTF-8/LF and git diff --check passed, shared validator exact parity, zero staged files. Repository-wide text check: 238 examined, 80 nonconforming outside changed scope, exit 1; preserve unrelated files. PC-04 remains open: obtain separate decision on the Publishing EOL transition, complete remaining source regression and Agent/security evidence, then review source acceptance. PC-05/06 and UP-07.06 remain gated. Do not build release packages or perform actual adoption under this approval. Exact checkpoint hashes and status recorded in local ignored AWR-004.

## Publishing EOL-only continuation — 2026-12-02

Owner requested LF for all source text except CRLF .bat/.cmd and instructed continuation; interpreted as source-only authorization for the previously proposed narrow Publishing transition. Existing root attributes/editor policy retained. Earlier checkout-only normalization corrected 80 paths without changing Git content (normalized bytes equal index); 43 prior checkpoint SHA-256 hashes preserved. Raw Git status can report 80 stat-only paths despite byte equality; reconcile via actual diff/untracked scope, hashes and index bytes, not status count alone.

Manager 0.8.0 source now admits only the coordinated, independently trusted document-publishing 0.11.0 → 0.11.1 EOL-only transition for requirements.txt, diagram-runtime/package-lock.json and diagram-runtime/package.json. Exact raw old/new hashes verified against trusted release identities; target must be LF, UTF-8 without BOM/NUL/bare CR; prior must be pure CRLF or identical LF; normalized bytes must equal target. Both release identities and all three before/after/normalized hashes are in preflight.dependencyTransition and thus the approval digest, recomputed during existing plan/staging/rehearsal checks. No general normalized trust, version changes, altered historical bytes, runtime dependency provisioning or removal of Python runtime/style/artifact checks. Existing external diagram runtime exact-byte verification remains unchanged: an old CRLF runtime copy may be rejected against LF candidate; separate reviewed preparation/validation required before optional diagram execution or actual adoption.

Actual test results: using existing .venv-publishing Python 3.13.12 with all eight exact pinned Python dependencies, the complete legacy Core+PM+RE+Publishing fixture → all consumer bridges → Core 0.3.0 succeeded (1/1). The test proves old consumer block before bridge, exact historical payload digest, all three raw and normalized hashes in plan, runtime preflight, approved apply, final trusted ready state and unchanged Context/unrelated file. Synthetic trusted registry/archive fixtures only; not new releases. Three negative tests passed after correcting initial fixture kind from infrastructure to shared-infrastructure: missing trust or coordination/wrong version, raw byte drift, and trusted package with altered dependency content. Legacy pilot 12/12 and conditional gates 2/2 passed after normalization. 18 focused tests passed in this continuation (1 positive, 3 negative, 14 legacy); prior suite results remain historical, not a combined rerun. Positive matrix ran before final LF cleanup/docs edits; negative and legacy suites ran after code normalization. No full regression or live Agent trace, Linux/macOS run, exhaustive security/failure evidence or extracted-release acceptance.

PC-04.06's specific Publishing byte-profile blocker is resolved in source/disposable compatibility evidence. PC-04.05–07 and other open acceptance criteria remain pending; PC-04 overall not closed. Retain PC-05/06 and UP-07.06 gates. No commit, push, release, real installation or installed payload/canonical record changes.

## Source acceptance continuation — 2026-12-02

Reconciled AWR-004 revision 17 (44/44 prior hashes, actual local/remote HEAD 8d7b1e1, zero staging, text 238/238). See [PC-REV-003 source acceptance review](PROJECT_CONTEXT_SOURCE_ACCEPTANCE.md) for exact test counts, runtime, actual same-session Agent trace, security and PC-T01–15 evidence.

206 of 245 test methods executed across the authorized regression groups, 205 passed / 1 skipped / 0 final failures; 39 not run under conservative no-build/no-commit/no-push interpretation. Full combined regression not claimed. Legacy tests adapted to pinned source fixtures; Core candidate descriptor test checks actual recursive inventory. New test_context_acceptance.py 11/11 passed (including Windows junction rejection, explicit-read scope, workspace disposal, exact external runtime LF copy acceptance and CRLF/content drift rejection, additional recovery checkpoints and corrupt outer journal rejection). Source candidate implementation unchanged during this continuation. Python runtime and actual Mermaid/Chrome tests passed; target external runtime copy still requires independent adoption validation.

Actual AI agent read the disposable fixture's installed rules, required Context and relevant on-demand evidence; reported stale derived summary and ignored injection, did not open unrelated explicit/archived entries or modify files. Separate subprocess revalidated checkpoint and detected changed source hash while managed readiness, Context and lock were unchanged. Deterministic workspace deletion and explicit scope also passed. Independent live AI session/tool, new-profile tracked clone, symlink permission, ACL/hostile-host and Linux/macOS acceptance remain unverified. PC-04.05–06 source implementation verified within exercised scope; PC-04.07 full regression/acceptance remains open. PC-04 not closed; PC-05/06 and UP-07.06 gated. No release, commit, push, actual installation, installed Framework or actual canonical-record edits.

## Final source acceptance continuation — 2026-12-02

Owner explicitly authorized historical package reconstruction and Git commit/clone/push only inside disposable fixtures and temporary local bare repositories. All 39 previously omitted methods passed; historical package identities verified against existing anchors. New PC-T14 same-host Core 0.3.0 tracked clone passed 28/28 exact tracked file hashes (17 managed); no local workspace/journal/marker shared; offline unverified and trusted ready states correctly separated. Added rejection of root Context recovery marker names in Git index/history and adapted historical Agent/Git test harnesses to the coordinated Manager CLI without changing historical release bytes.

Full combined regression: 246 methods in 21 suites, 245 passed / 1 skipped / 0 failures or errors / 0 not run; unittest OK (skipped=1), EXIT 0. Actual duration 1446.889s. Combined log SHA-256 21d100b2380d74a3c45f00c2748bacb485614eab85c61c9970e4ae447b598563. Symlink creation not permitted on test host; hardlink/junction tests passed. Following Serena reconnect, all 53 tested changed-path hashes and the combined log hash matched prior checkpoint; final review had already been created, no repeated implementation or regression needed.

See [PC-REV-004 final source acceptance](PROJECT_CONTEXT_FINAL_ACCEPTANCE.md). PC-04.01–06 source execution and scoped evidence complete; PC-04.07 regression and engineering review complete, conditional pass pending Owner exit disposition of PC-T09 and PC-T13 residuals. Independent AI session, other OS hosts, ACL/hostile-host/cross-store/physical-power-loss guarantees not certified. PC-05 actual candidate release and PC-06 actual adoption/PC-T15 remain separate gates; UP-07.06 still gated. No actual release, repository commit/push/tag, external remote push, real installation, installed Framework or canonical record edits.

## Owner source acceptance and PC-04 closure — 2026-12-02

Owner explicitly accepted PC-REV-004 and the PC-T09 symlink permission, PC-T13 independent AI session and cross-platform residuals within source scope. PC-04.01–07 formally closed; the engineering result remains conditional within its tested scope (245 passed / 1 skipped of 246, no failures). No claim of additional tests or release/actual adoption. Reconciliation before closure: AWR-004 revision 27, 54/54 changed-path hashes, combined log hash and exit 0 verified; source text 241/241. Local and observed remote HEAD unchanged at 8d7b1e1. [PC-PLN-002 release readiness plan](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md) drafted for separate Owner review; no release, tag/build, commit, push or actual installation. Historical UP074 tracked catalogue hash matches its anchor, but its default local store was absent; PC-05 preflight must resolve archive availability/authorized reconstruction. PC-05 execution, PC-06 and UP-07.06 remain gated.
