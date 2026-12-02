# Historical Store and Independent Backup Gate Review

PC-REV-008 | v0.1.0 | 2026-12-03 local / 2026-12-02 UTC | Preparation complete; backup and historical archive acceptance not yet satisfied

## 1. Authority and reconciliation

Owner explicitly accepted [PC-REV-007](PROJECT_CONTEXT_RELEASE_IDENTITY.md) and the reviewed PC05 input SHA-256 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab, then authorized resumption of gate preparation only. This review follows [PC-PLN-002](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md) and [PC-REV-006](PROJECT_CONTEXT_SOURCE_FREEZE.md). No staging, commit, tag, build, release, push, fetch, backup creation, historical reconstruction, extraction, provisioning, installation, installed Framework or implementation/test changes authorized.

The earlier connection interruption exposed two differently located checkouts. After Owner stopped the other Serena environment, the intended source repository was reactivated and repeated root/HEAD checks returned the same C: checkout. No alternate checkout accessed for writes. This is evidence for these checks, not a guarantee of future routing. Stop if any root, branch, HEAD or evidence mismatch is observed. Verify the intended absolute root before every write.

| Field | Observed |
|---|---|
| Branch | main |
| Local HEAD | 6c567c229b535221773ab22fe01afd9a0d06feb4 |
| Frozen source | b41bc2ca2fab964003922a60b9e12b89ec2e0bce |
| Frozen tree | 0aa146205a51cddf7618502e9df420f629ac6595 |
| Observed origin/main | 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8 |
| Approved PC05 input | 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab |

All four prior review/input hashes matched, exact changed-path set matched, zero staged, no interrupted Git operation. Source text check at entry 246/246. Source freeze unchanged; prior source regression 245 passed / 1 accepted environmental skip of 246 and 17/17 focused post-EOF-cleanup tests remain prior evidence, not rerun or newly certified.

## 2. Actual historical trust checks

Reopened actual historical inputs, registries, anchors, manifests and committed Git blobs. Recomputed all four catalogue raw SHA-256 hashes against independently retained values in [PC-REV-005](PROJECT_CONTEXT_RELEASE_PREFLIGHT.md), compared repeated registry rows and input entries across snapshots, and verified tag objects/targets and manifest identity fields. Each historical declared file was read from its exact regular-file Git blob and transformed only in memory according to its approved LF path selection; per-file SHA-256 and canonical payload digest equal the retained manifest/catalogue. No archive generated, even in memory; no archive verification implied.

| Registry | Rows | SHA-256 (observed equals expected) |
|---|---:|---|
| LOCAL_PILOT_REGISTRY.json | 5 | ff7802532bbd3729c2a7b75f202a76f13711cffdb21b09d7ece8c56b7a9565f4 |
| LOCAL_PILOT_UP06_4_REGISTRY.json | 6 | 9dae4b5b33c1e9a5324813f50ce18745ccdd3be3623b106422c2c4272be3ab94 |
| LOCAL_PILOT_UP06_5_REGISTRY.json | 7 | a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c |
| LOCAL_PILOT_UP074_REGISTRY.json | 8 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 |

