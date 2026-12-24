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

Define expected Work Products, ownership, lifecycle, quality criteria, traceability, and change controls. Support collaboration by humans and AI on the same artifacts. Keep Framework-managed definitions, Project configuration, Project Context, and Project-owned Work Products separate. Preserve human changes during Framework updates.

### 5.7 Formora integration

Formora is a separate Project and owns the XML-based format specifications and any API contracts it publishes. AISDF may integrate by reading/writing XML according to those specifications or by calling published APIs when available. Validate format/API versions and maintain equivalent Work Product meaning across integration paths. Do not invent schemas, extensions, endpoints, or API availability.

## 6. Conceptual interaction flow

`User Message → Intent Understanding → Governance & Authority → Role Orchestration → Process/Workflow → Work Product and Context → Verification / Response`

The selected role works with shared Project Context and Work Products under the same Workflow and Governance rules regardless of whether the role was reached through PM or direct access.

## 7. Work-product lifecycle

A candidate lifecycle for detailed design is: Initiated → Draft → In Review → Verified → Approved → Baselined. Exact states, transition authority, and change-request rules must be specified and tailored before adoption by a Project; this overview does not establish a universal mandatory lifecycle.

## 8. Separation of concerns

- AISDF owns Framework definitions, role/process/workflow definitions, governance guidance, and Work Product requirements.
- Each consuming Project owns its Context, configuration, tailoring, decisions, and Work Product content.
- Formora owns its file-format specifications, schemas, serialization behavior, and published API contracts.
- Git provides repository history and collaboration controls where selected by the Project; it does not replace Work Product semantics or approval governance.

## 9. Open specification work

Detailed design remains for component interfaces; role catalogue and authority matrix; process/task definitions; Work Product catalogue and lifecycle transitions; task status and schedule/board synchronization; traceability and review criteria; Framework manifest and revision compatibility; installation/update conflict handling; detailed ISO element mapping; and evidence-based verification/conformity criteria.
