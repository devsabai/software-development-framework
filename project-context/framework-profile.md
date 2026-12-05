# Framework Profile - DEC-071/072 controlled Linux adoption

**Controlled Linux handoff.** Active only after separately approved exact migration and verified readback. Windows, browser rendering and Python drawing implementation remain deferred.

## Shared installation

[Project configuration](../.framework/project-config.json) records the shared
Manager identity and activation policy. [Manifest](../.framework/installed/manifest.json)
is desired selection authority; [portable lock](../.framework/installed/framework.lock.json)
records exact Component identities. Manager 0.12.1 and Publishing 0.12.0 are the exact version targets;
the final source commit, distribution commit and verifier/launcher digests
must be independently approved, not inferred from these files.

Portable Manager and verifier are tracked under .framework/manager/bin/.
Release stores, packages, plans, staging, verification and recovery stay local
under .framework/manager/. Do not carry old journals into the new recovery
identity. Keep the historical retirement/backup evidence recoverable.
The original Linux and Windows accepted paths and evidence remain documented
in their historical reviews.

Before executing any tracked Manager code, use the independently authenticated
launcher outside the Project with the reviewed trust JSON and SHA-256, exact
Project and release-store paths. Run status and git-check, then personal-plan
or session within the authorized scope. Do not run the legacy mutating CLI.
Production shared mutation and recovery must use the separately accepted
operation-specific plan. No automatic update, migration or publication.

## Personal setup and documents

Use explicit personal-plan and personal-apply approval for the local allowlist.
Read installed Core and only enabled Domain entry points returned by session.
New Modules are not automatically enabled. Shared config and team profiles
are project-owned; personal choices are ignored and not access control.
Canonical and validated generated documents are tracked, excluding operational
markers and temporary staging. No automatic issue, commit or push.

## Historical evidence

Retain [DEC-070 Linux acceptance](planning/MANAGER_011_LINUX_RELEASE_REVIEW.md),
[PC-06 adoption](planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md),
and [DEC-071 pre-install review](planning/MFM_PREINSTALL_REVIEW.md).

## Exact DEC-072 release and operator anchors

| Identity | Value |
|---|---|
| catalogSha256 | 9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e |
| distributionCommit | 388c18644a4da94bd70c3051ac4e5f8b258d522f |
| historicalRegistrySha256 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0, 1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94, 27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51, e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 |
| manifestSha256 | b6fb5ad36f22b0ed6beaf505d24ab54bd3f325c0476360839e9b650f1d0e3803 |
| payloadDigest | 95eb38129b8418dd42acb7f4f21c486259d35590ce5e21da30c6842aba811e41 |
| registrySha256 | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| sourceCommit | 67b0b62676b834f442d8db34f1fee614b55a0ff1 |
| verifierSha256 | aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb |
| version | 0.12.1 |
| trust JSON SHA-256 | d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7 |
| launcher SHA-256 | 7cc7d524a231bb68ad216a0a5f202b79494289c00225139e18176bb87e79eb50 |

Use the independently verified launcher outside the Project. Verify these anchors against the separately reviewed release evidence before executing tracked code. Do not infer trust from this profile.

```sh
/home/sarankon/serena/project/software-development-framework/.workspace/runtime/m11-publishing/bin/python -I -B /home/sarankon/serena/aisdf-adoption-0121-20261206/release/trusted_launch.py --project /home/sarankon/serena/project/software-development-framework --store /home/sarankon/serena/project/software-development-framework/.framework/manager/releases/fixture --trust-file /home/sarankon/serena/aisdf-adoption-0121-20261206/release/trust.json --trust-sha256 d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7 status
/home/sarankon/serena/project/software-development-framework/.workspace/runtime/m11-publishing/bin/python -I -B /home/sarankon/serena/aisdf-adoption-0121-20261206/release/trusted_launch.py --project /home/sarankon/serena/project/software-development-framework --store /home/sarankon/serena/project/software-development-framework/.framework/manager/releases/fixture --trust-file /home/sarankon/serena/aisdf-adoption-0121-20261206/release/trust.json --trust-sha256 d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7 git-check
```

Preserve the existing ignored Node.js runtime without moving or deleting it. Only direct ignored/untracked npm executable links under publishing/diagram-runtime/node_modules/.bin are admitted by migration inventory. Other link protections remain unchanged. Python default uses no Node runtime or fallback; required diagrams remain incomplete/not-promoted until the deferred Python renderer is implemented. Explicit Node selection is optional and actual browser acceptance remains deferred.

Retain the protected backup at /home/sarankon/serena/aisdf-adoption-0121-20261206/backup and transition control at /home/sarankon/serena/aisdf-adoption-0121-20261206/control. No automatic cleanup, Git staging, commit or push. Reconcile shared Git index after migration by separately authorized staging review; personal activation remains setup-required until explicitly selected.

See [controlled V4 release review](planning/DRE_CONTROLLED_RELEASE_0121_REVIEW.md).
