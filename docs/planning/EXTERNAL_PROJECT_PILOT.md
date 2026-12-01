# UP-07.1 — Controlled External Project Pilot

DEC-058 / DEC-059 / DEC-060 / DEC-061 / DEC-062 / DEC-063 | Local pilot guide, version 0.1.5 | 2026-12-01

Owner authorized preparation of an external pilot alongside Framework dogfooding. This is not authorization to write to any particular Project, nor public/production release acceptance. UP-07 and UP-07.1 may run in parallel; each actual target and write scope needs its own approval. UP-08 conditional migration gates and UP-09/10 remain unchanged.

This guide uses the verified UP-06.5 snapshot, Manager 0.6.0 and Core 0.2.2. The Core supplies agent work and disposable workspace instructions; Manager never creates workspace. See [review](AGENT_WORK_MANAGEMENT_REVIEW.md). Fresh Core plans include Project-owned root AGENTS.md creation when absent; existing case-insensitive agent/agents names are preserved and integration requires separate approval. See [Agent review](PROJECT_AGENT_ENTRY_POINT_REVIEW.md).

## 1. Select a suitable Project

Prefer a new non-production personal/development Project, or a disposable copy of an existing Project. For existing data, independently back up tracked, untracked and ignored files, local settings and any existing documents; verify restoration outside the original Project. A Git branch alone is not a backup. Inspect existing .framework, documents, docs, ID namespace, source and AI instruction files read-only. Never overwrite existing conventions, adopt records, or move old directories implicitly. Stop if ownership, paths, installed state or existing data conflict. Existing Framework installations are outside this first external pilot's fresh-install scope; direct updates require a separately approved exact transition and relevant gates. Use one writer; no concurrent Manager, publishing or artifact edits.

Scope proposal: draft PM planning/task tracking, draft RE elicitation/specification, optional five draft publishing recipes. Choose PM, RE or both independently; Core mandatory. Exclude production/deployment, formal issued/approval/baseline automation, migrations, uninstall, destructive changes, remote publish, cross-domain synchronization and application changes not separately authorized. Keep existing application source untouched during installation and PM/RE pilot. Actual software implementation is a separate task, not permission granted by this guide.

## 2. Trusted local baseline

Use the exact verified local release snapshot described in [Release Guide](../../releases/README.md), with Manager from 7f50fa889a8461257ae69e62a04b78bd1f836fdf and Core from 5323c41f63a9754d9d65867e86327dcd0f8318d8 and the three retained optional Component packages from b1dad73 (not a public release). The trusted checkout supplies the release verifier and reviewed registry anchor, not working-tree payload bytes. A newer documentation/tool HEAD is acceptable. Build a new snapshot if needed from the reviewed input; verify its registry against the separately trusted anchor, then extract selected exact versions into new external staging directories. Never reset a dirty checkout, substitute latest or change descriptor bytes. Compare each plan sourceDigest to the exact values below. Registry/payload digests are integrity checks, not signed provenance or remote trust.

| Component | Version | Source relative to checkout | Expected plan sourceDigest |
|---|---|---|---|
| Core | 0.2.2 | core | 9820fcba6fc80785efe2f2b24b559efe1190275c21d83a253580e408f59c4061 |
| Manager (external tool) | 0.6.0 | manager package extracted from verified release | 3f1cceacffb691afbf62890c1c57c7fd3c72ac36c2a72c5a731257b407151254 (not a target component pin) |
| PM | 0.1.1 | modules/project-management | c3edf5a4dc544921c20ee33c20be3b255e59b10cf475c7984cf044a31fddb29e |
| RE | 0.1.1 | modules/requirement-engineering | b0ed99e08f1ca464d2b43e48630c6c4e9ec90aee8abea129b09172f7abf0a8d4 |
| Publishing | 0.11.0 | publishing | e2e688544442f043e18438b8a398ec9b8c617aad15bb44c5234549e6ed699837 |

Manager runs from the verified extracted release directory; it is NOT installed into the consuming Project. Keep access to the trusted release store, staging and compatible interpreter. Do not copy the whole Framework repo into the target.

### AI and tool independence (DEC-059)

Installation and ongoing use are AI-agnostic and tool-agnostic. No specific AI provider, model, desktop/web client, IDE, agent, MCP server, plugin or connector is a Framework dependency. An AI host is only an execution environment; the installed Core/Module instructions, Manager CLI and Human approval remain authoritative. Verify the actual source and target absolute paths and authorized working context, not an assumed active Project.

