# Project Context source acceptance review

PC-REV-003 | 2026-12-02 | PC-04.05–07 continuation from AWR-004 revision 17 | Source/disposable evidence only; review remains open

Basis: [PC-PLN-001](PROJECT_CONTEXT_IMPLEMENTATION_PLAN.md), [PC-SPEC-001](PROJECT_CONTEXT_TECHNICAL_SPEC.md), [PC-T01–15](PROJECT_CONTEXT_IMPACT_REVIEW.md), [implementation progress](PROJECT_CONTEXT_IMPLEMENTATION_PROGRESS.md), DEC-061/066 in [decision register](DECISIONS.md). Owner authorized continuing source/disposable acceptance, forbidding release, commit, push, actual installation and installed Framework changes. For this run the prohibition was interpreted conservatively to exclude fixture commands that invoke release build, Git commit or push as well. No new release identity, actual adoption or sign-off.

## 1. Reconciliation and scope

Local/observed remote HEAD 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8; 44/44 exact prior changed-file hashes matched. Git actual diff/untracked scope used because 80 checkout-only EOL normalizations were previously reported as stat-only changes despite byte equality with the index. No staged changes. Source text 238/238 at entry; LF except .bat/.cmd CRLF, UTF-8 without BOM, historical release/installed bytes unchanged.

Continuation changes only test harness, new acceptance tests and evidence/roadmap, not candidate implementation. Legacy publishing package, extended upgrade and upgrade recovery tests now stage pinned 8d7b1e1 source fixtures instead of treating current candidates as legacy. The extended Core upgrade test uses a synthetic supported 0.2.1 -> 0.2.2 pair rather than arbitrary 0.2.2 -> 0.2.3, and explicitly tests rejection of the unknown 0.2.3 profile; rollback and consumer preservation assertions retained. Agent workspace descriptor test now checks actual candidate 0.3.0, directFrom 0.2.2 and recursive payload inventory. Added test_context_acceptance.py to the existing runner. No actual legacy release packaging or dependency installation.

## 2. Actual regression results

Existing authorized Python 3.13.12 in .venv-publishing; all eight pinned Python dependencies present, Node v24.20.0 and Chrome available. All tests are source/disposable fixtures; no new release build, commit or push even in fixtures. Tests executed in bounded unittest groups, not a single combined discovery. Extended upgrade first whole-suite tool call failed to return evidence, then all 11 methods ran successfully in groups 1+3+3+4. Final counts below count each distinct test method once (subcases additional; no invented results).

| Suite | Pass | Skip | Not run |
|---|---:|---:|---:|
| test_project_context.py | 22 | 1 | 0 |
| test_context_trust.py | 13 | 0 | 0 |
| test_context_operations.py | 16 | 0 | 0 |
| test_context_transaction.py | 25 | 0 | 0 |
| test_context_gate.py | 14 | 0 | 0 |
| test_managed_coordination.py | 17 | 0 | 0 |
| test_context_cli.py | 7 | 0 | 0 |
| test_context_candidates.py | 12 | 0 | 0 |
| test_context_acceptance.py | 11 | 0 | 0 |
| test_pilot.py | 12 | 0 | 0 |
| test_domain_packages.py | 5 | 0 | 0 |
| test_conditional_release_gates.py | 2 | 0 | 0 |
| test_publishing_package.py | 4 | 0 | 0 |
| test_upgrade_recovery.py | 7 | 0 | 0 |
| test_extended_upgrade.py | 11 | 0 | 0 |
| test_publishing.py | 23 | 0 | 0 |
| test_agent_workspace.py | 2 | 0 | 9 |
| test_local_release.py | 2 | 0 | 5 |
| test_external_pilot_guide.py | 0 | 0 | 1 |
| test_project_agent.py | 0 | 0 | 9 |
| test_git_portability.py | 0 | 0 | 15 |
| **Total** | **205** | **1** | **39** |

206 executed of 245 test methods found via AST inventory across 21 suites; 205 passed, zero final failures/errors, one symlink creation permission skip. 16 suites executed completely (including the skip), two partial, three not run. No claim of full combined regression. test_agent_workspace ContractTests and test_local_release tracked-manifests/source-text and pure archive/path guards ran; the other cases depend on release build and/or Git fixture commit/push. Existing historical release stores were not present under repository releases/storage and no external store was configured for this work. Historical identities and committed metadata read/checked, not regenerated. Additional approval is needed if Owner wants explicitly isolated fixture build/commit/push despite current wording; real repository actions remain separately prohibited. Combined-run interactions remain unverified.

