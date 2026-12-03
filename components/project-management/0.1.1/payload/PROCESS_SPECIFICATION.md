# Project Management — Process Specification

PM-PRC-001 | v0.1.0 | Draft — Pending Review | Phase 04
Authoring source: docs/modules/project-management/PROCESS_SPECIFICATION.md (versioned snapshot; authoring files not required at runtime). See installed README.md and RULES.md.
Decisions: DEC-034, DEC-040–043. This specification is ISO-informed, not a reproduction of the standard or conformance claim. Framework process IDs (PM-Pxx) are distinct from ISO IDs (PM.xx).

> Packaged design snapshot. Original design statements about implementation availability are historical. Current capabilities and restrictions are in README.md, AI.md and VALIDATION.md. Process defaults remain draft; no actual approval/issued automation.

## 1. Purpose and execution model

Manage a software project's commitments, work, progress, risks, decisions, changes and delivery evidence. A Human initiates work by conversation; AI inspects the installed PM version, applicable Core rules, Project policy and canonical records, then performs authorized operations. The process is event-driven and iterative, not a mandatory sequence of SDLC phases. PM does not need RE, SA or another Domain Module. An agreement, technical input or requirement reference can come from a Human or external authorized source. No foreign Module workflow or writes.

Proposed defaults below are for a practical pilot; Project can tailor vocabulary, roles, reporting cadence, tasks and approval gates within Core. Missing actual agreement, estimate or evidence can be marked unknown in a draft; never assume it exists or approve it on the Human's behalf. Project agreement, feasibility, people, lifecycle and infrastructure are Basic profile entry conditions (§5.2), not an installation dependency.

## 2. Roles and authority

| Role | Responsibility | Approval authority |
|---|---|---|
| Customer / sponsor (CUS) | Defines and accepts commitments, deliverables and customer-affecting changes | Agreement, plan/customer-affecting change, acceptance |
| Project manager (PJM) | Accountable for feasible plan, monitoring, corrective action and reporting | Internal planning/review decisions within mandate |
| Technical leader (TL) | Advises feasibility, dependencies, resources and quality/version control | Technical review evidence within assigned authority |
| Work team (WT) | Reports actual work, estimates, issues, evidence | Assigned work actions per Project policy |
| AI assistant | Drafts, analyzes, edits records, derives views, validates and reports | No independent Human sign-off |

Roles may be held by one person in solo projects. Record actual actor, role and authority; do not claim independent review where absent. Project owner maps roles and approved delegation. Source: ISO §6.3; AI role and delegation are Framework extensions.

### Default action policy (proposed)

| Action | Default |
|---|---|
| Read authorized records, propose plan, draft task/report, flag gaps | Allowed within requested scope |
| Add/update ordinary uncommitted task, progress or risk evidence; regenerate views | May proceed if delegated; record source and changes |
| Approve plan/baseline, change committed scope/delivery date/budget, accept risk outside tolerance | Explicit authorized Human decision before applying commitment |
| Customer-affecting change or acceptance | Actual customer/authorized representative decision; not replaced by AI |
| Destructive edits, external disclosure, install/update framework | Core approval rules; no implied permission |
| Unknown authority or contradictory policy | Stop affected action; ask only consequential question |

Approval records should identify actor, role, decision, scope, exact revision/source snapshot, date and evidence. Approving this design document is not approval of real Project commitments. Delegation cannot bypass customer or statutory approval obligations.

## 3. Process catalog

The following groups are original operational design, traceable to ISO clause/activity/task identifiers where reviewed. Work product names are logical outputs, not one file per item. Detailed artifact schema follows separately.

| ID | Process | Trigger / inputs | Result | ISO anchor / origin |
|---|---|---|---|---|
| PM-P01 | Establish project context | New/existing project, agreement, goals, feasibility, existing repo | Context and gaps, roles, lifecycle, objectives/scope/deliverables | §5.2, PM.01.01/.02/.12; Framework intake |
| PM-P02 | Build and review plan | Context, delivery needs, technical input | Draft plan, milestone/task breakdown, schedule/estimates/resources, risks, quality and version control strategy | PM.01; Table 1 |
| PM-P03 | Approve and baseline plan | Reviewed feasible plan, actual authority | Approval evidence, baseline snapshot, versioned repository | PM.01.13–15 |
| PM-P04 | Maintain tasks and monitor execution | Current plan, Human reports, authorized work evidence | Updated task records, progress status record, deviations | PM.02.01; PM.O2; task lifecycle extension |
| PM-P05 | Coordinate and review | Team/customer discussion, progress, risks | Meeting record, decisions, action items | PM.02.04–05; PM.O4 |
| PM-P06 | Assess and correct | Plan vs actual, issue/risk, missed target | Risk/issue/correction records and follow-up | PM.03; PM.O5 |
| PM-P07 | Control changes | Proposed change, affected commitments, evidence | Impact, decision, approved revised plan if applicable | PM.02.02–03, PM.03.03–04; PM.O3 |
| PM-P08 | Deliver and close | Delivery instructions, actual deliverables and acceptance authority | Delivery evidence, acceptance record, closure disposition | PM.04; §6.4.3 |
| PM-P09 | Maintain repository and publish | Changed records or templates, reporting request | Controlled history, current outputs, validation/manifest | PM.O6/O7, §6.4.3; ARC-006 Framework extension |

