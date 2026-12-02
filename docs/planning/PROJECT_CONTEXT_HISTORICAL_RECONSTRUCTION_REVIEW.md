# PC-REV-010 — UP074 Historical Reconstruction Review

PC-REV-010 | v0.1.0 | 2026-12-03 local / 2026-12-02 UTC | Historical store reconstructed and verified; independent historical archive backup pending

## 1. Authority and exact baseline

Owner accepted [PC-REV-009](PROJECT_CONTEXT_BACKUP_RESTORE_REVIEW.md) and BK-T01–14, authorized only UP074 reconstruction under [PC-REV-008](PROJECT_CONTEXT_HISTORICAL_GATE.md), including reserved parent and temporary build stage. No commit, staging, tag, new candidate build, release, push, actual install, installed edits, prebuild snapshot changes or actual historical-store backup authorized.

Source HEAD 7a776768e42a8b4b8844fe4810660cf062d68f4d; main; observed origin/main 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8 (read-only observation, no fetch). Frozen source b41bc2ca2fab964003922a60b9e12b89ec2e0bce/tree 0aa146205a51cddf7618502e9df420f629ac6595. Exact C: checkout verified. Reconciled 55 frozen file hashes, 33 committed metadata hashes, 9 refs and prior untracked PC-REV-009 bytes. Source text 248/248 at entry; no staged or tracked content diff.

Private FAT32 prebuild backup on independent D: disk 1 revalidated: device fingerprint matches, exact 39 files and 38 listed checksums, SHA256SUMS anchor d13959e77dbb10a42964bf82cc705cca47fbb1c87689641a43fe5fd0185270de, bundle and restore evidence match. Rechecked after reconstruction, unchanged. No new restore rehearsal needed in this scope; prior same-host restore acceptance remains evidence, not cross-host or power-loss certification.

## 2. Reconstruction and independent verification

| Binding | Actual value |
|---|---|
| Historical input | releases/LOCAL_PILOT_UP074_INPUT.json |
| Input SHA-256 | 292fdf204748a70280b21c9686a9bb13ac782f09dc33f25e7a0f45766b57ee1b |
| Frozen builder SHA-256 | 1c494544ba45653c249941a6c7e18a63f2de50b594be9a0988932a2e5b59a846 |
| Approved PC05 input SHA-256 (unchanged, not used for build) | 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab |
| Actual store | releases/storage/local-pilot-up074/ |
| Expected and observed registry SHA-256 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 |

Reserved ignored storage parent absent at entry, created under explicit approval; exact historical builder invoked with file-only Git transport and disabled global/system config. Exit 0, eight components, original registry anchor. Separate CLI verify against independently retained anchor exit 0. Registry raw bytes equal retained UP074 catalogue, eight archive SHA-256 and eight raw manifest hashes match original records; all manifest bytes equal tracked copies. Read 86 actual ZIP members, compared hashes and raw bytes with exact historical Git blobs using original LF selections; eight canonical payload digests match. Historical row equality across all four previously approved catalogues (5/6/7/8 versions). All eight historical tag objects/targets unchanged. Exact directory/file inventory verified, no residual staging directory or candidate store. No extraction to disk, install, source/test edits or runtime regression rerun.

| Historical version | Payload files | LF-selected | ZIP bytes |
|---|---:|---:|---:|
| core 0.2.1 | 3 | 0 | 6482 |
| core 0.2.2 | 6 | 6 | 27350 |
| manager 0.5.1 | 5 | 0 | 80332 |
| manager 0.6.0 | 5 | 5 | 90848 |
| manager 0.7.0 | 5 | 5 | 130969 |
| project-management 0.1.1 | 23 | 16 | 57838 |
| requirement-engineering 0.1.1 | 17 | 10 | 46838 |
| document-publishing 0.11.0 | 22 | 0 | 214146 |

Store contains exactly 17 files: registry.json and eight pairs of package.zip/release.json, total 672310 bytes. Inventory SHA-256 3ba922638be26988d31dfb07888d5bafb267a50339966777a499bd02ef6c32e1, computed as sorted path/bytes/sha256 entries, compact sorted-key ASCII JSON plus final LF. All individual expected archive and manifest hashes are retained in [UP074 registry](../../releases/LOCAL_PILOT_UP074_REGISTRY.json). Historical identity reproduced under recorded hashes; does not establish public signed provenance or reconstruct all earlier snapshot directories independently.

## 3. Proposed exact independent historical store backup (not executed)

Propose separate new sibling snapshot on the Owner-approved physical device: D:/framework-pc5-backup/pc05-up074-historical-07c4528 (absent on read-only check). Keep existing pc05-up074-prebuild-7a77676 entirely unchanged. Device fingerprint and prebuild checksums matched again, observed free bytes 30749720576. FAT32 and private physical custody constraints from PC-REV-009 remain. No writes to D: in this run.

Proposed new folder contains historical-store/ (exact 17-file UP074 snapshot), historical-inventory.json (17 entries, bound to approved inventory digest above, registry anchor and source identity), SHA256SUMS and backup-verification.json. Proposed copy scope excludes all new candidates, source bundle duplication, workspace, installed data and unrelated files. Recheck exact device identity, source root/HEAD, original registry anchor, inventory digest, no unexpected paths or reparse points, absent destination, capacity, prebuild backup 38 checksums and permissions before any write. Create directories exclusively; copy each raw file exclusively, flush and verify readback. Independently run frozen builder verify against original anchor on D: historical-store, compare every file and manifest with approved source store, verify all 8 archives/86 members and exact inventory, retain evidence and independently anchored final checksum list. No overwrite, deletion or modification of prebuild backup or historical source store. Stop on any mismatch, preserve evidence. No write-permission probe or actual copy for this new folder yet. Proposed operation requires separate Owner approval, including metadata/evidence file creation.

## 4. Disposition

PC-REV-009 accepted; UP074 historical archive verification now passes. Independent historical archive backup still pending; PC-05.04 remains gated until backup verified and separate new tag/build approval. No PC05 registry, new tag or candidate package created. PC-05.05/06 and PC-06 remain separate. Retain this review only; prior uncommitted PC-REV-009 unchanged, no roadmap/decision edit in this bounded run. No commit, tag, new candidate build, release, push, actual install, installed change or modification of prior backup snapshot. Historical reconstruction only, explicitly approved.