| Historical version | Exact tag target commit | Files / LF-selected | Annotated tag object |
|---|---|---|---|
| core 0.2.1 | b1dad7313bc7287d3d0d9b46bc793429e2d1f116 | 3 / 0 | 84aa9cd362a049bb9149795cae5218028ae711ed |
| core 0.2.2 | 5323c41f63a9754d9d65867e86327dcd0f8318d8 | 6 / 6 | 35a31a4e5dc31cdd6bb12748ca102f1225918705 |
| manager 0.5.1 | b1dad7313bc7287d3d0d9b46bc793429e2d1f116 | 5 / 0 | 0f74bc648f6eba69589ff4472a702c88d1f01e0e |
| manager 0.6.0 | 7f50fa889a8461257ae69e62a04b78bd1f836fdf | 5 / 5 | dd817df7b8687b69c0f2027a1f4834cbdceca7d3 |
| manager 0.7.0 | 5534d5f8cf729b6128f7c7d3e287c057563fb966 | 5 / 5 | 2da7a22c29e85356982aab0311ddadd8bc987975 |
| project-management 0.1.1 | b1dad7313bc7287d3d0d9b46bc793429e2d1f116 | 23 / 16 | 463788705a9ad9ce3bf127b6cce76c9a2c3e4a87 |
| requirement-engineering 0.1.1 | b1dad7313bc7287d3d0d9b46bc793429e2d1f116 | 17 / 10 | 235931a4140ae220f1b402f8161d894b03cfc465 |
| document-publishing 0.11.0 | b1dad7313bc7287d3d0d9b46bc793429e2d1f116 | 22 / 0 | 6377ede0aa180e5736ffcfc761b798655cc0b161 |

All eight annotated tags, eight tracked manifest hashes, 86 historical file hashes and eight aggregate digests pass; total historical payload 644981 bytes. Historical per-version ZIP and manifest expected digests are retained in the exact [UP074 registry](../../releases/LOCAL_PILOT_UP074_REGISTRY.json) and [PC-REV-007](PROJECT_CONTEXT_RELEASE_IDENTITY.md), not reissued here. Actual ZIPs verified: zero. Eight historical input objects match the first eight objects of the approved 13-version PC05 input.

## 3. Independent backup assessment — not passed

Read-only Windows disk/partition/volume inspection from the exact source checkout returned only C: / Disk 0 / NVMe / NTFS / Healthy / Online; free bytes 589319651328 at volume observation (about 549 GiB). No separately identifiable backup device available to this environment. Earlier alternate environment D: is not evidence of an independent device accessible to this source host. No drive-wide search, permission probes, new directories, backup, restore or copying performed.

Reachable Git objects for main and eight tag refs have observed on-disk usage 1706012 bytes (git rev-list --disk-usage --objects); not a predicted bundle size, nor proof all objects can be restored. Raw historical payload 644981 bytes; candidate payload 612292 bytes (prior PC-REV-007); archives/metadata and working space are additional. Recheck capacity for the actual backup and restore rehearsal, not just these small raw counts.

Preferred destination: Owner-selected physically separate local external SSD/HDD; alternatively authorized private network storage with confirmed independent failure domain, access controls and no public exposure. No concrete destination approved. Same-volume sibling directory is only disposable staging, not independent backup. Proposed private new folder framework-pc05-backup/<run-id>/ with source/framework-source.bundle, source/refs.json, metadata/, backup-inventory.json, SHA256SUMS and RESTORE.md. Later historical-store/ holds exact verified snapshot after historical gate. No use of an existing unrelated checkout.

Separate backup approval must identify exact device/path, ownership, write and read permissions, retention/access policy and fresh disjoint restore location. Revalidate safe paths/no reparse points, no overwrite, source identity and exclusive writer before writes. Include main at exact observed HEAD and all eight annotated tag refs, reachable frozen source and historical commits; reviewed PC05 input, all retained historical input/registry/anchor/manifest files and current review/decision evidence (including uncommitted approved files) with explicit hash inventory. Git bundle includes reachable committed Project records/installed payload and older private path references; Owner must approve this scope and keep private. Do not include unrelated untracked workspace, secrets or actual installed directory contents separately; do not upload. Verify bundle and refs/objects in an independent fresh disposable restore repository, using local-only transport and no real Git mutations; verify metadata hashes and recovery of exact frozen and historical blobs. Preserve evidence; no automatic deletion. After historical reconstruction/verification separately copy verified UP074 store to independent backup and verify all archived bytes against original anchor before new candidate build. Actual target backup belongs to PC-06.

## 4. Exact proposed historical reconstruction scope (not authorized)

