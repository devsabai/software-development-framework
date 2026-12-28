# WP.04 Correction Register — Controlled Detailed Template Design

**Status:** Proposed — pending User approval
**Prepared:** 2026-12-28
**ISO baseline:** ISO/IEC 29110-5-1-2:2025 (EN), Table 16 (printed p.40; PDF p.48), and PM.03 task list (printed pp.20–21; PDF pp.28–29).
**Formora baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Core, Document, Spreadsheet and Collaboration Extension 1.0.0 Draft).

## 1. Purpose and authority

This document proposes the logical detailed design for WP.04 Correction Register. It is a controlled design proposal, not a production template or an assertion of ISO conformity. The User retains approval authority. The existing approved Logical Template Design Baseline and the approved WP.04 direction remain governing constraints.

WP.04 records corrective activities established to correct a deviation or problem concerning accomplishment of a plan. It is a Project Management control record. It is not a general product-defect log, and it does not replace WP.03 Change Request when the issue requires a change to requirements, scope, or the Project Plan.

## 2. ISO source baseline

### 2.1 Table 16 — Correction Register

Table 16 identifies WP.04 as **Correction register**, sourced from **Project management**. Its description is: “Identifies activities established to correct a deviation or problem concerning the accomplishment of a plan.” It may have these characteristics:

- Identifies the initial problem.
- Defines a solution.
- Identifies corrective actions taken.
- Identifies the person responsible for completion of defined actions.
- Identifies the open date and target closure date.
- Contains a state indicator.
- Indicates follow up actions.

The applicable WP.04 states are exactly `initiated`, `approved`, and `completed`.

### 2.2 PM.03 Project assessment and control

PM.03 evaluates actual project performance against documented commitments and addresses significant deviations/problems, risks and corrective action.

PM.03.02 assigns PJM, TL and WT to establish actions to correct deviations, problems and identified risks concerning accomplishment of the Project Plan, as needed. Its input is Progress Status Record `[evaluated]`; its output is Correction Register `[initiated]`. The task directs the team to document actions in the Correction Register and track actions to closure. The task note identifies tracking to closure as conditional.

The task table does not separately specify a named approver or a detailed approval procedure for the WP.04 `approved` state. This design therefore does not invent one: the consuming Project must define the authorized approver and evidence method in its governance/context. The roles shown for PM.03.02 are preserved as the task roles, not converted into an unsupported approval rule.

### 2.3 Related process boundaries

- A deviation/problem/risk concerning accomplishment of the Project Plan may result in WP.04 and corrective action tracking under PM.03.02.
- A major deviation, risk or problem that requires a change to requirements or the Project Plan may also trigger WP.03 under PM.03.03; Customer approval for such changes is addressed by PM.03.04 where applicable.
- WP.04 documents and tracks corrective actions; WP.03 requests and controls a proposed modification. One issue may be cross-referenced by both records when both purposes apply; neither record is silently substituted for the other.
- WP.04 is distinct from defect correction/maintenance records unless the Project explicitly establishes a justified relationship. Table 16 is specifically about accomplishment of a plan.

## 3. Proposed logical structure

### 3.1 Register and record identity

- Register title and identifier.
- Project identifier and applicable Project Plan baseline/version.
- Correction item identifier (stable and unique within the Project).
- Record creation/open date and record owner/coordinator.
- Source Progress Status Record reference, including version or stable locator where available.

### 3.2 Initial problem / deviation

- Clear description of the initial problem, deviation or risk.
- Date detected and source/context.
- Affected Project Plan commitment, activity, milestone, deliverable or risk reference.
- Evidence and impact on accomplishment of the plan.
- Distinguish observed facts from analysis, assumptions and unresolved questions.

### 3.3 Defined solution

- Proposed solution or corrective approach addressing the identified cause/deviation.
- Rationale and expected result.
- Alternatives considered and constraints, where material.
- Dependencies, resources and risks associated with the solution.
- Whether the solution requires a WP.03 Change Request or another approval/change-control path; reference it rather than embedding an unapproved plan/requirements change.

### 3.4 Corrective actions and responsibility

For each action:
- Action identifier and specific action description.
- Responsible person (named person/role according to Project governance).
- Planned start or action date where used by the Project.
- Target completion/closure date.
- Actual action taken and completion evidence when performed.
- Action outcome, blocker or variance from the defined solution.

