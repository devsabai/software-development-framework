# PC-REV-012 — PC-05.04 Local Candidate Build Review

PC-REV-012 | v0.1.0 | 2026-12-03 local / 2026-12-02 UTC | Build and independent integrity review complete; new anchor provisional

## 1. Authority and inputs

Owner delegated execution through PC-06, including local tags/build, tests, backups, actual adoption and verified local commits; no push, public release, deletion of existing data, frozen source/architecture/contract changes or feature expansion. Routine steps may proceed under this authority but the exact new trust anchor requires explicit Owner acceptance under [PC-PLN-002](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md) and [PC-REV-007](PROJECT_CONTEXT_RELEASE_IDENTITY.md). The verified historical prerequisites are recorded in [PC-REV-009](PROJECT_CONTEXT_BACKUP_RESTORE_REVIEW.md), [PC-REV-010](PROJECT_CONTEXT_HISTORICAL_RECONSTRUCTION_REVIEW.md) and [PC-REV-011](PROJECT_CONTEXT_HISTORICAL_BACKUP_REVIEW.md). Both independent backups were revalidated before tags/build, and the historical source store was preserved.

| Binding | Value |
|---|---|
| Source HEAD at build | 9cc38974a0dc4b40e939af8ae677a64bb3b62ec2 |
| Frozen source commit | b41bc2ca2fab964003922a60b9e12b89ec2e0bce |
| Frozen tree | 0aa146205a51cddf7618502e9df420f629ac6595 |
| Reviewed input SHA-256 | 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab |
| Frozen builder SHA-256 | 1c494544ba45653c249941a6c7e18a63f2de50b594be9a0988932a2e5b59a846 |
| Historical registry SHA-256 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 |

## 2. Actual local tags and build

Created five previously absent annotated, unsigned local tags, each pointing to the exact frozen commit (not the latest documentation HEAD). Annotation: Local pilot PC-05: component-id version (candidate). Eight existing annotated tag objects unchanged; no force, replacement or push.

| New tag | Tag object | Files | ZIP bytes |
|---|---|---:|---:|
| core/v0.3.0 | 43d4aeb95b030ce9e375bfcb3f780d1b76274438 | 15 | 67917 |
| manager/v0.8.0 | f8f273b7585ddb9d5fe332965c6d135afe6d1b67 | 11 | 238002 |
| project-management/v0.1.2 | 397f500f502189eddd02cb94e9fb958dbf42c2f4 | 23 | 58535 |
| requirement-engineering/v0.1.2 | 374de704811880c85b34df37236a94a21a98c56a | 17 | 47565 |
| document-publishing/v0.11.1 | 6e94f078c0e5dbc07c11f1482cefb8b172356e52 | 22 | 210641 |

Built absent reserved ignored store releases/storage/local-pilot-pc05/ using exact LOCAL_PILOT_PC05_INPUT.json and frozen builder. Exit 0. Independent readback of registry raw bytes, canonical JSON, 13 tag objects and peeled targets, 13 archive and manifest hashes, all 174 ZIP member bytes against exact Git blobs with reviewed historical EOL profile and all-LF new payloads, 13 aggregate digests; all passed. Eight historical registry rows, manifest bytes and ZIP bytes exactly equal verified UP074 store. Five new payload digests equal approved input, Core/Manager shared validator bytes equal, Core bundle SHA-256 907eac81bc075011288b06a0ed8ea69b0e0010e5bb5377d35c8c015d263c3338. Separate CLI verify with observed candidate hash exit 0; this tests integrity, not independently authorized trust. No extraction to disk, actual installation or runtime regression in this step.

| New version | Archive SHA-256 | Manifest SHA-256 |
|---|---|---|
| core 0.3.0 | 23d90ce3a4704c7d0b3cf11e2e56d485f9676cc41ff15e03ba09bcbcc7c5b9cd | c76a30589f1095885bffd76fb0e8beb7d90fdf8b9a3cb06cbf28ed97aace47a2 |
| manager 0.8.0 | 087d26355102aadbbcabf99d186490fe8bb42c708d79366fab7bda2602cb72ed | 975aabbcc7d4438caed3540ce54e042a24f405bf393c751bb7abc0a429dcba9a |
| project-management 0.1.2 | 36ff6995457f8f2101f4c84a2015a38f7bbe30d256a3814fd78dfa905c07be5e | 24b87815731db7290d354c8ef3d20b625ae0cd7d158557bde91e399efbefc6a6 |
| requirement-engineering 0.1.2 | 7f4b79aba8d145755db24f07b8723d0afe588520c8d6bda240844548ae214226 | 50523123e2f71dbe0e424cb38364e7cd9f044903a09c4cb112a7ad350307acb0 |
| document-publishing 0.11.1 | 75417cba2e524a159497dafe54a30ed698bb2f99139b7c76b7150ea0ff1e5010 | edb0e18ee9974ec04cf341e2cdfae4991be2e6832a19f33c2da2e7d4058c6e77 |

## 3. Proposed exact new anchor and gate

| Field | Value |
|---|---|
| Observed registry SHA-256 (provisional) | e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 |
| Exact store inventory SHA-256 | ccee8a639ce65b8953db7f874e79dafec9ee7e089454658f6f6f4d8d9d5139c4 |
| Store inventory | 27 files, 1311016 bytes |
| Versions | 13 (8 historical plus 5 new) |

Inventory digest uses sorted relative path/bytes/sha256 entries in compact sorted-key ASCII JSON with final LF. No approved PC05 registry/anchor or candidate manifest copies promoted to tracked release catalogue yet; those belong to PC-05.06. PC-05.04 construction and technical verification complete, pending exact Owner trust-anchor admission. This is a new consequential trust decision, not a routine repeat authorization or an agent signing on behalf of Owner. After acceptance, revalidate exact store and refs, back up the new snapshot and evidence separately on the approved D: device without changing existing backups, then run PC-R01–09 against verified extracted packages in disposable roots. No actual target upgrade before PC-05 acceptance and PC-06 preflight/backup/restore/transition checks. Prior source regression (245 pass, one environmental skip) is not extracted acceptance; no cross-host, universal AI, public or production certification claimed. Preserve all evidence and stop on material mismatch.