If Owner supplies a known existing UP074 store, prefer read-only verify of that exact path against the retained UP074 anchor, then preserve it in approved independent backup. Otherwise propose reconstruction after independently verified source/metadata backup and separate historical authorization.

| Binding | Exact value |
|---|---|
| Source repository | intended source checkout, exact root checked at execution |
| Frozen source commit / tree | b41bc2ca2fab964003922a60b9e12b89ec2e0bce / 0aa146205a51cddf7618502e9df420f629ac6595 |
| Builder | releases/local_release.py |
| Builder SHA-256 | 1c494544ba45653c249941a6c7e18a63f2de50b594be9a0988932a2e5b59a846 |
| Historical input | releases/LOCAL_PILOT_UP074_INPUT.json |
| Historical input SHA-256 | 292fdf204748a70280b21c9686a9bb13ac782f09dc33f25e7a0f45766b57ee1b |
| Expected registry SHA-256 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 |
| Destination | releases/storage/local-pilot-up074/ |
| Inventory | only eight historical versions, 86 payload files |

Both proposed store children local-pilot-up074 and local-pilot-pc05 are absent; reserved ignored direct-child validation passed; parent releases/storage absent. No PC05 registry or anchor exists. Sibling ../pc05-acceptance/ absent. Previous documented external store was absent at PC-05.01; no arbitrary search or claim of permanent loss. Builder requires a new absent store under an existing parent. Separate historical authorization must explicitly include creation of missing reserved parent, temporary build staging under that parent, and exact eight-version output. Confirm permissions and no concurrent writer; do not create or move tags. Current builder makes deterministic ZIP_STORED entries using fixed timestamps/order/mode; reconstruction equality remains to be tested, not assumed. Builder's stage self-verification is not proof of equality to historical trusted identity.

Illustrative commands for a separately approved run only (not executed here; first satisfy backup, root, exact hashes, tag targets, absence/parent and permission checks):

```powershell
python -B releases/local_release.py build --repo . --spec releases/LOCAL_PILOT_UP074_INPUT.json --store releases/storage/local-pilot-up074
python -B releases/local_release.py verify --store releases/storage/local-pilot-up074 --registry-sha256 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0
```

After build compare registry raw bytes with tracked UP074 registry, all eight actual ZIP raw hashes, manifests raw bytes/hashes against retained metadata, all 86 unpacked per-member hashes and approved EOL profiles, eight aggregate digests, tag objects/targets and historical row equality across four prior catalogues. Require exact expected store inventory (registry.json plus eight version directories with release.json and package.zip; no unexpected files). Preserve old tracked inputs/anchors/manifests and historical tag refs unchanged. Do not use PC05 input for reconstruction. Any mismatch, unsafe path, missing backup, source drift, unexpected tag/metadata/store collision or verification error blocks admission; retain isolated output/evidence, no overwrite, retry or deletion without approval. The builder's temporary-stage cleanup is part of its implementation; no guarantee failed partial stage will persist. Record actual failure and any retained output. No new candidate tag/build or extraction/adoption authorized by historical scope.

## 5. Gate disposition and next approval

Preparation complete, not gate acceptance. Owner approval of PC-REV-007 and exact PC05 input is recorded; five candidate identities remain unbuilt. Historical source/metadata checks pass; independent backup destination, write permissions, restore verification and actual archives remain unverified. Require concrete approved independent backup destination, then separate backup/restore execution approval. Existing-store verification or exact historical reconstruction approval follows, and actual verified historical store must be backed up before separate PC-05.04 approval. No candidate registry trust anchor exists; PC-05.05/06 and PC-06 remain gated.

The initial attempt to create the local work record encountered Windows command quoting and the first combined read-only verification exceeded command length; both were retried with bounded scripts successfully, no backup/store/archive writes. No runtime regression rerun (no implementation or tests changed). This review and roadmap/decision follow-ups are retained planning documents; they do not grant execution authority. No commit, tag, build, release, push, backup, reconstruction, installation or installed changes performed.
