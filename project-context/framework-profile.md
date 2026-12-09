# Framework Profile - DEC-074 controlled Linux V7 adoption

**Controlled Linux handoff.** Active after verified Owner-authorized exact V6-to-V7 Manager upgrade. This is the actual local installed profile, not the consumer release selector. [Controlled V8 consumer release](../releases/cpa-v8/README.md) accepts bounded Native Windows/Linux use; local AISDF adoption of V8 is not performed. Browser rendering and Python drawing implementation remain deferred.

## Shared installation

[Project configuration](../.framework/project-config.json) records the shared
Manager identity and activation policy. [Manifest](../.framework/installed/manifest.json)
is desired selection authority; [portable lock](../.framework/installed/framework.lock.json)
records exact Component identities. Manager 0.15.0 and Publishing 0.12.0 are the exact installed versions;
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
Shared mutation and recovery must use a separately admitted operation-specific plan. Exact V4/V5/V6-to-V7 Manager-only upgrade with verified-safe unrelated Git state is accepted under DEC-074; no automatic or generic update, migration or publication.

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

## Exact DEC-074 release and operator anchors

| Identity | Value |
|---|---|
| catalogSha256 | 26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c |
| distributionCommit | 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| historicalRegistrySha256 | 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0, 1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94, 27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51, e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 |
| manifestSha256 | 4c1ca7a3910677ba34f9684b37afe559a2afbc96b4faf120cb32e4037ebfaad7 |
| payloadDigest | 9521971555ff691ed039f181f54b5550583a4e3740cf0f18dc2a72300d0f80d0 |
| registrySha256 | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| sourceCommit | 439fb07af561e3e4c2a128285c08a68201a8c4a1 |
| verifierSha256 | 8b3f1445f33ff58ba94b7ad5c761c126c425fadacce337c5b8e7b2c91c86eeb4 |
| version | 0.15.0 |
| trust JSON SHA-256 | b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59 |
| launcher SHA-256 | 06064a7950e8a0cd26e2a336af96a33dece264a6944ccaa70acf2642e5dcfb9c |

Use independently verified external launcher and trust. Confirm anchors against the [exact V7 review](planning/GSM_CONTROLLED_RELEASE_0150_REVIEW.md); do not infer trust from this profile.

```sh
python3 -I -B /home/sarankon/serena/aisdf-gsm-0150-20261207/candidate-r1/trusted_launch.py --project /home/sarankon/serena/project/software-development-framework --store /home/sarankon/serena/project/software-development-framework/.framework/manager/releases/upgrade-0.15.0 --trust-file /home/sarankon/serena/aisdf-gsm-0150-20261207/candidate-r1/trust.json --trust-sha256 b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59 status
python3 -I -B /home/sarankon/serena/aisdf-gsm-0150-20261207/candidate-r1/trusted_launch.py --project /home/sarankon/serena/project/software-development-framework --store /home/sarankon/serena/project/software-development-framework/.framework/manager/releases/upgrade-0.15.0 --trust-file /home/sarankon/serena/aisdf-gsm-0150-20261207/candidate-r1/trust.json --trust-sha256 b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59 git-check
```

Preserve the existing ignored Node.js runtime without moving or deleting it. Only direct ignored/untracked npm executable links under publishing/diagram-runtime/node_modules/.bin are admitted by migration inventory. Other link protections remain unchanged. Python default uses no Node runtime or fallback; required diagrams remain incomplete/not-promoted until the deferred Python renderer is implemented. Explicit Node selection is optional and actual browser acceptance remains deferred.

Retain the protected backup at /home/sarankon/serena/aisdf-adoption-0121-20261206/backup and transition control at /home/sarankon/serena/aisdf-adoption-0121-20261206/control. No automatic cleanup, Git staging, commit or push. Reconcile shared Git index after migration by separately authorized staging review; personal activation remains setup-required until explicitly selected.

Retain the V4 release store and the new protected backup, rehearsal and completed control journal under /home/sarankon/serena/aisdf-mup-0140-20261206. Personal activation remains setup-required. See [actual V6 adoption review](planning/MUP_ACTUAL_ADOPTION_REVIEW.md) and [historical V4 review](planning/DRE_CONTROLLED_RELEASE_0121_REVIEW.md).

Retain the V6 store and the V7 protected backup, rehearsal, and completed journal under /home/sarankon/serena/aisdf-gsm-0150-20261207. See [actual V7 adoption](planning/GSM_ACTUAL_ADOPTION_REVIEW.md). Personal activation unchanged, setup-required.
