# Requirement Engineering — Module Foundation

RE-FND-001 | v0.1.0 | Draft — Pending Owner Review | Phase 05
Module ID: requirement-engineering (proposed v0.1.0 release, not published)
Parent: [Framework Foundation](../../foundation/FOUNDATION.md), [ARC-002](../../architecture/MODULE_ARCHITECTURE.md), [ARC-003](../../architecture/MODULE_CONTRACT.md)
Reference: [ISO Mapping](../ISO_MAPPING.md), [Document Publishing](../../architecture/DOCUMENT_PUBLISHING.md), DEC-034/040–043

## 1. Definition and Vision

RE is an independent domain for transforming customer/stakeholder needs into understandable, testable, reviewed and traceable requirements. RE-VIS-001: ให้ Human และ AI สามารถร่วมกันจัดการ Requirement ที่ชัดเจนและเปลี่ยนแปลงได้อย่างมีหลักฐาน โดยผู้เกี่ยวข้องทั้งเชิงธุรกิจและเทคนิคอ่านและตรวจสอบข้อมูลเดียวกันได้

## 2. Mission

- RE-MSN-001 Elicit and clarify genuine stakeholder needs, agreement, product boundaries and constraints.
- RE-MSN-002 Analyze, specify, classify and prioritize requirements with sources, assumptions and measurable acceptance conditions where possible.
- RE-MSN-003 Enable technical verification, customer validation, approval and controlled baselining with evidence.
- RE-MSN-004 Track changes and optional trace links without requiring PM, SA or test Modules.
- RE-MSN-005 Publish accessible stakeholder views and formal documents consistently from canonical records, with project-level tailoring.

## 3. Objectives and proposed success criteria

| ID | Objective | Evidence of success |
|---|---|---|
| RE-OBJ-001 | Capture needs | Sources, stakeholders, context, agreed scope and unresolved questions distinguish facts from assumptions |
| RE-OBJ-002 | Specify requirements | Identifiable FR/NFR and applicable constraints/business rules with clarity and testable conditions |
| RE-OBJ-003 | Maintain traceability | Customer/Agreement needs linked to software requirements; absent future targets recorded honestly |
| RE-OBJ-004 | Verify specification | Review completeness, ambiguity, contradiction, correctness, consistency and testability; record findings/corrections |
| RE-OBJ-005 | Validate and baseline | Authorized customer acceptance, review evidence, baseline and version history; no synthetic sign-off |
| RE-OBJ-006 | Control changes | Record reason, affected requirements, impact and approval; preserve prior baseline |
| RE-OBJ-007 | Maintain independent use | RE-only project handles requirements with direct/external inputs; no PM installation needed |
| RE-OBJ-008 | Deliver consistent views | HTML and configured DOCX/XLSX views reflect same selected canonical records/revisions |
| RE-OBJ-009 | Support collaboration | Solo/team role mapping, method-neutral templates, safe delegated AI; new session can resume from repository |

## 4. Scope and capability proposals

P0: product context/vision, stakeholder needs, elicitation, analysis, scope/feasibility input, requirement classification, functional/quality requirements, constraints/assumptions, business rules, acceptance criteria, priority, specification, verification, customer validation, baseline, traceability, change and impact analysis. Scope/feasibility analysis relates to product requirements; PM owns management scope/plan and resource commitments. SI.O2, SI.02 and requirements-specific portions of SI.O7/O6 mapped in MAP-001; RE is a Framework-defined domain, not an ISO standalone process. P1: optional user story/use case formats, richer modeling/prototypes, trace analysis and external tool integration. Conditional preliminary user documentation SI.02.06–07 and its baseline are explicitly outside initial implementation; if applicable, track gap or external evidence rather than claim coverage. SA, implementation, test execution and broader SI outcomes deferred.

Candidate artifacts: needs/requirement records, Requirements Specification (WP.13 informed), requirements-side Traceability Record (WP.21 partial), Verification Record, Validation Record, Change Request/evidence and approved baseline. Business rules, acceptance criteria, assumptions and clarification log may be record fields or distinct linked records depending on size; avoid duplicate authoritative SRS and requirements register. Use source evidence directly when PM absent. Do not assume actual agreement, plan, customer or technical feasibility if unavailable. Record missing prerequisite as gap, allow draft work where meaningful, block false approval/baseline. User story/use case is optional representation, not imposed method.

## 5. Principles

RE-PRN-001 Stakeholder needs and verified source evidence guide specification; AI suggestions clearly labeled, never silently become customer requirements.
RE-PRN-002 Stable requirement IDs and controlled revision, baseline and source history; never overwrite approved evidence.
RE-PRN-003 Verification and validation distinct: review quality and obtain Human/customer confirmation; passing requirement review does not prove implementation/test pass.
RE-PRN-004 Methodology independent and appropriately lightweight; preserve meaningful requirements, quality and constraints regardless of format.
RE-PRN-005 Independent domain and optional trace IDs. No foreign workflow invocation or forced design/test links to absent Modules.
RE-PRN-006 Canonical Markdown and derived views; Mermaid for suitable diagrams, not a second source of data. Report stale outputs.
RE-PRN-007 Project-defined delegation/approval and access under Core. AI not customer, independent verifier or signatory.
RE-PRN-008 Tailor explicitly; distinguish ISO guidance, Framework enhancements and project-specific policies. Never claim conformity from selective mapping.

## 6. Roles and interaction

ISO §7.3 describes SI roles; relevant RE responsibilities are customer, analyst and technical leader plus contributors/reviewers as appropriate. BA is a proposed project mapping to analyst responsibilities, not a new ISO role. One Human may hold multiple roles in a solo project; document reviewer limitations. AI facilitates elicitation, drafts requirements, detects conflict and ambiguity, proposes acceptance criteria, updates records and generates views; authorized Human confirms intended needs and approves consequential changes/baseline. Example: Human asks for login behavior → AI clarifies actors, constraints, acceptance and source → drafts requirement → reviews correctness/testability → obtains applicable approvals → updates canonical records and affected outputs. If a change affects cost/schedule, propose impact for relevant decision owner; do not update PM tasks automatically.

## 7. Non-goals

RE-NGL-001 Does not manage project schedule, budget, task execution, architecture decisions, implementation or execute tests.
RE-NGL-002 Does not require PM/SA or future Modules, central DB, external tracker or AI provider.
RE-NGL-003 Does not invent requirements, approval, test evidence or traceability.
RE-NGL-004 Does not claim full SI, WP.21 or Basic profile conformity.
RE-NGL-005 No compulsory story/use-case format or exhaustive modeling before practical use.
RE-NGL-006 No independent authoring of derived HTML/XLSX/DOCX or automatic import.

## 8. Customization and outputs

Project may define requirement categories, priority model, terminology, stakeholder roles, review process, approval matrix, templates and view/output preferences within Core rules; document tailoring rationale. Markdown canonical records with JSON metadata; Mermaid for approved requirement models where useful. Derived HTML for BA/customer, XLSX for tabular register/trace matrix, DOCX for SRS or formal delivery. All selected required outputs follow same current source snapshot, validation and style template; issued signed versions remain snapshots. External reviewer feedback is proposed change to source, not direct automatic merge.

## 9. Review and validation

Pending: exact ID/type model, data granularity, baseline grouping, requirement lifecycle, approval policy, field-level mapping to WP.13/21/22, deliverable output sets. Proposed pilot criteria: standalone RE, elicitation with unknowns, verified FR/NFR and trace, authorized validation/baseline, change preserving baseline, resume session, configured formats consistency and template customization. No implementation/test yet. Version 0.1.0 initial draft.
