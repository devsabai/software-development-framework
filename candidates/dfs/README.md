# DFS-DRAFT-01 — Documentation-First Preview

DEC-078: sole active Framework approach. Historical managed systems are archived; do not read or use them. [Archive policy](../../ARCHIVE.md) applies.

Owner-authorized preview publication on main under DEC-077; not a Stable/Production or fully accepted release. Owner authorizes real-project pilot use under target-specific approval; independent pilot acceptance and Stable release remain pending. Prefer a reversible, bounded first adoption; preserve existing data. The source agent does not access consumer Projects. Start with [Windows Quick Start](WINDOWS_QUICK_START.md). Record the reviewed full commit ID; the knowledge bytes retain their DFS-DRAFT-01 candidate identity. The existing V8 managed release and historical V7 installation are not changed. Read [decision and plan](../../project-context/planning/DOCUMENTATION_FIRST_PLAN.md).

## Role-based extension (DEC-079, real-project preview)

Twelve [role definitions](knowledge/roles/README.md), [role policy](knowledge/core/ROLE_POLICY.md), [module availability](knowledge/core/MODULE_CATALOG.md), [work products](knowledge/core/WORK_PRODUCTS.md) and [optional tooling](knowledge/core/TOOLING.md) extend the preview. Only PM and RE are available-pilot. SD/UX have full documentary candidate contracts, implemented-pending-pilot. Eight planned Module README placeholders and five tooling design drafts remain authoring-only. DEC-082 permits explicitly selected implemented-pending-pilot SD/UX in actual Projects with acknowledged limits; planned modules remain excluded. No independent acceptance claim. Owner approved publication and bounded real-project pilot use. Independent role behavior and native Windows acceptance remain pending.

## What a consuming Project needs

Copy the contents of [knowledge/](knowledge/) into .aisdf/ as described in [ADOPTION.md](knowledge/ADOPTION.md): the two root files (VERSION.md and ADOPTION.md), core/, roles/ and only selected authorized available-pilot or implemented-pending-pilot modules/. A file-capable AI can do this with normal file tools. Review existing Project instructions/Context, then agree the bounded adoption. Preserve existing application, Git, canonical records and local workspace. Use Core templates only for approved missing Project-owned files. No Python, Git, Manager, package store, activation runtime or platform-specific installer required. Do not copy this authoring README or tests into .aisdf/.

- [Core](knowledge/core/README.md): Human/AI authority, Context, artifact conventions and work continuity.
- [PM](knowledge/modules/project-management/README.md): independent draft planning/management knowledge, 14 templates.
- [RE](knowledge/modules/requirement-engineering/README.md): independent draft requirements knowledge, 8 templates.
- Optional compatible publishing/validation tools remain separate, not automatically installed.
- [Version](knowledge/VERSION.md): consumer version. The separate SOURCE_MAP.json in this authoring directory is development provenance only; exclude it from consumer copies and routine AI use.

