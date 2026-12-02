# PC-05.03 Release Identity Preparation Review

PC-REV-007 | v0.1.0 | 2026-12-03 (2026-12-02 UTC) | Reviewed input prepared and verified; awaiting separate execution approval

## 1. Authority and baseline

Owner accepted [PC-REV-006](PROJECT_CONTEXT_SOURCE_FREEZE.md) and authorized PC-05.03 only, under [PC-PLN-002](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md). No staging, commit, tag, build, release, push, fetch, historical package reconstruction, backup/store creation, extraction, provisioning, actual installation or installed Framework edits authorized.

- Frozen commit: b41bc2ca2fab964003922a60b9e12b89ec2e0bce
- Frozen tree: 0aa146205a51cddf7618502e9df420f629ac6595
- Local HEAD: 6c567c229b535221773ab22fe01afd9a0d06feb4 (documentation-only child of frozen commit)
- Observed origin/main: 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8, local ahead 2 / behind 0 against read-only observation; no fetch.
- Release builder SHA-256: 1c494544ba45653c249941a6c7e18a63f2de50b594be9a0988932a2e5b59a846 (working and frozen bytes match).

Reconciled 55 frozen committed file hashes and four subsequent documentation hashes; actual content changes absent at entry, no staged content or interrupted Git operation. Source text 244/244 passed at entry. [PC-REV-004](PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) source regression evidence remains unchanged: 245 passed, 1 accepted environmental skip of 246, prior EOF-only source cleanup and focused 17/17 separately recorded. No runtime regression rerun; no new test/implementation change. This is input preparation, not extracted-release acceptance.

## 2. Historical identity verification

Four historical catalogue anchors independently compared with previously reviewed expected hashes, and repeated registry rows/input entries compared across the four snapshots (5, 6, 7, 8 rows). All eight existing annotated tag targets, tracked raw manifest SHA-256 values, 86 declared historical file hashes and canonical aggregate payload digests match. Exact historical byte profiles reproduced only as in-memory file bytes for hash comparisons, not ZIPs. [PC-REV-005](PROJECT_CONTEXT_RELEASE_PREFLIGHT.md) retains the full anchor list.

| Historical component/version | Files | LF-selected | Recorded archive SHA-256 (not archive verification) |
|---|---:|---:|---|
| core 0.2.1 | 3 | 0 | 670999b8d779f557409fa173d544995af347f9466c8645001053096f187415e9 |
| manager 0.5.1 | 5 | 0 | 4e578f6e2482b240cb8d52e122f570dabb5d17d08978762e1d120405d6de3ff1 |
| project-management 0.1.1 | 23 | 16 | 9881b65a207675168f079368951793d6dd90d18ebb6d0e43dfbd6da344a37b0c |
| requirement-engineering 0.1.1 | 17 | 10 | 496f5a081d992c21a3171d571ebd627462e5bacbb6f1bb8f68cda860eae3b89f |
| document-publishing 0.11.0 | 22 | 0 | 4f2941ec4c63abadd485b9d18d5a9edaae26a2ffc2be001db439272167070892 |
| manager 0.6.0 | 5 | 5 | ec26128d532f5d31733b7b067d5b0a73a2e0dfb50c027be84c88f60129f0e48a |
| core 0.2.2 | 6 | 6 | fa6aba6cbab9463fb942260b47443c777bb97e49345ef53eaa2f18ec2fe817b7 |
| manager 0.7.0 | 5 | 5 | baa5ecf3c0872df3bca8057db4939d5b9c0da5e7a70f8d50c40bc724035f7846 |

[UP074 input](../../releases/LOCAL_PILOT_UP074_INPUT.json) raw SHA-256: 292fdf204748a70280b21c9686a9bb13ac782f09dc33f25e7a0f45766b57ee1b. [UP074 registry](../../releases/LOCAL_PILOT_UP074_REGISTRY.json) expected SHA-256: 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0. All historical input objects, including the order of their LF path lists, retained without value changes; original files untouched. No ZIP file verified. The default storage parent remains absent; prior checked external location was absent during PC-05.01. No new search of unrelated drives or inference of permanent loss.

## 3. New candidate identities and reviewed input

