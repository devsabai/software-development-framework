# PC-REV-013 — PC-05 extracted-release acceptance and local release review

PC-REV-013 | v0.1.0 | 2026-12-03 local / 2026-12-02 UTC | Scoped engineering pass; Owner release acceptance pending

## 1. Authority and immutable identity

Owner explicitly accepted PC-REV-012 and exact registry and store inventory below, and delegated execution through PC-06 while retaining every acceptance gate. Routine local backup, extraction, acceptance and verified metadata commits authorized. This review is engineering evidence, not an independent reviewer or Owner sign-off. PC-PLN-002 section 3 requires Owner acceptance of the verified local release before actual PC-06 adoption. No push, public release, deletion of existing data, source/contract/architecture change or feature expansion.

Reconciled main HEAD d15f97cc3cb9dce05c9dc22a8f421918653bdd1c; origin/main read-only observed 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8; frozen source b41bc2ca2fab964003922a60b9e12b89ec2e0bce/tree 0aa146205a51cddf7618502e9df420f629ac6595. All 13 local annotated refs match [PC-REV-012](PROJECT_CONTEXT_CANDIDATE_BUILD_REVIEW.md); no source/test changes. Existing source backup and historical archive backup retained unchanged.

| Binding | Accepted value |
|---|---|
| [Reviewed input](../../releases/LOCAL_PILOT_PC05_INPUT.json) SHA-256 | 049a5af9eeb3b96259c6c3d00df1c530cab2e4e5727efba0331c7b5297d657ab |
| [Registry](../../releases/LOCAL_PILOT_PC05_REGISTRY.json) SHA-256 / [anchor](../../releases/LOCAL_PILOT_PC05_REGISTRY.sha256) | e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 |
| Store inventory SHA-256 | ccee8a639ce65b8953db7f874e79dafec9ee7e089454658f6f6f4d8d9d5139c4 |
| Store | releases/storage/local-pilot-pc05/; 27 files, 1311016 bytes, 13 versions |

## 2. Independent backups

Original physical device fingerprint reproduced using method in [PC-REV-011](PROJECT_CONTEXT_HISTORICAL_BACKUP_REVIEW.md). Same private removable FAT32 D: disk 1; no encryption, cross-host or power-loss durability claim. Three prior snapshots remain immutable.

| Snapshot (under approved backup root) | Actual verification |
|---|---|
| pc05-up074-prebuild-7a77676 | 39 files; 38 checksums unchanged |
| pc05-up074-historical-07c4528 | 20 files; 19 checksums unchanged |
| pc05-candidate-e25b48e | 35 files, 1418991 bytes; 34 checksums; 27 store files plus 6 exact committed evidence files and verification envelope; frozen builder verify on D: exit 0 |
| pc05-acceptance-e25b48e | 256 files, 1299271 bytes; 255 checksums; 253 logs and one harness copied, plus inventory envelope and checksum list |

Candidate backup SHA256SUMS anchor 50c296cf02862fab64648270d8e7adc226ac0b1721fcb93e96c43dafc315f76e; verification evidence SHA-256 c97b1203033d5090b09f18ebca722b2da9f7972a8570e03c21449322ff01c0b6. Acceptance evidence inventory SHA-256 48f12d03939fb8da1cdf736ae4c61d8a10c052d14a4bd6fe015d054f51c9ffaa (254 files, 1224875 bytes; compact sorted-key ASCII JSON path/bytes/sha256 list plus LF). Acceptance backup SHA256SUMS anchor 5fea3fb1ca09495c2a368e4833b7018bfc8a3929df48555a4f9d5f193f50c229. Raw fixture commands and observations remain private disposable evidence, not canonical instructions. No actual Project backup or recovery-store reuse implied.

## 3. Extracted acceptance matrix

All 13 versions extracted separately using exact approved anchor into new disjoint sibling pc05-acceptance/extracted; 174 exact files, 88 new and 86 historical. Actual Manager CLI from extracted 11-file package; verified all payloads again after tests. Disposable projects, external recovery roots and negative copies disjoint; no mutations of actual installed Framework. Test harness in acceptance root, not frozen source. Actual tests used Python 3.13.12; compatible existing .venv-publishing for runtime-dependent operations; isolated Git file-only protocol, disabled global/system configuration and prompts. No dependency provisioning.

