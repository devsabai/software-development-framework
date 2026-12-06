# AISDF Bootstrap — current discovery and setup gate

Repository: https://github.com/devsabai/software-development-framework

Read [README](README.md), [Release Guide](releases/README.md), [Setup Workflow](project-context/architecture/SETUP_WORKFLOW.md) and [Installation Readiness](project-context/planning/INSTALLATION_READINESS_REVIEW.md).

## Release selection gate

Controlled V6: Manager 0.14.0; distribution `fb4a20b4546fce76c0308a20a076749e772a2d92`. Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0 unchanged. See [exact release review](project-context/planning/MUP_CONTROLLED_RELEASE_0140_REVIEW.md) and [V6 verified setup and upgrade guide](releases/mup-v6/README.md). 19 focused Linux test methods passed. Verify actual access to exact distribution and independently reviewed delivery files; see the [actual AISDF adoption review](project-context/planning/MUP_ACTUAL_ADOPTION_REVIEW.md) and independently verify remote availability.

The independently authenticated bootstrap launcher admits bounded existing fresh Linux roots (Mode 01/02), clean clone onboarding, and exact Manager-only V4/V5 → V6 upgrade and reviewed rollback/reconciliation. The installed launcher admits status, shared Git verification, personal setup and session selection. General update/migration/recovery apply is not admitted. Do not use historical fixture API, manufacture approval or resolve an unreviewed latest. Stop if release, capability or target is unavailable.

## 1. Read-only discovery

Identify exact Project root, existing instructions, Git status/index, Context, installed lock and manifest, shared config, local recovery/marker evidence, independently approved trust inputs, runtime and permissions. New layout: .framework/installed/ and .framework/manager/; personal .workspace/config/framework.json ignored. Recognize historical layouts and incomplete states; stop rather than overwrite or assume absence.

## 2. One approval for routine supported routes

Present actual target, exact release and supported route. Select Mode 01 (Context Only) or Mode 02 (Core mandatory, optional shared PM/RE/Publishing), personal installed Domain allowlist (empty valid), explicit Git staging choice, necessary backup and external control scope. For verified clone onboarding choose personal modules only. For Context reuse preserve existing bytes. Explain expected paths and effect. Discovery prompt is not permission to install.

After approval of the displayed bounded setup scope, acquire and verify the release, prepare reviewed minimum Context and explicit grant in disjoint roles, obtain `fresh-plan` or `clone-plan`, compare every planned effect to the approved scope, then invoke the corresponding `fresh-apply` or `clone-apply` with the exact digest. The released operator verifies shared bytes, Context and the approved personal allowlist. The AI records scope approval and verified digest; it must not claim the Human explicitly approved a digest they did not see. No repeated approval of routine steps; distinct internal transactions and digest validation remain required. If no released capability supports the route, report the blocker and stop. Do not present source candidate tests as production installation evidence.

## 3. Exact Manager-only upgrade (DEC-073)

Use the [V6 guide](releases/mup-v6/README.md) only for an authorized exact V4/V5 Framework installation with clean Git, verified shared state and Context, no pending operation, and preserved personal configuration. Use independently authenticated old and new trust. Verify full protected backup and restore rehearsal, exact plan and digest against explicit bounded grant or exact approval, then apply. Verify installed status and separately authorized exact shared staging before Git check. No automatic Git actions or generic migration. Unknown/conflicting recovery state blocks. Preserve old stores and evidence.

## 4. Exception gates

Use `inspect-interruption` for read-only journal inspection; preserve pending markers and control evidence. Separate explicit approval is required for conflicting existing instructions, invalid Context repair, unsupported migration/update, recovery, missing/inadequate backup, drift, role collision, runtime provisioning, privileges, destructive change, commit, push or other expanded scope. Keep all transaction evidence and backup; do not auto-rollback or silently delete. No automatic Node fallback or install; Python is default. Node links are admitted only in the exact ignored/untracked legacy npm executable-link role under DEC-072.

## 5. Installed use and verification

Use a separately verified exact launcher with independent trust and the target-local store. Verify shared state, Context, recovery, and personal activation before Domain work. Load only relevant enabled Domain instructions via session gate. Publishing and canonical writes require their own authorized work scope. Installed state does not imply personal setup or release publication.

Historical bootstrap instructions are retained in Git at d8f71bc6167ecf78059c934d698506f5eb321e91:bootstrap.md, not a fallback for new installations.
