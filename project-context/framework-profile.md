# Framework Profile - DEC-073 controlled Linux V6 adoption

**Controlled Linux handoff.** Active after verified Owner-authorized exact V4-to-V6 Manager upgrade. Windows, browser rendering and Python drawing implementation remain deferred.

## Shared installation

[Project configuration](../.framework/project-config.json) records the shared
Manager identity and activation policy. [Manifest](../.framework/installed/manifest.json)
is desired selection authority; [portable lock](../.framework/installed/framework.lock.json)
records exact Component identities. Manager 0.14.0 and Publishing 0.12.0 are the exact installed versions;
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
Shared mutation and recovery must use a separately admitted operation-specific plan. Exact V4/V5-to-V6 Manager-only upgrade is accepted under DEC-073; no automatic or generic update, migration or publication.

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

## Exact DEC-073 release and operator anchors

| Identity | Value |
|---|---|
| catalogSha256 | 99637259998cf7f30e37fdb94c4c06abf7f4f776826fd14a1cc4718844414ede |
| distributionCommit | fb4a20b4546fce76c0308a20a076749e772a2d92 |
| historicalRegistrySha256 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0, 1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94, 27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51, e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 |
| manifestSha256 | cb122724eea30b31881fbdd5eec26de841eb3cbb38f5cfe4288329ede41c12fa |
| payloadDigest | 978fc5fae5181e97ce55168890be4d1167735f68513abf3255a2659014fa834f |
| registrySha256 | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| sourceCommit | a128fcbbf061026e51b4e39055fcae7146cc20af |
| verifierSha256 | ca46194d2059cffb91345bd5dbe2ca64167581e26b8bf26504e71922dbfbcab6 |
| version | 0.14.0 |
| trust JSON SHA-256 | 8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a |
| launcher SHA-256 | 504e2bc27fcbb3753945e215bb270f3db38240db92bf457d0359f760e5c9ae75 |

Use independently verified external launcher and trust. Confirm the anchors against the [exact V6 review](planning/MUP_CONTROLLED_RELEASE_0140_REVIEW.md) before execution; do not infer trust from this profile.

```sh
python3 -I -B /home/sarankon/serena/aisdf-mup-0140-20261206/candidate-r1/trusted_launch.py --project /home/sarankon/serena/project/software-development-framework --store /home/sarankon/serena/project/software-development-framework/.framework/manager/releases/upgrade-0.14.0 --trust-file /home/sarankon/serena/aisdf-mup-0140-20261206/candidate-r1/trust.json --trust-sha256 8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a status
python3 -I -B /home/sarankon/serena/aisdf-mup-0140-20261206/candidate-r1/trusted_launch.py --project /home/sarankon/serena/project/software-development-framework --store /home/sarankon/serena/project/software-development-framework/.framework/manager/releases/upgrade-0.14.0 --trust-file /home/sarankon/serena/aisdf-mup-0140-20261206/candidate-r1/trust.json --trust-sha256 8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a git-check
```

Preserve the existing ignored Node.js runtime without moving or deleting it. Only direct ignored/untracked npm executable links under publishing/diagram-runtime/node_modules/.bin are admitted by migration inventory. Other link protections remain unchanged. Python default uses no Node runtime or fallback; required diagrams remain incomplete/not-promoted until the deferred Python renderer is implemented. Explicit Node selection is optional and actual browser acceptance remains deferred.

Retain the protected backup at /home/sarankon/serena/aisdf-adoption-0121-20261206/backup and transition control at /home/sarankon/serena/aisdf-adoption-0121-20261206/control. No automatic cleanup, Git staging, commit or push. Reconcile shared Git index after migration by separately authorized staging review; personal activation remains setup-required until explicitly selected.

Retain the V4 release store and the new protected backup, rehearsal and completed control journal under /home/sarankon/serena/aisdf-mup-0140-20261206. Personal activation remains setup-required. See [actual V6 adoption review](planning/MUP_ACTUAL_ADOPTION_REVIEW.md) and [historical V4 review](planning/DRE_CONTROLLED_RELEASE_0121_REVIEW.md).
