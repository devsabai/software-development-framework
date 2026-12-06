# MUP actual AISDF adoption — DEC-073

2026-12-06. Owner explicitly approved bounded independent Manager upgrade, actual adoption and shared commit, Linux acceptance, protected full backup/restore rehearsal, preservation of personal configuration, and exact Git publication. AI verified the actual plan digest against that bounded grant; the Owner was not asked to approve an unseen digest as a separate step.

## Exact actual operation

| Item | Observed evidence |
|---|---|
| Source | Manager 0.12.1, V4 distribution 388c18644a4da94bd70c3051ac4e5f8b258d522f |
| Target | Manager 0.14.0, V6 distribution fb4a20b4546fce76c0308a20a076749e772a2d92 |
| Exact V6 source | a128fcbbf061026e51b4e39055fcae7146cc20af |
| Pre-upgrade Git HEAD | c8ce3c56f2d048ee9f28a08c348bb0d451dd9dc8 |
| Backup/restore rehearsal | verified, 13,692 files and directories; inventory digest 3e47beda0e00a6909b96e2c4a2d1241724d255be555c5dd15075cdf8a9bdb7c7 |
| Reviewed plan digest | b9d2b5c31e1ac05c85e5f13e4d8d6f0d105d79e9c3d8bcee8166fdc01604a9d8 |
| Apply | manager-upgrade-verified, exit 0; journal completed |
| Independent status | candidate-ready, verified-exact-release-bytes, Context pass, recovery none-observed |
| Shared index | shared-index-verified, 113 files (V4: 107) |
| Shared adoption commit | f512c18fd6ac80c451b06994536c7d94db613413 |
| Personal | setup-required before and after; absent config retained; no Domain enabled |
| Manifest SHA-256 | d256c1a7abfba3dadc15f845aa03779337225517b2c8aa89047ca802875c69ad unchanged |
| Lock SHA-256 | 184bac7e6413c965dfb7b34db2c77242c95cf20715e0feade8f659faf6d5b6d4 unchanged |

Only six approved Manager-related plan actions: retire old Manager/verifier directories to external control; install new Manager/verifier; add target-local release store; update shared project-config Manager identity. No automatic staging. Exact shared scope staged and verified, then committed. Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0, required Context hashes, installed manifest/lock and personal activation were compared and remained equal. Canonical Documents and project-owned data were preserved by full inventory verification; the shared adoption commit changes only Manager paths and project-config. Later handoff documentation is a separate project-owned edit. Historical stores/identities retained.

## Evidence and scope

Protected external evidence root: /home/sarankon/serena/aisdf-mup-0140-20261206 (0700).
Retain actual-backup, actual-rehearsal, actual-control (completed journal and retired payload), actual-plan.json, actual-backup.log, actual-apply.log, actual-status.json and actual-git-check.json. Never remove a recovery marker or discard evidence to bypass a gate. Backup is same-host, not physical-disk independent. No rollback needed for actual successful apply.

[Exact release acceptance](MUP_CONTROLLED_RELEASE_0140_REVIEW.md): 19 focused Linux methods passed, plus invalid trust rejection; V4 and V5 exact paths tested, including one injected interruption/rollback boundary. This is not exhaustive crash/power-loss, hostile writer, Windows, browser, cross-host, generic component migration, Stable or Production acceptance. T06–08 historical broader migrations are not waived. No automatic personal activation, publishing, or generic self-update. The Git refs are independently read back after authorized push; this document records local adoption, not a pre-claimed remote result.

## Verified remote publication

Authorized atomic non-force push completed for main, distribution and annotated manager/v0.14.0 tag. Readback of the publication commit and refs returned:

| Ref | Observed object |
|---|---|
| refs/heads/main | 115ec2127fb5d97fd731f4e2f6444462f478cb72 |
| refs/heads/distribution | fb4a20b4546fce76c0308a20a076749e772a2d92 |
| refs/tags/manager/v0.14.0 | f4506cd095b778d7e728ad2a073b27aab702a937 |
| refs/tags/manager/v0.14.0^{} | a128fcbbf061026e51b4e39055fcae7146cc20af |

A separate protected bare repository fetched the exact remote distribution and independently verified all 444 files and 25 component identities (git-distribution-v6). Evidence: remote-v6-refs.json and remote-v6-verification.json under the protected external root. The main ref above is the initial atomic publication commit; subsequent documentation-only readback evidence is committed separately. No GitHub Release asset or Stable/Production promotion is claimed.
