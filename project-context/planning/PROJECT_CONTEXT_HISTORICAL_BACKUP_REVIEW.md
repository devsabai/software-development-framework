# PC-REV-011 — Independent Historical Store Backup

PC-REV-011 | v0.1.0 | 2026-12-03 local / 2026-12-02 UTC | Independent historical archive backup verified

## 1. Authority and reconciliation

Owner delegated execution through PC-06, including private backup, local tag/build, acceptance, actual upgrade and verified local commits within the retained gates. No push, public release, existing-data deletion, changes to frozen source/architecture/contract or feature expansion. Material decisions outside the scope and failed required gates stop affected execution. Follows [PC-REV-009](PROJECT_CONTEXT_BACKUP_RESTORE_REVIEW.md), [PC-REV-010](PROJECT_CONTEXT_HISTORICAL_RECONSTRUCTION_REVIEW.md) and [PC-PLN-002](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md).

Reactivated the intended C: checkout at main HEAD 9cc38974a0dc4b40e939af8ae677a64bb3b62ec2; frozen b41bc2ca2fab964003922a60b9e12b89ec2e0bce/tree 0aa146205a51cddf7618502e9df420f629ac6595 unchanged. Read-only origin/main observation 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8; no fetch. Prior checkpoint and historical inventory match. No tracked/actual untracked content diff at entry.

Existing blocked work record reconciled: original device fingerprint method recovered from prior execution, not a new identity or waiver. Windows Get-Partition for C and D, Get-Disk for D's physical disk, Get-Volume for D. Require C disk 0, D disk 1, USB, healthy FAT32, online and not read-only. Construct PowerShell object with exact case-sensitive keys disk=Number, bus=BusType.ToString(), id=UniqueId, serial=SerialNumber, size=Size, partition=PartitionNumber, volume=UniqueId; ConvertTo-Json -Compress; parse JSON using Python; hash UTF-8 bytes of json.dumps(obj,sort_keys=True) with default separators and ensure_ascii=True, no trailing LF. Actual original SHA-256 eee43e4c54647f538d1d70e2fc74d36cae6a9cdb5f1af3f79f6c0896cd0f821c matched. Raw identifiers not retained. Prebuild snapshot 39 files/38 checksums independently matched before and after copy; checksum anchor d13959e77dbb10a42964bf82cc705cca47fbb1c87689641a43fe5fd0185270de unchanged.

## 2. Actual historical archive backup

| Binding | Observed result |
|---|---|
| Original source store | releases/storage/local-pilot-up074/ |
| Independent device folder | D:/framework-pc5-backup/pc05-up074-historical-07c4528 |
| Store inventory | 17 exact files, 672310 bytes |
| Inventory digest | 3ba922638be26988d31dfb07888d5bafb267a50339966777a499bd02ef6c32e1 |
| Original registry anchor | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 |
| Backup inventory envelope SHA-256 | 23d949895e263fdb600b2827084b647f744e582d925b6cddec628d609824afee |
| Backup verification SHA-256 | a3c09f866de54f6f39dcaab0f41395996cd78fb0f1a2850d83edc1fadf88709d |
| Backup SHA256SUMS SHA-256 | 677b2c397ec53e6a677d78882c141c517bbc4ae2bab8adc5118f3289bf339b4a |
| Total | 20 files, 678032 bytes; 19 listed checksums |

Fresh separate directory created exclusively; original store under historical-store/ and historical-inventory.json, backup-verification.json, SHA256SUMS outside store. Copied raw bytes with exclusive creation, flush/fsync, readback; all 17 files match source and exact inventory. Frozen release builder verify against original anchor on D: exit 0, eight archive and manifest pairs and 86 ZIP members verified, registry raw bytes match retained original. No overwrite, cleanup of old evidence, new candidate, installed edits or modification of prebuild snapshot in this backup step. Same FAT32 private physical custody constraints; no encryption, cross-host or power-loss claim. Historical backup and source backup verified in their approved scope; separate actual Project backup/restore still required for PC-06.

## 3. Disposition

Historical backup prerequisite of PC-05.04 satisfied. Owner's delegated routine execution permits exact five local tags and candidate build after revalidation of source and input; new registry remains provisional until independently verified and its exact new anchor accepted by Owner under PC-PLN-002. Do not equate a build hash with trusted admission. PC-05.05/06 and PC-06 remain gated. No runtime regression rerun for backup. Preserve both independent snapshots.