| Available capability | Supported operating mode |
|---|---|
| Authorized filesystem read/write and command execution on the target host | AI-assisted plan/apply/status and approved artifact work; report observed results. |
| Read-only file access or unavailable command execution | Read-only analysis/proposals; Human may run the exact approved CLI commands and supply actual results. No AI write while managed state is unverified. |
| Chat only, no target access | Explain and prepare instructions/drafts; Human performs local steps. Do not claim direct inspection, installation or validation. |

Use compatible Python and the documented CLI; optional Publishing needs its own validated runtime. Confirm permissions, paths and execution environment before action; a desktop application alone does not prove local filesystem/terminal access. Never transfer confidential Project files to an unapproved host or service. If the host cannot access the target or run the necessary commands, stop the affected operation and ask the Human to select/authorize a capable environment or perform the manual steps. No internal engine/API bypass. No universal host compatibility or cross-platform runtime acceptance claimed.

## 3. Installation walkthrough (Windows PowerShell)

Read [bootstrap](../../bootstrap.md), [Manager guide](../../manager/README.md) and [AI starter prompts](EXTERNAL_PILOT_AI_PROMPTS.md) first. All absolute example paths below are placeholders; replace them with the actual trusted checkout, approved target and available interpreter. Windows PowerShell is an example command shell, not an AI or OS requirement; use equivalent shell commands on another supported environment after verifying local runtime and filesystem capabilities. Use existing source/target and approved empty external staging parent. Source and target must be disjoint for this external pilot; staging must be disjoint from both and from store. Store may be a direct child of source/releases/storage/ (ignored, untracked, existing parent) or a disjoint external directory; never inside the external consuming target. A build destination must not exist. For internal dogfooding only, source and target coincide by separate approved strategy; still extract outside both. Verify all commands and exit codes before continuing. Use the existing isolated Python 3.13 environment when available; no automatic pip/npm downloads. Manager alone uses the standard library.

```powershell
$fw = 'C:\path\to\trusted-framework-checkout'
$project = 'C:\path\to\approved-pilot-copy'
$py = Join-Path $fw '.venv-publishing\Scripts\python.exe'
$store = Join-Path $fw 'releases\storage\local-pilot-up06.5'
$stage = 'C:\path\to\approved-existing-empty-staging-directory'
$releaseTool = Join-Path $fw 'releases\local_release.py'
$anchor = (Get-Content (Join-Path $fw 'releases\LOCAL_PILOT_UP06_5_REGISTRY.sha256') -Raw).Trim()
& $py --version
git -C $fw status --short --branch
# If store does not exist, separately approve creation of the ignored storage parent and build from trusted input:
# & $py -B $releaseTool build --repo $fw --spec (Join-Path $fw 'releases\LOCAL_PILOT_UP06_5_INPUT.json') --store $store
& $py -B $releaseTool verify --store $store --registry-sha256 $anchor
# Only after successful verification and explicit staging approval:
& $py -B $releaseTool extract --store $store --registry-sha256 $anchor --component manager --version 0.6.0 --destination (Join-Path $stage 'manager')
$mgr = Join-Path $stage 'manager\pilot.py'
& $py -B $mgr status --project $project
```

Check exit codes after each command. Expect not-installed for a fresh target; unknown or interrupted state is a stop condition. For each selected package, start with core, then optional PM/RE/Publishing in any order. Example for Core:

```powershell
& $py -B $releaseTool extract --store $store --registry-sha256 $anchor --component core --version 0.2.2 --destination (Join-Path $stage 'core')
$pkg = Join-Path $stage 'core'
& $py -B $mgr plan --project $project --package $pkg
```

Review exact plan sourceDigest, component/version, target, payloadChanges, metadataWrites, beforeStateDigest, createDirectories, limitations and planDigest. Confirm fresh install action and no migration. Review agentEntryPoint (create with exact template hash and expected absence, or preserve-existing with observed paths/hashes) and root AGENTS.md in metadataWrites only for creation. Human reviews and explicitly approves that exact plan; never approve automatically just because a digest was printed. Replace the placeholder only with that approved digest:

