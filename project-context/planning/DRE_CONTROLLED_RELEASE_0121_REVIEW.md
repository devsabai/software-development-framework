# DEC-072 — controlled local V4 release review

Owner authorized local source commit, controlled release, exact Linux acceptance, fresh protected backup and actual read-only install plan on 2026-12-06 (Asia/Bangkok). No push, actual installation/migration, Node runtime relocation or Python drawing-engine expansion.

## Exact release identities

| Item | Value |
|---|---|
| Source commit | 67b0b62676b834f442d8db34f1fee614b55a0ff1 |
| Distribution commit | 388c18644a4da94bd70c3051ac4e5f8b258d522f |
| Previous V3 distribution | e11ce044424d6eea8d373cb67d66b9caf6610b48 |
| Distribution tree | 654dc9b2d550360738840fda7e07e4eb842bb9e8 |
| Registry SHA-256 | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| Catalogue SHA-256 | 9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e |
| Manager manifest SHA-256 | b6fb5ad36f22b0ed6beaf505d24ab54bd3f325c0476360839e9b650f1d0e3803 |
| Manager payload digest | 95eb38129b8418dd42acb7f4f21c486259d35590ce5e21da30c6842aba811e41 |
| Composition inventory SHA-256 | 92289e765cd2a4f2527bbaf20a0bd32187892ce8f7e4f14d8dae7728e88f3f21 |
| Independent verifier SHA-256 | aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb |
| Independent launcher SHA-256 | 7cc7d524a231bb68ad216a0a5f202b79494289c00225139e18176bb87e79eb50 |
| Independent trust JSON SHA-256 | d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7 |

Historical registry anchors retained: 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0, 1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94, 27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51, e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624.

Manager 0.12.1 (22 files), Publishing 0.12.0 (24 files); Core 0.3.1, PM and RE 0.1.3 are the exact retained V3 identities. V4 independently verified 387 files and 23 identities, retaining all 21 V3 identities. Local annotated manager/v0.12.1 and document-publishing/v0.12.0 tags peel to the exact source commit. Local distribution ref advanced atomically with those two tags. Existing tags unchanged. Local automation identity was used per prior convention without changing Git configuration. No push.

## Bounded acceptance

Exact release tests 3/3 passed (127.285 seconds): actual historical snapshot disposable migration/rollback with all 12 Node runtime symlinks retained, post-migration Git index check in separate copy, exact Publishing default/pending and provenance, V4 historical identity verification. Source-focused DRE candidate 9/9 and existing shared output review 5/5 passed. Total 17 distinct passed; zero failures/skips in these runs. Logs under ignored .workspace/work/dre-controlled-0121-acceptance, dre-controlled-0121-dre, dre-controlled-0121-focused. A repeated command encountered the existing exclusive log directory; original completed log and summary show EXIT 0, not an additional test run.

Python default performs no Node probe or fallback. Non-diagram Publishing works; required diagrams are incomplete/not-promoted until Python implementation is added during real use. Optional Node selection remains explicit; actual browser and Windows acceptance, persisted renderer configuration, comprehensive crash and cross-host acceptance remain outside this scope. The only link exception is the explicitly ignored/untracked legacy npm .bin role, relative direct regular-file targets within that same runtime. Managed and other ordinary paths remain strict. No T06/T07/T08 blanket waiver.

## Actual pre-install evidence and authority

Protected external local release directory: /home/sarankon/serena/aisdf-adoption-0121-20261206/release/. Exact actual backup and plan are operational evidence prepared after this review is committed (so the backup includes the final Git state); keep the protected external adoption root, exact verifier, launcher, trust JSON, backup, prepared target, handoff, plan and separate control directory. Verify independent anchors again before use. Same-filesystem protected backup is not protection against disk loss. Do not change the actual Git/source/index/runtime/Context or other bound files after the final plan without revalidation and renewed exact approval. The installed historical Manager 0.11.0 and Component set remain unchanged until separately approved actual migration. The actual Install gate is not established by this release record alone; it requires the external final review and exact plan digest. No actual apply, stage, install, migration or push under this authorization.

See [DEC-072 pre-install review](DRE_PREINSTALL_REVIEW.md) and [architecture](../architecture/DIAGRAM_RENDERER_ARCHITECTURE.md).
