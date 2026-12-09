# UP-07 — External Dogfooding and Feedback-driven Development

**Status: ACTIVE — Owner approved UP-07 continuation on 2026-12-09; source-side preparation authorized, actual external-use evidence pending.** Original planning direction and feedback register published in commit 17b47ff190401498bd54b6078e6475ab298753e9. See [DEC-075](DECISIONS.md), [Roadmap](ROADMAP.md), and [External Usage & Evidence Guide](UP07_EXTERNAL_USAGE_GUIDE.md). This is not blanket authority for another Project, Component release or acceptance.

## 1. Purpose and boundaries

Develop AISDF in its own source repository; exercise the released Framework and independently selected Domain Modules on actual consuming Software Projects. Bring observed usage and sanitized evidence back to AISDF for analysis, prioritization, controlled fixes, regression and new independent Component releases. Do not require AISDF itself to activate PM/RE or use every Module to develop the Framework.

The previous internal UP-07.01–.05 and UP-07.4 adoption/portability evidence remains valid within its original scope. The 9 PM and 11 RE canonical records, existing PLN-001 and TSK-001–006, original decision DEC-064 and all historical release identities are preserved. No retroactive acceptance, automatic task completion, remapping or canonical writes. Under the subsequent UP-07 approval, native Project Context and planning authority are reconciled for external continuation; internal records are retained without editing their original statuses or revisions. Personal PM/RE remain unchanged (setup-required, both disabled at last verified status).

External use is voluntary and target-specific: Owner chooses Components and personal activation in each consuming Project, follows verified installation and operation gates, and supplies only authorized sanitized feedback. No access, mutation, installation or data transfer from external Projects is authorized here. UP-07.1 external pilot and other release/migration gates retain their independent approval boundaries.

## 2. Approved UP-07 continuation

Preserve existing identifiers and prior completed scope. The following is the approved workstream scope. Actual external operations and evidence collection depend on selected targets and authorization; no rewrite of historical canonical task records.

| Work item | Existing task reference | Proposed future purpose and evidence | Execution gate |
|---|---|---|---|
| UP-07.05 | TSK-001 | Retain accepted incremental adoption and historical evidence | Completed in original scope |
| UP-07.06 | TSK-002 | PM usage in an actual external Project; record planning, tasks, progress, constraints and PM validation evidence | Awaiting real PM evidence |
| UP-07.07 | TSK-003 | RE usage in an actual external Project; record elicitation, analysis, specification, trace and RE validation evidence | Awaiting real RE evidence |
| UP-07.08 | TSK-004 | Cross-session Agent continuity using actual authorized checkpoints, record revisions, Git isolation and resume evidence | Awaiting actual cross-session evidence |
| UP-07.09 | TSK-005 | Actual consuming Project publishing with selected supported recipes, explicit validation, output status and presentation review | Awaiting actual publishing evidence |
| UP-07.10 | TSK-006 | Triage feedback, prioritize fixes, reproduce issues, validate changes and obtain Owner disposition of residuals and real-use acceptance | Active intake; FB-001 awaits external retest; new fixes gated |

PLN-001 and existing task records remain authoritative for their original historical recorded task state only. The native Roadmap, Decisions and this plan govern the active external-use scope; the Feedback Register governs individual feedback dispositions. Do not reinterpret TSK-002–006 as completed or update those records to represent external use. Project Context indexes PLN-001 as historical/explicit reference; its canonical bytes remain unchanged.

## 3. Feedback loop

Release -> Adopt in a real Project -> Use -> Collect sanitized evidence -> Triage -> Reproduce -> Improve and test -> Independently version/release affected Components -> Retest in consuming Project.

Keep [Framework Feedback Register](FRAMEWORK_FEEDBACK_REGISTER.md) independent of PM, RE, Publishing and personal activation. Record reported versus observed facts, exact affected release/Component, expected versus actual behavior, evidence, classification, resolution and verification. Separate disposable/technical acceptance from actual external retest, and do not call an external case accepted solely because a fixture passes. Retain historical evidence and avoid storing secrets, private Project data or raw transcripts. Use permission and minimal data before inspection or transfer.

## 4. Approval boundary and next action

Owner authorized publishing the five planning documents and starting UP-07. This continuation permits source-side preparation, evidence intake and analysis within the approved scope. No consuming Project was selected or granted access; no actual usage report beyond FB-001 was supplied in this turn. Do not run external operations, activate domains, mutate released payloads or perform further Git/release operations without applicable scope and approval.

Next: Owner uses the selected released Modules in an actual consuming Project and returns the sanitized evidence described in the [External Usage & Evidence Guide](UP07_EXTERNAL_USAGE_GUIDE.md). Triage each submission, reproduce actionable gaps, plan fixes with exact scope and separately verified gates, record technical and real-use evidence independently. No automatic execution, formal ISO conformity, complete domain validation or Stable/Production claim.
