# AISDF Architectural Decision Register

This register captures the architectural direction agreed for the new AISDF baseline. It is not a substitute for detailed specifications or Project-specific approval records.

## DEC-001 — AI Operating Framework

AISDF is an AI Operating Framework for Software Project Development. It defines how AI roles collaborate with humans, execute project processes, manage work products, and follow governance. It is not centered on an installer, CLI, or additional runtime tool.

## DEC-002 — Hybrid AI Role Operating Model

Adopt both PM-centric orchestration and direct specialist-role access. Both paths share Project Context, Work Products, Decisions, Workflow, and Governance. Direct access does not bypass workflow controls, authority, or traceability.

## DEC-003 — User Intent Understanding

Interpret what the user wants the AI to do, not only the topic mentioned. Recognize inquiry, action request, advice request, review request, information/context, decision/approval, and discussion/exploration. Multiple intents may coexist. Apply the corresponding response, prerequisite, authority, and clarification rules.

## DEC-004 — Methodology Tailoring

Do not mandate one project methodology. Support Agile, Waterfall, iterative, incremental, and hybrid approaches, tailored to Project context.

## DEC-005 — Formora as Separate Format Owner

Formora is a separate Project and owns XML-based file-format specifications. AISDF must follow published Formora specifications and must not create a competing format or duplicate schemas.

## DEC-006 — Hybrid Formora Integration

Support specification-based XML integration and API-based integration when Formora publishes an API. Do not assume APIs, schemas, extensions, or endpoints before they are defined. Validate compatibility and preserve equivalent work-product behavior across integration paths.

## DEC-007 — Project Data and Update Separation

Separate Framework-managed definitions, Project customization, and Project-owned work products. Framework updates must preserve Project customization, human edits, and generated work products. Changes require appropriate traceability and governance.

## DEC-008 — Human Authority and Governed Collaboration

Human direction, decisions, and approvals remain explicit. AI acts within assigned role and delegated authority. Work-product governance distinguishes editing, review, approval, and baselining; direct role access cannot bypass these controls.

## Open details

Role catalog, authority matrix, component specifications, process/workflow definitions, work-product catalog, lifecycle transitions, traceability model, quality criteria, adoption/update procedure, and Formora contract details remain to be designed and validated. No unresolved detail is silently treated as decided.
