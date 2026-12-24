# AISDF Architecture Overview

**Status:** agreed architectural baseline; detailed component specifications remain to be developed.

## 1. System intent

AISDF is an AI Operating Framework for Software Project Development. It governs how AI roles and humans collaborate across the software project lifecycle. The framework is primarily expressed as structured instructions, role definitions, process guidance, workflow rules, governance, and work-product definitions—not as a mandatory executable runtime.

## 2. Architectural capabilities

### 2.1 Intent understanding

Interpret the user's intended interaction before selecting a response or execution path. Separate message topic from requested action. Support inquiry, action, advice, review, information/context, decision/approval, and discussion/exploration; allow multiple intents in one message. Apply authority, prerequisite, and ambiguity checks before consequential actions.

### 2.2 Hybrid role operating model

Provide both PM-centric orchestration and direct specialist-role access. Both access paths share Project Context, Work Products, Decisions, Workflow, and Governance. Direct role access must not bypass workflow controls, authority boundaries, or traceability.

### 2.3 Role system

Roles define identity, responsibilities, authority, knowledge, inputs, questions, activities, outputs, quality criteria, and handoffs. Multiple roles may be performed by one AI while keeping their contexts and authorities distinct. Independent review is required where the applicable governance calls for it.

### 2.4 Process and workflow system

Support tailored Agile, Waterfall, iterative, incremental, and hybrid approaches. Processes describe repeatable practices and controls; workflows coordinate role handoffs, states, decisions, and work-product transitions. No single methodology is imposed on every Project.

### 2.5 Shared Project context and governance

Maintain a common source of Project context, decisions, constraints, and authority for every role. Human direction and approval remain explicit. Role routing cannot create or imply approval.

### 2.6 Work-product management

Define expected work products, ownership, lifecycle, quality criteria, traceability, and change controls. Support collaboration by humans and AI on the same artifacts. Keep Framework-managed definitions, Project customization, and Project-generated work products separate. Preserve human changes during Framework updates.

### 2.7 Formora integration

Formora is a separate Project and owns the XML-based format specifications and any API contracts it publishes. AISDF may integrate by reading/writing XML according to those specifications or by calling published APIs when available. Validate format/API versions and maintain equivalent work-product meaning across integration paths. Do not invent schemas, extensions, endpoints, or API availability.

## 3. Conceptual interaction flow

`User Message → Intent Understanding → Response / Action Decision → Role Orchestration → Governed Execution → Verification / Response`

For execution, the selected role works with shared Project Context and Work Products under the same Workflow and Governance rules regardless of whether the role was reached through PM or direct access.

## 4. Work-product lifecycle

A candidate lifecycle for detailed design is: Initiated → Draft → In Review → Verified → Approved → Baselined. Exact states, transition authority, and change-request rules must be specified and tailored before adoption by a Project; this overview does not establish a universal mandatory lifecycle.

## 5. Separation of concerns

- AISDF owns operating rules, role/process/workflow definitions, governance guidance, and work-product requirements.
- Each consuming Project owns its context, tailoring, decisions, and work-product content.
- Formora owns its file-format specifications, schemas, serialization behavior, and published API contracts.
- Git provides repository history and collaboration controls where selected by the Project; it does not replace work-product semantics or approval governance.

## 6. Open specification work

The following require subsequent design and validation: detailed component boundaries; role catalog and role authority matrix; process/workflow definitions; work-product catalog and lifecycle transitions; traceability and review criteria; Project adoption/update safeguards; Formora schema and API version negotiation once Formora publishes its contracts; and verification criteria for real Project use.
