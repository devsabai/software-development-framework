# AISDF Software Project Workflow Guide (BETA)

> **Status: BETA — Pilot use.** This guide is an operational starting point for real Projects. Expect gaps and iteration. It is not a declaration of ISO/IEC 29110 conformity, certification, or production readiness.
>
> **Basis:** ISO/IEC 29110-5-1-2:2025, especially Clause 5 (profile overview), Clause 6 (Project Management), Clause 7 (Software Implementation), Clause 8 (roles), Clause 9 (Work Products), and informative Annexes A–E where selected. AISDF adds the customer-discovery and human–AI collaboration views; it does not replace or renumber ISO activities or Work Products.

## 1. How to read this guide

The workflow is a practical map from the first customer conversation to product delivery. It combines:

- **Customer discovery / pre-project framing** — AISDF guidance to understand a potential need and prepare an Agreement. This is not a separately numbered ISO Basic-profile activity.
- **Project Management (PM)** — ISO PM.01–PM.04 establishes and controls the project, including customer approvals, change handling, repository and closure.
- **Software Implementation (SI)** — ISO SI.01–SI.06 performs requirements analysis, design, construction, integration/testing and product assembly.
- **Continuous control** — PM.02/PM.03 and verification, validation and testing activities recur while SI work progresses. The flow is not required to be Waterfall.

Use the stage table to prepare information for AI. You do not need to know every answer at the start. Mark unknown items as **Unknown / to be discovered**; AI must not invent them.

### 1.1 Check the ISO Basic-profile entry conditions

Before treating the work as a started ISO Basic-profile Project, check the entry conditions in Clause 5.2:

- The **Agreement** is documented, approved by the VSE management and baselined before Project start.
- A **Project feasibility study** has been performed before Project start.
- The Project team, including the Project Manager, is assigned and trained.
- The selected development cycle (e.g. Waterfall, iterative, incremental, evolutionary or Agile) is documented.
- The goods, services and infrastructure needed to start the Project are available.

If an item is not ready, record the gap, owner and proposed treatment. Do not silently waive an entry condition or pretend the Project has passed it. The User/customer and authorized Project management decide how to proceed.

## 2. End-to-end workflow

The diagram is a navigation view. The ISO activity identifiers and Work Product names remain authoritative in the detailed sections and the standard.

```mermaid
flowchart TB
    C["Customer / User need"] --> D["0. Discover and frame the opportunity"]
    D --> A["WP.02 Agreement — draft, review and approval"]
    A --> P["PM.01 Project planning"]
    P --> P10["WP.10 Project Plan"]
    P --> REPO["WP.11 Project Repository + WP.12 Backup"]
    P10 --> I["SI.01 Implementation initiation"]
    I --> R["SI.02 Requirements analysis"]
    R --> WP13["WP.13 Requirements Specification"]
    WP13 --> VREQ["SI.02.05: customer validates requirements"]
    VREQ --> WP22["WP.22 Validation Record"]
    WP22 --> G1{"Requirements approved / baselined?"}
    G1 -->|Clarify / change| R
    G1 -->|Approved| DS["SI.03 Architecture and detailed design"]
    DS --> WP16["WP.16 Software Design"]
    DS --> WP21["WP.21 Traceability Record"]
    WP16 --> G2{"Design review / verification"}
    G2 -->|Rework| DS
    G2 -->|Ready| BUILD["SI.04 Software construction"]
    BUILD --> WP15["WP.15 Software Components"]
    BUILD --> WP14["WP.14 Software"]
    BUILD --> TEST["SI.05 Integration and tests"]
    TEST --> WP19["WP.19 Test Cases and Test Procedures"]
    TEST --> WP20["WP.20 Test Report"]
    TEST --> WP23["WP.23 Verification Record"]
    TEST --> G3{"Verification / test exit criteria met?"}
    G3 -->|Defects / rework| BUILD
    G3 -->|Ready for assembly| ASM["SI.06 Software Product Assembly"]
    ASM --> WP17["WP.17 Software Product"]
    ASM --> DOCS["WP.06 / WP.08 / WP.18 when applicable"]
    WP17 --> HAND["Internal handoff to Project Manager"]
    HAND --> PM04["PM.04 Project Closure and customer delivery"]
    PM04 --> WP01["WP.01 Acceptance Record"]
    PM04 --> DONE["Project closure"]

    P --> MON["PM.02 Execution + PM.03 Assessment and Control"]
    MON -. progress, risks, corrections, changes .-> P
    MON -. approved requirement / plan changes .-> R
    MON -. review and status .-> BUILD
    MON -.-> PM04
    A -. governs scope and delivery .-> PM04
    REPO -. controlled storage and versions .-> WP13
    REPO -.-> WP17
```