The record must distinguish planned corrective actions from actions actually taken. Do not mark an action as taken merely because it was proposed or assigned.

### 3.5 Dates, state and approval evidence

- Open date.
- Target closure date.
- Current WP.04 state: `initiated`, `approved`, or `completed`.
- State history with date, actor, rationale and supporting reference.
- Approval decision/evidence for transition to `approved`, including approver identity/role and evidence reference, according to consuming Project governance.
- Completion evidence and completion date supporting `completed`.

The three ISO states are preserved as the WP.04 state vocabulary. Internal action statuses (for example, not started/in progress/blocked/done) may be used only as clearly labelled AISDF/Project supporting fields; they are not additional ISO WP.04 states and must not replace the WP.04 state indicator.

### 3.6 Follow-up and closure

- Follow-up action, owner, due date and outcome.
- Review/check that corrective actions were performed and whether the intended correction addressed the problem.
- Remaining issues, residual risk, dependencies or further action.
- Closure rationale and evidence; actual closure date.
- Links to subsequent Progress Status Records, WP.03 Change Requests, Meeting Records, Project Plan versions and other affected Work Products.

The design does not assume that `completed` means a Project Plan change has been approved, or that the corrective action automatically changes the baseline. Those are separately governed decisions and records.

## 4. Cross-WP consistency and traceability

| Related item | Boundary / relationship |
|---|---|
| WP.03 Change Request | Change control for requested modifications; reference where corrective solution needs requirement/Project Plan change. |
| WP.09 Progress Status Record | Source/input evidence for PM.03.02 and subsequent progress/follow-up evidence. |
| WP.07 Meeting Record | May record discussion, agreements and follow-up; does not replace WP.04 action tracking. |
| WP.10 Project Plan | Identifies the commitment/deviation being corrected; baseline changes remain controlled. |
| WP.11 Project Repository | Stores controlled WP.04 record and its versions/references. |
| WP.01 Acceptance Record | Customer acceptance of delivered Work Products; not corrective-action closure. |

## 5. Formora mapping and limitations

### 5.1 Candidate representations

- **`.fspreadsheet` candidate:** suitable for a register with multiple correction items and structured filtering/sorting. A correction item can be represented as a stable Record with stable Field identifiers for the Table 16 characteristics. If multiple corrective actions per item are represented separately, use a related action table/sheet and explicit stable references only where the adopted Spreadsheet specification supports them. Do not rely on row/column coordinates as durable identity.
- **`.fdocument` candidate:** suitable for a detailed single correction record or a narrative record containing the problem, solution, actions, responsibility, state/approval evidence and follow-up. Use supported Sections, headings, paragraphs, lists, tables and references.
- The final file-type choice remains a Design Decision under `decisions/work-product-file-type-policy.md`; this proposal does not permanently mandate either format. A representative trial must establish which representation preserves the one-to-many relationship between a correction item and its corrective actions without losing evidence or traceability.

### 5.2 Constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 are Draft at the pinned revision above.
- Do not invent a Formora workflow, native approval/state machine, identity assurance, authorization, signature or audit capability. The Formora collaboration suggestion states are not WP.04 ISO states.
- Stable identifiers and references must follow the exact adopted specification. Do not treat spreadsheet coordinates or visual row positions as stable record identity.
- Preserve IDs, references, order and unknown content. If a safe, preservation-capable read/write path is unavailable, do not generate or rewrite a production artifact.
- The existence of a Formora schema or Collaboration Extension does not prove deployed Application UI or runtime behavior.

## 6. Open design decisions and readiness gates

1. Confirm with the consuming Project how `approved` authority and evidence are defined; ISO PM.03.02 task table does not name a separate approver/procedure.
2. Determine whether one WP.04 record contains multiple action entries in a Document, or a structured parent/action model in Spreadsheet; validate stable references and round-trip preservation.
3. Define the Project's criteria for when follow-up/closure tracking is required, retaining PM.03.02's conditional note.
4. Validate traceability to Progress Status Record, Project Plan baseline, WP.03 and evidence records.
5. Conduct representative Formora validation and preservation/round-trip trials before creating a production template.
6. Do not claim Formora Application approval, notification, workflow or audit functionality without independent evidence.

## 7. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.04 only. It will not approve a production `.fdocument`/`.fspreadsheet`, a generated template or prototype, Formora Application behavior, Project-specific authority assignments, a lossy migration, or ISO conformity/certification.

No production template or prototype is created by this proposal.