## 4. Process execution details

### PM-P01 — Context and adoption
Inspect current Project artifacts and installed scope; map existing records rather than create duplicates. Record product description and management boundaries, agreement evidence, objectives, deliverables, roles and delivery approach. For informal solo work, draft an explicit lightweight agreement for Human confirmation. Record applicable constraints, feasibility unknowns and chosen development approach. Output may be draft with gaps; do not imply Basic profile entry conditions met. Owner: PJM with Customer/TL inputs.

### PM-P02 — Planning
Identify deliverables and required work, including review/verification activities, dependencies between tasks (not modules), estimated duration/effort/cost, assigned resources and dates. Define milestones and task completion criteria. Identify risks and planned quality/version control/delivery approach. Validate feasibility, dependency cycles, conflicting dates, missing resources and unexplained assumptions. Generate proposed roadmap from canonical records. Unknown estimates remain null/unknown; no invented cost or duration. Owner: PJM, TL consulted. Review with team/customer as applicable. Source: Table 1, PM.01.01–09/.11–12; version/quality strategy from PM.O6/O7 and §6.4.2.2.

### PM-P03 — Plan baseline
Freeze reviewed plan scope and exact planned record revisions; compare with agreement and unresolved gaps. Record internal review and actual customer approval as applicable. If approval absent, retain draft/review state. Store immutable baseline reference (Git commit or snapshot manifest plus retained sources), then maintain current working records separately. No blanket approval of future edits. Source: PM.01.13–15. Repository version strategy must reflect actual backups and access; a local Git commit alone is not proof of backup.

### PM-P04 — Daily task and progress workflow
Read current task and relevant milestone/plan; create/modify only PM records authorized by policy. Maintain status, owner, priority, planned/actual dates, effort, evidence and blockers where known. Record actuals against approved baseline, not just latest rewritten plan. If the change affects a commitment, route proposal to PM-P07 before applying it. A task is complete only when completion evidence/criteria are satisfied; task count is not effort or earned-value progress. Use configured metrics with formula, denominator and as-of date; unknown metric stays unknown. Owner: PJM/WT. Source: PM.02.01. Example: "เพิ่ม Task login ใน Milestone 1" → inspect scope → draft/create task if delegated → validate → refresh affected roadmap/plan/status views. Optional REQ ID allowed without resolving.

### PM-P05 — Coordination and decisions
Capture actual participants, time, decisions, questions, follow-up owner/due date and evidence from discussion; distinguish AI summary from approved minutes. Track commitments until disposition. Do not invent meetings or imply absent customers attended. If new customer-affecting commitment appears, route to PM-P07. Source: PM.02.04–05.

### PM-P06 — Risk, issue and correction
Compare actual status with baseline; identify deviation, risk or observed issue. Record probability/impact where justified, owner, mitigation/action, expected result and follow-up. Differentiate uncertain future risk from current issue. Verify correction effectiveness before closure; changes to commitments go to PM-P07. Owner: PJM/TL with team evidence. Source: PM.03 and PM.O5.

### PM-P07 — Change control
Capture request and initiator, reason, affected IDs/revisions, alternatives, scope/time/cost/technical and quality impact; record unknowns. For material changes seek actual authorized decision; customer-affecting changes require customer decision. Rejected/deferred requests remain recorded. On approval apply only agreed PM changes; retain prior baseline and create a new approved snapshot when commitments change. Related RE changes are suggestions/ID references, not writes to foreign artifacts. Routine edits that do not change commitment follow delegated policy and change history. Source: PM.02.02–03, PM.03.03–04.

### PM-P08 — Delivery and closure
Check actual delivered items against agreed delivery instructions and acceptance criteria; identify unresolved work, risks and exceptions. Capture actual acceptance or rejection and authorized evidence. Close only with required acceptance/disposition or explicit authorized closure exception labeled as such. No fabricated signatures; mass-market/customer-specific acceptance method must be defined by Project and limitations recorded. Preserve issued documents and final records. Source: PM.04 and §6.4.3.

