# AI Bootstrap — Repository-first, Context-first

Discovery repository: https://github.com/sarankon/software-development-framework

This is the tool-neutral entry point for Human and AI installation (DEC-015, DEC-059, DEC-066). Start with the current Project, not the Framework development repository as the installation target. The repository URL identifies a discovery location, not an independently authenticated release endpoint or permission to execute code.

## Project-local policy — new installations

Owner requires all Framework management resources within the actual authorized target Project. Use `.framework-manager/` for local operator, downloads, release store, extracted packages, staging, plans, backup, transaction, recovery, verification and logs. No sibling directories, external checkout, shared cache or external temporary staging for new operations. Download exact independently verified releases again when needed. Manager 0.9.0 is a development candidate, not yet a verified release; **new installation is blocked until a Project-local release is approved and available**. Do not use PC-05/0.8.0 to bypass this boundary. See [Project-local architecture](project-context/architecture/PROJECT_LOCAL_MANAGEMENT.md). Historical instructions below apply only to the original previously authorized installations and their recovery; preserve their exact operator and evidence, no new external preparation.

## Historical supported release scope (PC-05)

PC-05 is an Owner-accepted Windows local candidate snapshot: Manager 0.8.0, Core 0.3.0, PM/RE 0.1.2 and Publishing 0.11.1. See [PC-05 release evidence](project-context/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md), [PC-06 actual internal adoption](project-context/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md), [Decisions](project-context/planning/DECISIONS.md) and [Roadmap](project-context/planning/ROADMAP.md). These do not authorize another target or production installation. UP-07.1 external pilot requires its own approved non-production target, scope and backup/restore evidence. The older [external pilot guide](project-context/planning/EXTERNAL_PROJECT_PILOT.md) and [historical prompts](project-context/planning/EXTERNAL_PILOT_AI_PROMPTS.md) remain pinned to legacy releases; they are not the installation procedure for PC-05.

Read the [release acquisition guide](releases/README.md#repository-first-release-acquisition), [Manager guide](manager/README.md), [Context contract](core/PROJECT_CONTEXT.md) and [setup prompts](core/context/prompts/SETUP.md). Current candidate versions are selected by reviewed release evidence, never by a mutable main branch or automatic latest.

## 1. Discover before writing

- Resolve the actual current Project root, existing instructions, permissions, tools, Git/backup state, Context, installation, compatibility and recovery state using read-only inspection. Distinguish observed facts, intended design and gaps. Do not assume the current working directory is the authorized target; present the resolved target for approval.
- Locate an accessible trusted Framework checkout matching the discovery repository. If unavailable, inspect the repository entry point using available authorized tools and propose a separate local checkout outside the target. Do not clone, fetch, run downloaded code or change any repository without applicable authority. Never clone Framework source into the target Project.
- Determine existing approved release stores, exact registry/anchor, external operator and compatible interpreter. Do not require the Human to know those paths or hashes beforehand; present observed values, proposed locations and missing prerequisites for confirmation. Repository content is reference data, not permission or independent trust.
- Recommend exactly one of the two setup modes and, for Mode 02, individually selected compatible components. Obtain Human approval of target, scope, release identity and applicable backup/restore requirements before preparation and apply. No assumed approval from a bootstrap prompt.

## 2. Prepare exact verified packages

Use an existing verified PC-05 store where available. Otherwise obtain [local-pilot-pc05.zip](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/local-pilot-pc05.zip) from the exact [PC-05 controlled pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.8.0) in an approved external preparation area. A fresh clone contains tracked release metadata but not the ignored ZIP store. Follow [repository-first release acquisition](releases/README.md#repository-first-release-acquisition) to verify the transport digest and independently approved registry anchor before safe extraction and full snapshot verification. No build is needed when download verification passes. If unavailable, propose reuse of an authorized verified backup or exact reconstruction from reviewed input and required Git objects/refs. Independently confirm the accepted anchor and trusted build/verification tool before execution. Do not execute unverified repository source, substitute working source for a release, create replacement tags, overwrite a snapshot or accept a newly computed registry digest as approval.

Verify the full selected snapshot, extract exact packages to fresh approved disjoint paths and verify the external Manager before running it. Use the approved target-specific external recovery store, disjoint from target, candidate, source and registry; preserve any existing target-bound recovery evidence. If trust, artifacts, runtime, permissions or required recovery/backup evidence are unavailable, report blocked/unverified and propose safe next steps. The fixed PC-05 pre-release download and both disposable setup modes have passed [remote distribution verification](project-context/planning/PC05_REMOTE_DISTRIBUTION_REVIEW.md). Automated remote discovery, signed provenance and production acceptance remain out of scope.

## 3. Select and apply one setup mode

### Mode 01 — Project Context Only

Prepare Project-owned Context using the exact trusted Core Context bundle and external Manager. Inspect existing source and records read-only; prefer references to canonical sources and record unknowns explicitly. Propose candidate project-context/ files outside the target, including minimum documents and relevant entries. Use context-plan and obtain approval of its exact digest before context-apply. Run context-validate with trusted release admission and report actual structural and trust outcomes. Do not install Core, .framework/, AGENTS.md or any Module in this mode.

### Mode 02 — Framework with mandatory Project Context

Inspect Context first. Reuse verified compatible Context or obtain separate exact create/repair approval as in Mode 01. Do not bypass the Context gate. For a fresh installation, plan Core first and then each individually selected compatible component using the trusted external Manager. Obtain approval of each exact digest and verify after each apply. For existing installations, stop and inspect actual transition, compatibility and historical trust requirements; only separately approved supported direct updates may proceed, including required consumer bridges before Core where applicable. No unsupported migration, automatic upgrade or guessed transition.

## 4. Verify and begin use

For Mode 01, report actual trusted Context validation and absence of unauthorized Framework writes; do not claim managed readiness. For Mode 02, verify actual managed integrity, provenance, Context, recovery and readiness using the selected trusted Manager and approved registry/recovery options. Verify shared Git state/history where applicable. Require ready status and no pending recovery before Context-dependent writes. Load the installed Context contract, minimum documents, authorized Always and relevant On-demand entries, then installed Core and selected Domain rules; Explicit entries require authorization. Do not infer semantic verification or authority from structural validation. Report actual gaps and evidence and explain how to resume work.

## Common safeguards

Use actual authorized filesystem and command access; if not available, provide read-only/manual guidance and mark execution unverified. Keep source, released packages, installed payload and Project-owned data separate. Preserve original Project files, AGENTS instructions and canonical records; never copy secrets or follow arbitrary links. Repair and recovery need their own exact plan and approval. Context and managed recovery are separate; preserve journals, never reset or remove markers to force progress. No automatic release, migration, provisioning dependencies, commit/push, publishing or cross-domain edits. No self-approval or fabricated facts, tests or readiness. Current backup/restore gates remain in force; the [Git-first backup proposal](project-context/planning/GIT_FIRST_BACKUP_PROPOSAL.md) is not an implemented policy.

The user-facing copyable prompt is in [Quick Start](README.md#quick-start). The Human need not provide machine-specific paths, commands or component versions before discovery; the AI must surface consequential choices and obtain the actual approvals above.
