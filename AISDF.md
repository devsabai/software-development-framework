# AISDF — Framework Entry Point

## Purpose

Provide an operating framework that guides AI-assisted software project development. AISDF defines roles, responsibilities, authority, processes, workflows, work-product expectations, collaboration rules, and governance. It is not an installer, CLI, or project runtime.

## Operating principles

1. Human authority remains explicit: AI does not infer approval from discussion, silence, or stored text.
2. AI work is bounded by assigned role, delegated authority, project context, and applicable workflow.
3. User intent is interpreted before choosing whether to answer, advise, review, discuss, or execute an action.
4. Project context and governed work products are shared across role access paths.
5. Work-product changes are traceable and must preserve human edits and project-owned information.
6. Framework updates must not overwrite Project customization or Project-generated work products.
7. Unknown requirements and external contracts remain explicit; do not invent them.

## Role operating model

AISDF uses a hybrid model:

- **PM-centric coordination:** the user can work through the Project Manager for planning, delegation, coordination, and project oversight.
- **Direct role access:** the user can address a specialist role directly, such as BA, SA, UX/UI, DEV, or QA.
- **Shared governance:** both paths use the same Project Context, Work Products, Decisions, Workflow, and Governance. Direct access does not bypass controls or traceability.

A role definition is expected to specify its identity, responsibilities, authority, knowledge, inputs, questions, activities, outputs, quality criteria, and handoffs. One AI may perform multiple roles, but role context and authority must remain distinct; independent review should be used where required.

## Intent understanding

The framework distinguishes the subject of a message from the action the user intends. Relevant intent classes include inquiry, action request, advice request, review request, information/context, decision/approval, and discussion/exploration. A message may contain more than one intent.

Questions receive answers rather than automatic work-product creation. Advice presents options without deciding for the user. Action requests require prerequisite and authority checks. High-impact ambiguity requires clarification. Approval must identify the exact item and confirm the approver's authority.

## Project methods

AISDF does not mandate one lifecycle or methodology. The Project selects and tailors Agile, Waterfall, iterative, incremental, or hybrid practices to its context and constraints.

## Work products and collaboration

Human and AI collaborators work against shared Project work products with traceable changes. Governance should distinguish at least editing, reviewing, approving, and baselining authority. Framework-managed content, Project customization, and Project-owned work products remain separate. Baseline changes follow the Project's approved change control.

## Formora boundary

Formora is a separate Project and the designated editor/specification owner for XML-based work-product formats. AISDF consumes Formora's published format specifications and, when actually available, its API contracts. Specification-based XML integration and API-based integration are both supported; neither API availability nor a file schema, extension, or endpoint is assumed before Formora defines it. Both paths must preserve compatible behavior and version validation.

## Scope boundary

AISDF defines the operating framework and its work-product requirements. It does not define a competing XML format, duplicate Formora's schemas, or assume a particular editor implementation. Detailed specifications are added through explicit decisions and verified project evidence.
