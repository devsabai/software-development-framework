# WP.10 Project Plan — Controlled Detailed Design

**Status:** Proposed — pending User approval
**Date:** 2026-12-29
**Governing logical design baseline:** `architecture/work-product-template-design-specification.md` revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`
**Formora reference baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Draft specifications)

## 1. Purpose and approval boundary

This document proposes the logical detailed design for AISDF Work Product WP.10, Project Plan. It translates the approved WP.10 direction into a controlled, integrated plan that explains how Project processes and activities will be executed to achieve successful completion and deliver work products of the required quality according to schedule.

If approved, this proposal authorizes the logical detailed design direction for WP.10 only. It does not approve a Project-specific Project Plan, schedule, estimate, budget, risk response, team assignment, customer commitment, generated `.fdocument`/`.fspreadsheet`, production template/prototype, or ISO conformity/certification.

## 2. ISO source requirements and task context

### 2.1 Table 22 — Project Plan

ISO/IEC 29110-5-1-2:2025 Table 22 (printed p.43; PDF p.51) identifies WP.10 as a Project Management work product. It presents how Project processes and activities are executed to assure successful Project completion and the quality of work products delivered according to schedule.

Table 22 identifies the following elements and characteristics:

1. **Product description**
   - Purpose.
   - General Customer requirements.
2. **Scope description** of what is included and what is not included.
3. **Objectives** of the Project.
4. **Development cycle selected**, e.g. waterfall, iterative, incremental, evolutionary or agile.
5. **Deliverables** — list of Work Products to be delivered to the Customer.
6. **Tasks**, including verification, validation and reviews with Customer and Work Team to assure Work Product quality; tasks may be represented as a Work Breakdown Structure (WBS).
7. **Estimated duration** of tasks.
8. **Resources** — human, materials, standards, equipment and tools — including required training and the schedule when resources are needed.
9. **Composition of Work Team.**
10. **Project task schedule**, including expected start and completion dates for each task and task relationships/dependencies.
11. **Estimated effort and cost.**
12. **Identification of Project risks.**
13. **Version control strategy**, including:
    - Work Product repository tools or mechanism identified.
    - Repository location and access mechanisms specified.
    - Version identification and control defined.
    - Selected Project baselines described, e.g. requirements/Agreement, design and product baselines.
    - Backup and recovery mechanisms defined.
    - Storage, handling and delivery mechanisms specified, including archival and retrieval.
14. **Delivery Instructions**, including:
    - Elements required for product release identified (hardware, software, documentation, etc.).
    - Delivery requirements.
    - Sequential ordering of tasks to be performed.
    - Applicable releases identified.
    - Applicable media identified (e.g. paper, electronic).
    - All delivered Software Components and Work Products identified with version information.
    - Necessary backup and recovery procedures identified.

Table 22 requires the Project Plan to be **signed by the Customer and Project Manager**. Its applicable states are exactly `validated`, `accepted`, `updated` and `reviewed`.

### 2.2 PM.01 — Project planning task flow

The PM.01 task list is in Table 1 (printed pp.15–18; PDF pp.23–26):

- **PM.01.01:** PJM/TL review the approved Agreement and select/record the development cycle; Agreement is an entry condition and is already approved/baselined before Project start.
- **PM.01.02:** PJM/CUS define Delivery Instructions; identify the Work Products to be delivered as specified in the Agreement.
- **PM.01.03:** PJM/TL identify tasks to produce deliverables; include PM/SI tasks and verification, validation and Customer/Work Team reviews; align tasks with the selected development cycle.
- **PM.01.04:** PJM/TL establish estimated task durations.
- **PM.01.05:** PJM/TL identify and document resources; resources include human, material, equipment, tools and standards; add when resources are needed.
- **PM.01.06:** PJM/TL establish Work Team composition and assign roles/responsibilities according to available resources.
- **PM.01.07:** PJM/TL create the task schedule with estimated start/completion dates, assigned resources, sequence and dependencies.
- **PM.01.08:** PJM calculate and document estimated effort and cost based on schedule and resources.
- **PM.01.09:** PJM/TL identify and document risks that may affect the Project; risk concerns the effect/impact of uncertainty on Project objectives.
- **PM.01.10:** PJM/TL document the version control strategy, including selected baselines.
- **PM.01.11:** PJM generate/integrate the Project Plan from the previously documented elements.
- **PM.01.12:** PJM/TL add the product description, scope, objectives and deliverables from the approved Agreement.
- **PM.01.13:** PJM/TL validate the Project Plan, correct it until PJM approves it, and ensure all elements are feasible and consistent. The task table lists a Validation Record `[approved]` as output; the accompanying task note says validation results are documented in a Verification Record. Preserve and flag this source terminology inconsistency rather than silently resolving it.
- **PM.01.14:** PJM obtains Customer approval; Customer reviews and signs the Project Plan, ensuring its elements match the Agreement. Outputs include Project Plan `[approved]` and Meeting Record `[published]`.
- **PM.01.15:** PJM/TL establish the Project Repository using the version control strategy; output Project Repository `[established]`.
- **PM.01.16:** PJM add the approved Agreement and Project Plan to the Project Repository; they are stored as baselined. Changes to the baselined Agreement and Project Plan are made through approved Change Requests.

Preserve the sequence and task-specific work product states above. Table 22 applicable states and PM.01 task-table states must not be collapsed into a single status vocabulary.

### 2.3 PM.02 execution and change control

PM.02 executes the documented plan. PM.02.01 monitors execution and produces WP.09 Progress Status Record `[published]`. PM.02.02–PM.02.03 evaluate and obtain approval/rejection of Change Requests; update the Project Plan if necessary. PM.02.04/PM.02.05 review meetings may produce Meeting Records and related agreements. A change to a baselined Project Plan must follow approved Change Request control; a progress report, meeting record or informal instruction does not itself amend the baseline.

## 3. Intended users, scope and planning basis

### 3.1 Primary users and authority

The Project Manager (PJM) owns coordination and preparation of the Project Plan; the Technical Lead (TL) contributes technical planning; the Customer (CUS) defines/reviews Delivery Instructions and signs/approves the Project Plan; the Work Team (WT) contributes estimates, task and resource information. Other specialist roles may contribute within their assigned responsibilities.

The plan must distinguish who prepares, contributes, reviews, validates, approves, performs and receives each activity or deliverable. Role assignment in a plan does not itself grant authority beyond the applicable Project governance or Agreement.

### 3.2 Planning basis and assumptions

Identify the authoritative planning inputs and their exact revisions, including:
- Approved and baselined Agreement (WP.02).
- Product description and Customer requirements from the Agreement and relevant approved sources.
- Delivery Instructions and agreed release/delivery constraints.
- Project constraints, assumptions, dependencies, standards and applicable policies.
- Estimates, resource availability, development-cycle choice and risk information.

Record assumptions, exclusions, constraints, dependencies and unresolved planning questions explicitly. Do not invent contractual scope, Customer commitments, budgets, dates or approval authority.

## 4. Proposed logical structure

### 4.1 Document control and Project overview

- Work Product ID/title: WP.10 Project Plan.
- Project name/identifier, customer, Project Manager and Technical Lead.
- Plan identifier, revision, preparation/review/validation/approval dates and lifecycle state evidence.
- Planning period, status/effective date and applicable product/release scope.
- References to the Agreement, Delivery Instructions, prior plan revisions and related controlled Work Products.
- Executive overview of purpose, intended outcome, major milestones and material constraints.

### 4.2 Product description

- Product/service identity and concise description.
- Purpose and intended use.
- General Customer requirements and expected outcomes, traced to the approved Agreement and relevant requirement sources.
- Operating/delivery context at the level needed to plan the Project.
- Major interfaces, dependencies or constraints that materially affect planning.

Do not turn the Project Plan into a duplicate Requirements Specification. Detailed software requirements remain in WP.13 and are referenced by stable identifiers.

### 4.3 Scope, objectives and exclusions

- Included work, product/service elements and Project activities.
- Explicit exclusions and boundaries.
- Project objectives/goals and measurable success criteria where established.
- Constraints, assumptions, dependencies and acceptance/delivery boundaries.
- Traceability to the approved Agreement and Customer decisions.

Scope and objectives must be consistent with the Agreement. Any proposed change to an approved commitment follows WP.03 Change Request and the applicable approval path.

### 4.4 Development cycle and lifecycle approach

- Selected development cycle (e.g. waterfall, iterative, incremental, evolutionary or agile).
- Rationale and Project-specific tailoring.
- Phases, iterations, increments, releases or other lifecycle units as applicable.
- Entry/exit criteria, milestone gates and dependencies between lifecycle units.
- How PM and SI activities, verification, validation, reviews and delivery are incorporated.

Do not imply that a particular method is required by ISO; record the Project's selected approach and how it is applied.

### 4.5 Delivery Instructions and deliverables

Maintain a controlled list of deliverables and delivery conditions:
- Deliverable/Work Product ID and name.
- Whether it is delivered to the Customer or retained internally, based on the Agreement and Customer-defined Delivery Instructions.
- Applicable release/version and required state/evidence at delivery.
- Required product elements (hardware, software, documentation and other agreed items).
- Delivery requirements, sequence/order and dependencies.
- Delivery media/channel (paper, electronic or other agreed medium).
- Software Components and Work Products included, each with exact version/revision information.
- Required backup/recovery procedures and relevant references.
- Responsible owner, planned delivery milestone and receipt/acceptance evidence reference.

Delivery Instructions determine which conditional Work Products are required. Do not assume every ISO Work Product is customer-delivered in every Project; preserve all Work Products in the AISDF framework while recording Project applicability and delivery decisions.

### 4.6 Tasks and Work Breakdown Structure

- Hierarchical task list/WBS with stable task IDs.
- Task description, purpose, responsible role/owner and contributors.
- Inputs, outputs and predecessor/successor relationships.
- Planned verification, validation, Customer reviews and Work Team reviews to assure Work Product quality.
- PM and SI process tasks tailored to the selected development cycle.
- Deliverables/Work Products produced or updated by each task.
- Milestone, iteration or release association.
- Task assumptions, constraints and completion evidence/exit criteria.

The WBS is a planning representation; it does not replace the detailed Work Product content or evidence records. Avoid treating task completion as Work Product verification, validation, approval or Customer acceptance unless the required evidence exists.

### 4.7 Estimated duration and schedule

- Estimated duration for each task.
- Expected start and completion dates.
- Task sequence, dependencies and critical relationships.
- Milestones, review points, validation/verification windows and delivery dates.
- Resource assignments/capacity assumptions affecting dates.
- Schedule assumptions, constraints, buffers and known external dependencies.
- Baseline schedule version and approved changes, preserving previous baselines.

Distinguish estimates, approved baseline dates, actual dates and forecasts. Do not overwrite the approved schedule with a forecast or actual-progress update.

### 4.8 Resources, training and Work Team composition

**Resources** may include:
- Human resources/roles and availability.
- Materials, standards, equipment, tools, facilities and other required resources.
- Resource quantity/capacity, allocation and period when needed.
- Required training/competency and planned training activities.
- Dependencies, constraints, provisioning assumptions and responsible owner.

**Work Team composition** identifies:
- Team members or role-based allocation as appropriate.
- Roles, responsibilities and reporting/coordination relationships.
- Assignment of responsibilities and authorities according to available resources and Project governance.
- Customer and external stakeholder participation where relevant.
- Required competencies, substitutions/coverage and escalation contacts where defined.

Protect confidential personnel information; include only details necessary for planning and authorized distribution.

### 4.9 Estimated effort and cost

- Effort estimates by task, role/resource, phase or other useful planning dimension.
- Cost estimates by relevant category and period.
- Estimation method, assumptions, units, currency and cost basis.
- Resource and schedule basis for estimates.
- Contingency/reserve assumptions where authorized and defined.
- Estimate uncertainty, exclusions and confidence limitations.
- Planned budget/cost baseline and approval reference where applicable.

Do not invent budgets, rates, tax treatment, commercial terms or financial authority. Actual/committed/forecast costs are tracked in WP.09 or authoritative financial records, not silently substituted into the approved estimate.

### 4.10 Project risks

- Risk ID, description and affected Project objective/product outcome.
- Cause, uncertainty/event and potential positive/negative effect or impact.
- Likelihood/impact or other assessment using the Project-defined method.
- Planned mitigation, contingency or opportunity actions.
- Risk owner, triggers, due dates and review cadence.
- Residual/accepted risk and approval evidence where applicable.
- Links to related Change Requests, Correction Register entries, security/safety records or external risk registers.

Preserve risk history and assessment dates. Do not invent universal risk scales or claim a risk has been accepted/closed without the relevant authority/evidence.

### 4.11 Version control strategy

The Project Plan must describe the Project's approach to controlling Work Product versions, including:

1. **Repository tools/mechanism:** identify the selected repository and version-control mechanism(s).
2. **Location and access:** specify repository location, access method and applicable access-control governance.
3. **Version identification/control:** define identifiers, revision conventions, branching/tagging or other controls as selected, change history and controlled update procedure.
4. **Baselines:** describe selected baselines, including as applicable requirements/Agreement, design and Software Product baselines; identify what enters each baseline, approval/evidence gate and change control.
5. **Backup and recovery:** define mechanisms, scope, responsibility, frequency/trigger as selected, retention and recovery procedure/evidence.
6. **Storage, handling, delivery, archival and retrieval:** specify how controlled Work Products are stored, protected, transferred/delivered, archived and retrieved.

Keep the strategy Project-specific and consistent with WP.11 Project Repository and WP.12 Project Repository Backup. The Project Plan describes the strategy; WP.11/WP.12 provide the respective repository and backup Work Products. A Git commit, branch or tag alone must not be asserted as proof of every baseline, backup or recovery requirement unless the Project's defined controls and evidence support that conclusion.

### 4.12 Delivery, release and handover planning

- Product elements required for each release.
- Applicable release identifiers and included Work Product/Software Component revisions.
- Delivery sequence and prerequisites.
- Delivery media/channel and requirements.
- Required installation, operation, user or maintenance documentation where applicable.
- Backup/recovery procedures required for delivery or transition.
- Planned verification/validation and release-readiness activities.
- Handover responsibilities, Customer review/receipt and WP.01 acceptance process references.

Distinguish the plan for delivery from actual delivery, receipt and Customer acceptance. WP.17 Software Product and WP.01 Acceptance Record provide separate release/acceptance evidence.

### 4.13 Validation, Customer approval, signatures and baselining

Preserve the PM.01 sequence:
- PM.01.13: PJM/TL validate feasibility and consistency of all Project Plan elements; corrections continue until PJM approves the plan. Record validation findings and the related validation/verification evidence. The source task table/task note terminology inconsistency concerning Validation Record versus Verification Record must remain visible for governance clarification; do not silently alter either source statement.
- PM.01.14: Customer reviews and signs the Project Plan to confirm alignment with the Agreement; record Customer approval and the related Meeting Record `[published]`.
- Table 22 requires signatures of both Customer and Project Manager. Capture each signer's identity/authority context, signed exact revision, date and verifiable signature evidence through an authorized mechanism.
- PM.01.15: establish the Project Repository using the version control strategy.
- PM.01.16: add the approved Agreement and Project Plan to the repository as baselined Work Products; changes to baselined Agreement/Project Plan go through approved Change Requests.

Table 22 applicable states remain exactly `validated`, `accepted`, `updated` and `reviewed`. PM.01 task-table states such as `[initiated]`, `[validated]`, `[approved]`, `[established]` and repository `[updated]` are task outputs and must not be conflated with the Table 22 state list. Preserve the source distinction between PJM validation/approval and Customer approval/signature.

## 5. Cross-Work Product boundaries

| Related Work Product | Relationship and boundary |
|---|---|
| WP.02 Agreement | Authoritative approved scope, objectives, Customer requirements and commitments used as the planning basis; WP.10 carries them into the Project Plan and must not silently redefine them. |
| WP.03 Change Request | Controls proposed changes to baselined commitments; approved applicable changes may update WP.10. |
| WP.04 Correction Register | Tracks corrective actions for deviations/problems; WP.10 plans work and controls, WP.09 reports actual progress/deviations. |
| WP.05 Implementation Environment | Describes selected implementation tools/environment; WP.10 plans resources and implementation activities without duplicating environment details. |
| WP.07 Meeting Record | Records reviews, agreements and decisions; WP.10 is the integrated plan and is updated only through its controlled change path. |
| WP.08 Product Operation Guideline | Included in Delivery Instructions where applicable; WP.10 schedules its preparation/review/delivery. |
| WP.09 Progress Status Record | Reports actual performance against the approved plan; it does not replace or silently modify WP.10. |
| WP.10 Project Plan | Integrates product, scope, objectives, development cycle, deliverables, tasks, duration, resources/team, schedule, effort/cost, risks, version control and Delivery Instructions; signed by Customer and PJM. |
| WP.11 Project Repository | Implements the repository mechanism/location/access and storage/retrieval aspects referenced by the version control strategy. |
| WP.12 Project Repository Backup | Implements backup/recovery mechanisms planned in the version control strategy. |
| WP.13 Requirements Specification | Holds detailed software requirements; WP.10 references them and plans their analysis, verification, validation and delivery. |
| WP.16 Software Design | Design Work Product and design-baseline planning; WP.10 schedules design activities and reviews. |
| WP.17 Software Product | Identifies the integrated release/product and included controlled Work Products; WP.10 plans release contents and delivery. |
| WP.18 Software User Documentation | Included in Delivery Instructions when applicable; WP.10 plans its development, verification, approval and delivery. |
| WP.19/WP.20/WP.21 | Test specification, test report and traceability records; WP.10 schedules their creation/review and required quality activities without duplicating their evidence. |
| WP.22 Validation Record / WP.23 Verification Record | Preserve validation and verification evidence separately; WP.10 schedules required reviews and gates and references the correct records. |
| WP.01 Acceptance Record | Records actual customer receipt/acceptance of delivered elements; a signed Project Plan is not customer acceptance of the final delivered product. |

## 6. Formora representation and constraints

### 6.1 Candidate representation

- **Primary candidate: `.fdocument`** for the integrated Project Plan narrative, scope, objectives, development approach, governance, task planning, resource/risk strategy, version control and Delivery Instructions.
- **Optional linked `.fspreadsheet`** for detailed WBS, schedule, resource allocation, effort/cost estimates, risk register or deliverable/version matrix where structured rows/columns materially improve planning and maintenance.
- The Project Plan remains the controlling integrated Work Product. Any companion spreadsheet must have explicit ownership, revision/baseline linkage and unambiguous relationship to the signed Project Plan; it must not become an uncontrolled parallel plan.
- File type and companion-artifact decisions remain subject to the approved changeable file-type policy and representative validation.

### 6.2 Adopted Formora constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 remain Draft at pinned revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Use only defined Document/Spreadsheet constructs and validated semantics. Do not assume native project scheduling, dependency calculation, resource leveling, cost calculation, risk workflow, signature, identity, authorization, approval, audit, baseline management or repository integration.
- Formora author metadata is descriptive, not proof of Customer/PJM identity, authority or signature.
- Human signing/approval evidence must be provided by a validated authorized mechanism if the Formora Application cannot establish it.
- Collaboration Suggest/Accept/Reject states are not WP.10 ISO states and do not constitute PJM validation, Customer approval, signatures or baselining.
- External source files, schedules, calculations and evidence remain in their authoritative locations and are referenced. No secrets or credentials are embedded.
- Preserve unsupported content; no lossy conversion, silent omission or destructive migration.

## 7. Readiness gates and open design decisions

1. Confirm Project-specific Agreement revision, product description, Customer requirements, scope, objectives and Delivery Instructions.
2. Select and justify the development cycle and lifecycle tailoring.
3. Establish the WBS/task model, quality activities, estimates, dependencies, resources, Work Team composition, schedule, effort and cost using explicit assumptions and authoritative sources.
4. Define risk identification/assessment/response methods and responsible owners.
5. Define the repository/version-control strategy, selected baselines, access, backup/recovery, storage/handling, delivery, archival and retrieval mechanisms in coordination with WP.11/WP.12.
6. Establish a controlled deliverable list with applicable releases, media, sequence, version information and required backup/recovery procedures.
7. Define PJM validation and Customer review/signature evidence; resolve the source terminology inconsistency around Validation Record versus Verification Record through Project governance without rewriting the ISO source.
8. Validate feasibility and consistency across Agreement, Delivery Instructions, WBS, schedule, resources, effort/cost, risks and version-control/delivery strategy.
9. Validate representative `.fdocument` and any companion `.fspreadsheet` round trips, links, versioning and preservation before production use.
10. Do not claim Customer approval, PJM signature, validation, acceptance, update or baselining without evidence for the exact revision.

## 8. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.10 only. It will not approve a Project-specific Project Plan, any estimate/budget/schedule/resource assignment/risk response or Customer commitment, generated `.fdocument`/`.fspreadsheet`, production template/prototype, signing/approval mechanism, Formora Application behavior, or ISO conformity/certification.

No production template or prototype is created by this proposal.
