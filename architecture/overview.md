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

See [Component Architecture](component-architecture.md) for responsibilities, dependencies, and open interfaces. The proposed [Role Model and Collaboration Workflow](role-model-and-collaboration-workflow.md) specifies the PM-centric and direct-specialist collaboration paths, role authority, intent handling, handoffs, and WP.01–WP.23 accountability mapping; it remains Proposed pending User review.

The proposed [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md) describes the shared Core lifecycle, Project-based/SaaS/Managed Service variants, Conditional Extensions, and lifecycle quality gates. It remains a proposal pending User approval; it does not yet change the agreed Foundation or Decision Register.

The proposed [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md) inventories the ISO Basic-profile Work Products and informative-annex additions, and defines AISDF's Human-AI collaboration, role, traceability, and delivery mapping. It remains a proposal pending User review.

The proposed [Priority Work Product Definitions and Role Responsibility Mapping](priority-work-product-definitions.md) details the initial five priority Basic-profile Work Products (WP.02, WP.10, WP.13, WP.16 and WP.21), including content, role authority, review criteria, handoffs and Formora capability boundaries. It remains a proposal pending User review.

The proposed [Project Management and Project Control Work Product Definitions](project-management-work-product-definitions.md) defines WP.01, WP.03, WP.04, WP.07, WP.09, WP.11 and WP.12, including ISO-grounded content/states, PM task handoffs, authority boundaries and repository/backup distinctions. It remains a proposal pending User review.

The proposed [Software Implementation and Product Delivery Work Product Definitions](software-implementation-work-product-definitions.md) defines WP.05, WP.06, WP.08, WP.14, WP.15, WP.17 and WP.18, including implementation/product boundaries, conditional documentation, SI task handoffs and release assembly. It remains a proposal pending User review.

The proposed [Test, Verification and Validation Work Product Definitions](test-verification-validation-work-product-definitions.md) completes the detailed Basic Profile definitions for WP.19, WP.20, WP.22 and WP.23, distinguishing test execution, verification, validation and customer acceptance. It remains a proposal pending User review.

The [Work Product Definition Consistency Review](work-product-definition-consistency-review.md) records the cross-document review of all 23 Basic Profile Work Products. The review found complete coverage and no material contradiction requiring changes; all definitions remain Proposed pending User review.

The [WP.13 and WP.21 Template Prototype Review](work-product-template-prototype-review.md) records the first internal review and refinement of the two Draft Formora template prototypes. It does not approve the template design or authorize production use.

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

Define expected Work Products, ownership, quality criteria, traceability, and change controls. Support collaboration by humans and AI on the same underlying files. AISDF adopts Formora as its primary native Work Product format from the outset, with exactly two primary file types: Document (`.fdocument`) for narrative/document-oriented artifacts and Spreadsheet (`.fspreadsheet`) for structured Project data. A Spreadsheet contains one or more Sheets; a Sheet is not a separate primary file type. Tasks, backlogs, timelines, schedules, traceability, test records and resource data belong in Spreadsheet where supported by the adopted specification. Gantt and Kanban are AISDF views over structured data, not assumed native Formora view types. AI reads and writes the XML files directly according to the adopted specification, while Human users View/Edit the same files through the Formora Application.

Keep Framework-managed definitions, Project configuration, Project Context, Project Work Products, and Framework Execution Work separate. Preserve human changes during Framework updates. Project Work Product governance (including any task status, review, approval, or baseline controls) is owned by AISDF/Project workflow, not by Formora.

### 5.7 Formora file integration

Formora is a separate Project that owns its XML-based file-format specifications and the Formora Application Editor. The Application is for Human View/Edit only and has no document lifecycle. AI/AISDF accesses the files directly according to the published Formora specifications; AI file operations do not require the Formora Application, API, SDK, MCP server, or runtime. Do not assume or invent schemas, extensions, attributes, or behaviors beyond the applicable specification.

AISDF adopts Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f` as its current Draft working contract: Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, Repository, and Collaboration Extension 1.0.0 remain Draft. The former single-Sheet 1.0.0 format is deprecated and legacy-only. Spreadsheet formulas remain governed by Formula Language 1.0.0. Collaboration Extension 1.0.0 defines in-file suggestions and atomic human Accept/apply, but does not establish deployed Formora Application UI, authentication, authorization, or audit evidence. Formora remains not ready for normative release; independent interoperability and preservation-capable Reader/Writer evidence remain open. AISDF records and reviews exact revisions rather than automatically floating. Apply the compatibility, validation, preservation and migration rules in [Formora Specification Adoption Baseline](formora-spec-adoption.md).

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

The proposed [Work Product Template Design Specification](work-product-template-design-specification.md) maps all 23 Basic-profile Work Products to recommended native Formora or external artifact representations, defines reusable logical content patterns, and records template implementation gates and Draft-format constraints. It remains Proposed pending User review; no template files are generated by this specification.
