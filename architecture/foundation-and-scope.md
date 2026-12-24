# AISDF Foundation and Framework Scope

**Status:** Agreed foundation direction; detailed specifications are developed incrementally.
**Baseline:** AISDF clean-start architecture, extended by DEC-009 onward.

## 1. Purpose

AISDF is an AI Operating Framework for Software Project Development. It defines how humans and AI collaborate to plan, engineer, manage, verify, and govern software projects through shared context and work products.

AISDF is designed to make both the framework specification and its practical use evolve together. The Framework should provide useful initial documents and operating guidance early; evidence from actual Project use is then fed back into controlled Framework improvements.

AISDF is primarily a structured, repository-distributed set of specifications, role definitions, process guidance, workflow rules, governance rules, and work-product definitions. It is not defined as a mandatory executable runtime, installer, or CLI.

## 2. Design goals

1. **Usable from the start:** a consuming AI can read the Framework and establish a usable Project workspace with minimal user setup.
2. **Human-directed collaboration:** the User directs work and retains decisions and approvals that require human authority.
3. **Shared work products:** AI creates initial work products; humans can edit them directly; AI reads the current files and continues from their current state.
4. **Reliable Project context:** Project facts, architecture, constraints, and decisions are maintained separately from Framework definitions and work products.
5. **Safe Framework evolution:** users explicitly request installation or update; updates preserve Project-owned content and customization.
6. **Standards traceability:** the ISO/IEC 29110-5-1-2:2025 Generic Basic profile is the process and work-product base, with explicit traceability and controlled extensions.
7. **Tailoring without silent omission:** Project-specific applicability can be recorded, but ISO-derived elements are not silently deleted from the Framework baseline.
8. **Methodology flexibility:** Projects can tailor lifecycle practices while preserving the applicable base requirements and traceability.

## 3. Framework scope

AISDF defines and governs these capability areas:

- Framework identity, principles, scope, terminology, and architecture.
- Human and AI roles, responsibilities, authority, and handoffs.
- User-intent interpretation and governed action selection.
- Project Management (PM) and Software Implementation (SI) process guidance.
- Process activities, tasks, workflow states, gates, and dependencies.
- Project context and decision management.
- Work-product definitions, ownership, lifecycle, quality criteria, and traceability.
- Planning, task execution, monitoring, assessment, corrective action, and closure.
- Requirements, architecture/design, construction, integration, testing, and product assembly.
- Verification, validation, quality, risk, security, accessibility, and other applicable extensions.
- Framework distribution, installation, revision identification, adoption, and update safeguards.
- ISO profile coverage and extension mapping.
- Tool and external-framework integration boundaries, including the separate Formora ownership boundary.

Detailed role catalogues, task specifications, templates, and acceptance criteria are separate specifications and must not be assumed complete merely because a capability is listed here.

## 4. ISO/IEC 29110-5-1-2:2025 as the base

AISDF uses ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile*, as its base for the software project management and implementation process model and associated roles and work products.

The base includes the standard's full applicable structure:
- Clauses 1–5: scope, references, terminology, conventions, and profile overview.
- Clause 6: Project Management (PM) process.
- Clause 7: Software Implementation (SI) process.
- Clause 8: role descriptions.
- Clause 9: work-product descriptions.
- Clause 10: software tools.
- Annex A: support process.
- Annex B: additional testing tasks.
- Annex C: accessibility tasks.
- Annex D: security additions.
- Annex E: deployment packages.

The distinction between requirements in the main body and informative annex guidance must be preserved. Annexes are retained as part of the Framework's reference and extension model; their informative status must not be misrepresented as normative requirements.

### 4.1 No silent removal

The Framework must retain a traceable representation of every relevant ISO clause, process, activity, task, role, work product, tool consideration, and annex element. AISDF may add further requirements and practices.

A Project may record an element as applicable, conditionally applicable, or not applicable only through an explicit tailoring record with rationale, authority, and impact. A tailoring decision does not delete the element or its traceability from the Framework baseline.

### 4.2 Scope awareness

The cited Basic profile has a defined intended scope, including non-safety-critical software and a single product developed by a single work team in a VSE context. AISDF may support broader Project contexts through explicit extensions, but must not imply that the Basic profile by itself covers every such context.

When Project characteristics fall outside the profile's stated scope, AISDF must identify the boundary, retain the base mapping, and identify additional standards, controls, or engineering practices that may be needed. Safety-critical applicability must not be inferred from this profile.