Use [Adopt AISDF](../../README.md#adopt-aisdf) or [Update AISDF](../../README.md#update-aisdf) only. Disclose maturity and acknowledged limitations; collect real-use feedback.

## Observed source evidence

Baseline source HEAD 9a998bba4f9d189764b077c486c97e6236e7e322 and remote main matched before work. Read-only independently pinned V7 launcher status and git-check: Core 0.3.1, PM/RE 0.1.3, Manager 0.15.0, Context pass, exact managed bytes, recovery none-observed, 115 shared Git files, PM/RE disabled/setup-required. The earlier external V7 evidence path was absent in this session. Reused the exact published launcher and trust bytes after independently checking the recorded hashes, via an external temporary directory. No managed payload or release changed.

| Local check | Result |
|---|---|
| Knowledge inventory / source map | Previous published consumer: 52 files. Current Role-based Preview: 71 files with both available modules, plus 31 SD/UX candidate files and 8 planned module scope drafts excluded from consumer copies. 31 inherited files unchanged; no executable dependency. |
| Domain contracts / templates | Both artifact/process specifications and all 22 templates byte-identical; validation V-02–06 unchanged, V-01 terminology aligned |
| Selected-module subsets | Core-only, Core+PM, Core+RE, Core+PM+RE; all selected local links resolved in non-Git disposable fixtures |
| Existing data | Legacy Context/managed placeholder, instructions and record bytes unchanged by copy |
| Scoped update | Synthetic approved single-file change; all other files preserved; drift detected in fixture |
| Dirty Git | Original index and all prior file bytes preserved, including staged/unstaged app, CRLF policy, LFS attribute rule, ignored/untracked content |
| Continuity | AWR contract unchanged; disposable workspace removal leaves Project-owned record bytes and knowledge intact |

Focused authoring test: `python3 -I -B -m unittest discover -s tests -p test_dfs_candidate.py -v` — 7/7 passed on Linux. Python and Git are authoring/test tools here, not consumer dependencies. Test helpers simulate ordinary file-copy and update, not an installer. The LFS fixture tests a policy rule only, not materialized LFS behavior; the candidate does not touch unrelated LFS paths. No actual domain process completion or approval is inferred. No independent AI session, native Windows run, actual legacy transition, real consumer install, production readiness, full regression or publishing acceptance performed.

## Next gates

[Pilot protocol](PILOT.md) is prepared for DFS-06. [Local authoring pilot review](PILOT_LOCAL_REVIEW.md) records two separate Linux domain fixtures (9 records and draft revision checks) and a same-session reconciliation probe. Independent AI/Human and native Windows gates remain open. DFS-06: run on native Windows and Linux disposable Projects, use independent AI sessions with only selected local knowledge. Assess Human decision points, PM task/plan and RE need/requirement workflows, canonical revisions and continuity, conflict handling, and preservation. Gather evidence against retained PM-V01–10 / RE-V01–10, marking not-run honestly. Use actual consumer Projects only with target-specific authorization; collect actual feedback without automatic transfer. DFS-07: preview publication and Windows entry point authorized; stable/default release acceptance remains pending actual independent pilot and separate decision. DFS-08: real-use feedback via UP-07. Do not introduce new mandatory installer infrastructure to satisfy tests.

## DEC-080 plan-first extension (real-project preview)

[Agent Workflow](knowledge/core/AGENT_WORKFLOW.md) now requires a proportional plan for every execution and verified step checkpoints using existing AWR v1. Role-based advice is evidence-first; Human decides within approved boundaries. No new runtime or PM task duplication. Owner approved publication and bounded real-project pilot use; independent continuity pilot remains pending.

## DEC-081 implementation candidate (Owner-approved publication)

BA/SA, full SD (8 templates), full UX (7 templates) and [Customer Confirmation Package](knowledge/core/CUSTOMER_CONFIRMATION.md) documented. [ISO alignment](DEC081_ISO_ALIGNMENT.md) identifies open evidence and test-design gaps. Actual independent pilot and Owner readiness approval required before promoting SD/UX; DEC-082 permits real-use selection while status remains implemented-pending-pilot. No other role revision or PM/RE contract change.

DEC-081 optional tooling guidance: [guide](knowledge/core/tooling/README.md) covers on-demand host detection, optional platform-specific Mermaid preparation, offline preparation, diagnosis and fallback. Included as Core documents only; no executable adapter or package installation. Existing authoring integration drafts remain planned. CLI installation examples are not tested across target platforms; prior isolated bundle render remains distinct evidence.

DEC-082 implementation candidate (Owner-approved publication): ordinary Adopt/Update includes maturity disclosure, explicitly approved implemented candidates and sanitized real-use feedback. Knowledge inventory 117 files; maximum selected consumer copy 109 (PM/RE/SD/UX), eight planned placeholders excluded. PM/RE-only copy remains 78. Historical fixture counts above describe earlier revisions.

DEC-083 implementation candidate (Owner-approved publication): role-driven execution and work-product delivery; 122 knowledge documents, maximum consumer selection 114 (PM/RE/SD/UX), PM/RE-only 83; eight planned placeholders excluded. See [Project execution](knowledge/core/PROJECT_EXECUTION.md), [Delivery](knowledge/core/DELIVERY.md). Existing status and artifact templates retained; actual independent acceptance and Sarabun DOCX layout verification pending.

Clinic One (Case Study) is retained by name in source-level aggregate verification reporting only. Detailed review drafts, actual Project records and generated test documents are private authoring evidence, excluded from publication and consumer Knowledge.

DEC-084 implementation candidate (Owner-approved publication): Project Schedule & Gantt Visualization; 124 knowledge files, PM/RE subset 85, all four selected 116. Existing module status and contracts retained. No runtime; independent acceptance pending.