All 88 declared candidate blobs read from frozen commit, match working source, and satisfy strict UTF-8/LF, descriptor inventories and portable path constraints. Total 612292 raw bytes. Five digests match PC-REV-006. Core/Manager validator bytes identical; Core Context bundle verified. Proposed annotated tags all absent at inspection.

| Component | Version | Files | Payload SHA-256 | Proposed tag |
|---|---|---:|---|---|
| core | 0.3.0 | 15 | 38e005d85d71813b2266a6167035cd7b0a8da38925bf6b8dd221fef1f3b91d20 | core/v0.3.0 |
| manager | 0.8.0 | 11 | 611d13e7c6a6577dd9902c75944100edd201651d9d638bb1e9b6d933824bc6d6 | manager/v0.8.0 |
| project-management | 0.1.2 | 23 | fe0a954bc0bca2208b39b2351ad3b3d07021173ea1aab37bc233746284de4014 | project-management/v0.1.2 |
| requirement-engineering | 0.1.2 | 17 | 5d065a1d9d10965d1f164e6d7af0651dbec505df43461636a8a73c67dd958ad2 | requirement-engineering/v0.1.2 |
| document-publishing | 0.11.1 | 22 | f63b24e4c99a88e1f1be5421b2e98ee570ac250aecd1794c527e07e9c216ad6a | document-publishing/v0.11.1 |

Created [LOCAL_PILOT_PC05_INPUT.json](../../releases/LOCAL_PILOT_PC05_INPUT.json) exclusively, after calculating exact bytes and SHA-256 in memory; flushed and read back. It is a reviewed input candidate, not an approved build instruction.

| Field | Actual value |
|---|---|
| Schema | local-release-input-v1 |
| Profile | utf8-explicit-eol-v1 |
| Encoding | UTF-8 / LF, sorted-key indented JSON, final LF |
| Entries | 13 unique (8 historical + 5 new) |
| Payload file entries across versions | 174 (86 historical + 88 new) |
| Size | 8932 bytes |
| Raw input SHA-256 | 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab |

Verified parsed fields, unique component/version pairs, exact first eight objects against UP074 and complete LF path selections for all five new versions; recomputed all 13 payload digests from exact Git blobs on readback. Input contains no placeholder commit/hash or added review fields. Serialization may differ from historical input file; retained entries are structurally equal and original historical bytes are not rewritten. No new registry/manifest/archive generated, including in memory. Initial read-only command exceeded Windows command-line length; split into two successful checks without side effects. No calls to make_entry, archive, build or extract.

## 4. Proposed historical availability gate (separate approval)

Choose the existing-store route first if Owner can supply a known backup/store: inspect authorized exact path safely, verify all eight identities against independently retained UP074 anchor and historical catalogue/manifest/ZIP hashes, without modifying it. If none available, propose reconstruction of exactly the eight-version UP074 snapshot into absent `releases/storage/local-pilot-up074/`. Creating the missing parent, reconstruction, backup and actual verification require separate permission. Use only the existing reviewed UP074 input and frozen, verified builder; preserve all old tags and metadata. Never use the 13-entry PC05 input for historical-only reconstruction. No new version/tag for old bytes.

For a reconstruction approval, bind the exact old input SHA-256 and expected UP074 anchor above, destination and builder hash; ensure source, destination, permissions, capacity, backups and exclusive writer checks. The builder recreates stored ZIP bytes deterministically by intended fixed member ordering/metadata; equality is not assumed. Independently verify resulting registry raw SHA-256 and bytes, all eight archive and manifest raw hashes, per-member hashes, retained historical catalogue rows and old snapshot subset equivalence. If any mismatch occurs, stop, keep evidence isolated and seek review; never replace old trust anchors or silently delete a failed output. This single UP074 store is sufficient for the eight retained identities, not an assertion that each older snapshot directory was restored.

## 5. Proposed tag and PC-05.04 execution scope