### 4.3 Copyright and evidence

AISDF documentation should identify the standard and cite clause/annex identifiers and concise original summaries. It must not reproduce substantial copyrighted ISO text, tables, or templates in the AISDF repository without the required permission.

Architecture-level mapping is not proof of conformity, certification, or successful implementation. Any conformity claim requires a separate evidence-based assessment against the applicable requirements and the relevant conformity criteria.

## 5. Extensions

AISDF may extend the base with additional roles, workflows, controls, work products, or practices where justified by Project needs or other standards.

Every extension should state:
- its purpose and source or rationale;
- whether it supplements or changes how a base element is performed;
- affected ISO clauses, tasks, roles, and work products;
- dependencies and compatibility implications;
- ownership, authority, and verification criteria.

An extension must not silently replace or erase a base element. If an extension changes execution, the relationship and retained base coverage must remain explicit.

## 6. Operating model

The Framework supports:
- PM-centric coordination and direct specialist-role access;
- human-led decisions and AI work within delegated authority;
- Agile, Waterfall, iterative, incremental, evolutionary, and hybrid approaches as appropriate to the Project;
- shared Project Context, Decisions, Workflow, Governance, and Work Products;
- both newly created Projects and existing Projects adopting AISDF.

The detailed operating and folder model is specified in [Project Adoption and Workspace Structure](project-adoption-and-structure.md).

## 7. Formora collaboration and work domains

AISDF uses Formora as the primary native format for shared Project Work Products from the outset, with exactly two primary file types: Document (`.fdoc`) and Sheet (`.fsheet`). Document is used for narrative/document-oriented artifacts; Sheet is used for structured Project data such as tasks, backlogs, timelines, schedules, traceability, test records, and resource allocation where supported by the adopted specification. Gantt and Kanban are views over Sheet data, not separate file types. Formora owns the XML file-format specifications and the Human-facing Application Editor. AI reads and modifies the XML files directly; Human users View/Edit the same files through the Application. The Application is not an AI dependency, and AI file operations do not require a Formora API, SDK, MCP server, or runtime. Formora has no document lifecycle. Any Project task, review, approval, or baseline governance is defined by AISDF/Project processes.

AISDF adopts the current published Formora Core, Document, and Sheet specifications as its working contract even while they remain Draft; Formora completion is not a prerequisite for AISDF adoption or use. The reviewed 1.0.0 specifications were Draft and not release-ready at the AWR-045 reference revision (`52229cd2fa1165c83e96078c52efc66925a03cc3`). Alternative formats and conversion are future interoperability capabilities, not primary Work Product output formats. AISDF must follow the exact available specification, label Draft compatibility, avoid claiming full conformance from partial schema validation, preserve unknown content and identifiers, and refuse lossy rewrites when safe preservation cannot be demonstrated. Markdown remains acceptable when external repository/tool conventions require it; it is not the primary shared Work Product format.

AISDF distinguishes two work domains:
- **Project Work Management:** delivery tasks assigned to Project roles/people, represented by Project plans, schedules, status, and Work Products (normally in `document/`).
- **Framework Execution Work:** the AI's own execution plan, progress, and validation record for Framework/repository tasks, kept in private `.workspace/` and not treated as Project Work Products.

See [DEC-015 and DEC-016](../decisions/DECISIONS.md) and [Project Adoption and Workspace Structure](project-adoption-and-structure.md).

## 8. Out of scope

AISDF does not:
- replace human authority or customer/management approval;
- require a specific AI provider, model, editor, source-control product, or executable runtime;
- create or own Formora's XML formats, schemas, or API contracts;
- require AI to use the Formora Application or a Formora API/SDK/MCP/runtime to access the shared XML files;
- treat conversation history as the only durable record of Project state;
- authorize overwriting Project-owned files during installation or update;
- claim ISO conformity solely because a Project uses AISDF.

## 8. Foundation acceptance criteria

The Foundation is ready for detailed component design when:
- scope and boundaries are explicit;
- ISO base coverage and no-silent-removal rules are documented;
- extension and tailoring semantics are defined;
- Framework, Project Context, and Work Product ownership are distinguishable;
- the three adoption scenarios are supported by the architecture;
- unresolved implementation details remain visibly open rather than being treated as approved contracts.