```powershell
& $py -B $mgr apply --project $project --package $pkg --approve 'APPROVED_PLAN_DIGEST'
& $py -B $mgr status --project $project
```

Repeat verified extraction -> plan -> approval -> apply -> status independently for each selected optional component. Use --component project-management --version 0.1.1, requirement-engineering --version 0.1.1 or document-publishing --version 0.11.0, and set $pkg to its new extracted directory in $stage. Do not use working-tree package paths. Each plan is based on the latest target state; never reuse an earlier digest. Stop on error. Expect exact selected versions, verified-managed-state, .framework/manifest.json, framework.lock.json and transaction evidence. Compare Project source, settings and existing documents against pre-install inventory; allow only the approved new AGENTS.md, verify its exact planned hash and journal. Preserve any existing instruction file byte-for-byte; propose a separate reviewed merge/adoption if needed. No source artifacts, templates override or generated documents are created automatically. Status verifies managed payload, not domain semantics or runnable environment.

If an interrupted operation is reported, stop all writes, inspect and approve a fresh recovery plan per Manager guide:
```powershell
& $py -B $mgr recover-plan --project $project
& $py -B $mgr recover --project $project --approve 'APPROVED_RECOVERY_DIGEST'
```
Never remove markers, journals or backup evidence or import internal fixture APIs to bypass gates. Use independent backup and human review for unknown/corrupt state.

## 4. First real AI session

Read the root AGENTS.md if present (explicitly ask the host to read it if not auto-loaded); if existing instructions need integration, use the separately approved Project-owned merge procedure. Use Prompt B (start or resume an installed pilot) in [AI starter prompts](EXTERNAL_PILOT_AI_PROMPTS.md). Read installed Core and selected Module AI.md, rules, artifact/process specifications and validation. Confirm Manager status before writes. Read installed Core AGENT_WORKFLOW.md, AGENT_WORK_RECORD.md and AGENT_WORKSPACE.md; classify intent, check authorized Git freshness, request approval before sync and reconcile actual state before resume. Create an ignored root .workspace/ only for authorized work when needed; persist step checkpoints, keep canonical outputs/evidence independent and never commit workspace to shared branches. No automatic disposal. Review project-specific roles, delegation, existing paths/IDs, input confidentiality and proposed draft scope. Existing documents may be read as evidence only with permission; adoption is a separate approved plan. Agree whether to use documents/markdown/<module-id>/records/ as the canonical record root. No placeholder skeleton is a valid artifact until filled using actual evidence; do not seed example records into a real Project.

Suggested first outcomes: PM draft PLN and one relevant TSK/MLS if scope supports them; RE draft CTX, NED and REQ/SRS if actual needs support them. Create only selected records with unique IDs, accurate gaps and revisions. PM and RE do not automatically create/update each other's records. Review each domain's draft process and checklist with Owner; no fake role assignment, acceptance or evidence. New sessions reload installed versions and actual records.

## 5. Optional draft publishing

Read installed .framework/infrastructure/document-publishing/INSTALLED.md. Runtime provision and publication require separate authorization. Reuse the trusted local environment only if its versions and renderer/package/lock bytes match the installed package. Otherwise follow installed guide to prepare a separate environment; no writes inside managed payload. Run -B and check status before publication.

```powershell
$pub = Join-Path $project '.framework\infrastructure\document-publishing'
$env:AISDF_DIAGRAM_RUNTIME = Join-Path $stage 'document-publishing\diagram-runtime'
& $py -B (Join-Path $pub 'runtime_check.py')
```

Python dependencies must pass; diagram availability is only preliminary until actual rendering succeeds. Source is now LF, the historical renderer/package/lock bytes may differ; use the exact extracted Publisher runtime files and separately authorize dependency provisioning outside managed payload. Do not use the normalized working-tree renderer as a substitute. Node 24 and trusted local browser are needed for required Mermaid. Use actual root IDs, not example IDs. Example after approved PM record creation:

```powershell
$records = Join-Path $project 'documents\markdown\project-management\records'
$out = Join-Path $project 'documents'
$mapping = Join-Path $pub 'mappings\compositions.json'
$root = 'PLN-001' # replace with actual selected root ID
& $py -B (Join-Path $pub 'publish.py') validate --records $records --mapping $mapping --output $out --recipe pm-project-plan --root $root
# Only after explicit publication approval and successful validation:
& $py -B (Join-Path $pub 'publish.py') publish --records $records --mapping $mapping --output $out --recipe pm-project-plan --root $root
& $py -B (Join-Path $pub 'publish.py') status --records $records --mapping $mapping --output $out --recipe pm-project-plan --root $root
```

