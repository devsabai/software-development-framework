# PC-04 final source acceptance review

PC-REV-004 | 2026-12-02 | Final engineering review of bounded source/disposable acceptance | Conditional source engineering pass — Owner accepted scoped residuals; PC-04 closed 2026-12-02

Basis: [PC-PLN-001](PROJECT_CONTEXT_IMPLEMENTATION_PLAN.md), [PC-SPEC-001](PROJECT_CONTEXT_TECHNICAL_SPEC.md), [PC-REV-003](PROJECT_CONTEXT_SOURCE_ACCEPTANCE.md), [implementation progress](PROJECT_CONTEXT_IMPLEMENTATION_PROGRESS.md), [PC-T01–15](PROJECT_CONTEXT_IMPACT_REVIEW.md), DEC-061/066. This review supersedes the incomplete regression counts and PC-T14 not-run status in PC-REV-003, while preserving its actual Agent/runtime/security evidence and limitations. It is not release or adoption approval.

## 1. Authorization and reconciliation

Owner explicitly authorized historical package reconstruction, local Git commit/clone/push only in disposable fixtures and temporary local bare repositories, completion of the 39 omitted methods, PC-T14 and full regression. Actual Framework Repository release, commit, push, external remote push, actual installation and installed changes remain prohibited. At entry AWR-004 revision 21: 50/50 hashes matched actual diff/untracked inventory; HEAD and observed remote main both 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8; source text 240/240; zero staging. Git fixture subprocesses use file-only transport, no global/system Git configuration or prompts; test overrides removed for full run. Historical build outputs confined to disposable roots, never release storage or tags in the real repository. Historical input/registry/manifests verified without changing original bytes. Existing Python environment reused; no provisioning.

## 2. Changes and new-profile clone

- tests/test_git_portability.py now uses current Manager's explicit external recovery store, coordinated process-crash paths, structured status exit 2 for unverified provenance and verified terminal recovery result names. Local transport only. Retains original checks for payload hashes, user records, backup/rehearsal, staged/dirty/diverged state, concurrent lock, trust, history and recovery.
- tests/test_project_agent.py exercises the current coordinated CLI and exact approved recovery; historical Agent template pinned to Git commit 8d7b1e1, preserving original v1 bytes. tests/test_external_pilot_guide.py similarly verifies the historical template rather than comparing it to the new Context template.
- manager/pilot.py: bounded Git local-data guard also rejects root .project-context-operation and .pc-marker-* names (case-insensitive) in index/history and existing mutation preflight. Found during PC-T14 review. No schema, release, compatibility or recovery bypass.
- tests/test_context_acceptance.py: new TrackedContextTests.test_context_profile_tracked_clone_and_local_marker_guards. Real Git init, commit, clone in disposable project, full Core 0.3.0 source candidate using synthetic trusted fixture. 28/28 tracked file hashes identical (17 managed files), including LF Context and CRLF run.cmd. Workspace, managed transactions and common marker absent from clone. New separate empty external recovery store; offline status exit 2, managed integrity verified but provenance/Context unverified; trusted status ready and same state digest. Editing Project-owned identity Markdown changes Context snapshot without lock rewrite; missing identity blocks readiness; exact prior identity bytes restored and managed lock remained unchanged. A separate post-restoration readiness check was not run. Negative fixture index entries for both marker forms rejected; deliberately committed then removed markers still rejected by historical range check. Git-check covers managed bytes/local-data policy; Context readiness and exact Context tracked bytes verified separately, not a claim git-check itself is a Context validator or secret scanner. Windows same-host scope only.

## 3. Actual full combined regression

Command (existing compatible .venv-publishing Python 3.13.12):
python -B tests/run_tests.py --combined --logs .workspace/test-logs/pc04-final-r24

The runner launched foreground with sanitized environment (GIT_ALLOW_PROTOCOL=file and Git configuration isolation; no AISDF_TEST_* overrides). Tool retry returned FileExistsError because the original runner had already created the log directory and was running; no second run or overwrite, original process and log monitored to completion. Final summary returncode=0; actual unittest summary Ran 246 tests in 1446.889s, OK (skipped=1); EXIT 0. Start 2026-12-02T15:31:32.552306+00:00, finish 2026-12-02T15:55:41.001409+00:00. Combined log SHA-256 21d100b2380d74a3c45f00c2748bacb485614eab85c61c9970e4ae447b598563. Local log is disposable supporting evidence; this retained review records its substantive results independently, not a required workspace dependency. All 53 actual changed paths matched pre-combined checkpoint after run. Test inventory via AST 246 methods / 21 suites. Source text checked 240/240 during run.