After historical gate and backup verification, request separate Owner approval for exactly the five new annotated tag refs in section 3, all pointing to frozen commit b41bc2ca2fab964003922a60b9e12b89ec2e0bce. Proposed annotation: "Local pilot PC-05: <component-id> <version> (candidate)". No move, force, reuse, delete or push. Check exact tag targets independently before and after build: builder's source-of-truth is input commit and does not itself enforce the Git tag target. Verify the exact input SHA-256 above just before build; any changed input requires renewed review.

Proposed build output: `releases/storage/local-pilot-pc05/`, distinct from UP074. Recheck builder location, reserved direct-child rule, Git ignore, absence, safe parent and storage free capacity. Current builder reads exact Git blobs and regenerates all rows, including historical ones; therefore independently compare all eight retained historical registry rows, archive bytes/hashes and manifest bytes/hashes against the verified historical store and trusted catalogue. Verify all 13 resulting entries, exact new descriptor inventory, Core/Manager validator parity, all-LF new payload, and expected five digests. Newly generated registry SHA-256 is not known now: retain provisional results and independently reviewed evidence, then seek explicit Owner acceptance of exact new anchor before PC-05.05 extraction/acceptance. No public or signed release implied. No commit/push in this proposal. Metadata copies and final release review belong to separately authorized later scope.

## 6. Proposed storage, backup and staging boundaries

All proposed paths below are relative to source repository or explicitly designated external roots; no new directories created. The builder location checks passed read-only for both proposed store children; storage parent absent, no tracked storage paths. Free capacity observed 589566148608 bytes (about 549 GiB) on repository volume; not evidence of write permission, backup capacity or independent storage. Proposed sibling acceptance parent `../pc05-acceptance/` absent. Confirm concrete absolute safe paths before any authorized write.

| Purpose | Proposed location / policy |
|---|---|
| Historical restored store | releases/storage/local-pilot-up074/ (absent, only if reconstruction approved) |
| New candidate store | releases/storage/local-pilot-pc05/ (absent, never replace) |
| Independent backup | Owner-selected separate volume/device, new folder framework-pc05-backup/<run-id>; exact destination and permissions not established |
| Disposable acceptance root | ../pc05-acceptance/ (sibling of source repository, absent; separate later approval) |
| Extraction / disposable projects / recovery | distinct children extracted/, projects/, recovery/ under that sibling, fresh per fixture, never within each other or the source/store/installed Project |
| Optional deterministic repeat store | distinct new ignored direct-child snapshot or disjoint external location, separate approval; never overwrite primary |

Before any tag or store writes, preserve verified source/refs and release evidence: propose a local Git bundle with explicit main and all eight historical tag refs (including reachable frozen commit), reviewed input plus retained historical input/registry/anchors/manifests, and any verified existing historical store if found. Include byte-hash inventory, record exact refs, verify bundle contents and test read-only recovery/restore in fresh disjoint disposable location under separate backup approval. Backup must be on independent storage; same-volume staging is not an independent backup. A Git bundle of these refs necessarily includes their reachable committed history, including any tracked installed payload or Project records; treat it as private, access-controlled backup data and review that scope before copying. Do not separately copy untracked workspace, secrets or actual installed data; do not publish or upload the bundle. After build and anchor acceptance, back up exact new snapshot and retained evidence under the approved retention policy. No automatic deletion, overwrite or cleanup of evidence. Actual permissions, physical device, retention and restore rehearsal not tested here. Actual Project backup/restore remains PC-06, not part of package preparation.

## 7. Approval and stop conditions

PC-05.03 complete in input-preparation scope, pending review of PC-REV-007 and approval of exact input. Historical archive gate unresolved. Recommend next approval for historical-only locate/verify or exact reconstruction plus separately scoped release backup, with concrete approved backup destination before writes. Do not combine historical reconstruction approval with automatic creation of five new tags or 13-entry build. Stop on source/branch drift, hash/anchor/manifest/tag conflict, unsafe path, preexisting unexpected destination, missing permissions, failed backup verification, or unexpected Git/installed changes. Preserve all evidence and ask for bounded remediation. Source regression and accepted PC-T09/13/cross-platform residuals are not extracted-release acceptance. Older history privacy finding before push remains open. PC-05.05/06, PC-06 and UP-07.06 gated. No staging, commit, tag, package build, release, push, reconstruction, backup, installation or installed edits performed.
