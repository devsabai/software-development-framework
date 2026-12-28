# WP.03 Change Request — Controlled Detailed Template Design

**Status:** Proposed — pending User review and approval
**ISO baseline:** ISO/IEC 29110-5-1-2:2025 (EN), Table 15; PM.02 and PM.03 task tables; applicable SI tasks
**Formora working baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Core 1.0.0 Draft; Document 1.0.0 Draft)

## 1. Purpose and authority

WP.03 Change Request identifies a software or documentation problem or desired improvement and requests modifications. Its sources include Software Implementation, Customer and Project Management. A request may originate with the Customer or internally through the Project Manager, Technical Leader or Work Team. WP.03 records the request and its evaluation/decision; it is not itself the corrective-action register, implementation record, or evidence that the requested change has been implemented.

The applicable ISO states are exactly `initiated`, `evaluated`, `accepted` and `rejected`. Do not substitute `approved`, `implemented`, `closed`, or Formora Collaboration states for these WP.03 states. Any additional Project workflow labels must be separately identified as local workflow metadata and must not replace the ISO state.

## 2. ISO source baseline

### 2.1 Table 15 — Change Request (printed p.40; PDF p.48)

Table 15 describes WP.03 as identifying a software or documentation problem or desired improvement and requesting modifications. It may include:

- Purpose of change.
- Request states (examples given: initiated, evaluated, accepted and rejected).
- Requester contact information (e.g. Customer, Project Manager).
- Impacted software product or component.
- Defined impact to operations of existing software.
- Defined impact to associated documentation.
- Criticality of the request and date needed.

The applicable states are `initiated`, `evaluated`, `accepted` and `rejected`. Preserve every characteristic; assess project-specific applicability of the “may have” list without silently removing the ISO content.

### 2.2 Project Management task evidence

- PM.02.02 (Table 2; printed p.19 / PDF p.27): PJM/TL analyse and evaluate Change Requests for cost, schedule and technical impact. A request may be initiated by Customer or internally by PJM, TL or WT. A request affecting the Agreement should be negotiated by Customer and PJM.
- PM.02.03 (Table 2; printed p.19 / PDF p.27): PJM/CUS obtain approval of the evaluated Change Request; the output is Change Request `[approved or rejected]`. The task notes that if approved by Customer or PJM, the Project Plan is updated if necessary. The Project's authority rules must identify which party decides which class of change; do not infer universal authority from a single role column.
- PM.02.05 (Table 2 continued; printed p.20 / PDF p.28): Customer review meetings may initiate Change Requests, record agreements between Customer and PJM and track them to closure; a request affecting the Customer should be negotiated to reach acceptance of Customer and PJM.
- PM.03.03 (Table 3; printed p.21 / PDF p.29): PJM/TL/WT identify changes to requirements or Project Plan, document actions in a Change Request and track actions to closure; the task is conditional and addresses major deviations, potential risks or problems concerning plan accomplishment.
- PM.03.04 (Table 3; printed p.21 / PDF p.29): CUS/PJM obtain Customer approval for changes to requirements or Project Plan. The task is conditional when there is no such change.
- PM.03 activity description (printed p.20 / PDF p.28) includes documented Change Requests, appropriate corrective action and tracking changes to closure.

**Source cross-reference note:** PM.02.02 note 3 refers to PM.02.04 for negotiation of Agreement-affecting requests, while Table 2 labels PM.02.04 as Work Team review and PM.02.05 as Customer review/agreements. This is preserved as printed; the design does not silently correct the source reference. Project tailoring should explicitly reconcile the operational interpretation.

### 2.3 Software Implementation task evidence

- SI.02.04 (Table 6; printed p.26 / PDF p.34): verification of the Software Requirements Specification can conditionally initiate a Change Request when significant changes (e.g. affecting delivery schedule or project cost) are needed.
- SI.02.05 (Table 6; printed p.26 / PDF p.34): Customer validation of the Software Requirements Specification; significant changes arising from the validation may conditionally initiate a Change Request.
- SI.02.07 (Table 6 continued; printed p.27 / PDF p.35): verification/approval of Software User Documentation, when applicable, may conditionally initiate a Change Request if significant changes are needed.
- SI.03.05 (Table 7 continued; printed p.29 / PDF p.37): verification/approval of Software Design may conditionally initiate a Change Request if significant changes are needed.

These examples show WP.03 can be initiated by findings during implementation activities, not only by Customer requests or Project Plan monitoring. The originating activity and source Work Product should therefore be recorded where applicable.

## 3. Proposed logical structure

The proposed representation is one `.fdocument` per Change Request. This is a logical design choice for independently identifying, evaluating, deciding and tracing each request; it is not a requirement that every Project must use one file per request. A Project may choose a controlled register/index that references individual records, provided every WP.03 record and its history remain identifiable and retrievable.

