# AISDF — Framework Entry Point

## Purpose

AISDF is an AI Operating Framework for Software Project Development. It defines how humans and AI collaborate across Project Management, software engineering, work-product management, verification, and governance.

AISDF develops specification and usability together. It is designed to provide usable initial guidance and draft work products early, then improve through feedback and evidence from real Project use.

It is primarily a repository-distributed set of structured specifications, role definitions, process guidance, workflows, governance rules, and work-product definitions. It is not centered on a mandatory installer, CLI, or executable Project runtime.

## Foundation and ISO base

ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile*, is the base for AISDF's software Project Management and Software Implementation coverage. AISDF retains traceability to the full standard structure, including clauses, roles, work products, tools, and Annexes A–E. AISDF may add further capabilities, but must not silently remove ISO-derived elements.

Project tailoring records applicability and rationale; it does not delete the element from the Framework baseline. The standard's stated profile scope and the distinction between main-body requirements and informative annex guidance must remain visible. AISDF does not claim conformity or certification solely from this architecture.

See:
- [Foundation and Scope](architecture/foundation-and-scope.md)
- [ISO Base and Traceability](architecture/iso-base-and-traceability.md)

## Operating principles

1. Human authority remains explicit: AI does not infer approval from discussion, silence, or stored text.
2. AI work is bounded by assigned role, delegated authority, Project Context, and applicable workflow.
3. User intent is interpreted before choosing an answer, advice, review, discussion, or action.
4. Project Context and governed Work Products are shared across role access paths.
5. Work-product changes are traceable and must preserve human edits and Project-owned information.
6. Framework updates must not overwrite Project configuration, Project Context, Work Products, source code, or other Project-owned data.
7. Unknown requirements and external contracts remain explicit; do not invent them.
8. Installation and update are initiated by an explicit User request.
9. The canonical Repository is the Framework source; each adopting Project maintains a revision-identified local snapshot.

## Role operating model

AISDF uses a hybrid model:

- **PM-centric coordination:** the User can work through the Project Manager for planning, delegation, coordination, and Project oversight.
- **Direct role access:** the User can address a specialist role directly, such as BA, SA, UX/UI, DEV, or QA.
- **Shared governance:** both paths use the same Project Context, Work Products, Decisions, Workflow, and Governance. Direct access does not bypass controls or traceability.

A role definition is expected to specify its identity, responsibilities, authority, knowledge, inputs, questions, activities, outputs, quality criteria, and handoffs. One AI may perform multiple roles, but role context and authority must remain distinct; independent review should be used where required.

## Intent understanding

The Framework distinguishes the subject of a message from the action the User intends. Relevant intent classes include inquiry, action request, advice request, review request, information/context, decision/approval, and discussion/exploration. A message may contain more than one intent.

Questions receive answers rather than automatic Work Product creation. Advice presents options without deciding for the User. Action requests require prerequisite and authority checks. High-impact ambiguity requires clarification. Approval must identify the exact item and confirm the approver's authority.

## Project methods

AISDF retains the ISO Basic profile as its base and supports appropriate tailoring and extensions. Projects may use Agile, Waterfall, iterative, incremental, evolutionary, or hybrid approaches as suitable to their context. Tailoring must remain traceable and must not silently remove base elements.

## Project workspace and adoption

An adopting Project separates:
- `.aisdf/framework/`: revision-identified Framework snapshot;
- `.aisdf/config/`: Project-owned Framework configuration and tailoring;
- `.aisdf/metadata/`: installation revision and update history;
- `.context/`: durable Project facts, architecture, constraints, decisions, and discovery;
- `document/`: Project-owned Work Products shared by humans and AI.

New Projects receive suitable initial Context and draft Work Products. Existing Projects are first inspected and documented in Context; substantial new Work Products are created when requested. Framework updates occur only when the User explicitly asks, and protect Project-owned content.

See [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md).

## Work products and collaboration

Human and AI collaborators work against shared Project Work Products with traceable changes. Governance distinguishes editing, reviewing, approving, and baselining authority. AI reads the latest repository state before continuing and preserves human changes. File creation or task completion markers do not by themselves imply approval or baselining.

## Formora boundary

Formora is a separate Project and the designated editor/specification owner for XML-based Work Product formats. AISDF consumes Formora's published format specifications and, when actually available, its API contracts. Specification-based XML integration and API-based integration are both supported; neither API availability nor a file schema, extension, or endpoint is assumed before Formora defines it. Both paths must preserve compatible behavior and version validation.

## Scope boundary

AISDF defines the operating Framework and its Work Product requirements. It does not define a competing XML format, duplicate Formora's schemas, or assume a particular editor implementation. Detailed specifications are added through explicit decisions and verified Project evidence.
