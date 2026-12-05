# DEC-071 — pre-install preparation review

2026-12-05 | Scope: Owner requested continuation to the installation gate. Source and disposable release-preparation work only. No actual migration, release publication/tag, source commit or push. The earlier explicit separation of these operations remains in force.

## 1. Actual AISDF baseline, reverified read-only

| Item | Observed result |
|---|---|
| Exact Project | /home/sarankon/serena/project/software-development-framework |
| Source HEAD / observed remote main | ff4aebc80f1dff0f18c9763318903fc0b20c9f55 |
| Source worktree | Uncommitted DEC-071 source/design/test changes; not staged |
| Installed Manager | 0.11.0; exact 12 payload files verified |
| Installed components | Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1 |
| Existing V2 distribution | e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2; 16 identities, 229 files |
| State digest | 5092ce56c3f00996b0309e257563202dc0e1439fcdbf6887b848393df7dac4a2 |
| Actual status | managedIntegrity=verified, provenance=verified-local-release, gitReleaseIntegrity=verified, context=pass, recovery=none-observed, readiness=ready |
| Git managed index | 79 paths verified |
| Context contract | 0.1.0; exact bundle/validator preserved |
| Transaction capability | not-assessed (read-only check) |

Authenticated the existing verifier against DEC-070 digest, verified V2, compared all actual Manager bytes with verified distribution before executing its status/git-check. No mutation or new runtime provision. Old release and recovery stores remain at their original paths.

## 2. Versioned candidate composition (not a release)

[candidates/mfm/compose.py](../../candidates/mfm/compose.py) explicitly composes independent versioned source packages from old source inventories plus the reviewed MFM additions. Old source descriptors and released identities stay untouched. The new Core mandatory activation capability, compatible PM/RE/Publishing descriptors, portable Manager helper inventory and Context trust support are tested from the composed bytes. Narrow new compatibility is >=0.3.1 <0.3.2, rather than claiming compatibility with historical Core without its activation gate. Existing Context bundle bytes are preserved. New Manager disables the legacy mutating pilot CLI. Publishing's Git-index review is independent of Manager imports.

A local review snapshot was saved in ignored .workspace/work/mfm-preinstall-candidate/composed/ with inventory.json and regression-summary.json. Snapshot is reproducible from the current uncommitted source, not a committed source/release identity. Exact inventory SHA-256:

`9a674f0382b86c39f9115eb19452571b8234da2e2131e9ae0a0ab5a39cbb03f2`

| Component | Candidate version | Files | Payload map digest |
|---|---|---:|---|
| Core | 0.3.1 | 17 | 3b4d929a38020278e08130ded7a2fe5b7f0dc73c6ce539dbecdc51ac676b5492 |
| PM | 0.1.3 | 23 | 35f1f47ebbbd0f69bc08ce7bfb83f925bacb96ab6320c94da71779e32b8e7522 |
| RE | 0.1.3 | 17 | 66cf0c301cbb15502707d128085295570f3cfe295548eef6ef93f839ef4248cb |
| Publishing | 0.11.2 | 23 | 6f67027dc5026eab75972720e71eac0512f1d066cb1a124744284aa658289267 |
| Manager | 0.12.0 | 19 | 9dee1fe9c21658c6e3edb667feca4b4f9edb27ada50615a35f1fd25c144defe3 |

Composed V3 verifier SHA-256: 1928b3e8206e30d326ea88d020ab72bdfd8fd74db6b902c3f9d74a20cd128201. V3 verification includes the independently admitted V2 commit and retained prior registries/Manager identities; new identity rows and payloads verified separately. Test fixture Git commits were created only in disposable repositories; do not approve them as actual release identities. Actual controlled distribution build from approved committed source and independently pinned final anchors remains required.

## 3. Observed acceptance

