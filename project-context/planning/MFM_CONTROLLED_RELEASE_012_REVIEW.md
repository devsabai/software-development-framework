# DEC-071 — Manager 0.12.0 controlled local V3 release review

Date: 2026-12-05. Owner explicitly authorized source review/commit, controlled release and disposable acceptance; no push and no actual install or migration. Acceptance is bounded to the observed Linux disposable tests, not production or cross-platform acceptance.

## Exact identities

| Item | Value |
|---|---|
| Source commit | `6cb4965de6c802928bab2682299e8f3bcf3a5d15` |
| Source parent / observed remote main | `ff4aebc80f1dff0f18c9763318903fc0b20c9f55` |
| Local distribution commit | `e11ce044424d6eea8d373cb67d66b9caf6610b48` |
| Distribution parent (retained V2) | `e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2` |
| Distribution tree | `6142393a8804678d20a78b3c0ecc7c4500508e71` |
| Inventory SHA-256 | `6fc6f03bac9139f50710d166ccef8e9a024073b576833eadccf60078f39391b6` |
| Composer SHA-256 | `834a2cad74300491d1ec540276fd62b3dc1ca4ed7f670886ad36bee825eb2e49` |
| Independent launcher SHA-256 | `d38b80d56514ff9e6f0cbda9a0bf656fb902ccfbeccafb98281e18c25d260373` |
| V3 verifier SHA-256 | `1928b3e8206e30d326ea88d020ab72bdfd8fd74db6b902c3f9d74a20cd128201` |
| Registry SHA-256 | `1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94` |
| Catalogue SHA-256 | `4cb2901d4e1add0c79e984e1cd50d7670a3b2c143febf46e731043c82b58bac5` |
| Manager manifest SHA-256 | `585ff8a9d78d3dfd6921d562f20d40369e59d4cbb184cd5d998e0e3a882baf21` |
| Manager payload digest | `fdca82704db4a4771ddb3e55c606de6c4eba7f7d8f2854ae2c50fb5bdc656340` |
| Trust JSON SHA-256 | `48a08c76ea146280b791abb1f8f3cb746263a125fe3230c79f3cb0cedbcf5966` |
| Prepared review JSON SHA-256 | `997d5e3edf9f4a831325d2a67d21e5e789a2c15057d26a091bcafe2618bdc722` |

Historical registry SHA-256 anchors (retained exactly):

- `07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0`
- `27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51`
- `e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624`

| Component | Version | New files | Local annotated tag |
|---|---:|---:|---|
| Core | 0.3.1 | 17 | core/v0.3.1 |
| PM | 0.1.3 | 23 | project-management/v0.1.3 |
| RE | 0.1.3 | 17 | requirement-engineering/v0.1.3 |
| Publishing | 0.11.2 | 23 | document-publishing/v0.11.2 |
| Manager | 0.12.0 | 21 | manager/v0.12.0 |

All five source tags peel to the exact source commit above. They identify reviewed composition inputs, not historical source descriptor replacements. The local distribution ref was advanced from the exact V2 parent and all five new annotated tags created in one ref transaction after acceptance; no existing tag was moved. No public publication, remote push or source signing claim. V3 verification checked 337 files and 21 release identities, preserving the prior 16 identities.

## Source review and release creation

The source commit covers 32 DEC-071 files (4,516 insertions, 2 deletions), including explicit composition profile documentation and an exact-controlled-release acceptance harness. No installed bytes, canonical artifacts, live root Git policies, or actual Manager/recovery paths were committed. Staged diff-check identified two blank trailing lines; only a trailing empty line in Manager shared_installation.py changed the composed inventory, compared with the earlier r2. Re-composition and syntax checks passed. The 101-file reviewed r3 inventory above supersedes the r2 inventory. The existing automation identity was used only in Git commands; no Git configuration was changed.

The controlled builder read regular Git blobs from the exact source commit and required the reviewed composer and composed inventory digests. Distribution was created in an isolated local Git repository, verified against the prepared file map and exact V2 history, and tested before importing the exact distribution commit into the actual local Git object database. The actual local ref update did not checkout the distribution branch. Source tags and branch remain local.

Local operational release evidence (ignored, not tracked):

- .workspace/work/mfm-controlled-release-012/ — review.json, trust.json, verified V3 verifier, independent trusted launcher, prepared distribution tree and bare store at store/repository.
- .workspace/work/mfm-controlled-review-r3/ — composed 101-file inventory reviewed before source commit.
- .workspace/work/mfm-controlled-012-acceptance/ — actual exact release test log and summary.
- .workspace/work/mfm-controlled-012-activation/, .workspace/work/mfm-controlled-012-integrated/, .workspace/work/mfm-controlled-012-focused/ — source regression logs.

The review and trust digests above are recorded in the source repository; the local working directory is not a durable backup. Before later approved use, reconstruct or independently verify the exact store, launcher, trust JSON and materialized bytes. Do not use the historical Manager or a working-source substitute for 0.12.

## Observed acceptance

The versioned test suite used AISDF_MFM_CONTROLLED_DIR and explicit trust/launcher SHA-256 inputs, loaded exact verified V3 payloads from e11ce04 rather than rebuilding a fixture release, and ran in temporary projects. All five cases passed (117.957 seconds): context-only and full setup including independent launch, exact migration/backup/recovery, independent component composition, legacy layout transition/rollback rehearsal and versioned Publishing/shared Git index. Fixture migration tested wrong approval, backup drift, exact restoration, preserved dirty source and personal config, and a simulated interruption. No actual target mutation or independent real backup.

| Scope | Cases | Passed | Failed | Skipped |
|---|---:|---:|---:|---:|
| Exact controlled V3 versioned acceptance | 5 | 5 | 0 | 0 |
| Activation/layout source regression with historical 0.11 fixture | 15 | 15 | 0 | 0 |
| Integrated workflow/recovery source regression with historical 0.11 fixture | 6 | 6 | 0 | 0 |
| Shared output source regression | 5 | 5 | 0 | 0 |
| Total this release review | 31 | 31 | 0 | 0 |

The previous 239 successful historical regression cases are evidence from the earlier pre-install review, not rerun as a complete suite in this release review. Prior RE Diagram/Browser Publishing subtest failures and skips, Windows/cross-host, exhaustive crash/recovery boundaries and independently durable actual backup remain open. No implicit acceptance waiver. Generic shared production mutation/recovery and empty-project production setup outside the verified disposable scope remain gated. No full platform or production readiness claim.

## Actual Project and next gate

Actual historical Manager 0.11.0 verifier and distribution were independently checked again; actual status ready, Context pass, recovery none-observed, Git release integrity verified; state digest `5092ce56c3f00996b0309e257563202dc0e1439fcdbf6887b848393df7dac4a2` unchanged. Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1 remain installed. Existing recovery and local Manager paths remain untouched. The source repository has a local source commit and local distribution commit; remote main was checked and remained at ff4aebc. No actual push, install, migration, backup or generated document publication.

MFM-07 controlled local release and bounded disposable acceptance are recorded; actual adoption (MFM-08) remains blocked pending host-specific remaining acceptance or explicit narrowly scoped decision, independently approved backup destination/scope and exact actual backup verification, final handoff with independently reviewed trust anchors, exact transition plan, separate Install approval. Preserve original historical scope and source-development guidance. Do not infer an approval to push or adopt from this release. See [pre-install evidence](MFM_PREINSTALL_REVIEW.md).
