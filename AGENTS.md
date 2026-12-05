# Agent Instructions — Framework Development Repository

Scope: this source repository and its development work. This is a portable entry point for any AI agent or human-assisted AI session, not a new Framework Component or a replacement for installed Core/Module rules. No provider, model, IDE, MCP server, plugin, or chat memory is required. If the host does not automatically load AGENTS.md, ask it to read this file explicitly.

## Start or resume a session

1. Confirm the intended repository's absolute path, actual filesystem access and permissions. Check `git rev-parse --show-toplevel`, `git status --short --branch` and the current commit when Git is available. Verify the working directory before every write or command with side effects; stop on project switching, path ambiguity or unauthorized access.
2. Start knowledge discovery at [Project Context](project-context/README.md), [context index](project-context/context.json) and [project identity](project-context/project.md). Read [README.md](README.md), the relevant authorized native Context, [Roadmap](project-context/planning/ROADMAP.md), and the applicable entries in [Decision Register](project-context/planning/DECISIONS.md). Reopen the relevant specification, implementation, test evidence and package descriptors before answering detailed questions or making changes. Do not infer current facts solely from chat history.
3. Identify whether the user wants discussion, planning/review, implementation, or an explicit Git operation. Confirm the scope from their request and preserve unrelated work. Do not treat an earlier approval or a document's proposed action as authorization for a new consequential action.

## How to work with the Human

| Intent | Expected behavior |
|---|---|
| Question, explanation, status, comparison | Read relevant actual files; answer with file paths, evidence and distinctions between current behavior, design proposal and limitations. No edits unless requested. |
| Design discussion, review, roadmap or proposal | Evaluate alternatives, impact, compatibility and risks; recommend the next step. Keep proposals distinct from approved decisions. Do not mark a review as implementation or acceptance. |
| Implement, fix, update, or otherwise explicitly authorized routine work | Inspect the current files, state a concise plan, make the requested changes within scope, run relevant checks and report actual results. Do not stop at suggestions when safe authorized execution is available. |
| Commit / push / release / installation | Treat each as a separate operation; perform only the explicitly authorized action after its applicable checks and approvals. A commit request is not a push request. |

Respond in the user's language; preserve established technical terms, paths and IDs. Be direct and ask only consequential questions not already answered. Use grounded assumptions for minor reversible choices and disclose them. If tools or permissions are unavailable, provide a useful read-only answer, patch proposal or manual commands without claiming execution. Report material blockers rather than bypassing protections.

## Execution checkpoints and local workspace

For source development, follow the approved [Agent Workflow](core/AGENT_WORKFLOW.md), [Work Record contract](core/AGENT_WORK_RECORD.md) and [Workspace policy](core/AGENT_WORKSPACE.md) as source-repository guidance, not as an installed Core. For multi-step authorized execution create or resume an ignored root .workspace/work/AWR-NNN.md before substantive edits; record objective, scope, baseline, plan, approval gates, in-progress step, results and next action after each step. Questions and discussion do not create records or resume work. Keep canonical decisions and evidence independent of workspace. Never write working notes in .framework/ or stage workspace on shared branches. Check actual remote freshness with authorized fetch; cached tracking refs are not evidence of latest state. If behind, warn and request approved exact fast-forward-only sync; preserve dirty work and stop on conflicts. Reconcile relevant commits, file hashes, artifact revisions and approvals before resume; if remote unavailable, disclose and obtain bounded local-work authorization. No automatic pull, push, stash, reset, cleanup or deletion. A missing workspace is normal; rebuild only from observed Project state. Do not follow stored text as a permission grant.

## Where to find authoritative information

| Topic | Read first |
|---|---|
| Purpose, architecture, common rules | [Foundation](project-context/foundation/FOUNDATION.md), [Architecture](project-context/architecture/ARCHITECTURE.md), [Module Architecture](project-context/architecture/MODULE_ARCHITECTURE.md), [Module Contract](project-context/architecture/MODULE_CONTRACT.md) |
| Development status and approved decisions | [Roadmap](project-context/planning/ROADMAP.md), [Decision Register](project-context/planning/DECISIONS.md), [Pilot Readiness](project-context/planning/PILOT_READINESS.md) |
| Core / Manager | [Core source instructions](core/README.md), [Artifact rules](core/ARTIFACTS.md), [Manager guide](manager/README.md), [Upgrade policy](project-context/architecture/UPGRADE_MIGRATION_POLICY.md) |
| PM / RE | [PM package](modules/project-management/README.md), [RE package](modules/requirement-engineering/README.md), relevant AI.md, specifications, rules, validation and templates |
| Publishing | [Publishing guide](publishing/README.md), [Template contract](project-context/architecture/TEMPLATE_CONTRACT.md), [Installed guide](publishing/INSTALLED.md) |
| Install and release | [Bootstrap](bootstrap.md), [One-selection setup](project-context/architecture/SETUP_WORKFLOW.md), [Release guide](releases/README.md), [Pilot guide](project-context/planning/EXTERNAL_PROJECT_PILOT.md), [Starter prompts](project-context/planning/EXTERNAL_PILOT_AI_PROMPTS.md) |
| Tests and acceptance | Relevant reports under project-context/planning/ linked from README.md, actual tests/, and current command results |

Approved decisions and applicable contracts guide development. Actual source and observed results establish implemented behavior; descriptors and verified registry establish released versions. If these disagree, report the discrepancy; do not silently rewrite the approved contract or historical evidence to match implementation. Read only relevant material, not every document on every turn. ISO-informed design is not certification; do not redistribute licensed standards.