### 2.1 Continuous management and feedback loop

```mermaid
flowchart LR
    PLAN["Approved Project Plan"] --> EXEC["Perform planned PM / SI work"]
    EXEC --> STATUS["PM.02: record progress"]
    STATUS --> ASSESS["PM.03: compare actual vs plan, risks and deviations"]
    ASSESS --> DECIDE{"Action needed?"}
    DECIDE -->|No| EXEC
    DECIDE -->|Correction| CORR["WP.04 Correction Register"]
    DECIDE -->|Scope / requirement / plan change| CR["WP.03 Change Request"]
    CR --> CUSTOMER{"Customer approval required?"}
    CUSTOMER -->|Approved| UPDATE["Update affected baseline and plan"]
    CUSTOMER -->|Rejected| CLOSE["Record rejection / retain baseline"]
    CORR --> EXEC
    UPDATE --> EXEC
    CLOSE --> EXEC
```

PM.03 is not a substitute for defect recording in test/verification Work Products: **WP.03 Change Request** governs requested changes; **WP.04 Correction Register** tracks corrective actions for Project deviations/problems. A software defect is recorded in the relevant test/verification evidence and corrected through the applicable SI work.

## 3. Stage-by-stage guide: what to prepare and what you get

The input lists below are practical elicitation prompts for the User/customer. They are not claims that every item is a mandatory ISO input to every task. The ISO process/task tables define formal task inputs and outputs; the Project Plan and Agreement tailor the work to the actual scope.