### 3.1 Request identity and control

- Unique Change Request ID and title/short description.
- Project identifier and related product/release or development cycle.
- Date/time initiated and current ISO WP.03 state.
- Revision/history identifier and references to superseding or related requests, where applicable.
- Originating process/activity and source Work Product (e.g. validation, verification, review, Customer request, Project assessment).

### 3.2 Requester and origin

- Requester name/organization, role and contact information.
- Request source category: Customer, PJM, TL, WT, or other Project-defined source.
- Date received/submitted and channel/reference.
- If raised by AI or another tool, identify it as a submitting agent/tool and retain the accountable human requester/authority where the Project requires one. AI authorship does not confer approval authority.

### 3.3 Problem or desired improvement and purpose

- Describe the problem, defect/limitation or desired improvement.
- State why the change is requested and intended outcome.
- Identify observed context, reproduction/reference evidence or supporting material where applicable.
- Distinguish facts observed from hypotheses and proposed solutions.

### 3.4 Affected product, components and documentation

- Identify impacted software product(s), version/release and component(s), using stable project identifiers.
- Identify impacted associated documentation and its revision (including requirements, design, test, user or maintenance documentation as applicable).
- Identify related Work Products, configuration items, interfaces or dependencies where relevant.
- Explicitly record “none identified” or “not assessed” rather than leaving impact ambiguous.

### 3.5 Operational impact

Define the impact to operations of existing software, including applicability of:

- Current users/business operations and service continuity.
- Deployment, installation, configuration, migration, rollback or coexistence.
- Data, integrations, interfaces and external dependencies.
- Performance, availability, reliability, security, privacy, safety or accessibility where applicable.
- Support, maintenance, monitoring, training and operational documentation.

Record impact, rationale and evidence; distinguish no impact from not assessed. These are AISDF elaboration prompts to make the Table 15 operational-impact characteristic assessable, not a claim that every category is mandatory for every request.

### 3.6 Criticality and needed date

- Criticality/urgency and its Project-defined scale or rationale.
- Date needed / target need-by date, with time zone if material.
- Business or delivery reason for the requested date.
- Consequence if the date is not met.

Do not equate criticality automatically with implementation priority or acceptance; Project policy defines prioritization.

### 3.7 Impact analysis and evaluation

Record evaluation by authorized PJM/TL and supporting roles as applicable:

- Technical feasibility and affected architecture/design/construction/test areas.
- Cost/effort and resource impact.
- Schedule, milestone and delivery impact.
- Requirements, Agreement, Project Plan, scope and deliverable impact.
- Product/component, operations and documentation impact.
- Risk, security, privacy, safety, accessibility, quality and compliance impact where applicable.
- Dependencies, alternatives, assumptions, constraints and evidence.
- Traceability impact: affected requirements, design elements, test cases/results and Work Products.
- Evaluation conclusion, evaluator(s), role, date and rationale.

PM.02.02 explicitly calls for cost, schedule and technical impact analysis. Other analysis categories extend the evidence needed to assess Table 15's product, operations and documentation impact; apply them according to project context.

### 3.8 Negotiation and decision

- Negotiation record when the Agreement or Customer is affected: participants, alternatives, points agreed/disagreed, outcome and date.
- Decision: `accepted` or `rejected` following evaluation and applicable authorization.
- Decision rationale and conditions/constraints.
- Decision authority, role, decision date and authoritative evidence/reference.
- Customer approval evidence when changes affect requirements or Project Plan, and Customer/PJM agreement where required for Agreement/customer impact.
- Rejection rationale and any follow-up or resubmission conditions.

`accepted` means the request has been accepted through the applicable decision process; it does not mean implementation, verification, validation, release or delivery is complete. `rejected` records the decision and rationale. A pending request remains `initiated` or `evaluated` as applicable; do not invent a fifth ISO state such as `pending-approval`.

### 3.9 State and history

Maintain a chronological history of state transitions:

- `initiated`: request recorded with its origin and initial description.
- `evaluated`: impact analysis completed and evaluation recorded.
- `accepted`: authorized decision to accept the requested change.
- `rejected`: authorized decision to reject the request.

For each transition record from/to state, date/time, actor, role/authority, rationale and evidence reference. Do not overwrite prior decisions; corrections to the record preserve history. If the Project needs post-acceptance implementation tracking, reference the relevant implementation, test, validation, release and delivery records rather than changing WP.03 into an implementation tracker.

### 3.10 Related Work Products and traceability

