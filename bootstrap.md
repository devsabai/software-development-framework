# AISDF Bootstrap — current discovery and setup gate

Repository: https://github.com/devsabai/software-development-framework

Read [README](README.md), [Release Guide](releases/README.md), [Setup Workflow](project-context/architecture/SETUP_WORKFLOW.md) and [Installation Readiness](project-context/planning/INSTALLATION_READINESS_REVIEW.md).

## Release selection gate

The current published controlled distribution is V4 (388c18644a4da94bd70c3051ac4e5f8b258d522f), Manager 0.12.1, Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0. Independent source/distribution/registry/catalogue/launcher/verifier anchors are recorded in [the V4 release review](project-context/planning/DRE_CONTROLLED_RELEASE_0121_REVIEW.md). Verify the exact approved anchors and target, not a branch name, README or unreviewed latest. Obtain trusted launcher/verifier bytes from the approved exact source and verify before execution; never execute an unverified working copy.

**Capability gate:** V4 actual AISDF Linux migration and installed status, shared Git and personal setup gates are verified. V4 does not admit general fresh production installation or arbitrary shared update/recovery. The INS One Approval installer is an unreleased source candidate; do not execute its internal fixture APIs against a consuming Project or fall back to older Manager versions. Proposed Manager 0.13.0 is not yet a released identity.

## 1. Read-only discovery

Identify exact Project root, existing instructions, Git status/index, Context, installed lock and manifest, shared config, local recovery/marker evidence, independently approved trust inputs, runtime and permissions. New layout: .framework/installed/ and .framework/manager/; personal .workspace/config/framework.json ignored. Recognize historical layouts and incomplete states; stop rather than overwrite or assume absence.

## 2. One approval for routine supported routes

Present actual target, exact release and supported route. Select Mode 01 (Context Only) or Mode 02 (Core mandatory, optional shared PM/RE/Publishing), personal installed Domain allowlist (empty valid), explicit Git staging choice, necessary backup and external control scope. For verified clone onboarding choose personal modules only. For Context reuse preserve existing bytes. Explain expected paths and effect. Discovery prompt is not permission to install.

Within the exact approved scope, acquire and verify release, create/check plan digest, apply, verify shared bytes and Context, apply the approved personal allowlist and recheck. No repeated approval of routine steps; distinct internal transactions and digest validation remain required. If no released capability supports the route, report the blocker and stop. Do not present source candidate tests as production installation evidence.

## 3. Exception gates

Separate explicit approval is required for conflicting existing instructions, invalid Context repair, unsupported migration/update, recovery, missing/inadequate backup, drift, role collision, runtime provisioning, privileges, destructive change, commit, push or other expanded scope. Keep all transaction evidence and backup; do not auto-rollback or silently delete. No automatic Node fallback or install; Python is default. Node links are admitted only in the exact ignored/untracked legacy npm executable-link role under DEC-072.

## 4. Installed use and verification

Use a separately verified exact launcher with independent trust and the target-local store. Verify shared state, Context, recovery, and personal activation before Domain work. Load only relevant enabled Domain instructions via session gate. Publishing and canonical writes require their own authorized work scope. Installed state does not imply personal setup or release publication.

Historical bootstrap instructions are retained in Git at d8f71bc6167ecf78059c934d698506f5eb321e91:bootstrap.md, not a fallback for new installations.
