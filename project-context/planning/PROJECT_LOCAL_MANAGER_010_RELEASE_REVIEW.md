# Manager 0.10.0 — Git-native controlled pre-release review

Owner explicitly approved Manager 0.10.0 through GitHub Pre-release and installation verification from actual Git. Scope: Windows disposable pilot, not production or actual Clinic One recovery/install. [DEC-068 architecture](../architecture/GIT_NATIVE_DISTRIBUTION.md) and [source readiness](PROJECT_LOCAL_MANAGER_010_READINESS.md).

## Exact candidate identities

| Identity | Value |
|---|---|
| Source commit | de4cec6ac058c8aae34554c10ee320e64edd4ac4 |
| Distribution commit | d992653c5a77282c8563feb301283fbae3b0a745 |
| Catalogue SHA-256 | 5fd3f725e2c91db780209de794cc693d7247a3eb9e91e50d71baa1f479878485 |
| Retained registry SHA-256 | 27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51 |
| Manager manifest SHA-256 | 8500b6037d7f86f855a15b568e1a0b3aa5bbb2614ca1ef1a9c4fa539da422fdd |
| Manager payload digest | 761458b4c197220da89bb584db4c50095d6dbcce9aa215018b29fc990378b6e4 |
| Git verifier SHA-256 | 8f9c6d9e4f92b5c88fd240db018fe919fbdcdffd6ed2a1ae4e5c154aac6eb28a |
| Git verifier length | 18585 bytes |

Build uses the exact committed source and reconstructs historical regular payload bytes from their original pinned commits and original manifests. Local verification from a separate bare Git store passed: 214/214 regular tree files, 15/15 identities, all 14 historical component identities preserved, new Manager payload byte-identical to its exact source commit. No new ZIP release. Retained archive hashes are historical metadata, not new transport. No installed payload, canonical records or previous manifests altered.

## Regression

23/23 completed suite logs, 257 methods run, 256 pass, zero failures and one environmental symlink-creation skip. Windows junction rejection and Git tree symlink rejection passed. All 157 recorded implementation/test/release source hashes matched before freeze. Source text checks 278/278 passed and staged diff check passed. No claim of independent restricted AI host acceptance.

## Exact distribution and publication gate

Actual exact distribution acceptance passed 5/5 (612.114s); anonymous GitHub fetch of the exact distribution and SHA-256-verified raw verifier passed 5/5 (624.554s), with zero failures/errors/skips in each. Both setup modes, all selected components, link denial, clean consumer Git drift, incorrect pin/catalogue, unsafe Git tree mode, capability denial and historical staging abort verified. Published [GitHub pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.10.0), release ID 468237870, at 2026-12-03T19:37:07Z, draft=false, prerelease=true, no uploaded ZIP/assets. Anonymous GitHub API independently confirmed these fields. Remote distribution ref d992653c5a77282c8563feb301283fbae3b0a745 and annotated tag b2df23907a963670fcc5f34fe9f152a3ef1f6f80 peeling to de4cec6ac058c8aae34554c10ee320e64edd4ac4 verified. Bootstrap enabled for exact controlled scope, subject to target approvals. Logs retained under .workspace/work/010-release-de4cec6/. No real Clinic One mutation or live sandbox acceptance. Existing Clinic One staging journal is preserved, requires a fresh target-bound abort-staging recovery plan and separate approval.
