# Priority Work Product Definitions and Role Responsibility Mapping

**Status:** Proposed — Phase 3 design baseline for User review; not an active Project execution policy.
**ISO baseline:** ISO/IEC 29110-5-1-2:2025, Basic Profile Work Products WP.02, WP.10, WP.13, WP.16, and WP.21.
**Formora capability reference:** see [Formora Specification Adoption Baseline](formora-spec-adoption.md), pinned to `f1cf1549b281afa12e5cfe76b04652fd2724f187`. Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, and Collaboration Extension 1.0.0 are Draft; legacy Sheet 1.0.0 is deprecated.
**Related:** [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [ISO Base and Traceability](iso-base-and-traceability.md), [Component Architecture](component-architecture.md).

## 1. Purpose and design rules

This document defines the first five priority Work Products at a level suitable for later template design and practical Human-AI collaboration.

AISDF is **Human-led, AI-assisted, and Work-product-driven**:
- People and AI roles collaborate to create and maintain the same Project Work Product.
- AI may elicit, draft, analyze, reconcile, cross-check, and prepare review material within its assigned role.
- The User/customer or another explicitly authorized human stakeholder makes decisions and approvals.
- A generated file, completed checklist, or AI statement is not evidence of approval by itself.
- Each Work Product has an accountable owner, contributors, review responsibilities, approval authority, inputs, outputs, and quality checks.
- ISO Work Product identifiers and source meanings remain intact. AISDF adds collaboration guidance; it does not replace ISO content.

The content outlines below distinguish:
- **ISO baseline content:** content directly grounded in the ISO Work Product definition and relevant process/task intent.
- **AISDF collaboration additions:** proposed information to make ownership, decisions, review, traceability, and handoff explicit. These are not represented as ISO-mandated fields unless the cited ISO source requires them.
- **Conditional content:** included only when the Project, Agreement, delivery instructions, risk, contract, or applicable obligation requires it.

The exact required contents and acceptance criteria for a Project are confirmed during tailoring and recorded in its Project Plan / applicable Work Product. Do not interpret the proposed outlines as a claim that every field is mandatory in every Project.

## 2. Role and authority conventions

| Role | Responsibility in this mapping |
|---|---|
| User / Customer / authorized Product Owner | Supplies business intent and constraints; resolves scope decisions; reviews and approves the Agreement and customer-facing baselines; approves changes and acceptance within assigned authority. |
| PM | Accountable for Project coordination and the Project Plan; coordinates Agreement clarification, commitments, estimates, schedule, resources, risks, quality approach, repository/version control, and delivery instructions. |
| BA | Facilitates elicitation and analysis; drafts/reconciles Agreement requirements and Requirements Specification; maintains requirement quality and links to decisions and traceability. |
| SA | Leads Software Design; ensures architectural and detailed design coherence, technical constraints, and traceability to requirements. |
| DEV | Supplies feasibility/implementation input; contributes to design and impact analysis; keeps implementation relationships and technical facts current. |
| QA / Tester | Advises on verifiability and validation; reviews quality and traceability; identifies gaps, ambiguity, and test coverage concerns. |
| Technical Leader / designated reviewer | Performs technical review and approval only where assigned by the ISO task or Project governance; supports technical consistency and handoff. |

**Authority rules**
1. The role matrix below is an AISDF coordination proposal; ISO task-level role assignments remain authoritative.
2. A role may be performed by one person or AI instance alongside other roles where the profile/Project permits, but role context must remain explicit.
3. The author must not be treated as an independent reviewer merely by switching role labels.
4. PM coordination does not grant authority to approve customer requirements or waive customer decisions.
5. AI may recommend a disposition but must not accept scope, approve a baseline, accept delivery, or accept risk unless a separate explicit human-controlled delegation defines that authority. No such delegation is assumed here.

## 3. WP.02 — Agreement

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 3.1 Purpose and outcome

The Agreement establishes the development work and the shared understanding between the customer and the development organization. It defines the product/work scope, objectives, general requirements, and deliverables at the level needed to authorize and plan the Project.

It is the principal commitment reference for scope and delivery. It is not a substitute for the detailed Requirements Specification or the Project Plan.

### 3.2 Content definition

**ISO baseline content**
- Customer and development organization identification, as applicable to the Project.
- Product / software to be developed and its intended purpose.
- Objectives and agreed scope of the development work.
- General requirements and high-level constraints.
- Agreed deliverables / delivery items.
- Other terms and conditions needed to establish the development agreement, as applicable to the source task and Project context.

**AISDF collaboration additions**
- Agreement identity, version/revision, status, effective date, and relationship to the Project.
- Named human decision-makers and their authority for scope, change, review, and acceptance.
- Assumptions, dependencies, exclusions, and unresolved questions, clearly distinguished from agreed commitments.
- Links to the Project Plan, Requirements Specification, Delivery Instructions, and relevant decisions.
- Change-control reference: how proposed scope/commitment changes are raised, assessed, and authorized.
- A decision/approval record identifying who approved what version and when; approval evidence is not inferred from document metadata or AI output.

**Conditional content**
- Commercial, licensing, intellectual property, privacy, security, regulatory, service, warranty, maintenance, support, or operational commitments when applicable to the actual contract.
- SaaS or Managed Service boundaries, service levels, support channels, data responsibilities, customer/provider responsibilities, transition and exit conditions when those services are in scope.
- Customer-specific deployment, environment, integration, or migration commitments where agreed.

### 3.3 Responsibility mapping

| Activity | Responsible / producer | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Elicit purpose, scope, general requirements | PM + BA | User/customer, SA, DEV, QA as needed | PM / designated reviewer | User/customer and provider signatory or authorized representatives |
| Draft and reconcile Agreement | PM coordinates; BA supports content | SA/DEV/QA and relevant specialists | PM and designated technical/commercial reviewers | Authorized human representatives of the parties |
| Resolve scope ambiguity / assumptions | BA facilitates | User/customer and relevant roles | PM | User/customer for customer intent; provider authority for provider commitments |
| Approve and baseline | PM coordinates record | BA maintains traceability | Designated reviewer | Authorized human representatives; not AI |

### 3.4 Inputs and outputs

**Inputs:** User/customer request and discovery information; business objectives; constraints; proposal/estimate if applicable; existing contract or procurement conditions; known technical and delivery assumptions.

**Outputs:** Approved/baselined Agreement (WP.02); agreed scope and deliverable commitments; inputs to Project Plan (WP.10), Requirements Specification (WP.13), and Delivery Instructions; explicit open items and change-control reference.

### 3.5 Review and quality criteria

- Product, purpose, objectives, and scope can be understood consistently by customer and provider.
- General requirements and constraints are stated clearly enough to guide detailed requirements work.
- Deliverables and known exclusions are explicit.
- Commitments, assumptions, dependencies, and unresolved matters are not conflated.
- The Agreement is consistent with the Project Plan and does not promise unsupported scope, schedule, or service.
- Approval evidence identifies the authorized human party/representative and the exact approved revision.
- Any later change is traceable to a change request/decision and the affected Work Products.

### 3.6 Handoffs

WP.02 authorizes and constrains planning (WP.10); it frames detailed requirements (WP.13); it establishes what deliverables and delivery conditions must be addressed in delivery instructions and acceptance evidence (WP.01). Material changes require impact assessment and authorized agreement before dependent baselines are changed.

## 4. WP.10 — Project Plan

**ISO Basic Profile · Candidate formats: Formora Document (.fdocument) and Spreadsheet (.fspreadsheet)**

### 4.1 Purpose and outcome

The Project Plan defines how the Project will be executed and controlled. It is the coordination baseline for tasks, resources, estimates, schedule, risks, quality, repository/version control, and delivery instructions. AISDF treats the plan as the central human-readable Project execution agreement, with structured planning data represented in Formora Sheet only where the adopted Sheet specification supports it.

### 4.2 Content definition

**ISO baseline content**
- Project purpose/scope reference and lifecycle/process approach.
- Tasks and activities needed to produce the agreed software product and Work Products.
- Task dependencies and sequencing.
- Resources, responsibilities, and estimated effort/cost as applicable.
- Schedule, milestones, and planned completion dates.
- Risks and relevant mitigation/contingency actions.
- Quality assurance / verification approach and responsibilities.
- Configuration management, repository, version control, and backup approach.
- Delivery instructions, including the Work Products and product items to be delivered and relevant delivery arrangements.

**AISDF collaboration additions**
- Role assignments and explicit human authority/approval points.
- Work Product register reference: expected items, owner, contributors, reviewer, approval authority, planned milestone, applicability, and delivery visibility.
- Decision log and assumptions/constraints reference.
- Change-control and baseline management approach.
- Project reporting cadence, escalation path, and collaboration/handoff expectations between human and AI roles.
- Distinction between Project Work Management Tasks and private AI Framework Execution Work.
- Tailoring record: included/conditional/not-applicable items with rationale and approving authority.

**Conditional content**
- Iteration/release plan, sprint or flow views, service readiness, deployment, migration, training, support, operational transition, SaaS/Managed Service activities, security/accessibility testing, and external assurance when applicable.
- Detailed cost/resource breakdown, vendor dependencies, or customer-specific approvals where required.

### 4.3 Responsibility mapping

| Activity | Responsible / producer | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Establish Project approach and plan | PM | User/customer, BA, SA, DEV, QA | Designated reviewer / Technical Leader as relevant | Authorized Project authority and customer where commitments are affected |
| Define requirements/design tasks and estimates | PM coordinates; BA/SA/DEV estimate their areas | QA and specialists | PM and relevant role peers | PM for internal plan baseline; customer approval if scope/commitment changes |
| Define quality and verification approach | QA advises; PM integrates into plan | BA, SA, DEV | Technical Leader / designated reviewer | PM or Project authority according to governance |
| Define delivery instructions | PM coordinates | User/customer, SA, DEV, QA | Relevant technical reviewer | Authorized Project/customer authority for delivery commitments |
| Maintain plan and report status | PM | All assigned roles | Project governance participants | PM for authorized plan updates; customer approval where required |

### 4.4 Inputs and outputs

**Inputs:** Approved Agreement (WP.02); requirements and discovery baseline; organizational/project constraints; resource availability; risk information; lifecycle tailoring; delivery expectations.

**Outputs:** Validated/accepted/updated Project Plan (WP.10); task and milestone plan; role/resource allocation; quality and risk approach; repository/configuration/backup arrangements; delivery instructions; planned Work Product register and handoffs.

### 4.5 Review and quality criteria

- Plan scope and deliverables are consistent with the approved Agreement.
- Tasks and dependencies cover the planned work and required Work Products.
- Estimates, resources, and schedule are plausible and assumptions are visible.
- Responsibilities and approval authorities are explicit.
- Risks have owners and proportionate treatment/contingency.
- Verification, validation, configuration management, repository, and backup activities are planned.
- Delivery instructions identify what is to be delivered and any applicable customer-specific conditions.
- Plan changes are versioned, justified, reviewed, and approved by the correct authority.

### 4.6 Handoffs

WP.10 coordinates all downstream Work Products and tasks. It consumes WP.02 commitments and establishes when WP.13, WP.16, WP.21, implementation, verification, assembly, delivery, and acceptance work is planned. Actual status is reported through the applicable Progress Status Record (WP.09), not silently overwritten into a plan baseline.

## 5. WP.13 — Requirements Specification

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 5.1 Purpose and outcome

The Requirements Specification defines the software requirements in a uniquely identifiable and verifiable/assessable form, including relevant quality characteristics. It provides the agreed detailed basis for design, construction, verification, validation, and traceability.

### 5.2 Content definition

**ISO baseline content**
- Uniquely identified software requirements.
- Requirements stated clearly enough to be verified or assessed.
- Functional behavior and relevant interfaces/constraints, as applicable to the product.
- Quality characteristics and non-functional requirements relevant to the product.
- Consistency and completeness needed to support design, testing, validation, and traceability.

**AISDF collaboration additions**
- Requirement source, rationale, and stakeholder/decision reference.
- Priority or criticality and release/scope allocation where the Project uses them.
- Acceptance/verification method or success measure where useful to demonstrate verifiability.
- Dependencies, assumptions, constraints, and unresolved questions.
- Requirement owner / clarifier and approval authority.
- Change history and links to Agreement scope, design elements, test cases/results, validation evidence, and change requests.
- Explicit distinction between agreed requirements, proposed requirements, assumptions, and out-of-scope requests.

**Conditional content**
- Regulatory, privacy, security, accessibility, safety-related exclusions/constraints, performance, availability, resilience, data retention, localization, interoperability, or service requirements when applicable.
- User stories/use cases, business rules, data definitions, API/interface contracts, or migration requirements where appropriate to the product.

### 5.3 Responsibility mapping

| Activity | Responsible / producer | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Elicit and analyze requirements | BA | User/customer, PM, SA, DEV, QA | BA peer / QA for quality | User/customer or authorized Product Owner |
| Define architecture/technical constraints | SA | BA, DEV, QA, specialists | Technical Leader / peer reviewer | Authorized technical authority; customer where scope is affected |
| Define verifiability and quality measures | BA coordinates; QA advises | User/customer, SA, DEV | QA / designated reviewer | User/customer for acceptance intent; authorized Project authority for baseline |
| Approve/baseline requirements | BA maintains artifact; PM coordinates | User/customer, SA, DEV, QA | Designated reviewer | Authorized human stakeholder(s) |

### 5.4 Inputs and outputs

**Inputs:** WP.02 Agreement; discovery/interview/workshop outcomes; business rules and domain information; constraints and applicable obligations; existing product/context documentation; approved change requests.

**Outputs:** Verified/validated/baselined Requirements Specification (WP.13); requirement identifiers and quality information; input to Software Design (WP.16); basis for test cases/procedures (WP.19 and selected Annex B items); validation and traceability links (WP.21/WP.22).

### 5.5 Review and quality criteria

- Every in-scope requirement has a stable unique identifier.
- Each requirement is clear, unambiguous, feasible, and testable/assessable to a proportionate degree.
- Requirements do not conflict with the Agreement or with one another.
- Relevant functional and quality characteristics are represented.
- Source, rationale, assumptions, constraints, dependencies, and unresolved decisions are visible where needed.
- Requirements are not silently inferred from AI suggestions or meeting notes; the authorized stakeholder confirms intended commitments.
- Changes are assessed for impact and reflected in downstream design, tests, traceability, and plan.

### 5.6 Handoffs

WP.13 is the principal input to WP.16 Software Design and to test design/execution Work Products. WP.21 links requirements forward to design, components, test cases/procedures, and results and backward from those items. WP.22 Validation Record captures relevant stakeholder validation evidence.

## 6. WP.16 — Software Design

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 6.1 Purpose and outcome

Software Design describes the software architecture and detailed design, using textual and/or graphical information that supports construction and testing. It explains how the requirements are realized by the software structure and design decisions.

### 6.2 Content definition

**ISO baseline content**
- Architecture/design description at the level needed to understand the software structure.
- Relevant components/subsystems and their relationships.
- Detailed design information needed to construct and test the software.
- Textual and/or graphical design representations appropriate to the Project.
- Design consistency with the Requirements Specification and the software to be built.

**AISDF collaboration additions**
- Design rationale and significant alternatives considered.
- Architecture decisions, constraints, assumptions, and consequences.
- Interfaces, data responsibilities, component boundaries, and dependency relationships as relevant.
- Requirement-to-design references and design-to-test/implementation traceability.
- Security, privacy, accessibility, performance, deployment, integration, and operational design considerations when applicable.
- Reviewer, approval authority, design status, and baseline/revision evidence.
- Explicit open design questions and technical risks.

**Conditional content**
- Deployment topology, cloud/service boundaries, tenant isolation, integration architecture, data migration, backup/recovery, observability, scalability, and operational model where relevant.
- Detailed API contracts, data models, threat models, accessibility design, or specialized diagrams where the Project scope/risk warrants them.

### 6.3 Responsibility mapping

| Activity | Responsible / producer | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Develop architecture and detailed design | SA | BA, DEV, QA, User/customer for constraints | Technical Leader / independent peer | Authorized technical authority; User/customer where contract or scope requires |
| Validate requirement/design coverage | SA | BA, DEV, QA | QA and designated technical reviewer | Project technical authority |
| Assess implementation feasibility | DEV | SA, BA | SA / Technical Leader | SA or assigned technical authority |
| Review and baseline design | SA coordinates | Relevant technical roles | Independent reviewer where required | Authorized human technical authority |

### 6.4 Inputs and outputs

**Inputs:** WP.13 Requirements Specification; WP.02 Agreement constraints; WP.10 Project Plan and technical approach; implementation environment (WP.05); relevant risks, constraints, and approved change requests.

**Outputs:** Verified/approved Software Design (WP.16); architecture and detailed design references for construction; design decisions/constraints; input to WP.21 Traceability Record and test planning.

### 6.5 Review and quality criteria

- Design addresses all relevant approved requirements or records justified gaps.
- Architecture and detailed design are internally consistent and sufficiently precise for construction and testing.
- Components, interfaces, dependencies, and key data/control flows are understandable.
- Significant decisions and constraints have rationale and consequences.
- Risks and conditional quality attributes are addressed proportionately.
- Design references stable requirement IDs and can be traced to implementation/test evidence.
- Required technical review and approval are evidenced by authorized humans.
- Design changes trigger impact analysis and updates to traceability and dependent Work Products.

### 6.6 Handoffs

WP.16 guides WP.15 Software Components and WP.14 Software construction, and informs test design and integration. WP.21 records links between requirements, design, components, test cases/procedures, and results. Design changes are coordinated through the Project's approved change process.

## 7. WP.21 — Traceability Record

**ISO Basic Profile · Candidate format: Formora Spreadsheet (.fspreadsheet)**

### 7.1 Purpose and outcome

The Traceability Record maps requirements forward and backward to software design, software components, test cases/procedures, and test results. It provides objective navigation and coverage evidence across the development lifecycle.

It is a relationship/coverage record, not a substitute for the source Work Products. The linked Work Products remain authoritative for their own content.

### 7.2 Content definition

**ISO baseline content**
- Stable requirement identifiers and references.
- Forward/backward relationships between requirements and Software Design.
- Relationships between design and Software Components.
- Relationships to Test Cases and Test Procedures (WP.19 and relevant Annex B items where selected).
- Relationships to test results (WP.20 Test Report and relevant execution evidence).
- Updated traceability when requirements, design, components, tests, or results change.

**AISDF collaboration additions**
- Relationship type (for example implements, verifies, validates, decomposes, depends on, supersedes) where the Project defines the vocabulary.
- Source and target Work Product identifiers, versions/baselines, and stable element IDs.
- Coverage state (covered, partial, not covered, not applicable, pending) with rationale; these are AISDF mapping values, not ISO-defined Work Product states.
- Orphan detection: requirements without design/test links and design/components/tests without a valid requirement or approved rationale.
- Change impact view and links to change requests and decisions.
- Last checked/reconciled date and responsible role.
- Explicit distinction between missing links and links that are not applicable by approved rationale.

**Conditional content**
- Links to risks, security controls, accessibility criteria, deployment items, data migration, incidents, and operational requirements when selected by the Project.
- Release/build identifiers and test execution environment references where needed for auditability.

### 7.3 Responsibility mapping

| Activity | Responsible / producer | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Establish traceability model and maintain links | BA coordinates requirement links; SA owns design links; QA owns test/evidence links | DEV, PM, relevant specialists | QA / designated reviewer | PM or designated Project authority for process; requirement/design owners approve source changes |
| Update implementation and test relationships | DEV / QA for their respective artifacts | BA, SA | QA / SA peer review | Designated technical authority |
| Reconcile coverage and orphan links | QA coordinates review; BA/SA/DEV resolve domain gaps | All Work Product owners | Independent reviewer where appropriate | Authorized Project authority accepts residual gaps/N/A rationale |
| Publish/baseline traceability snapshot | Assigned traceability owner (often BA or QA) | PM and source owners | Designated reviewer | Project authority per governance |

### 7.4 Inputs and outputs

**Inputs:** WP.13 Requirements Specification; WP.16 Software Design; WP.15 Software Components; WP.19 Test Cases and Test Procedures; WP.20 Test Report; approved changes and relevant source baselines.

**Outputs:** Updated Traceability Record (WP.21); coverage/orphan views; change impact evidence; links supporting verification, validation, review, and release decisions.

### 7.5 Review and quality criteria

- Each in-scope requirement is represented by a stable identifier.
- Required forward and backward links exist across requirements, design, components, test cases/procedures, and test results.
- Every relationship points to an existing, identifiable source item and known revision/baseline.
- Missing/orphan/partial links are visible and assigned for resolution.
- Not-applicable relationships have rationale and authorized disposition.
- A source Work Product change triggers reconciliation of affected links.
- The record can be filtered or reviewed by requirement, design element, component, test, and result without changing source ownership.
- Coverage values are not presented as proof of quality or acceptance by themselves.

### 7.6 Handoffs

WP.21 is updated as WP.13, WP.16, WP.15, WP.19, and WP.20 evolve. It supports Verification Record (WP.23), Validation Record (WP.22), and release/delivery readiness review. It does not replace those records or independently authorize release.

## 8. Cross-Work Product consistency rules

1. **Agreement before commitment:** WP.10, WP.13, and delivery commitments must remain consistent with the authorized WP.02.
2. **Plan coordinates, not duplicates:** WP.10 references and schedules detailed Work Products; it should not become a duplicate Requirements Specification or Design.
3. **Requirements are the source for design:** WP.16 must reference approved WP.13 requirements; design decisions do not silently create customer requirements.
4. **Traceability references sources:** WP.21 links to source elements and versions; it must not become an alternate copy of requirements/design/test content.
5. **One decision, linked consequences:** A scope/requirement/design change is recorded through the Project's change/decision process and reflected in all affected Work Products.
6. **Human approval is explicit:** Record approver identity/authority, approved revision, date, and evidence using supported Project conventions; AI-generated content remains draft until authorized review/approval.
7. **No silent N/A:** Exclusion or non-applicability of an item/link requires rationale and the authority specified by Project governance.
8. **Separate status dimensions:** Work Product progress, review outcome, approval, baseline, and delivery/acceptance status are distinct.
9. **Handoff is explicit:** A producer identifies what is ready, what remains open, and which downstream role/Work Product is affected.
10. **Evidence over ceremony:** Review depth and document detail are proportionate to Project size/risk, while required ISO coverage and commitments are preserved.

## 9. Formora representation guidance and capability limits

The first five priority Work Products have the following candidate representations:

| Work Product | Candidate Formora type | Reason | Draft capability considerations |
|---|---|---|---|
| WP.02 Agreement | Document (.fdocument) | Primarily narrative commitments, scope, conditions, and approval information. | Use supported headings, paragraphs, lists, tables, metadata, and references. Do not invent approval/signature workflow semantics. |
| WP.10 Project Plan | Document (.fdocument) + Spreadsheet (.fspreadsheet) | Narrative plan plus structured task, schedule, resource, risk, and Work Product register data. | Spreadsheet 1.0 supports typed fields/values, enum and cross-Sheet reference dropdowns, basic formatting, validation, Grid Views and computed Fields under Formula Language 1.0.0. Formula use is limited to the explicitly defined syntax, functions and same-Spreadsheet reference rules; formula source is authoritative and cached values are not. It does not define charts, pivots, Gantt semantics, dependency scheduling or workflow engines. |
| WP.13 Requirements Specification | Document (.fdocument) | Narrative specification organized into sections and uniquely identified requirements. | Use supported document structures and stable IDs/references; do not assume a dedicated requirements schema or requirement lifecycle. |
| WP.16 Software Design | Document (.fdocument) | Narrative architecture and detailed design with textual/graphical references. | Use supported text, tables, images/assets and references; do not assume arbitrary embedded diagram semantics or executable architecture models. |
| WP.21 Traceability Record | Spreadsheet (.fspreadsheet) | Structured relationships and coverage views are naturally tabular. | Use supported typed fields, values, references, validation, formatting, Grid Views and computed Fields under the pinned Formula Language 1.0.0 contract; do not assume unsupported formula functions, charts, pivots, graph traversal or automatic bidirectional synchronization. |

**Working specification reference**
- Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, and Collaboration Extension 1.0.0 are Draft at repository revision `f1cf1549b281afa12e5cfe76b04652fd2724f187`.
- Formora Sheet 1.0.0 is deprecated and legacy-only.
- Recheck the source `spec-index.json` and [Formora Specification Adoption Baseline](formora-spec-adoption.md) before creating `.fdocument` or `.fspreadsheet` files.

This document defines semantic content and candidate format choices only. It does **not** define XML elements, attributes, schemas, extension points, formulas, lifecycle behavior, or application behavior. Before producing actual Formora files, inspect the exact adopted specification text and schema artifacts, select only defined structures, validate against available validators, and preserve unknown content/IDs/references/order. If a needed capability is absent, record a gap rather than inventing a structure or silently moving the Work Product to Markdown/Word/Excel as a primary output.

## 10. Implementation sequence

1. Confirm the Project-specific applicability and delivery context.
2. Establish WP.02 Agreement content and obtain authorized human approval.
3. Create WP.10 Project Plan from the agreed scope, tailoring, resources, risks, quality approach, repository controls, and delivery instructions.
4. Elicit and baseline WP.13 Requirements Specification with the User/customer.
5. Develop and review WP.16 Software Design against the approved requirements.
6. Establish WP.21 Traceability Record and maintain it as source Work Products evolve.
7. Use the same definitions and authority rules when defining the remaining ISO Work Products.
8. Design concrete Formora templates only after capability mapping against the exact Draft spec revision.

## 11. Source traceability and limitations

Primary ISO source: user-supplied ISO/IEC 29110-5-1-2:2025 (English).
- WP.02 Agreement, WP.10 Project Plan, WP.13 Requirements Specification, WP.16 Software Design, and WP.21 Traceability Record are Basic-profile Work Products defined in Clause 9.
- Their source processes and applicable states are listed in Clause 9; task-level inputs, outputs, and role assignments are defined in the PM and SI process task tables in Clauses 6 and 7.
- The concise content summaries above are based on Clause 9 and related task intent; the full licensed standard remains authoritative.

Formora source: `devsabai/formora-spec`, revision `f1cf1549b281afa12e5cfe76b04652fd2724f187`; Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, and Collaboration Extension 1.0.0 are Draft, while the former Sheet 1.0.0 extension is deprecated. See [Formora Specification Adoption Baseline](formora-spec-adoption.md) for detailed source evidence and limitations.

This document is an AISDF proposal and mapping aid. It does not claim ISO conformity, customer approval, or Formora normative conformance.