- WP.02 Agreement and its baseline when affected.
- WP.04 Correction Register when the issue also requires corrective actions to address a deviation/problem in plan accomplishment.
- WP.10 Project Plan when tasks, resources, schedule, cost or delivery commitments change.
- WP.13 Requirements Specification and WP.21 Traceability Record when requirements/traceability change.
- WP.16 Software Design, WP.17 Software Product, WP.19 Software Test Specification, WP.20 Software Test Report, WP.22 Validation Record and WP.23 Verification Record as applicable.
- Meeting Record / decision records and repository baseline references.

## 4. WP.03 / WP.04 boundary

| Concern | WP.03 Change Request | WP.04 Correction Register |
|---|---|---|
| Primary purpose | Request modification to software/documentation for a problem or desired improvement. | Identify activities established to correct a deviation/problem concerning accomplishment of a plan. |
| Core question | What change is requested, what is its impact, and is it accepted or rejected? | What corrective actions are required, who owns them, and are they completed? |
| Typical origin | Customer, Software Implementation activity, or Project Management. | Project Management monitoring/review identifying deviations/problems. |
| Lifecycle | initiated → evaluated → accepted or rejected. | initiated → approved → completed. |
| Completion meaning | Decision on request; not proof of implementation. | Corrective actions tracked to completion; not a substitute for a Change Request when a software/documentation modification is requested. |

A single underlying event may require both records: WP.04 tracks correction of the plan deviation/problem; WP.03 records a requested modification to software/documentation. Link the records; do not merge their states or content.

## 5. Formora Document 1.0.0 mapping and limitations

Pinned source reviewed read-only at revision `0faf93b2399b5705e21fbabd488e5371fdce557f`; Document 1.0.0 is Draft.

| Proposed content | Supported Document construct | Mapping notes / limits |
|---|---|---|
| Request sections | `doc:section` and `doc:heading` | Use headings to organize identity, request, impact, evaluation, decision and history. |
| Narrative request and rationale | `doc:paragraph` and inline content | Suitable for problem/purpose, impact rationale, analysis and decision rationale. |
| Affected item lists | `doc:list` / `doc:list-item` | Give referenced entries stable IDs where supported; avoid table row/cell identity. |
| Impact/evaluation summaries | `doc:table` or lists | Tables are presentation structures; rows/cells are not addressable in Document 1.0. Use lists/headings with IDs when individual impact items need traceability. |
| Related Work Products | Supported references/cross-references to addressable elements | External URI/path semantics and repository links must follow Project conventions; do not invent them. |
| Decision/state history | Paragraphs/lists and references to authoritative evidence | Formora Document does not define WP.03 state semantics, authorization, identity, signatures, audit or decision workflow. These remain AISDF/Project content and governance. |
| Attachments/evidence | Supported references only where defined by the pinned spec | Do not assume arbitrary embedded files or binary attachments are supported; use controlled external evidence references under Project rules. |

Document root requirements, Core metadata, ordering and preservation rules remain applicable. Use only defined Document structures and declared extensions; preserve IDs and unknown extension content. The Collaboration Extension's Suggest/Accept/Reject semantics are separate from WP.03 initiated/evaluated/accepted/rejected. Its author descriptor is not identity or authority proof. A human decision must be evidenced through the consuming Project's authorized process; a typed name, AI-generated text, Formora suggestion state or Git commit alone is insufficient.

## 6. Open design decisions / readiness gates

1. **Decision authority matrix:** define who may accept/reject each request category and when Customer approval is mandatory (especially changes to requirements, Project Plan, Agreement or Customer commitments). Align with PM.02.03, PM.03.04 and contractual governance.
2. **Criticality scale and prioritization:** define severity/criticality values and how they relate (or do not relate) to implementation priority and target dates.
3. **State transition policy:** define whether an evaluated request may be re-evaluated, how accepted/rejected decisions may be superseded/reopened, and how to preserve the four ISO states without adding substitute states.
4. **Record granularity and register:** decide one `.fdocument` per request versus a register/index plus individual records; ensure IDs, history, search and traceability.
5. **Evidence references:** define secure repository references for source evidence, approvals, supporting files and related Work Products; do not assume unsupported attachment behavior.
6. **Change implementation linkage:** define how accepted requests link to WP.10 plan updates, WP.13 requirement revisions, WP.21 traceability, implementation/test/validation and release records.
7. **Project-specific impact applicability:** define how operational, security, privacy, safety, accessibility, regulatory and service impacts are assessed for each Project.
8. **Formora preservation trial:** validate the proposed structure using a preservation-capable Reader/Writer and representative edits before production authoring.

## 7. Approval boundary

This document is a Proposed logical detailed design for WP.03 and is submitted for User review. It does not approve a production `.fdocument`, prototype, a particular change request, Project decision authority, Formora Application capability, or ISO conformity/certification.