### PM-P09 — Repository and publishing
Every authorized record edit follows Core IDs/revisions, inspect source state and avoid concurrent lost update. Preserve baseline, decision evidence and project ownership. Determine affected current output set (plan, roadmap, status, registers). Generate configured HTML/XLSX/DOCX from same source snapshot using ARC-006 contract; validate and record stale/failure if any required output unavailable. Never independently rewrite exports. Issued deliverables immutable. Repository protection/backup must be verified by actual evidence; do not auto-push. This is proposed operational design, publishing helper not yet implemented.

## 5. Lifecycle and baseline proposal

| Entity | Proposed states | Transition constraints |
|---|---|---|
| Plan | draft → in-review → approved → superseded | Approved revision immutable as baseline; change creates new candidate |
| Task | todo → in-progress ↔ blocked → done; cancelled | Evidence to done; reopen with reason; cancel with approval if committed |
| Risk | open → monitoring → mitigated/accepted/closed | Acceptance authority; retain rationale |
| Issue/action | open → in-progress → resolved → closed | Verify resolution; reopen if needed |
| Change | proposed → assessed → approved/rejected/deferred → applied → verified | Only approved scope applied; record outcome; rejected/deferred not applied |
| Closure | open → acceptance-pending → closed | Real acceptance/disposition evidence; reopen only approved scope |

These are Framework states, not ISO exact states. Work product states, approval, revision and publication health are separate dimensions. Project can map alternate states to semantic transitions; do not hide missing approval. Current execution can proceed within authorized scope while baseline remains stable.

## 6. Iterative workflow

```mermaid
flowchart TD
  A[Human intent or event] --> B[Inspect PM records and authority]
  B --> C[Analyze and propose record changes]
  C --> D{Material commitment or restricted action?}
  D -->|Yes| E[Authorized Human decision]
  E -->|Approved| F[Edit canonical PM records]
  E -->|Rejected or pending| G[Record decision or gap; no change]
  D -->|No and delegated| F
  D -->|No authority| G
  F --> H[Validate records and derive current outputs]
  H --> I{Required outputs verified?}
  I -->|Yes| J[Report completion and evidence]
  I -->|No| K[Report saved source and pending/stale outputs]
  J --> A
```

## 7. Artifact/output candidates and validation

| Source group | Generated view / report candidates |
|---|---|
| Plan + objectives/milestones/tasks | Plan MD/source, roadmap HTML, task workbook XLSX, formal plan DOCX |
| Task/progress records | Status dashboard HTML, status XLSX, progress report DOCX |
| Risks/issues/corrections/decisions | Aggregate registers HTML/XLSX and formal summary DOCX |
| Change/approval/delivery/acceptance records | Change/closure reports HTML/XLSX/DOCX as configured |

Exact artifact fields, ID prefixes, content/format mapping and templates follow Artifact Specification. All selected formal deliverables require consistent semantic content; aggregate views derive from records rather than duplicate data. No output may claim approval without evidence. Check IDs, revisions, plan vs actual, status transitions, affected scope and output consistency. Source-derived values and displayed metrics must be reproducible.

## 8. Pilot acceptance scenarios (unexecuted)

| ID | Scenario | Expected |
|---|---|---|
| PM-V01 | New solo Project, no RE | Draft/approve actual plan using authorized input; no other Module dependency |
| PM-V02 | Existing team Project | Map existing records, preserve original work and role authority |
| PM-V03 | Add routine task and update roadmap | Single canonical edit, affected views refreshed or explicitly stale |
| PM-V04 | Change approved milestone date | Impact/approval before applying; old baseline preserved |
| PM-V05 | Blocked task/risk/issue | Actual evidence and action, no invented completion |
| PM-V06 | Unavailable REQ reference | PM still works, no foreign invocation |
| PM-V07 | Delivery without customer acceptance | Remain pending/explicit gap, no fabricated signature |
| PM-V08 | Renderer failure or edited source during publication | No false completion, retain prior issued version, stale status |
| PM-V09 | New AI session | Resume from installed rules and actual records |
| PM-V10 | Customized workflow/template | Data and approval semantics preserved |

## 9. Review and open items

Draft process groups, lifecycle and authority defaults are proposals, not approved policies. No real PM release, task execution or rendering tests. Need artifact catalog and field-level ISO work product mapping; project policy schema/role mapping; source/output contract and template definition; PM AI entry point and executable validation. ISO references are selectively reviewed; detailed task mapping (including unreviewed subtask conditions), work product states and full conformance remain open. No licensed task tables reproduced.

Revision: 0.1.0 initial draft.