| Stage / process position | What the User should prepare (inputs) | What AI does / roles | Main Work Products and handoff |
|---|---|---|---|
| **0. Customer conversation and discovery** (AISDF pre-project framing) | Problem/opportunity; who experiences it; business outcome; target users; current process/system; pain points; desired timing; budget range if known; known constraints; decision-makers; existing documents/examples. | `@PM` facilitates discovery; `@BA` asks structured questions, separates facts/assumptions/unknowns and drafts problem framing; `@UX`/`@UI` may support user journeys when needed. | Discovery notes / Project brief (AISDF supporting material); initial scope and feasibility questions; candidate WP.02 Agreement inputs. No project baseline is implied. |
| **1. Agreement and project start** (PM entry / PM.01) | Customer and provider identities; product/service description; scope and objectives; general requirements; deliverables; acceptance expectations; constraints, assumptions, exclusions; responsibilities; commercial/legal terms supplied by authorized parties. | `@PM` structures the Agreement and checks entry conditions; `@BA` clarifies needs; `@SA` flags feasibility/technical unknowns. AI highlights missing commitments; authorized humans negotiate, approve and baseline. | **WP.02 Agreement**; feasibility assessment as required by entry conditions; decision to start or defer. Handoff to PM.01 planning. |
| **2. Project planning and controls** (PM.01) | Approved/agreed scope; target dates; budget/resource availability; team and decision-makers; preferred life cycle (Agile/iterative/incremental/Waterfall/hybrid); environments/tools; risks; quality expectations; repository/access/backup needs; delivery instructions; requested WP.08/WP.18 applicability. | `@PM` prepares plan, estimates, tasks, resources, schedule, risks, quality/configuration strategy and delivery instructions; specialists contribute estimates and constraints. User/customer reviews and accepts the Project Plan as required. | **WP.10 Project Plan**; **WP.11 Project Repository**; **WP.12 Project Repository Backup**; **WP.05 Implementation Environment** is established during SI setup. Team commitment proceeds to SI.01. |
| **3. Implementation initiation** (SI.01) | Approved Project Plan; assigned team/roles; access and infrastructure; development/test environments; tools and constraints. | `@PM`/ `@TL` coordinate; `@DEV` and `@QA` confirm readiness, access, tools and environment needs. | Project Plan revision/commitment; **WP.05 Implementation Environment [established]**. Handoff to requirements analysis. |
| **4. Requirements analysis** (SI.02) | Stakeholders and user groups; business rules; user stories/use cases; functional needs; data and reports; interfaces/integrations; quality attributes (performance, security, privacy, availability, accessibility, usability, etc.); regulatory/contractual constraints; acceptance criteria; examples and edge cases; priorities; out-of-scope items. | `@BA` elicits, decomposes, uniquely identifies and traces requirements; `@SA` checks feasibility and constraints; `@UX`/`@UI` support user needs; `@QA` checks testability and acceptance criteria. Customer validates and approves the requirements specification; AI records evidence but cannot approve for the customer. | **WP.13 Requirements Specification [verified, validated, baselined]**; **WP.21 Traceability Record [updated]**; **WP.22 Validation Record [initiated, approved]** for SI.02.05 requirements validation; **WP.23 Verification Record** for verification evidence. Approved requirements feed design and test design. |
| **5. Architecture and detailed design** (SI.03) | Baselined requirements; target platforms/runtime; integration/interface contracts; data model and migration needs; security/privacy constraints; scalability/performance expectations; availability/recovery expectations; deployment/operation constraints; technology standards; existing architecture and dependencies. | `@SA` develops architecture, components, interfaces and detailed design; `@DEV` assesses implementability; `@QA` derives test implications; `@UX`/`@UI` define interaction design where applicable. User/design authority resolves material architecture trade-offs. | **WP.16 Software Design [verified, approved]**; **WP.21 Traceability Record [updated]**; **WP.19 Test Cases and Test Procedures [initiated/updated]**. Design baseline gates construction. |
| **6. Construction** (SI.04) | Approved design; implementation environment; coding standards; repository/branch strategy; dependency and license constraints; test strategy; sample/test data rules; security requirements; deployment target constraints. | `@DEV`/`@PR` implement components and unit tests; `@SA` supports design decisions; `@QA` reviews testability and evidence; AI reports changed files, tests run, failures and known gaps. | **WP.15 Software Components [unit tested/corrected/baselined as applicable]**; **WP.14 Software [tested/corrected/baselined as applicable]**; **WP.21 Traceability Record [updated]**. Handoff to integration and tests. |
| **7. Integration, testing and verification** (SI.05) | Integrated build; verified design; test cases/procedures and expected results; test environment/data; integration dependencies; test scope and exit criteria; supported browsers/devices/platforms; security/accessibility/performance test needs; known limitations. | `@QA` plans/coordinates and executes assigned tests; `@DEV` integrates and fixes defects; `@REVIEWER`/independent verifier reviews where needed; `@BA` supports requirement coverage. Customer/user involvement follows the approved test/validation scope. | **WP.19 Test Cases and Test Procedures [verified, baselined]**; **WP.20 Test Report [initiated, defects corrected, baselined]**; **WP.23 Verification Record [initiated, approved]**; **WP.21 Traceability Record [updated/verified]**. Defects loop back to construction. If Annex B is selected, its additional acceptance-validation task and WP.T01–WP.T07 apply as tailored; do not relabel that extension as Basic WP.22. |
| **8. Product assembly** (SI.06) | Approved delivery instructions; release/version identifier; final build/artifacts; required documentation; environment/configuration information; known issues and accepted deviations; packaging and handover constraints. | `@DEV` assembles release artifacts; `@QA` confirms required evidence; `@SA`/`@OPS` support operational/deployment information; `@PM` receives internal handoff. | **WP.17 Software Product [delivered/accepted as applicable]**; **WP.06 Maintenance Documentation [validated, baselined]**; **WP.08 Product Operation Guideline [verified, baselined]** and **WP.18 Software User Documentation [verified, baselined]** when required/listed in Delivery Instructions. SI.06 internally hands the product to PM. |
| **9. Customer delivery and project closure** (PM.04) | Final deliverables; agreed delivery instructions; acceptance criteria; delivery recipient/channel; open issues and agreed dispositions; customer acceptance decision and authorized signatory. | `@PM` coordinates formal delivery and acceptance; AI prepares evidence and records but cannot accept/sign for customer or PM. Customer/authorized representative decides acceptance. | **WP.01 Acceptance Record [initiated, signed]**; repository updated; closure evidence and remaining obligations recorded. Formal customer delivery/acceptance is PM.04, not SI.06. |

