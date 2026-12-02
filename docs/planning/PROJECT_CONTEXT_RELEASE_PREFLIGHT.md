# PC-05.01 Release Readiness Preflight

PC-REV-005 | v0.1.0 | 2026-12-02 | Preflight complete; proposed source freeze awaiting Owner review; release execution gated

## 1. Authority and scope

Owner approved [PC-PLN-002 v0.1.0](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md) and only PC-05.01. Reconcile [PC-REV-004 source acceptance](PROJECT_CONTEXT_FINAL_ACCEPTANCE.md), DEC-061/065/066 in [decision register](DECISIONS.md), actual Git state, historical trust, candidate source and security. Retain review and next-step proposal; no staging, commit, tag, build, release, push, fetch, actual installation, installed Framework edits, provisioning or historical reconstruction. PC-04 accepted residuals are not additional release evidence.

## 2. Exact source baseline

Root software-development-framework, main; HEAD b41bc2ca2fab964003922a60b9e12b89ec2e0bce, parent and observed origin/main 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8, tree 0aa146205a51cddf7618502e9df420f629ac6595. Read-only ls-remote observation on 2026-12-02, no fetch; local ahead 1 / behind 0 against observed commit. Before review edits, no actual unstaged, staged or untracked content; 78 stat-only entries byte-identical to Git index. No interrupted merge/rebase/cherry-pick/revert or index lock observed. All 55 approved committed and working-file hashes match the local commit checkpoint; compared to accepted source checkpoint only manager/managed_coordination.py differs, as already documented by the subsequent authorized commit: exactly one redundant trailing LF removed, identical Python AST including source locations, focused 17/17 tests passed. Commit changed no installed payload, canonical records or historical manifests.

Verified previous combined log SHA-256 21d100b2380d74a3c45f00c2748bacb485614eab85c61c9970e4ae447b598563 and actual OK (skipped=1), EXIT 0. Original combined regression 245 pass / 1 accepted environmental skip / 0 failures of 246; prior EOF cleanup tested separately. Source text check at entry 242/242. No runtime regression rerun in preflight; no claim combined run tested the exact post-cleanup bytes. PC-T09/13 and Linux/macOS residuals remain accepted for source scope only.

## 3. Historical trust and archive availability

Read-only checks of all four retained registry/input pairs and anchors, eight manifest copies and eight annotated local tags. All catalogue raw SHA-256 values match their recorded anchors. Repeated identity rows and exact input entries agree across snapshots.

| Registry catalogue | Rows | Recorded and observed SHA-256 |
|---|---:|---|
| LOCAL_PILOT_REGISTRY.json | 5 | ff7802532bbd3729c2a7b75f202a76f13711cffdb21b09d7ece8c56b7a9565f4 |
| LOCAL_PILOT_UP06_4_REGISTRY.json | 6 | 9dae4b5b33c1e9a5324813f50ce18745ccdd3be3623b106422c2c4272be3ab94 |
| LOCAL_PILOT_UP06_5_REGISTRY.json | 7 | a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c |
| LOCAL_PILOT_UP074_REGISTRY.json | 8 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 |

For each historical identity: verified exact tag target commit, regular committed descriptor and declared payload, explicit historical LF/CRLF byte profile in memory, all per-file SHA-256 values, aggregate canonical payload digest, manifest raw hash and manifest identity fields. Eight annotated tags and eight manifest copies matched; 86 historical payload files across versions (3 + 6 Core, 5 + 5 + 5 Manager, 23 PM, 17 RE, 22 Publishing). Used the existing release reader/descriptor helpers without calling make_entry, archive, build or extract. No archive generated even in memory; manifest archive hashes are recorded identities, not newly verified ZIP bytes.

Availability: releases/storage parent absent, hence all documented in-repository snapshots including UP074 absent; former external store identified in [standardization review](REPOSITORY_STANDARDIZATION_REVIEW.md) also absent when checked. Other review/evidence documents use placeholders or contain no usable external store location. No arbitrary disk scan and no assumption that all independent backups/staging have disappeared. No user-supplied external archive store. Therefore actual ZIP availability, archive hash verification and full on-disk historical-store integrity remain **unverified**. Prior verified release status is historical evidence only. The local metadata is consistent with the reviewed anchors; this is not signed publisher provenance.

Required later gate: either provide an authorized existing store and verify it read-only against the retained UP074 anchor, or separately approve reconstruction using exact pinned [UP074 input](../../releases/LOCAL_PILOT_UP074_INPUT.json) and existing historical tag/commit identities into a new absent approved store. Compare resulting registry bytes/anchor, all eight archive and manifest hashes, and all prior snapshot rows to the retained metadata. Preserve existing stores and tags; stop on mismatch, no new identity under old version. Reconstruction not authorized or performed in PC-05.01. Do not treat the in-memory file-digest check as archive acceptance.

## 4. Candidate payload scope

Read from exact committed Git blobs using the current release reader, without packaging. All 88 files match working bytes and satisfy the supported regular-file, safe path, UTF-8/LF, no BOM/NUL/CR, and descriptor inventory rules. Total 612,292 raw payload bytes. Each component within builder size and inventory limits. No batch scripts in the declared candidate payload; repository source policy still permits CRLF for .bat/.cmd. Core Context bundle contents and canonical manifest validated; Core/Manager validator bytes identical.

