# WP.09 Progress Status Record — Controlled Detailed Design

**Status:** Proposed — pending User approval
**Date:** 2026-12-29
**Governing logical design baseline:** `architecture/work-product-template-design-specification.md` revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`
**Formora reference baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Draft specifications)

## 1. Purpose and approval boundary

This document proposes the logical detailed design for AISDF Work Product WP.09, Progress Status Record. It translates the approved WP.09 direction into a structured record for monitoring and evaluating actual Project performance against the approved Project Plan while preserving ISO/IEC 29110-5-1-2:2025 content and task relationships.

If approved, this proposal authorizes the WP.09 logical detailed design only. It does not approve a Project-specific progress report, generated `.fdocument` or `.fspreadsheet`, production template/prototype, project-management tool integration, or ISO conformity/certification.

## 2. ISO source requirements and task context

### 2.1 Table 21 — Progress status record

ISO/IEC 29110-5-1-2:2025 Table 21 (printed p.42; PDF p.50) identifies WP.09 as a Project Management work product. It records the status of the Project against the Project Plan. Its characteristics may include:

- Status of actual tasks against planned tasks.
- Status of actual results against established objectives/goals.
- Status of actual resource allocation against planned resources.
- Status of actual cost against budget estimates.
- Status of actual time against planned schedule.
- Status of actual risk and mitigation against previously identified risks.
- Record of deviations from planned tasks and the reason why.
- Signature of the Project Manager.

The applicable state is exactly `published`.

### 2.2 PM.02 monitoring and recording

**PM.02.01 — Monitor the project plan execution.** (printed p.18; PDF p.26)
- Roles: PJM, TL and WT.
- Input: Project Plan `[approved]`.
- Output: Progress Status Record `[published]`.
- Actual data are recorded in the Progress Status Record.
- Monitoring data include tasks, results, resources and effort, cost, elapsed time and defects.

**PM.02.04 / PM.02.05 — Work Team and Customer review meetings.** (printed pp.19–20; PDF pp.27–28)
- Progress Status Record `[published]` is an input to review meetings.
- Meetings identify problems, review risk status and record agreements; a detected problem may initiate WP.04 Correction Register.
- Customer-impacting changes are handled through the applicable Change Request and Project Plan update path; meeting records document agreements.

### 2.3 PM.03 assessment and control

The PM.03 activity evaluates Project performance against documented commitments (printed p.20; PDF p.28).

**PM.03.01 — Evaluate project progress with respect to the Project Plan.** (printed p.20; PDF p.28)
- Roles: PJM, TL and WT.
- Inputs: Project Plan `[approved]` and Progress Status Record `[published]`.
- Compares actual tasks against planned tasks; actual results against objectives; actual resource allocation against planned resources; actual cost against budget estimates; actual time against schedule; and actual risk against previously identified risks.
- Output: Progress Status Record `[evaluated]`.

**PM.03.02 — Establish actions to correct deviations, problems and identified risks.**
- Input: Progress Status Record `[evaluated]`.
- Output: Correction Register `[initiated]`, as needed.
- Actions are documented and tracked to closure; closure tracking is conditional.

**PM.03.03 / PM.03.04 — Identify and obtain approval for changes.**
- Progress Status Record `[evaluated]` may lead to a Change Request `[initiated]` for major deviations, potential risks or problems; customer approval is obtained for applicable changes to requirements or the Project Plan.
- Related Meeting Record, Correction Register and Agreement outputs remain separate Work Products with their own purposes and states.

Preserve Table 21's applicable WP.09 state `published` separately from task-table labels `[published]` and `[evaluated]`. Evaluation is an activity/result in PM.03; do not silently redefine the Clause 9 state or imply that every published report has been evaluated.

## 3. Intended users, scope and reporting period

### 3.1 Primary users

The primary users are the Project Manager (PJM), Technical Lead (TL) and Work Team (WT), with the Customer receiving or reviewing the information as appropriate to the Project's governance and reporting arrangements. The record should be understandable to its intended recipients and clearly distinguish reported facts, forecasts, assessments and decisions.

### 3.2 Reporting scope

Each record or reporting cycle identifies:
- Project and approved Project Plan identity/revision.
- Reporting period, status date/cut-off and publication date.
- Prepared-by and contributing roles/sources.
- Project phase/milestone or workstream scope covered.
- Intended recipients and distribution/classification where defined by Project governance.
- Previous Progress Status Record reference and changes since the prior reporting period.

A report must not combine data from incompatible Project Plan baselines or reporting periods without explicitly identifying the differences and their effects.

## 4. Proposed logical structure

### 4.1 Document control and executive status

- Work Product ID/title: WP.09 Progress Status Record.
- Project identifier, report identifier, revision and reporting period.
- Approved Project Plan baseline/revision used for comparison.
- Publication date, status date and reporting owner.
- Concise overall status and material changes since the previous report.
- Summary of key achievements, significant issues, risks, decisions required and forecast concerns.

Any overall status scale or traffic-light thresholds are Project-defined. Do not invent universal thresholds or imply an ISO-mandated color/status model.

### 4.2 Actual tasks against planned tasks

For relevant tasks/milestones:
- Task ID/name and responsible role/owner.
- Planned start/end dates, duration or milestone from the approved Project Plan.
- Actual start/end dates and completion evidence, where available.
- Current task status and percentage/progress measure only where its calculation is defined.
- Planned versus actual effort/resources where relevant.
- Variance, cause/reason and impact on dependencies or milestones.
- Forecast completion and recovery/corrective action references where applicable.

Retain stable task identifiers and traceability to the Project Plan. Do not replace planned baselines with current forecasts; preserve both for comparison.

### 4.3 Actual results against objectives/goals

For each relevant established objective, goal or planned result:
- Objective/goal ID and approved source.
- Planned target/result and due milestone.
- Actual result achieved as of the status date.
- Evidence/reference supporting the actual result.
- Gap/variance, explanation, impact and forecast.
- Related deliverable or Work Product references.

Distinguish completed outputs from outcomes that are not yet measurable or accepted. Do not mark a Work Product accepted merely because a progress report describes it as complete.

### 4.4 Actual resource allocation against planned resources

Record, as applicable:
- Resource category/personnel/role or other planned resource identifier.
- Planned allocation/capacity and period.
- Actual allocation and effort consumed for the same period.
- Variance, availability constraints, utilization assumptions and forecast needs.
- Resource conflicts, dependencies and proposed responses.

Avoid exposing personal or confidential personnel data beyond the Project's authorized reporting need. Summaries by role/team may be used where individual detail is unnecessary.

### 4.5 Actual cost against budget estimates

Record, as applicable:
- Approved budget/cost baseline and relevant cost category.
- Planned cost for the reporting period and cumulative planned cost.
- Actual cost for the period and cumulative actual cost as of the status date.
- Committed/forecast cost separately from incurred actual cost.
- Variance, reason, assumptions, forecast at completion and source evidence.
- Currency, tax/accounting basis and reporting cut-off where needed for meaningful comparison.

Do not invent budget values, accounting rules, cost-estimation precision or approval authority. Reference the approved Project Plan and applicable financial records.

### 4.6 Actual time against planned schedule

- Approved schedule baseline and milestone identifiers.
- Planned versus actual elapsed time for relevant tasks/periods.
- Schedule variance and critical dependencies affected.
- Forecast dates and assumptions, clearly distinguished from actual dates.
- Reasons for slippage or acceleration and impact on subsequent work/delivery.

This section should remain consistent with the task comparison in Section 4.2 while providing schedule-level aggregation where useful.

### 4.7 Actual risks and mitigation against previously identified risks

For each relevant risk:
- Risk ID and reference to the Project risk record/register.
- Previously identified risk description, assessment and planned mitigation.
- Current/actual status and observed indicators/events.
- Mitigation actions planned versus performed and evidence/results.
- Residual risk, changes in likelihood/impact assessment and rationale, using the Project's defined method.
- New or emerging risks clearly marked as new, with source and owner.
- Escalation, decision or Change Request/Correction Register references as applicable.

Do not silently overwrite the previous risk assessment. Preserve prior assessment and the current assessment with their dates and basis. WP.09 reports status; authoritative risk treatment details may remain in the Project's designated risk record.

### 4.8 Deviations from planned tasks and reasons

Maintain an explicit deviation log containing:
- Deviation ID and affected task, objective, resource, cost, schedule or risk reference.
- Approved plan baseline/commitment affected.
- Planned condition versus actual condition.
- Date detected and reporting period.
- Reason/cause, evidence and impact assessment.
- Whether the deviation is resolved, ongoing or requires action, using Project-defined indicators.
- Related WP.04 Correction Register, WP.03 Change Request, WP.07 Meeting Record and decision references where applicable.

Do not treat the deviation log as a replacement for WP.04 corrective-action tracking or WP.03 change control. A deviation does not itself authorize a Project Plan baseline change.

### 4.9 Defects and other monitoring data

PM.02.01 explicitly includes defects among the actual project data to monitor. Include a concise status summary or controlled reference to the authoritative defect/correction records:
- Defect/problem identifier and source record.
- New/open/closed counts or status breakdown for the reporting period, if meaningful and consistently defined.
- Severity/priority only according to the Project's established classification.
- Impact on tasks, objectives, quality, schedule or delivery.
- References to WP.04 Correction Register, test reports or other authoritative records.

Avoid duplicating the full defect register where a traceable summary and stable reference suffice.

### 4.10 Decisions, actions and forecast

- Decisions required from PJM, Customer or other authorized stakeholders, with due dates and references.
- Forecast of milestone, resource, cost and schedule outcomes, with assumptions.
- Recommended responses clearly distinguished from approved decisions.
- Actions assigned to owners with target dates and links to WP.04/WP.03/WP.07 as applicable.

A recommendation or forecast is not approval to change the Agreement, requirements, Project Plan or baseline.

### 4.11 Project Manager signature and publication evidence

Preserve the Table 21 requirement for the Project Manager's signature. The record should identify:
- Project Manager as the responsible signer.
- Signature/approval evidence and date, using the Project's authorized signing mechanism.
- Exact report revision signed/published.
- Publication date and controlled repository location/reference.
- Intended recipients or distribution evidence where required by Project governance.

Formora author metadata alone is not proof of identity, authority or signature. If the selected document system cannot provide valid signature evidence, use an authorized external signing/evidence process and reference its result. Do not claim that a report is signed without evidence.

## 5. Lifecycle and workflow boundaries

- WP.09 Table 21 applicable state remains exactly `published`.
- PM.02.01 produces Progress Status Record `[published]` based on actual data.
- PM.03.01 evaluates the published record and produces Progress Status Record `[evaluated]` as a task-table output.
- Do not invent an additional ISO WP.09 state `evaluated`; preserve the task context as evaluation evidence/metadata linked to the published record or its controlled evaluation revision, without conflating it with the Table 21 state.
- Publication and Project Manager signature must be represented as distinct evidence where the Project's signing mechanism requires it; do not infer that file storage equals publication or signature.
- Updates should preserve reporting-period history, the Project Plan baseline used, and superseded report revisions.

## 6. Cross-Work Product boundaries

| Related Work Product | Relationship and boundary |
|---|---|
| WP.02 Agreement | Establishes contractual scope/objectives and commitments; WP.09 reports progress against the approved Project Plan and related commitments. |
| WP.03 Change Request | Records proposed changes; a WP.09 deviation or forecast does not itself approve or implement a change. |
| WP.04 Correction Register | Tracks corrective actions for deviations/problems/risks; WP.09 summarizes and references actions but does not replace their tracking. |
| WP.07 Meeting Record | Records meeting proceedings and agreements; WP.09 may reference review outcomes but is not meeting minutes. |
| WP.09 Progress Status Record | Periodic status against the approved Project Plan, including actual tasks/results/resources/cost/time/risks/deviations, defects monitoring and PJM signature. |
| WP.10 Project Plan | Provides the approved plan, targets, schedule and resource/budget commitments against which status is compared. |
| WP.11 Project Repository / WP.12 Project Repository Backup | Store and protect controlled reports and history; repository backup status is not the same as Project progress status. |
| WP.19 Software Test Specification / WP.20 Software Test Report | Provide test plans and results; WP.09 may summarize relevant defect/test impacts with references, not duplicate test evidence. |
| WP.21 Traceability Record | Provides trace links; WP.09 may reference requirement/deliverable status but does not replace traceability. |

## 7. Formora representation and constraints

### 7.1 Candidate representation

- **Primary candidate: `.fspreadsheet`** for repeated reporting periods and structured comparisons across tasks, objectives, resources, costs, schedule, risks, deviations and defects.
- A concise `.fdocument` executive narrative may be considered as a companion only where the reporting audience needs material analysis that cannot be communicated clearly in the structured record. A companion document is not mandatory by default.
- The spreadsheet should preserve stable IDs, baseline references, reporting period, units/currency, planned/actual/forecast distinctions, source/evidence references and revision history.
- File type remains a changeable Design Decision under `decisions/work-product-file-type-policy.md`, subject to representative validation.

### 7.2 Adopted Formora constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 remain Draft at pinned revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Use only defined Spreadsheet structures and supported cell/value/formula semantics. Do not assume unverified formula, pivot, chart, validation, cross-sheet calculation, workflow, access-control, audit or signature behavior.
- If a needed calculation or control is unsupported or not validated, retain explicit values and source references or use a separately validated calculation process; do not silently substitute unverified formulas.
- Formora author metadata is descriptive, not proof of PJM identity, authority or signature.
- Collaboration Suggest/Accept/Reject states are not ISO WP.09 states and do not establish evaluation, signature, publication or approval.
- Preserve unsupported content and references; no lossy conversion or silent data removal.

## 8. Readiness gates and open design decisions

1. Define reporting cadence, cut-off, recipients and report ownership for each Project instance.
2. Identify the exact approved Project Plan baseline and stable task/objective/resource/risk identifiers used for comparison.
3. Define Project-specific status scales, variance thresholds, cost basis, currency, effort/time units and forecast methods; do not imply these are prescribed by ISO.
4. Establish authoritative sources and evidence for actual tasks, results, resources/effort, cost, elapsed time, defects, risks and mitigation.
5. Define how PM.03.01 evaluation is recorded while preserving Table 21 state `published` separately from task-table output `[evaluated]`.
6. Define the Project Manager signature mechanism and evidence; verify the selected Formora Application or external signing process rather than assuming capability.
7. Validate representative reporting periods, calculations, baseline comparisons, traceability and preservation through Formora round-trip tests before production use.
8. Confirm that deviations, corrections and proposed changes route to WP.04 and WP.03 respectively, and that customer decisions/agreements are recorded in their appropriate Work Products.
9. Do not claim a task, result, cost, risk mitigation, signature or publication status without traceable source evidence.

## 9. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.09 only. It will not approve a Project-specific progress report, status scale, calculation method, generated `.fspreadsheet`/`.fdocument`, production template/prototype, Formora Application behavior, signature mechanism, or ISO conformity/certification.

No production template or prototype is created by this proposal.