### 3.1 Important distinction: requirements validation, product testing and customer acceptance

These are related but not interchangeable:

- **Requirements validation (Basic SI.02.05):** the customer validates and approves the Software Requirements Specification. The execution is documented in **WP.22 Validation Record**. This occurs during requirements analysis, before design/build proceeds on the approved requirements baseline.
- **Verification and integration/system testing (SI.03/SI.05):** checks work products and software against specified requirements/design using defined criteria; records include **WP.23 Verification Record**, **WP.19 Test Cases and Test Procedures**, and **WP.20 Test Report**. Verification should be sufficiently objective; an AI reviewing its own work cannot claim independent verification.
- **Product acceptance testing (informative Annex B, when selected):** Annex B adds testing tasks and Work Products, including an acceptance-validation task under SI.06.05.TT1. This is an optional extension, not a reason to move Basic WP.22 to the end of testing.
- **Formal customer acceptance of delivered Work Products (PM.04):** the customer makes the delivery acceptance decision recorded in **WP.01 Acceptance Record** according to the Agreement and Delivery Instructions.

### 3.2 Work that runs throughout the project

| Continuous activity | What User/team supplies | Work Products / evidence |
|---|---|---|
| Progress, schedule, cost, resources and risk monitoring (PM.02 / PM.03) | Current status, completed/blocked tasks, actual effort/cost, new risks, decisions and forecast. | **WP.09 Progress Status Record [published]**; updated **WP.10 Project Plan**; **WP.04 Correction Register** for corrective actions; **WP.03 Change Request** for proposed changes; **WP.07 Meeting Record** for review agreements. |
| Configuration, repository and backup (PM) | Repository location/access, branch/release policy, protected data, backup/recovery expectations. | **WP.11 Project Repository**; **WP.12 Project Repository Backup**; controlled revisions/baselines. |
| Verification / validation / quality assurance | Review criteria, evidence, authorized reviewers, customer/user availability, acceptance criteria. | **WP.23 Verification Record**, **WP.22 Validation Record**, relevant review/test records; issues routed to correction or change control. |

## 4. User input checklist — start a Project conversation

You can copy this short checklist into the first conversation. Fill what you know; leave the rest blank or say “not decided”.

- **Project name / working title:**
- **What problem are we solving?**
- **Who are the customers, stakeholders and target users?**
- **What outcome would make this Project successful?**
- **What product is expected (web, mobile, API, desktop, data platform, etc.)?**
- **What are the first known capabilities / requirements?**
- **What is explicitly out of scope (if known)?**
- **Existing system, repository, documents, mockups or examples:**
- **Known technology/platform/integration constraints:**
- **Security, privacy, accessibility, performance or regulatory concerns:**
- **Target date / budget / resource constraints (if known):**
- **Who can clarify requirements and who can approve scope/requirements/acceptance?**
- **Preferred development approach (or ask AISDF to recommend one):**
- **Anything uncertain, risky or important not to assume:**

Suggested opening message:

> I want to start a new software Project using AISDF Beta. Act as `@PM` and guide me through discovery one question at a time. Do not assume missing facts. Help me identify the customer/stakeholders, problem, outcomes, scope, constraints and unknowns. Recommend when to involve `@BA`, `@SA`, `@UX`, `@UI`, `@DEV` and `@QA`. Prepare Draft Work Products only when appropriate, show me the inputs and decisions needed, and wait for my approval at governance gates.

## 5. Roles and decision boundaries

