# AISDF Component Architecture

**Status:** Foundation architecture direction; component specifications and interfaces remain open for detailed design.

## 1. Architecture overview

AISDF is organized as cooperating specification components. Components share Project Context, Work Products, Decisions, Workflow, and Governance; no role or access path owns a private competing Project state.

```mermaid
flowchart TD
    U[User / Human Authority] --> I[Intent Understanding]
    I --> G[Governance & Authority]
    G --> O[Role Orchestration]
    O --> R[Role System]
    R --> P[Process & Workflow]
    P --> W[Work Product Management]
    P --> C[Project Context & Decisions]
    W <--> C
    P --> Q[Quality, Verification & Traceability]
    F[Framework Lifecycle & Distribution] --> R
    F --> P
    F --> W
    S[ISO Base & Extension Mapping] --> P
    S --> W
    S --> Q
    T[Tools & External Integrations] <--> W
```

The diagram shows conceptual responsibilities, not a mandatory runtime call graph.

## 2. Core components

### 2.1 Framework Foundation

Owns Framework identity, purpose, scope, principles, terminology, boundaries, compatibility policy, and architecture decisions. It provides the stable vocabulary used by other components.

### 2.2 Intent Understanding

Determines what the User wants the AI to do, independently of the topic. It distinguishes inquiry, action request, advice request, review request, information/context, decision/approval, and discussion/exploration. It routes the request to an appropriate response or governed action.

### 2.3 Governance and Authority

Defines human decision rights, delegated AI authority, approval requirements, escalation, change control, and constraints. Neither a role nor an automated workflow may infer approval from silence, discussion, or the existence of a file.

### 2.4 Role System and Orchestration

Defines role identity, responsibilities, authority, knowledge, inputs, questions, activities, outputs, quality criteria, and handoffs. Supports PM-centric orchestration and direct specialist-role access under the same governance.

### 2.5 Process and Workflow System

Defines process purposes, outcomes, activities, tasks, sequencing, dependencies, entry/exit conditions, states, handoffs, and tailoring. The ISO-based PM and SI process model is retained as the base. Additional processes may be added with explicit mapping.

### 2.6 Project Context and Decision Management

Maintains durable Project facts, constraints, architecture, technology choices, assumptions, decisions, and discovery findings. It supplies a shared context to all roles. Project Context is not a replacement for detailed work products or source code.

### 2.7 Work Product Management

Defines work-product types, ownership, expected content, quality criteria, version/change history, and relationships. Work Products are durable Project records shared by humans and AI. The AI must read current files before acting and preserve human changes. Formora is the primary native file format for AISDF Work Products, with Document (`.fdocument`) for document-oriented artifacts and Spreadsheet (`.fspreadsheet`) for structured Project data such as tasks, timelines, schedules, traceability, and test records where the adopted specification supports them. A Sheet is an entity within a Spreadsheet, not a separate file type. Gantt and Kanban are AISDF views over structured data, not separate Formora file types. AI operates directly on the XML files, while Human users View/Edit the same files in the Formora Application. The file itself is the shared content source of truth. Any task/review/approval/baseline governance is owned by AISDF or the consuming Project, not by Formora. See [Formora Specification Adoption Baseline](formora-spec-adoption.md).

### 2.8 Planning and Project Control

Supports project agreement/context, feasibility and readiness, plans, estimates, resources, schedules, task breakdown, progress assessment, issue/risk handling, corrective action, and closure. It preserves the relevant ISO PM coverage while allowing Project-specific management extensions.

### 2.9 Software Engineering

Supports software initiation, requirements analysis, architecture and detailed design, construction, integration and testing, and product assembly. It preserves the relevant ISO SI coverage and allows additional engineering disciplines where required.

### 2.10 Quality, Verification, Validation, and Traceability

Defines quality criteria, review and verification evidence, validation, testing, defect handling, traceability, and coverage reporting. It links requirements, design, implementation, tests, and delivered work products as applicable.

### 2.11 Standards and Extension Mapping

