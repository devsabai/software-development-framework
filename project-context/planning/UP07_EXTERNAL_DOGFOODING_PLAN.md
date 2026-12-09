# UP-07 — External Dogfooding and Feedback-driven Development

**Status: WAITING FOR DEVELOPMENT APPROVAL.** Direction recorded at Owner request on 2026-12-09; recording this document is authorized, implementation of the proposed UP-07 work is not. See [Decision Register](DECISIONS.md), DEC-075 (planning record), and [Roadmap](ROADMAP.md).

## 1. Purpose and boundaries

Develop AISDF in its own source repository; exercise the released Framework and independently selected Domain Modules on actual consuming Software Projects. Bring observed usage and sanitized evidence back to AISDF for analysis, prioritization, controlled fixes, regression and new independent Component releases. Do not require AISDF itself to activate PM/RE or use every Module to develop the Framework.

The previous internal UP-07.01–.05 and UP-07.4 adoption/portability evidence remains valid within its original scope. The 9 PM and 11 RE canonical records, existing PLN-001 and TSK-001–006, original decision DEC-064 and all historical release identities are preserved. No retroactive acceptance, automatic task completion, remapping or canonical writes. Retain actual Project Context and authority until a separately approved transition reconciles it. Personal PM/RE remain unchanged (setup-required, both disabled at last verified status).

External use is voluntary and target-specific: Owner chooses Components and personal activation in each consuming Project, follows verified installation and operation gates, and supplies only authorized sanitized feedback. No access, mutation, installation or data transfer from external Projects is authorized here. UP-07.1 external pilot and other release/migration gates retain their independent approval boundaries.

## 2. Proposed revised UP-07 continuation

Preserve existing identifiers and prior completed scope. The following is proposed future acceptance scope, not a rewrite of historical canonical task records.

| Work item | Existing task reference | Proposed future purpose and evidence | Execution gate |
|---|---|---|---|
| UP-07.05 | TSK-001 | Retain accepted incremental adoption and historical evidence | Completed in original scope |
| UP-07.06 | TSK-002 | PM usage in an actual external Project; record planning, tasks, progress, constraints and PM validation evidence | Waiting for approval |
| UP-07.07 | TSK-003 | RE usage in an actual external Project; record elicitation, analysis, specification, trace and RE validation evidence | Waiting for approval |
| UP-07.08 | TSK-004 | Cross-session Agent continuity using actual authorized checkpoints, record revisions, Git isolation and resume evidence | Waiting for approval |
| UP-07.09 | TSK-005 | Actual consuming Project publishing with selected supported recipes, explicit validation, output status and presentation review | Waiting for approval |
| UP-07.10 | TSK-006 | Triage feedback, prioritize fixes, reproduce issues, validate changes and obtain Owner disposition of residuals and real-use acceptance | Waiting for approval |

PLN-001 and existing task records remain authoritative for their original recorded task state. This proposal is the planning gate for future continuation; it does not declare existing tasks revised or authorize activating PM to change them. Reconcile scope, Project Context and task ownership at a separately approved UP-07 start.

## 3. Feedback loop

Release -> Adopt in a real Project -> Use -> Collect sanitized evidence -> Triage -> Reproduce -> Improve and test -> Independently version/release affected Components -> Retest in consuming Project.

Keep [Framework Feedback Register](FRAMEWORK_FEEDBACK_REGISTER.md) independent of PM, RE, Publishing and personal activation. Record reported versus observed facts, exact affected release/Component, expected versus actual behavior, evidence, classification, resolution and verification. Separate disposable/technical acceptance from actual external retest, and do not call an external case accepted solely because a fixture passes. Retain historical evidence and avoid storing secrets, private Project data or raw transcripts. Use permission and minimal data before inspection or transfer.

## 4. Approval boundary and next action

Only documentation of the proposed strategy and feedback entry is authorized now. No UP-07 development, tests on external Projects, changes to PM/RE/Publishing/Manager payloads, activation, migration, Git commit/push or release follows automatically from this record.

Next: wait for Owner to approve the exact revised UP-07 scope, select actual consuming Projects/Components and evidence-handling boundaries, reconcile historical task and Context authority, and define applicable acceptance criteria. At that time re-read current installed release, Git state and evidence, determine exact changes and apply bounded approvals. No automatic execution based on this document, and no claim of formal ISO conformity, complete domain validation or Stable/Production acceptance.
