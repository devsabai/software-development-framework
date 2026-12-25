# AISDF Architecture Overview

**Status:** Foundation and high-level component architecture agreed; detailed component specifications remain to be developed.

## 1. System intent

AISDF is an AI Operating Framework for Software Project Development. It governs how AI roles and humans collaborate across the software Project lifecycle. The Framework is primarily expressed as structured instructions, role definitions, process guidance, workflow rules, governance, and Work Product definitions—not as a mandatory executable runtime.

AISDF develops specification and practical usability together. It should provide a useful starting point early and improve through evidence from real Project use.

## 2. Foundation and base

ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile*, is the base for AISDF's software Project Management and Software Implementation process coverage. The Framework retains traceability to the standard's clauses, roles, work products, tool considerations, and Annexes A–E. AISDF may add extensions but must not silently remove base elements.

Project applicability and tailoring are recorded with rationale; they do not erase the corresponding Framework mapping. The standard's scope boundaries and informative annex status remain explicit. High-level architecture is not a conformity assessment.

See [Foundation and Scope](foundation-and-scope.md) and [ISO Base and Traceability](iso-base-and-traceability.md).

## 3. Component architecture

AISDF comprises cooperating specification components:

1. Framework Foundation and Scope
2. Intent Understanding
3. Governance and Authority
4. Role System and Orchestration
5. Process and Workflow System
6. Project Context and Decision Management
7. Work Product Management
8. Planning and Project Control
9. Software Engineering
10. Quality, Verification, Validation, and Traceability
11. Standards and Extension Mapping
12. Framework Lifecycle and Distribution
13. Tools and External Integrations

These components share Project Context, Decisions, Work Products, Workflow, and Governance. PM-centric coordination and direct specialist access use the same shared state and controls.

See [Component Architecture](component-architecture.md) for responsibilities, dependencies, and open interfaces.

The proposed [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md) describes the shared Core lifecycle, Project-based/SaaS/Managed Service variants, Conditional Extensions, and lifecycle quality gates. It remains a proposal pending User approval; it does not yet change the agreed Foundation or Decision Register.

The proposed [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md) inventories the ISO Basic-profile Work Products and informative-annex additions, and defines AISDF's Human-AI collaboration, role, traceability, and delivery mapping. It remains a proposal pending User review.

The proposed [Priority Work Product Definitions and Role Responsibility Mapping](priority-work-product-definitions.md) details the initial five priority Basic-profile Work Products (Agreement, Project Plan, Requirements Specification, Software Design, and Traceability Record), including content, role authority, review criteria, handoffs, and Formora capability boundaries. It remains a proposal pending User review.

## 4. Project adoption and workspace

AISDF supports three adoption scenarios:
- new Project with no existing workspace;
- existing Project without AISDF, where discovery precedes Work Product generation;
- existing AISDF Project where the User explicitly requests a Framework update.

The target Project structure separates the revision-identified Framework snapshot (`.aisdf/framework/`), Project configuration (`.aisdf/config/`), installation metadata (`.aisdf/metadata/`), Project Context (`.context/`), and collaborative Work Products (`document/`).

The canonical Repository remains the source of Framework revisions. Installation and update are explicit User-initiated operations. Updates protect Project configuration, Context, Work Products, source code, and human edits.

See [Project Adoption and Workspace Structure](project-adoption-and-structure.md).

## 5. Architectural capabilities

### 5.1 Intent understanding

Interpret the User's intended interaction before selecting a response or execution path. Separate message topic from requested action. Support inquiry, action, advice, review, information/context, decision/approval, and discussion/exploration; allow multiple intents in one message. Apply authority, prerequisite, and ambiguity checks before consequential actions.

### 5.2 Hybrid role operating model

Provide both PM-centric orchestration and direct specialist-role access. Both access paths share Project Context, Work Products, Decisions, Workflow, and Governance. Direct role access must not bypass workflow controls, authority boundaries, or traceability.

### 5.3 Role system