| Suite | Pass | Skip |
|---|---:|---:|
| test_agent_workspace.py | 11 | 0 |
| test_conditional_release_gates.py | 2 | 0 |
| test_context_acceptance.py | 12 | 0 |
| test_context_candidates.py | 12 | 0 |
| test_context_cli.py | 7 | 0 |
| test_context_gate.py | 14 | 0 |
| test_context_operations.py | 16 | 0 |
| test_context_transaction.py | 25 | 0 |
| test_context_trust.py | 13 | 0 |
| test_domain_packages.py | 5 | 0 |
| test_extended_upgrade.py | 11 | 0 |
| test_external_pilot_guide.py | 1 | 0 |
| test_git_portability.py | 15 | 0 |
| test_local_release.py | 7 | 0 |
| test_managed_coordination.py | 17 | 0 |
| test_pilot.py | 12 | 0 |
| test_project_agent.py | 9 | 0 |
| test_project_context.py | 22 | 1 |
| test_publishing.py | 23 | 0 |
| test_publishing_package.py | 4 | 0 |
| test_upgrade_recovery.py | 7 | 0 |
| **Total** | **245** | **1** |

246 executed, zero failures/errors, zero undiscovered/not-run methods in suite inventory; one actual skipped method test_symlink_refused_if_supported (symlink creation not permitted on test host). Windows junction and hardlink tests passed. This is 100% execution of discovered methods including one skip, not 100% security/code coverage. Previously omitted 39 methods passed in split runs and combined. Initial LocalRelease run 6 pass / 1 error because three recently edited test files had CRLF; normalized those paths under DEC-061 and complete combined run passed source text assertion. No initial failure hidden.

## 4. Final PC-T matrix

| Scenario | Engineering disposition |
|---|---|
| PC-T01 | Scoped pass: standalone create/adopt/repair/no-op, unrelated bytes unchanged; no full Framework in Mode 01. |
| PC-T02 | Scoped pass: trusted synthetic required profile, independent selected components, same-session Agent reads actual fixture. |
| PC-T03 | Scoped pass: byte-preserved Context reuse between modes. |
| PC-T04 | Scoped pass: trust/descriptor/gate/readiness and old Manager rejection. |
| PC-T05 | Scoped pass: required drift and exact plan rejection/recovery; actual subprocess termination and additional checkpoint injection. |
| PC-T06 | Scoped pass: managed rollback preserves independent Context; exact prior bytes and user data. |
| PC-T07 | Scoped pass: invalid Context blocks readiness, explicit repair/recovery, committed payload finalization independent of Context. |
| PC-T08 | Scoped pass: actual same-session Agent trace, explicit scope rehearsal, archived excluded; no universal AI enforcement. |
| PC-T09 | Conditional: structural/path/resource/duplicate/hardlink/junction tests pass; actual symlink test skipped for OS permissions. |
| PC-T10 | Scoped pass: stale observation, authoritative-source conflict and unknown scope reported; semantic truth/as-is-to-be breadth not exhaustive. |
| PC-T11 | Scoped pass: malicious instruction treated as data in exercised task; no exhaustive hostile-host/secret scanner guarantee. |
| PC-T12 | Source pass: 12/12 candidate matrix including all-consumer bridge, legacy extracted historical acceptance, exact EOL-only transition, runtime and archive identity checks; actual new extracted release belongs to PC-05. |
| PC-T13 | Conditional: actual same-session Agent and independent subprocess revalidation/workspace deletion; independent new live AI conversation/provider not executed. |
| PC-T14 | Scoped pass: real same-host tracked clone 28/28 byte hashes, 17 managed, trusted/offline distinction, local marker guards; no cross-host claim. |
| PC-T15 | Not run / out of PC-04 scope; actual approved internal adoption at PC-06. |

## 5. Exit disposition and remaining gates

PC-04.01 design freeze complete; .02–.04 implemented and exercised in full regression; .05 Context-first instructions and actual same-session Agent evidence passed within scope; .06 source compatibility, historical regression and PC-T14 passed; .07 combined regression complete with environmental skip. Original engineering disposition: **conditional pass / ready for Owner exit review**, not unconditional formal sign-off. At review time PC-T09 and PC-T13 required explicit Owner disposition or additional host/session evidence; see subsequent acceptance in section 6. Linux/macOS, ACL/hostile-host races, cross-store lost-marker and physical power-loss safety not certified. New exact released packages and actual external runtime preparation/validation still belong to PC-05/06, not this source fixture. Actual internal adoption, PM/RE use and UP-07.06 remain gated.

No new candidate package release, real repository commit/push or tag, actual project installation, installed Framework edit or canonical Project-record mutation. Candidate versions remain Core 0.3.0, Manager 0.8.0, PM/RE 0.1.2, Publishing 0.11.1.

## 6. Owner acceptance and formal closure — 2026-12-02

Owner explicitly approved PC-REV-004 and accepted the recorded PC-T09, PC-T13 and cross-platform limitations within source acceptance. PC-04 is formally closed on that basis. This disposition does not change the original test outcomes: 245 passed, 1 skipped, zero failures of 246; independent live AI session and Linux/macOS are not tested. The other documented security/recovery limitations and separate actual-release/adoption gates remain intact. No retroactive certification.

Owner authorized updating AWR-004, roadmap and associated evidence and preparing the [PC-05 Release Readiness Plan (PC-PLN-002)](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md) for review only. No release, commit, push or actual installation authorized; no tag or package build, actual adoption, installed changes or dependency provisioning. PC-05 execution requires separate approval; PC-06 and UP-07.06 remain gated.