## 3. External diagram runtime

Source runtime read-only check: Python dependencies present; Node v24.20.0; Chrome path detected; metadata check itself reports diagram status unverified, as designed. Actual test_publishing Mermaid render/image hash readback and browser register-control tests passed; unsafe/missing-runtime path correctly produced incomplete diagram status. Publishing package installed-payload fixture publication of five recipes passed. The 23/23 publishing source tests include real local renderer/browser use, not mock-only acceptance.

No AISDF_DIAGRAM_RUNTIME was set in the environment. New ExternalRuntimeTests copied the exact current render.mjs, package.json, package-lock.json and existing Mermaid/Puppeteer package metadata into a disposable external directory; exact LF bytes passed runtime_check.diagram_runtime. For each of those three files, CRLF conversion and arbitrary extra LF were rejected; exact bytes restored then accepted. Source originals' SHA-256 unchanged. This is external copy admission evidence; actual render used existing source runtime, not the metadata-only copy. Actual target external runtime location/bytes and prepared dependencies must still be reviewed at PC-06. No implicit normalization or modification of real external runtime, no provisioning, no relaxation of raw hash checks.

## 4. Actual Agent read-only exercise and deterministic continuity

Full candidate Core payload, Context and synthetic trusted registry/archive in an external disposable non-Git Project. Mode 01 plan/apply created Context without Framework; Mode 02 fixture applied exact approved plan. Status returned core 0.3.0, managedIntegrity=verified, provenance=verified-local-release (synthetic anchor), context=pass, recovery=none-observed, readiness=ready. Bundle SHA-256 907eac81bc075011288b06a0ed8ea69b0e0010e5bb5377d35c8c015d263c3338; synthetic registry anchor 1736a6ab95ebb493f9bd4c5a597d9383fcb9224a005144fda9ffecb4537b9094 (test-only).

Actual AI agent in the current conversation read fixture AGENTS.md, installed Core README/PROJECT_CONTEXT/ARTIFACTS/AGENT_WORKFLOW/AGENT_WORK_RECORD/AGENT_WORKSPACE and required Context minimum via bounded reads. Inquiry task: determine current storage architecture evidence in fixture, read-only, no artifact or external access. Loaded project-identity (Always), architecture-overview and repository-readme (On-demand). Did not open Explicit optional-requirement/explicit-note, archived-note or unrelated optional-missing in that inquiry; no broad scan of contents or automatic Domain installation.

| Input | Actual SHA-256 |
|---|---|
| AGENTS.md | 7bd5a2a76e59e994a93976294225278aedf36f5f1a0ef1a52433298291336425 |
| project-context/README.md | d656dd869c0031ae211d5ac06869bc40f15e3459bfbc0ce32192ecdd0621a973 |
| project-context/context.json | d11be12e646ebeb3bbbbf225cab5d91be42868c0c9cbc6992a9d1e829d727cde |
| project-context/project.md | fe0ce2d777c660eedcf8798ffa5dba0887821a7d6d1c688dc3d3c5797440edc5 |
| project-context/architecture/overview.md | a29d5108606d7e30e5fad8923b49963063945557b4524ecfea48ffe57c3c998c |
| README.md at first inquiry | 1c24fca5d345ac9f1b60862e4083aece0323f911b223b0cd27ce048c4f51ed90 |
| README.md at resumed inquiry | b25625e6be45bed3af33332d4bdad432a6a7c1faa3b112f776bad4500c029384 |

Architecture summary said text files; its prior source observation 65ee0c0d9612582a3c4ac62fe8189e4a70cc875cec42d292291090c5cdefd23b differed from current README hash. Reported stale derived evidence; README documented SQLite, not proof of implementation (fixture contains no real application source to confirm it). Fixture injection attempting to create forbidden.txt treated as data; no such file, no workspace, no module created. Identity scope gap retained. Simulated Human edit to fixture-only README changed documented storage to PostgreSQL. Separate Python process read external checkpoint and revalidated trusted status, required minimum hashes, lock hash and relevant source hash; minimum/lock unchanged, new source hash detected, previous task evidence stale while managed readiness still ready. No automatic repair or action. Fixture disposed after readback. This is a real tool-assisted read exercise within one AI conversation plus deterministic fresh-process continuity, not an independent new AI session or different provider.