Roles define identity, responsibilities, authority, knowledge, inputs, questions, activities, outputs, quality criteria, and handoffs. Multiple roles may be performed by one AI while keeping their contexts and authorities distinct. Independent review is required where the applicable governance calls for it.

### 5.4 Process and workflow system

Retain the ISO-based PM and SI process model as the base. Support tailored Agile, Waterfall, iterative, incremental, evolutionary, and hybrid approaches. Processes describe repeatable practices and controls; workflows coordinate role handoffs, states, decisions, and Work Product transitions.

### 5.5 Shared Project Context and governance

Maintain a common source of Project context, decisions, constraints, and authority for every role. Human direction and approval remain explicit. Role routing cannot create or imply approval.

### 5.6 Work Product management

Define expected Work Products, ownership, quality criteria, traceability, and change controls. Support collaboration by humans and AI on the same underlying files. AISDF adopts Formora as its primary native Work Product format from the outset, with exactly two primary file types: Document (`.fdoc`) for narrative/document-oriented artifacts and Sheet (`.fsheet`) for structured project data. Tasks, backlogs, timelines, schedules, traceability, test records, and resource data belong in Sheet where supported by the adopted specification; Gantt and Kanban are views over Sheet data, not separate file types. AI reads and writes the XML files directly, while Human users View/Edit the same files through the Formora Application. The shared file is the content source of truth.

Keep Framework-managed definitions, Project configuration, Project Context, Project Work Products, and Framework Execution Work separate. Preserve human changes during Framework updates. Project Work Product governance (including any task status, review, approval, or baseline controls) is owned by AISDF/Project workflow, not by Formora.

### 5.7 Formora file integration

Formora is a separate Project that owns its XML-based file-format specifications and the Formora Application Editor. The Application is for Human View/Edit only and has no document lifecycle. AI/AISDF accesses the files directly according to the published Formora specifications; AI file operations do not require the Formora Application, API, SDK, MCP server, or runtime. Do not assume or invent schemas, extensions, attributes, or behaviors beyond the applicable specification.

AISDF adopts the current published Formora Core/Document/Sheet specifications as its working contract even while Draft; Formora completion is not a prerequisite for AISDF adoption or use. The reviewed 1.0.0 specifications were Draft and not release-ready at the AWR-045 reference revision (`52229cd2fa1165c83e96078c52efc66925a03cc3`). Alternative formats and conversion are future interoperability capabilities, not primary Work Product output formats. Until normative specifications and preservation-capable write behavior are available, AISDF must apply explicit Draft compatibility gates, report validation limits, preserve IDs/references/order/unknown content, detect stale writes, and refuse lossy updates. See DEC-015 and the adoption specification.

## 6. Conceptual interaction flow

`User Message → Intent Understanding → Governance & Authority → Role Orchestration → Process/Workflow → Work Product and Context → Verification / Response`

The selected role works with shared Project Context and Work Products under the same Workflow and Governance rules regardless of whether the role was reached through PM or direct access.

## 7. Project Work Product governance

A candidate governance lifecycle for Project Work Products (owned by AISDF/Project processes, not Formora) is: Initiated → Draft → In Review → Verified → Approved → Baselined. Exact states, transition authority, and change-request rules must be specified and tailored before adoption by a Project; this overview does not establish a universal mandatory lifecycle. Formora itself provides no lifecycle.

## 8. Separation of concerns

- AISDF owns Framework definitions, role/process/workflow definitions, governance guidance, and Work Product requirements.
- Each consuming Project owns its Context, configuration, tailoring, decisions, and Work Product content.
- Formora owns its file-format specifications, schemas, serialization behavior, and published API contracts.
- Git provides repository history and collaboration controls where selected by the Project; it does not replace Work Product semantics or approval governance.

## 9. Open specification work

Detailed design remains for component interfaces; role catalogue and authority matrix; process/task definitions; Work Product catalogue and lifecycle transitions; task status and schedule/board synchronization; traceability and review criteria; Framework manifest and revision compatibility; installation/update conflict handling; detailed ISO element mapping; and evidence-based verification/conformity criteria.