| Component | Version | Files | Raw bytes | Direct from | Proposed tag (absent) |
|---|---|---:|---:|---|---|
| Core | 0.3.0 | 15 | 66063 | 0.2.2 | core/v0.3.0 |
| Manager | 0.8.0 | 11 | 236792 | external | manager/v0.8.0 |
| Project Management | 0.1.2 | 23 | 55703 | 0.1.1 | project-management/v0.1.2 |
| Requirement Engineering | 0.1.2 | 17 | 45495 | 0.1.1 | requirement-engineering/v0.1.2 |
| Document Publishing | 0.11.1 | 22 | 208239 | 0.11.0 | document-publishing/v0.11.1 |

All three consumer descriptors declare >=0.2.2 <0.3.1; source acceptance covers endpoints 0.2.2/0.3.0, not every possible intermediate version. Core required capability contract/schema 0.1.0. Shared validator SHA-256 669fefd23e74548492287236406e1b46c9428f082aceccfff0dc8865373c4856; Core context/bundle.json SHA-256 907eac81bc075011288b06a0ed8ea69b0e0010e5bb5377d35c8c015d263c3338.

Preflight payload fingerprint previews (canonical sorted file-hash map, committed LF bytes; not reviewed build input, archive identity or approved release):

| Component | Preview SHA-256 |
|---|---|
| Core | 38e005d85d71813b2266a6167035cd7b0a8da38925bf6b8dd221fef1f3b91d20 |
| Manager | 611d13e7c6a6577dd9902c75944100edd201651d9d638bb1e9b6d933824bc6d6 |
| PM | fe0a954bc0bca2208b39b2351ad3b3d07021173ea1aab37bc233746284de4014 |
| RE | 5d065a1d9d10965d1f164e6d7af0651dbec505df43461636a8a73c67dd958ad2 |
| Publishing | f63b24e4c99a88e1f1be5421b2e98ee570ac250aecd1794c527e07e9c216ad6a |

Recompute under separately authorized PC-05.03 after exact freeze approval. No release input, archive, new registry anchor or candidate tag produced.

## 5. Security, storage and backup review

Bounded privacy scan of 117 distinct committed files (union of 55 changed paths and 88 candidate payload files): no matches for selected private-key/token shapes, credential-bearing HTTP URLs, or Windows Users/Serena path patterns. Does not cover all possible secrets, licensed content, private data, code vulnerabilities or entire reachable history. HEAD tree 332 entries: no tracked workspace, release storage, managed transaction/operation marker or root Context marker paths in checked forbidden categories. Exact candidate payloads exclude installed Framework, documents, runtime dependencies, generated outputs and recovery data. Prior [tracked commit review](TRACKED_INSTALLATION_COMMIT_REVIEW.md) documents a local path reference in older reachable history; it remains a separate privacy/disclosure review before any future push. No history rewriting, remote push or claim of comprehensive audit.

Repository volume free bytes observed 590938865664 (approximately 550 GiB); capacity appears adequate for raw payload size, not a full runtime/backup sizing or writable-permission test. Proposed releases/storage/local-pilot-pc05 and its parent absent, effective Git ignore verified, no tracked storage files. Proposed PC05 input/registry/anchor and five new local tags absent. Existing source/installed tree left untouched. Need approved new storage parent creation, store location, retention, independent backup destination and external extraction/disposable recovery roots; verify safe path chains, ownership, actual permissions, disjointness, absence and free space before writes. No backup, restore rehearsal or write permission probe performed here. Exact historical backups/store location remain unverified. For release testing, choose disjoint disposable roots outside repository/store/actual Project, not existing runtime or installed tree. Any actual target backup/restore remains PC-06.

Documentation consistency finding: root README currently describes Context as not implemented yet, although PC-04 has completed source acceptance. Historical released behavior remains unchanged; recommend a separately approved documentation-only correction distinguishing source candidate from verified release before release publication. Do not alter candidate bytes or historical package documentation at this preflight.

## 6. PC-05.02 source-freeze proposal — decision required

Recommended: approve existing exact local commit b41bc2ca2fab964003922a60b9e12b89ec2e0bce and tree 0aa146205a51cddf7618502e9df420f629ac6595 as frozen candidate source baseline for all five components. The previously authorized source commit already contains 55 reviewed paths; do not manufacture a redundant source commit. No tag or package build in PC-05.02. Compare exact commit/parent/tree, all 55 checkpoint bytes (including recorded EOF exception), 88 payload files and all relevant regression evidence, using read-only checks. Verify no newly introduced implementation or test changes. If source/test scope or baseline changes, stop, reconcile and review affected tests and freeze again.

This review adds only three planning documents outside declared payload: this report, ROADMAP.md and DECISIONS.md. Leave unstaged. Approve any subsequent documentation commit separately with exact diff, including the proposed README clarification only if requested. It is not necessary to include review-only changes in the candidate source commit; use the exact approved commit for tag/build even if future HEAD is a separate documentation-only commit. No claim that a documentation commit is authorized. If Owner requires a newer freeze, review exact new commit and payload parity, never silently change the freeze target.

Historical archive availability is an unresolved release gate, not a reason to invent a new source commit. Allow PC-05.02 freeze review while store resolution is pending; no PC-05.04 until exact historical verification/reconstruction and tag/build scope approved. PC-05.03 formal build input and proposed 13-row snapshot separately authorized. PC-05.05 extracted-release evidence and PC-05.06 acceptance remain unperformed. No actual adoption; PC-06 and UP-07.06 gated.

## 7. Preflight disposition

PC-05.01 review completed within authorized scope. Source freeze proposal ready for Owner consideration; release build not ready. Historical archive availability, explicit future store/backup paths and runtime/extracted-package acceptance remain unresolved. Preserve accepted source limitations and older-history privacy note. No staging, commit, tag, build, release, push, fetch, installation, actual managed/record changes or provisioning in this review.