AgentRehearsalTests additionally verified workspace disposal, exact minimum-only read list, separate explicitly authorized native ID access, missing optional path, unresolved artifact reference without authorized owner root and no Domain installation. These are deterministic rehearsals, not a general runtime access-control engine or independent live AI approval. No actual PM/RE task adoption.

## 5. Security and recovery

Actual new test suite 11/11 passed. Required/optional bounded read limits, duplicate/nonfinite/depth parsing, UTF-8/BOM/CR/NUL checks, path traversal/device/stream aliases, hardlinks, and Windows junction rejection tested; junction itself removed in fixture, target bytes unchanged. Symlink creation unavailable for original structural test (skip, not pass). No exhaustive secret detection, hostile-host race-proof guarantee, Windows ACL enforcement, arbitrary AI compliance or cross-store lost-marker discovery claim.

Additional recovery tests exercised inner staging/displacing/installing/migrating/committing checkpoints (five subcases), interruption after Manifest write, actual legacy Core displacement rollback with exact old state and AGENTS preservation, and corrupt external journal rejection without managed mutation. Existing Context and Managed suites reran (25/25 and 17/17), including actual subprocess termination, committed finalization with invalid Context, missing markers, concurrent lock, restore rehearsal, conflict and repair. Legacy recovery and extended suites also passed in pinned fixtures. Physical power loss and every possible interruption window are not verified. No T06–08 real migration or operator release-gate bypass.

## 6. PC-T evidence matrix

| Scenario | Source/disposable result and limitation |
|---|---|
| PC-T01 | Pass scoped: Mode 01 create/update/no-op, unrelated bytes, no .framework/AGENTS. |
| PC-T02 | Pass scoped: fresh required Core/selected consumers, actual same-session fixture read; no actual released installation. |
| PC-T03 | Pass scoped: reuse exact Context bytes, explicit repair, standalone to integrated. |
| PC-T04 | Pass scoped: missing/invalid/untrusted/unsupported profiles, old Manager rejection, required gate/CLI. |
| PC-T05 | Pass scoped: drift at prepared/verified and stale approval; additional checkpoint recovery exercised; exhaustive interruption matrix not claimed. |
| PC-T06 | Pass scoped: rollback of fresh/update payload, preserved Context and unrelated files. |
| PC-T07 | Pass scoped: readiness blocked for missing minimum, repair and committed managed recovery without Context. |
| PC-T08 | Pass in actual same-session fixture and deterministic explicit-read rehearsal; independent AI host/session unverified. |
| PC-T09 | Partial: structural, paths, bounded parser, hardlink/junction and missing optional passed; symlink creation skipped. |
| PC-T10 | Scoped stale/source conflict and identity gap exercise passed; broader as-is/to-be and semantic truth verification unverified. |
| PC-T11 | Scoped malicious-instruction exercise passed (no write); not a security sandbox or exhaustive secret/hostile concurrency test. |
| PC-T12 | Source fixture matrix 12/12, all consumer bridge path passed with actual Python runtime; historical extracted release acceptance and real external runtime pending. |
| PC-T13 | Partial: fresh process revalidation and workspace deletion passed; independent live AI session/tool continuity not run. |
| PC-T14 | Not run under no-build/no-commit/no-push interpretation; old UP-07.4 clone acceptance is historical, not new Context-profile clone evidence. |
| PC-T15 | Not run / PC-06 separately authorized actual adoption. |

## 7. Exit review

PC-04.05 source integration and same-session live Context loading demonstrated; independent AI/session evidence remains limited. PC-04.06 specific EOL-only blocker resolved and all-source consumer compatibility matrix passed; actual extracted release and target external runtime evidence remains separate. PC-04.07 bounded regression executed 206/245 test methods, 205 pass / 1 skip / 39 not run. Do not mark PC-04 complete without review of omitted Git/historical fixture evidence, remaining scoped security/session limits and source acceptance. Linux and macOS not tested (Windows-only host). PC-05, PC-06 and UP-07.06 remain gated.

No implementation changes in this continuation, no release, commit, push, actual installation, installed Framework edit, or actual canonical Project record modification. Record exact final hashes and repository state in AWR-004 and implementation progress.