- **User / authorized customer:** provides direction, supplies missing context, resolves trade-offs, and makes approvals/acceptance decisions within their authority.
- **`@PM`:** default coordinator when selected; manages plan, progress, risks, changes, meetings, repository and delivery. Do not assume PM is active unless the User selects it or the Project's configured entry prompt says so.
- **`@BA`:** requirements discovery, analysis, quality, acceptance criteria and traceability.
- **`@SA`:** architecture, technical constraints, interfaces and detailed design.
- **`@DEV`:** implementation, integration support, defect correction and code evidence.
- **`@QA`:** verification, test design/execution, validation support, coverage and defect evidence.
- **Supporting roles:** `@UX`, `@UI`, `@AN`, `@DES`, `@PR`, `@TL`, `@TESTER`, `@SEC`, `@A11Y`, `@OPS` and `@REVIEWER` are engaged when justified by the task and Project context.

Role aliases are AISDF collaboration labels. Preserve ISO task role assignments (e.g. CUS, AN, DES, PR, PJM, TL, WT) and human-only authority. One AI switching roles is not independent verification.

## 6. How to work iteratively

1. Start with the smallest useful outcome. The Project does not need every requirement or every Work Product fully detailed before the first useful increment.
2. Keep the approved Agreement, Project Plan and requirements/design baselines under change control.
3. For each increment, identify the requirements selected, design decisions, implementation scope, tests and evidence, and expected handoff.
4. Update progress and risks; route corrective action to WP.04 and requested scope/requirement/plan changes to WP.03.
5. Revisit affected requirements, design, code, tests and traceability when an approved change occurs.
6. Keep the ISO Work Product set and states visible even when several related items are represented in a consolidated file or tool.
7. Do not mark an artifact approved, baselined, verified, validated, delivered or accepted without the applicable evidence and authorized decision.

## 7. Optional extensions and when to consider them

The ISO standard's Annexes A–E are informative. They remain available and must not be confused with the mandatory Basic-profile WP.01–WP.23 catalogue.

- **Annex A — Support Process:** consider when the provider has ongoing product support/service responsibilities (incidents, production changes, service levels).
- **Annex B — Additional testing:** consider when deeper test planning, test status, test cases/procedures, execution records, test incidents or a test environment are needed.
- **Annex C — Accessibility:** consider when accessibility requirements, user groups, assistive technologies or applicable obligations make the tasks relevant.
- **Annex D — Security:** consider when security risks, controls, assurance or regulatory/contractual requirements need the added tasks and Work Product content.
- **Annex E — Deployment packages:** use as implementation guidance when packaging selected practices for a VSE.

AISDF may also add Project-specific controls. Record source, applicability, rationale and relationship to the ISO base; do not silently remove ISO elements.

## 8. BETA limitations and safe use

- AISDF is **BETA**. Role/task specifications, workflow contracts, Work Product definitions, metadata, installation/update mechanics and release evidence are still evolving.
- The repository contains Draft Work Product prototypes. Their existence does not mean they are approved production templates. Check the current [Master Roadmap](../roadmap.md) and prototype review record before use.
- Formora Core/Document/Spreadsheet specifications are adopted as Draft working contracts. Validate only capabilities actually supported; disclose checks not run and preserve unknown content.
- There is no claim that AISDF installation, a generated document, or a passing schema check establishes ISO conformity or certification.
- Installation/update is User-initiated. Inspect, plan, protect Project-owned content, compare revisions, validate and report. Never overwrite Project configuration, Context, Work Products, source code or human edits blindly.
- Human approval, customer acceptance, signatures, baseline decisions and independent verification cannot be simulated by AI.

## 9. Related references

- [AISDF Framework Entry Point](../AISDF.md)
- [Repository README and install/update prompts](../README.md)
- [Master Roadmap](../roadmap.md)
- [ISO Base and Traceability](../architecture/iso-base-and-traceability.md)
- [Role Model and Collaboration Workflow](../architecture/role-model-and-collaboration-workflow.md)
- [Software Lifecycle and Delivery Architecture](../architecture/software-lifecycle-and-delivery.md)
- [Work Product Catalogue and ISO Mapping](../architecture/work-product-catalogue-and-iso-mapping.md)
- [Project Adoption and Workspace Structure](../architecture/project-adoption-and-structure.md)