| ID | Result | Actual evidence |
|---|---|---|
| PC-R01 | Scoped pass | 13 exact registry rows and tag targets, archive/manifest/payload hashes, 8 old identities byte-identical to UP074, 5 candidate digests, 27 store files; all new payload text LF, UTF-8; no undeclared entries. |
| PC-R02 | Scoped pass | 13 verified extractions, 174 exact files; Manager 11, Core 15, validator parity and bundle pin; tampered registry/manifest/archive, wrong origin commit/archive, untrusted helper, path escape and old Manager rejection, no unexpected writes. |
| PC-R03 | Scoped pass | Actual extracted CLI fresh/existing Context-only creation, validation, exact no-op/reuse, explicit repair of invalid minimum and stale digest rejection; trusted origin; no .framework/AGENTS, app bytes retained. |
| PC-R04 | Scoped pass | Five independent Mode02 selections: Core-only, Core+PM, Core+RE, Core+Publishing, all. Missing Context/trust and stale approval rejected; offline status unverified; later PM operation blocked with invalid Context. Actual same-session read of installed Agent, Core Context rules, three minimum documents and PM/RE entry points; seven canonical fixture files and unrelated app preserved. |
| PC-R05 | Scoped pass | Actual all-consumer legacy 0.2.2/0.1.1/0.1.1/0.11.0 installed from extracted releases under portable trust, incompatible Core upgrade rejected before bridges and after PM/RE-only bridges. Prepared Context, individually applied PM/RE/Publishing before Core 0.3.0. Three dependency EOL raw/normalized hashes and runtime admission exact; status ready; AGENTS, Context and app retained. No T06-08 migration or metadata conversion required in this portable fixture. |
| PC-R06 | Scoped pass | Actual subprocess exit 79 at prepared/installing/verified/committed for extracted managed operator, and verified Context transaction. Rollback/finalization, common marker exclusion, managed recovery preserves Context, committed state finalizes with invalid Context but readiness blocked, stale approval, required drift, corrupt/missing evidence block; old extracted 0.7.0 recovery evidence unchanged until original operator recovery. |
| PC-R07 | Scoped pass | Real disposable local Git commit/clone, 87 exact tracked file hashes including 79 managed, Context LF and fixture CRLF cmd; local workspace/journals/markers excluded, empty clone recovery root, offline exit 2 vs trusted ready, Context drift/invalid/restore without lock rewrite, index and history marker rejection. |
| PC-R08 | Scoped pass | Exact Python 3.13.12 and all 8 pinned dependencies, Node 24.20.0, existing local Chrome and Mermaid/Puppeteer metadata versions 12.3.0/25.19.0. Actual external runtime is existing authoring runtime with 3 exact LF files matching extracted package; disposable metadata copy admitted, 6 CRLF/extra-LF cases rejected. Five actual CLI recipes validate/publish/status, 15 HTML/XLSX/DOCX outputs data-verified-draft and rendered RE diagrams, actual PM/RE register search/filter/sort via existing browser check. Canonical fixture input unchanged. No new runtime/dependency install. |
| PC-R09 | Scoped pass | 18 targeted source regression methods (InventoryTests and TrustTests) pass in 11.419s, exit 0; log SHA-256 2fde19dc991149a6bdb597a0c22709cfccf7f72c4cc94de4489b20ab8f372475. Prior combined source log exact SHA-256 21d100b2380d74a3c45f00c2748bacb485614eab85c61c9970e4ae447b598563, 245 pass, 1 environmental skip of 246; no source/test diff from freeze; no new full-suite rerun. Actual extracted acceptance above is distinct evidence. |

Two negative harness assertions initially expected exit 1 for PC-E03; actual exit 2 means trust unverified, as explicitly implemented by frozen CLI; verified correct rejection and no writes, continued remaining tests without changing product or acceptance criterion. Initial system Python lacked openpyxl, so stopped before legacy fixture creation and used authorized existing isolated interpreter (8/8 exact pins). No product failure hidden; raw logs retained. Acceptance log count is not a unit-test count. Prior PC-T09 symlink permissions, PC-T13 independent live AI session and cross-platform limitations remain unverified; no universal AI/security, power-loss, public/production or formal domain approval claim.

## 4. Disposition and catalogue

PC-05.05 engineering acceptance: nine scenario groups scoped pass, no unresolved required technical failure in exercised Windows local candidate scope. Preserve existing historical catalogues and manifests unchanged. Copy exact new registry, independently Owner-accepted anchor and five new manifest bytes into retained catalogue; review exact metadata commit and guide/roadmap follow-up under delegated local commit authority. PC-05.06 final Owner acceptance of this release review remains a distinct governance decision (PC-PLN-002); do not sign off as Owner or equate earlier trust-anchor admission with formal final acceptance. All actual PC-06 mutation remains gated by that acceptance and target-specific backup/restore, actual trusted status, exact approved transition plans, and Project-owned Context/AGENTS/data preservation. PC-T15 actual use still pending. UP-07.06 remains deferred. No actual Project mutation, push or public release in PC-05 acceptance.