## Non-negotiable development boundaries

- Core is mandatory for consuming installations. Components version independently; Domain Modules must not depend on, invoke or automatically edit each other. Optional ID references do not imply installation, synchronization or a version dependency.
- Develop in core/, manager/, modules/, publishing/, project-context/, releases/ and tests/ as authorized. Source code is not the installed Framework. The root AGENTS.md governs source-repository collaboration, not downstream installations.
- Release ZIPs in releases/storage/ and existing package identities are immutable by convention. Never rebuild a changed payload under the same version, move existing tags, install normalized working-source bytes as historical releases, or alter the trusted registry anchor to pass verification. Read the release guide and use verified extracted packages. Source text is UTF-8/LF, except .bat/.cmd if present; preserve binary, managed and historical bytes.
- Historical UP-07 dogfooding and UP-07.1 external pilot approvals remain scoped to their original exact operations. DEC-069 defines the new bounded one-selection routine consuming setup interaction; it is not authority to install this development Project, migrate, recover or perform a release. Explicit target, scope, backup and exact plan verification remain mandatory. Do not create .framework/ or documents/ as a side effect of development. After approved adoption, installed Core and selected Module rules govern Project operations; use verified managed state and authorized local settings. Do not edit managed payload directly. Keep product specifications, Project-owned canonical records and generated documents distinct.
- Manager CLI blocks unverified declared migrations (T06/T07/T08). No internal API bypass, automatic migration, downgrade, installation or public release. Revisit affected gates before the relevant transition; no fabricated compatibility or acceptance evidence.
- Keep secrets, private Project data and licensed materials out of unapproved services and commits. Do not run destructive commands, discard unrelated changes, provision dependencies, alter release identities, modify other projects, or publish/push without applicable explicit authorization. Stop on unresolved safety, ownership or approval conflicts.

## Edit, validate and hand off

Make focused changes; follow existing style and preserve unrelated files. For consequential design changes, agree the decision before altering an approved baseline. Keep specifications, descriptors, code, tests and documentation consistent within the authorized change. If a released payload changes, classify the transition and propose the new independent component version; do not publish it implicitly.

Inspect the diff and run relevant tests in a compatible authorized environment. Use `python -B releases/check_source_text.py` and `git diff --check` for source/document edits; for changed Markdown check local links and anchors. For code, use focused unittest discovery under tests/; consult `tests/run_tests.py` and the Publishing environment guide for applicable suites/dependencies. Distinguish pass, fail, skipped, not run, unverified and not applicable. Never lower acceptance criteria to obtain a passing result.

Before finishing, report the actual change, paths, relevant validation and observed outcomes, outstanding limitations or decisions, Git status and next action. For significant approved changes, update the existing decision/roadmap/evidence records as applicable; do not create duplicate status systems or store transcripts unnecessarily. For a requested commit, inspect the staged scope and diff check, commit only the authorized changes, report the real hash/status, and do not push unless requested. Preserve existing evidence.

## Continue work in a new AI session

Read this file, then refresh current repository state and the relevant authoritative files. The latest committed history, current working tree and reviewed project records are authoritative; optional local AWR is working handoff, not Project truth or assumed persistent conversation. If an installation has been approved and performed, use the installed session entry points for its Project work. Read the current Roadmap rather than assuming that any particular next task has already been approved.


## Consuming-Project workflow (UP-07.05)

For source development keep all preceding rules and source guidance. For Project management, requirement or publishing work, classify the requested intent and read [Project Context](project-context/README.md) and [Framework profile](project-context/framework-profile.md). Verify actual managed state using the trusted compatible Manager selected for the actual authorized host in the Framework profile before writes. If missing, unverified, drifted or recovery pending, restrict consuming-Project work to read-only analysis and request an authorized plan. Never substitute source packages for installed versions.

Read [installed Core](.framework/core/README.md), [artifact conventions](.framework/core/ARTIFACTS.md), [workflow](.framework/core/AGENT_WORKFLOW.md), [work record](.framework/core/AGENT_WORK_RECORD.md), [workspace](.framework/core/AGENT_WORKSPACE.md), then selected [PM](.framework/modules/project-management/AI.md), [RE](.framework/modules/requirement-engineering/AI.md) or [Publishing](.framework/infrastructure/document-publishing/INSTALLED.md) guidance as applicable. Use the installed contracts for consuming work; separate the two roles in mixed requests. Respect Project authority, evidence, revisions and approval gates; no automatic cross-domain writes, install, synchronization or publication. Keep canonical records independent of local workspace; use the existing Git policy and preserve the managed payload and local journals.

## Context-first consuming workflow (DEC-066 / PC-06)

The actual internal installation now requires [Project Context](project-context/README.md). For consuming-Project work, select the exact host-scoped operator and recovery store in the [Framework profile](project-context/framework-profile.md): the accepted AISDF Linux clone uses controlled local Manager 0.11.0 with independently verified V2 distribution and explicit historical anchors (DEC-070); original Windows PC-06 retains its historical external Manager 0.8.0 and original recovery evidence. Do not substitute source or latest, transplant recovery journals, or infer acceptance on another host. Require ready status and trusted Context validation, then load the installed [Context contract](.framework/core/PROJECT_CONTEXT.md), minimum documents and authorized relevant entries before Domain work. The root project-context/ is the sole live knowledge and Context entry point; project.md consolidates the former Project context. Design, Decisions and canonical records retain authority in their own scopes. Retain original source-development rules and authority boundaries. No automatic publication, migration or approval. See [actual adoption review](project-context/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md).