- New versioned candidate: 4/4 passed. Exact V3 fixture with both fresh setup modes (absent disposable target), packaged Manager 0.12.0 CLI/Context/profile/session gate and new payload Git policy, narrow Core compatibility and identical Context bundle, legacy-layout forward/rollback rehearsal using copies of actual historical payload and canonical records, and Publishing 0.11.2 generation and Git index review.
- Existing MFM focused suites rerun: 15 activation/layout, 6 integrated workflow/recovery, 5 shared-output cases passed. Total new/current MFM 30 distinct passes, zero final failures/skips, in grouped runs.
- Historical regression rerun: 18 of 24 historical suites completed successfully (193 passed, 1 skipped Windows junction). 5 historical suites hit the explicit per-suite timeout during concurrent runs: Context Candidates, Context CLI, Git Native Distribution, Git Portability, Project Local Pilot. Do not treat partial logs as complete passes.
- Historical Publishing suite: ran 23 tests; two RE document-section subtest errors (generationFolder absent after incomplete diagram generation), two browser/runtime skips. Same symptoms appear in the prior Manager 0.11 Linux log. No new assertion weakened; no sandbox bypass. The complete original suite is not accepted.
- 223 distinct passes across completed successful suites and MFM cases; not a full regression pass. No Windows native or cross-host acceptance. Detailed historical logs: ignored .workspace/work/mfm-preinstall-validation/. The same-host legacy transition rehearsal retains a separate copy and retired trees; it is not an independent backup or real T06/T07/T08 acceptance. Production migration, arbitrary crash boundaries and external writer cases remain open.

## 4. Actual target transition plan — preparation, not an executable approved plan

The Project is a development repository consuming its own Framework. Preserve its source-development entry point, existing uncommitted engineering work and canonical records. Do not overwrite real AGENTS.md with the fresh-project template. Review exact consuming-path and Framework-profile updates separately.

| Step | Target operation | Gate |
|---|---|---|
| P1 | Freeze and review candidate source composition; decide exact source commit and controlled V3 release build | Source review, separate commit/release authorization; never use fixture identities |
| P2 | Finish versioned production operator/Bootstrap and transition contract; use exact committed source and authenticated V3 distribution | Production CLI is currently disposable-only; review complete source/package/distribution operator and all acceptance boundaries |
| P3 | Rerun timed-out suites individually; test Windows/native portability and unresolved Publishing browser acceptance or obtain explicit narrowly bounded scope decision | No implicit test waiver |
| P4 | Prepare independently verified backup of actual tracked payload, source worktree and relevant local state, with restore instructions; reconcile exact historical recovery paths | User-approved durable backup destination outside the Project; no old waiver carried forward |
| P5 | Plan exact legacy-to-new layout change, explicit old/new release pins, manifest/lock, portable Manager, local recovery roles, shared config/profile; preserve Context minimum and documents | Verified actual baseline, source and Git-index scope, separate exact plan approval |
| P6 | Review project-owned AGENTS.md and framework-profile.md consuming changes, merge .gitignore and .gitattributes preserving source and history; track generated outputs only when validated | No blanket overwrite or automatic document issuance; preserve source role and historical evidence |
| P7 | Rehearse final exact migration/recovery with approved backup and full Git/Context/activation checks on disposable target | T06–08 and relevant migration/transaction gates; exact final release not yet available |
| P8 | Stop for Owner Install approval | Only after all required previous gates pass; do not install here |

Default personal activation remains empty/unconfigured until explicit user selection. No generated documents automatically issued or pushed. Do not delete old .framework-manager/ or relocate journals before exact reviewed transition; retired historical paths must remain recoverable to their original identity for rollback.

## 5. Status and handoff

MFM-02–05 advanced to versioned source-candidate evidence; MFM-06 partial acceptance; MFM-07 pre-install preparation started but not release-ready; MFM-08 not started. **Not yet awaiting only Install approval**: full acceptance, production operator/transition implementation, final committed release identities and independent backup remain blockers. Source CLI/fresh setup and transition rehearsal explicitly protect disposable scope. Further approved engineering does not require re-deciding the agreed four-folder architecture. No actual Project changes to installed state, manager journals, canonical records or real Git policy, and no source commit or push. See [source evidence](MFM_SOURCE_PROGRESS.md) and [version plan](MFM_CANDIDATE_VERSION_PLAN.md).

## 6. Exact-commit build, trusted execution and migration candidate — 2026-12-05

The Owner directed continued pre-install engineering. Actual installed state and source HEAD remain unchanged. No actual release, source commit, push, backup creation or migration was authorized/performed.