Maintains the relationship between ISO clauses/tasks/roles/work products and AISDF components, Project processes, and Project work products. It also records extensions and additional standards without silently dropping base coverage.

### 2.12 Framework Lifecycle and Distribution

Defines the canonical Framework Repository, release/revision identity, Project-local Framework snapshot, installation, update, compatibility checks, change history, and safe adoption. A user request is required to install or update; a new repository revision does not silently alter a Project.

### 2.13 Tools and External Integrations

Defines integration boundaries and tool-selection guidance. Formora remains a separate Project and owns its XML file-format specifications and the Human-facing Application Editor. AI accesses and manipulates the files directly; the Formora Application, API, SDK, MCP server, and runtime are not dependencies for AI file operations. AISDF must follow the actual Formora specification and must not invent schemas or extensions. Current adopted specifications are Core 1.0.0, Document 1.0.0, and Spreadsheet 1.0.0 Draft; legacy Sheet 1.0.0 is deprecated. Write operations remain subject to explicit compatibility and preservation safeguards. See [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 3. Shared information model

The following concepts are shared across components:
- **Project Context:** facts, constraints, architecture, technology, assumptions, and discovery information.
- **Decision:** a recorded choice with rationale, authority, status, and affected scope.
- **Work Product:** a controlled Project artifact with owner, version/change history, Project-governed status/lifecycle where defined, and traceability. Formora itself does not define that lifecycle.
- **Project Work Management Task:** an actionable unit of work in the consuming Project, assigned to a Project role/person and governed through Project plans, schedules, status, dependencies, and Work Products (typically represented in `document/`).
- **Framework Execution Work:** the AI's own operational plan and step-by-step execution record for carrying out a framework/repository task. It is kept in the private `.workspace/` area and is not a Project Work Product or a Project task assigned to a delivery role.
- **Workflow:** the governed sequence and state transitions for work.
- **Authority:** who may propose, edit, review, approve, baseline, or authorize a change.
- **Framework Revision:** the exact Framework release or source revision adopted by a Project.
- **Applicability Record:** the Project's explicit rationale for applying or not applying a base or extension element.

Detailed schemas and file formats are not established by this overview. AISDF's primary Work Product formats are Formora Document (`.fdocument`) and Spreadsheet (`.fspreadsheet`). The current Formora Core/Document/Spreadsheet Draft specifications are adopted as the working contract; the former single-Sheet format is deprecated and legacy-only. Integration must follow the exact pinned revision, capability limits, and preservation safeguards in [Formora Specification Adoption Baseline](formora-spec-adoption.md). Framework Execution Work files under `.workspace/` are operational records for the AI and are separate from Project-owned Formora Work Products.

## 4. Dependency and integrity rules

1. Governance constrains every component that performs or authorizes work.
2. Roles use shared Context and Work Products; they must not maintain conflicting private status as the authoritative Project state.
3. Processes define the work sequence; Work Product Management defines the artifacts and their controls.
4. Quality and Traceability verify process/work-product relationships and completion evidence.
5. ISO Mapping references base elements and extensions without owning or rewriting the source standard.
6. Framework Lifecycle may update Framework-managed content only; it must protect Project customization, Project Context, Work Products, and source code.
7. Project-specific tailoring is recorded as Project data and cannot rewrite the canonical Framework baseline.

## 5. Component specification template

Each detailed component specification should define:
- purpose and scope;
- responsibilities and explicit exclusions;
- inputs, outputs, and shared information;
- dependencies and interfaces;
- roles and authority;
- process/workflow behavior;
- work products and quality criteria;
- ISO base traceability and extensions;
- tailoring and configuration points;
- update/compatibility impact;
- verification and acceptance criteria;
- unresolved questions.

## 6. Open architecture work

Detailed design is still required for component interfaces, role catalogue and authority matrix, process/task catalogue, work-product catalogue, workflow state models, metadata/manifest fields, revision compatibility, installation/update conflict resolution, and verification criteria. This document does not make those details canonical by implication.