PM recipes pm-project-plan, pm-roadmap, pm-task-register (PLN); RE re-specification, re-requirement-register (SRS). Set RE records root for RE. Use explicit --override with authorized Project-owned .framework/templates/style-override.json consistently across commands if chosen; no discovery or automatic creation. Unsupported record types in records root may block the current renderer; never delete real records to get a successful export. Report limitation, propose authorized isolated selection if appropriate, or defer publishing. Output root is documents/, NOT generated/. Exit 2 indicates incomplete/stale; preserve last verified current generation; no incomplete promotion. Open documents/index.html and version.html, inspect HTML navigation and actual Word/Excel output visually; data-verified-draft is not formal approval or visual QA.

## 6. Walkthrough test evidence

2026-12-01 UP-06.5: current guide test passed 1/1 (4.773s) using the actual verified seven-version snapshot, and 1/1 (12.137s) using a temporary independently rebuilt snapshot with identical registry digest. Exact extracted Core 0.2.2, Manager 0.6.0, three optional components, four restore rehearsals, installed workflow instructions, AGENTS.md and PM draft publishing verified; no workspace created by installation. Existing Project files preserved. See [workspace review](AGENT_WORK_MANAGEMENT_REVIEW.md) for the separate 11/11 released-Core suite. No live AI or manual PowerShell acceptance.

2026-12-01 UP-06.4: updated `tests/test_external_pilot_guide.py` passed 1/1 (5.345s) against the actual UP-06.4 snapshot with extracted Manager 0.6.0 and four verified retained Component packages. Fresh Core plan and journaled creation produced exact root AGENTS.md template bytes; optional installs preserved it, prior application/docs/settings bytes and four restore rehearsals. The installed Publisher validated/published/checked one PM draft recipe in three formats, with portal/history; managed status verified. Disposable test only; no real host/Human workflow or manual PowerShell walkthrough. Historical 0.5.1 evidence follows.

2026-12-01: tests/test_external_pilot_guide.py 1/1 passed in 10.266 seconds. Actual Manager 0.5.1 CLI plan/apply/status installed all four selected packages sequentially into a temporary simulated existing Project, matched exact package digests, verified four restore rehearsal journals and unchanged existing application, docs, .gitignore and ignored local settings bytes. No records/exports created by install. Explicit test-only PM fixture copy, installed runtime check and validate/publish/status of pm-project-plan succeeded with three formats and portal/history; source bytes preserved, final managed status verified. Python 3.13.12, existing trusted local dependencies; diagram availability check is not full security verification. Test harness approved only its disposable fixture plans. PowerShell syntax and manual Human review were not exercised by this subprocess-based smoke test. No real AI workflow, real Project, external backup restore, all-domain acceptance or new combined regression claim. No runtime/package version changes.

UP-06.2 supersedes working-checkout installation as the recommended pilot source. The revised walkthrough test used the actual verified local ZIP snapshot and released Manager; see [release review](LOCAL_RELEASE_REVIEW.md) for the separate 1/1 released-package test and 4/4 release-tool tests. Manual PowerShell execution and real Human/AI workflow remain unverified.

## 7. Pilot evidence and exit gate

Record target alias/path privately, source commit and exact pins/digests, Owner-approved scope/roles, backup/restore evidence, plan approvals, installed status and touched file inventory; record actual PM and RE workflow cases separately (PM-V01–10 / RE-V01–10 only claim cases actually executed). For each session record request, evidence, edited IDs/revisions, gaps, validation status, output freshness, feedback, defect severity and proposed change. Record source/override/history preservation and document visual results when applicable. Use pass/fail/not-run/unverified/not-applicable, not invented success. Do not upload sensitive Project data into Framework feedback; use redacted evidence approved by Owner.

Stop on unexpected writes, state drift, unsupported migration, invalid required output, unresolved authority or loss of recovery evidence. No blanket approval from this guide. Owner reviews evidence before widening scope; UP-08 triggered immediately on affected contract transitions, otherwise reviewed after UP-07/07.1; UP-09 final regression/acceptance and UP-10 external release readiness still required. No production/public readiness claim.