- `candidates/mfm/controlled_build.py` prepares a new V3 distribution tree from an exact Git commit with independently reviewed composer and composed-inventory digests. It reads committed regular blobs; a deliberately dirty disposable working tree did not affect the build. Incorrect inventory approval was rejected. Historical V2 bytes and registry identities remain exact. No actual tag, commit or distribution publication is performed by this builder.
- `candidates/mfm/trusted_launch.py` authenticates the independent trust-file digest, exact verifier, distribution and tracked Manager inventory before executing a verified temporary copy in isolated Python. The test detected staged managed drift and rejected a tampered tracked Manager without executing its injected code. The composed 0.12 CLI supports installed-project status, Git check, Domain session and explicitly approved personal setup; generic shared installation/recovery and empty-project production bootstrap are not admitted by this scope.
- `candidates/mfm/migration_operator.py` adds separately approved historical-to-new layout plan/apply/recovery operations from the independently authenticated prepared Manager. It binds disjoint project/prepared/backup/control/handoff roots, exact backup inventory, old and new release identities, Context and Git state, and explicit plan digests. Backup policy is full Project except volatile workspace, retaining personal config; actual scope/destination still require approval. External same-volume control retains retired trees and journal, marker blocks ordinary work. No automatic staging/commit/push. A disposable exact-release fixture tested successful migration, separate rollback, backup drift and wrong approval rejection, preservation of dirty application and personal config, and recovery after injected interruption between historical tree moves. These are bounded Linux fixture tests, not production/Windows or exhaustive power-loss acceptance, and do not waive UPG-T06/T07/T08.
- `candidates/mfm/adoption_review.py` generated a read-only, target-specific review of the real AISDF baseline, exact 79 managed index paths, canonical/Context/local historical inventories and proposed before/after handoff files. Source-development AGENTS guidance is preserved; actual .gitignore, .gitattributes, AGENTS.md and framework-profile.md remain unchanged. The proposed profile is deliberately not installable until final trust anchors are approved.

### Current source review snapshot (supersedes the earlier 99-file snapshot)

Ignored local review output: .workspace/work/mfm-preinstall-candidate-r2/composed/ and inventory.json. 101 payload files across Core 0.3.1 (17), PM 0.1.3 (23), RE 0.1.3 (17), Publishing 0.11.2 (23), Manager 0.12.0 (21). Inventory digest excludes extra external launch/build review artifacts; these have separate review anchors.

- SHA-256 of canonical inventory.json: 58f144030e125ecd5ef60857fe61315534ab699e660c2d0c704de2d98af802dc
- composer SHA-256: 834a2cad74300491d1ec540276fd62b3dc1ca4ed7f670886ad36bee825eb2e49
- independent launcher SHA-256: d38b80d56514ff9e6f0cbda9a0bf656fb902ccfbeccafb98281e18c25d260373
- composed distribution verifier SHA-256: 1928b3e8206e30d326ea88d020ab72bdfd8fd74db6b902c3f9d74a20cd128201

These identify uncommitted review candidates, not approved release identities. The current exact source HEAD is ff4aebc80f1dff0f18c9763318903fc0b20c9f55. Build from the final separately approved committed source and compare the reviewed digests; do not approve disposable commits as release identities.

### Acceptance and remaining gates

Final MFM grouped runs: 31 distinct tests passed (15 activation/layout, 6 integrated, 5 output review, 5 versioned including exact migration/backup/recovery), zero failures/skips in those runs. All five previous historical suite timeouts passed in separate foreground reruns: Git Native Distribution 7, Context CLI 9, Context Candidates 12, Project Local Pilot 3, Git Portability 15. Total 239 historical passes in 23 successfully completed suites (one Windows junction skip), plus 31 MFM passes = 270 distinct passes in completed successful suites. Historical Publishing full suite still has two RE subtest errors and two browser/runtime skips; no Windows or cross-host acceptance, no sandbox bypass. This is not a complete full acceptance pass.

MFM-02–05 advanced; MFM-06 remains partial, MFM-07 source transition candidate and review preparation advanced, not closed. Next consequential gate is reviewed exact source commit/controlled release, followed by host-scoped acceptance (or explicit narrowly bounded scope decision), independent backup and final handoff/transition plan with approved exact release pins. Production migration candidate has only been exercised with disposable data. Actual Install remains blocked; MFM-08 not started. Source/release/backup/install approvals remain separate. No actual install, release, source commit/push or live canonical/managed changes.
