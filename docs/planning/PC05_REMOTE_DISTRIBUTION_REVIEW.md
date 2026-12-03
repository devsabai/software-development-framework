# PC-05 controlled remote distribution review

2026-12-03 | DEC-015 / DEC-059 / DEC-066 | UP-07.1 preparation

Owner authorized distribution of the already accepted PC-05 local candidates for real-project pilot evaluation, not a new version or stable release. The Owner manually published the pre-release after the earlier automated upload attempt was blocked. This review records engineering verification; it does not sign off an actual external target or change PC-REV-013/014.

## Published identity

- [GitHub pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.8.0), release ID 467600190, published 2026-12-03T10:58:25Z, draft=false, prerelease=true, immutable=false.
- Existing annotated manager/v0.8.0 tag object f8f273b7585ddb9d5fe332965c6d135afe6d1b67 points to frozen b41bc2ca2fab964003922a60b9e12b89ec2e0bce. It is only the distribution anchor, not a unified Framework version. All five missing original tags pushed atomically; all 13 original tag objects and peeled source commits match remote and fresh clone. No tag recreation or force update.
- Three assets were downloaded anonymously and verified byte-for-byte against the prepared exact local transport files.

| Asset | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| [local-pilot-pc05.zip](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/local-pilot-pc05.zip) | 826754572 | 1314726 | 21d417a9680873a61e765ceafb0013ec91c0efc29d1ae90b026e03663b9c51a8 |
| [registry.json](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/registry.json) | 826754713 | 6160 | e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 |
| [SHA256SUMS.txt](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/SHA256SUMS.txt) | 826754753 | 167 | 4ca929ee50a2536b10f57042e1994372eb7824b4573210ad482e0181164bee98 |

The transport contains 27 exact original store files including all 13 package archives, not Project data or recovery journals. The original independently Owner-approved PC-05 registry anchor above and [PC-REV-013](PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) remain authoritative. GitHub metadata and companion checksums alone are not independent trust. The published release body was observed truncated midway through its ZIP digest; do not use that truncated text as a checksum. Correcting the body is separate from asset verification. Assets are mutable at provider level; verify exact bytes every time.

## Remote acquisition and disposable smoke

| Scenario | Observed result |
|---|---|
| Anonymous download and bounded extraction | 3/3 asset hashes and sizes match; 27/27 expected regular files match accepted original store; checksum list exact |
| Fresh HTTPS Git clone | HEAD 178a0a464d477d93d2c9327e2df22d358ae5daef; 362/362 tracked raw hashes; 13/13 original tag objects/commits; operational ZIP store absent |
| Release verification using fresh-clone tool | 13/13 versions verified from downloaded store against original accepted anchor; five current component packages extracted and exact file inventories/hashes checked |
| Mode 01 | Disposable Context plan/apply/validate passed; trusted origin, no .framework or AGENTS created; original README preserved |
| Mode 02 | Separate disposable Project; Context plan/apply/validate passed; Core, PM, RE and Publishing independently planned and applied under delegated fixture-test authority; each trusted status ready, verified managed integrity and provenance, Context pass, recovery none-observed; original README and Context bytes preserved; AGENTS present |

These are actual Windows same-host tests using anonymous remote acquisition, isolated external downloaded store/operator and separate disposable non-Git Projects/recovery roots. No existing local release payload was used for installation. The local accepted inventories were used only to compare identity. No actual external consuming Project changed; no full regression, publishing runtime or Domain acceptance rerun. domainCriteria=not-run. No universal-host, independent live AI session, signature, physical recovery or production claim. Raw logs and test fixtures remain local supporting evidence, not required dependencies of this report.

## Scope and follow-up

Use [repository-first acquisition](../../releases/README.md#repository-first-release-acquisition) for the exact fixed pre-release; no automatic latest or remote registry service. Reuse verified local store when available; otherwise download, safely extract, verify all 13 identities, extract trusted Manager and use exact Context and component plans. Human confirms target scope, independent trust, backup/restore, recovery and each applicable approval. Actual UP-07.1 target evaluation, UP-07.06, UP-08 migration, UP-09 final regression and UP-10 broader distribution/retention and stable readiness remain separate. No new Component Version or changes to frozen source, installed Framework or canonical records.
