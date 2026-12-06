# GSM actual AISDF adoption — DEC-074

Owner authorized the nine-point bounded grant: exact Manager-only V7, unrelated Git preservation, protected full backup and rehearsal, Linux controlled acceptance, actual AISDF adoption preserving personal state, and publication. Exact plan digest verified by the AI against that grant, not a separate claim of Human approval of a future digest.

| Item | Observed evidence |
|---|---|
| Source | 0.14.0 V6 / fb4a20b4546fce76c0308a20a076749e772a2d92 |
| Target | 0.15.0 V7 / 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| Source commit | 439fb07af561e3e4c2a128285c08a68201a8c4a1 |
| Pre-upgrade Git HEAD | ca5d3825abf168feabd8312204253fbc530ccc86 |
| Git state | clean, 502 index entries; raw index identical through apply before separately approved staging |
| Backup and rehearsal | 13,873 files/directories; b9d3f56ae43b06bc05e72d8c9ff4e3a3d25234329332598a8b3b8e1172e66098 |
| Actual plan digest | a85417495c26de96fa415b18a0b8fee125787826a9ec03beaeddd1362355a05d |
| Actual apply | manager-upgrade-verified, exit 0; journal completed |
| Independent status | verified-exact-release-bytes, Context pass, recovery none-observed |
| Shared index | shared-index-verified; 115 files (V6: 113) |
| Shared adoption commit | 224e5290e2ba82c2ecd462306741bd84ea8edad6 |
| Personal | setup-required before and after; absent config preserved, PM/RE not enabled |
| Manifest SHA-256 | d256c1a7abfba3dadc15f845aa03779337225517b2c8aa89047ca802875c69ad unchanged |
| Lock SHA-256 | 184bac7e6413c965dfb7b34db2c77242c95cf20715e0feade8f659faf6d5b6d4 unchanged |

Only the six exact Manager-related actions were applied. V6 Manager/verifier retired to protected control; V7 Manager/verifier and local store published; project-config Manager identity changed. V4/V6 local stores retained. Core, PM, RE, Publishing, manifest/lock and required Context hashes unchanged; full inventory verification preserved unrelated files and modes. No automatic staging; 61 staged paths (no-renames count) verified in approved Manager scope before adoption commit. Actual Git was clean; dirty-state acceptance was tested separately on disposable fixtures, not by introducing unrelated modifications to real AISDF.

Protected evidence root /home/sarankon/serena/aisdf-gsm-0150-20261207 (0700): actual-backup, actual-rehearsal, actual-control, actual-plan.json, actual-backup.log, actual-apply.log, actual-status.json and actual-git-check.json. Retain evidence. Backup same-host only; volatile workspace except config excluded. No actual rollback needed.

[Exact V7 release and controlled Linux acceptance](GSM_CONTROLLED_RELEASE_0150_REVIEW.md) records 29 focused methods and supplemental checks. Disposable Serena Tunnel scenario passed; no access or edits to actual Serena Tunnel. Recognized upgrade rollback verified; fresh/clone interrupted operations remain inspection-only. Not generic migration, full regression, Windows, browser, cross-host, exhaustive crash/power-loss or production acceptance. Remote publication/readback independently checked after push, not inferred from this local adoption.

## Verified remote publication

Authorized atomic non-force main/distribution/annotated tag push completed. Readback returned:

| Ref | Object |
|---|---|
| refs/heads/main | 38e860048368ab31186028dca17f36d67c212fab |
| refs/heads/distribution | 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| refs/tags/manager/v0.15.0 | d254a2e5f0abc368433b08f2670f62ad40605390 |
| refs/tags/manager/v0.15.0^{} | 439fb07af561e3e4c2a128285c08a68201a8c4a1 |

Separate protected bare repository fetched exact remote distribution and independently verified all 476 files/26 identities. Evidence: remote-v7-refs.json and remote-v7-verification.json. Main above is the atomic publication commit; evidence-only follow-up commit records readback. No GitHub Release asset or Stable/Production claim.
