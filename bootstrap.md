# AISDF Bootstrap — current discovery and setup gate

Repository: https://github.com/devsabai/software-development-framework

Read [README](README.md), [current V7 setup and upgrade guide](releases/gsm-v7/README.md), [Release Guide](releases/README.md), and [Setup Workflow](project-context/architecture/SETUP_WORKFLOW.md). [INS Installation Readiness](project-context/planning/INSTALLATION_READINESS_REVIEW.md) is historical evidence, not a current release selector.

## Release selection gate

Controlled V7: Manager 0.15.0; distribution `750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d`. Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0 unchanged. See [exact release review](project-context/planning/GSM_CONTROLLED_RELEASE_0150_REVIEW.md), [V7 setup and upgrade guide](releases/gsm-v7/README.md) and [Git preservation contract](project-context/architecture/GIT_STATE_PRESERVATION.md). 29 focused Linux methods passed. Independently verify exact delivery, target release access and actual adoption; no Stable/Production claim.

The independently authenticated bootstrap admits fresh Linux roots (Mode 01/02), clone onboarding, exact V4/V5/V6 Manager-only upgrade and recognized upgrade rollback/reconciliation with verified-safe unrelated Git changes. Fresh/clone interruption recovery remains inspection-only. The installed launcher admits status, Git verification, personal setup and session selection. No generic migration or unreviewed latest; stop if release, capability or target unavailable.

## 1. Read-only discovery

Identify exact Project root, existing instructions, Context, installed lock/manifest, local recovery, runtime, permissions and independent trust. Run authenticated V7 `git-discover` before approval; classify Git HEAD/index/staged/unstaged/untracked and exact protected overlaps, inspect ignored paths and route-specific collisions. Report conflicts and exceptions upfront. Do not automatically ignore, stage, delete or commit unrelated paths. New layout: .framework/installed/ and .framework/manager/; personal .workspace/config/framework.json ignored. Historical layouts and unknown state require review.

## 2. One approval for routine supported routes

Present actual target, exact release and supported route. Select Mode 01 (Context Only) or Mode 02 (Core mandatory, optional shared PM/RE/Publishing), personal installed Domain allowlist (empty valid), explicit Git staging choice, necessary backup and external control scope. For verified clone onboarding choose personal modules only. For Context reuse preserve existing bytes. Explain expected paths and effect. Discovery prompt is not permission to install.

After explicit bounded approval, prepare reviewed Context, grant and disjoint roles; run `setup-backup` and verify full protected backup/restore rehearsal. Obtain `fresh-plan` or `clone-plan` with the backup roles, compare every planned effect and Git preservation scope to the grant, apply exact digest. Verify shared bytes, Context, personal allowlist and preserved unrelated Git state. Record actual digest, not fabricated Human signature. No repeated routine approval; drift or unsupported state stops.

## 3. Exact Manager-only upgrade (DEC-073)

Use the [V7 guide](releases/gsm-v7/README.md) for exact V4/V5/V6 Framework installations with verified-safe Git, verified shared state/Context, no pending operation and preserved personal configuration. Independently authenticate source and target. Verify protected full backup/restore, exact plan and digest against approved scope before apply. Verify installed status and separately authorized exact shared staging; preserve unrelated index/status. No automatic Git actions or general migration. Unknown state blocks recovery.

## 4. Exception gates

Use `inspect-interruption` for read-only journal inspection; preserve pending markers and control evidence. Separate explicit approval is required for conflicting existing instructions, invalid Context repair, unsupported migration/update, recovery, missing/inadequate backup, drift, role collision, runtime provisioning, privileges, destructive change, commit, push or other expanded scope. Keep all transaction evidence and backup; do not auto-rollback or silently delete. No automatic Node fallback or install; Python is default. Node links are admitted only in the exact ignored/untracked legacy npm executable-link role under DEC-072.

## 5. Installed use and verification

Use a separately verified exact launcher with independent trust and the target-local store. Verify shared state, Context, recovery, and personal activation before Domain work. Load only relevant enabled Domain instructions via session gate. Publishing and canonical writes require their own authorized work scope. Installed state does not imply personal setup or release publication.

## 6. Optional external usage feedback (UP-07 / DEC-075)

Controlled V7 is available for authorized real-project pilots within verified Linux scope; UP-07 real-use acceptance remains pending, not a prerequisite to starting an eligible pilot. PM/RE are optional documentation-first draft pilots. After actual use, offer the Owner a sanitized evidence handoff using the [External Usage & Evidence Guide](project-context/planning/UP07_EXTERNAL_USAGE_GUIDE.md). No automatic transfer, external Project access or approval inference.

Historical bootstrap instructions are retained in Git at d8f71bc6167ecf78059c934d698506f5eb321e91:bootstrap.md, not a fallback for new installations.
