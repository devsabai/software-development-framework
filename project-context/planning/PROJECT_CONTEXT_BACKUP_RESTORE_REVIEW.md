# PC-REV-009 — Independent Backup and Disposable Restore Verification

PC-REV-009 | v0.1.0 | 2026-12-03 local / 2026-12-02 UTC | Backup and restore execution verified; historical archive gate remains open

## 1. Authority and scope

Owner approved BK-01–07 and BK-T01–14, physical custody of the removable FAT32 device, private unencrypted reachable Git history backup, exact destination and 33-file metadata inventory. Follows [PC-REV-008](PROJECT_CONTEXT_HISTORICAL_GATE.md) and [PC-REV-007](PROJECT_CONTEXT_RELEASE_IDENTITY.md). No commit, tag, package build, release, push, historical reconstruction, format, existing-data deletion, actual installation or installed Framework edits authorized.

## 2. Device and exact baseline

Observed C: disk 0 NVMe NTFS; D: disk 1 USB removable FAT32; healthy and online. D: free 30752538624 bytes before writes, not hardware read-only. Independent physical disk verified. Destination absent before exclusive creation; pinned device fingerprint rechecked during writes. No unrelated directory traversal. FAT32 lacks NTFS file ACL and has 4 GiB minus one byte file limit. Owner physical custody required. USB medium type beyond removable not established; no encryption, remount, cross-host or power-loss durability claimed.

| Binding | Value |
|---|---|
| Snapshot folder on approved D: device | framework-pc5-backup/pc05-up074-prebuild-7a77676 |
| Source HEAD / branch | 7a776768e42a8b4b8844fe4810660cf062d68f4d / main |
| Frozen commit | b41bc2ca2fab964003922a60b9e12b89ec2e0bce |
| Frozen tree | 0aa146205a51cddf7618502e9df420f629ac6595 |
| Observed origin/main | 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8 |
| Approved metadata inventory SHA-256 | 03c0f8b5bcc813cce4673657906db85267264f92038295dcf0d2042db67319ab |

## 3. Backup results

Complete-history bundle of main and eight historical annotated tags; no --all or remote transfer. Nine advertised refs match. Copied exactly 33 approved committed metadata files (four historical inputs, four registries, four anchors, eight manifests, PC05 input, three release builder/checker/guide files, nine planning/review documents), 231820 raw bytes. All 33 hashes equal committed bytes and restored blobs. Approved inventory digest is compact sorted-key JSON of sorted path/bytes/sha256 entries plus final LF; actual backup-inventory.json is a separate envelope.

| File / scope | Actual result |
|---|---|
| source/framework-source.bundle | 849582 bytes; SHA-256 f048775df5ddd54c740428f2719219409924f4259fe4aabb03f7e52f6501a3fb |
| source/refs.json | SHA-256 eb838a1a28dda392b30979a7983e8685f2207f7f4e3fd28caca0fe574dc28aed |
| backup-inventory.json | SHA-256 dbee7bd317fef96a2fee33771e13bfc0c4467779dbd64779df4ff4c2851b1a5e |
| restore-verification.json | SHA-256 9060058d188d0bfdaed0ab6666dc07791e38672ed8aac21650564ca7f0e7f9bb |
| SHA256SUMS | SHA-256 d13959e77dbb10a42964bf82cc705cca47fbb1c87689641a43fe5fd0185270de |
| Backup total | 39 files, 1097398 bytes; 38 listed checksums verified (checksum file independently anchored above) |

RESTORE.md retained. Exclusive writes flushed and read back. Bundle includes reachable committed history, including any tracked Project records, installed payload and older private-path references; no separate copy of workspace, runtime dependencies or untracked installed data. Keep medium private and physically controlled; no upload or cleanup. Prebuild snapshot is retained unchanged; later review not appended to approved inventory.

## 4. Disposable restore and acceptance

Fresh absent sibling pc05-backup-restore-7a77676 created outside source repository. Bare init without templates, no checkout; bundle verify in empty repository passed. Fetched only nine explicit refs from local bundle with file-only transport and disabled global/system config, no automatic tags or network remote. Set bare HEAD to main; no alternates or configured remotes. Full strict git fsck exit 0, empty diagnostic output. Frozen commit/tree exact; restored 55 frozen file hashes, eight annotated tag objects/targets, eight manifest hashes, 86 historical payload hashes using original EOL selection and eight aggregate digests, four anchors and PC05 input match. Historical ZIPs not generated or inspected.

| ID | Result | Evidence |
|---|---|---|
| BK-T01 | Pass | Physical disk separation |
| BK-T02 | Pass | Exclusive writes, flush, readback |
| BK-T03 | Pass | Complete-history bundle verify, empty bare repository exit 0 |
| BK-T04 | Pass | 33/33 metadata hashes |
| BK-T05 | Pass | 9/9 restored refs |
| BK-T06 | Pass | git fsck --full --strict exit 0 |
| BK-T07 | Pass | Restored HEAD 7a77676 exact |
| BK-T08 | Pass | Frozen commit/tree exact |
| BK-T09 | Pass | 55/55 frozen source hashes |
| BK-T10 | Pass | 8/8 historical tag objects/targets |
| BK-T11 | Pass | 86/86 historical payload hashes from restored Git blobs |
| BK-T12 | Pass | 4/4 registry anchors |
| BK-T13 | Pass | Approved PC05 input SHA-256 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab |
| BK-T14 | Pass | Source content and refs unchanged before this review; 78 stat-only paths index-identical |

14 pass, zero fail. Same-host source/metadata recovery verified; not cross-host disaster recovery certification or actual Project backup. Retain disposable restore evidence; no cleanup authorized.

## 5. Disposition and next gate

Independent prebuild source/metadata backup and restore pass. Historical ZIP verification remains open; release storage absent. Request Owner acceptance of this review and separate exact eight-version UP074 reconstruction approval under [PC-REV-008](PROJECT_CONTEXT_HISTORICAL_GATE.md), including reserved parent and temporary staging creation, exact historical input and frozen builder. Compare registry bytes/anchor, all eight ZIP and manifest hashes and 86 member hashes; stop on mismatch. Back up verified historical snapshot separately to approved independent device, preserving prebuild snapshot. PC-05.04, extracted acceptance, release review and actual adoption remain separately gated. No implementation/test change or runtime regression rerun. Only this review retained in source working tree; roadmap/decision register unchanged in this bounded run. No commit, tag, package build, release, push, historical reconstruction, format, existing-data deletion, actual installation or installed edits performed.
