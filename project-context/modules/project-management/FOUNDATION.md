# Project Management — Module Foundation

PM-FND-001 | v0.1.0 | Draft — Pending Owner Review | Phase 04
Module ID: project-management (proposed v0.1.0 release, not published)
Parent: [Framework Foundation](../../foundation/FOUNDATION.md), [ARC-002](../../architecture/MODULE_ARCHITECTURE.md), [ARC-003](../../architecture/MODULE_CONTRACT.md)
Reference: [ISO Mapping](../ISO_MAPPING.md), [Document Publishing](../../architecture/DOCUMENT_PUBLISHING.md), DEC-034/040–043

## 1. Definition and Vision

PM is an independently usable domain for Human-led, AI-assisted planning, monitoring, decisions, risk/change control and delivery evidence. Vision PM-VIS-001: ให้บุคคลและทีมสามารถบริหาร Software Project ด้วยการพูดคุยกับ AI และตรวจสอบข้อมูลจริงจาก Repository ได้ โดยลดงานเอกสารซ้ำและมองเห็นสถานะของงานอย่างต่อเนื่อง

## 2. Mission

- PM-MSN-001 Translate Human intent into traceable project goals, scope, plans and work records.
- PM-MSN-002 Maintain an accurate, reviewable account of progress, risks, issues, decisions and changes.
- PM-MSN-003 Support planning and oversight aligned with relevant ISO Basic profile PM guidance without imposing a development methodology.
- PM-MSN-004 Produce usable views for developers, BA, stakeholders and formal delivery from the same approved records.
- PM-MSN-005 Protect Project ownership, Human authority and independent use; adapt to project policies.

## 3. Objectives and proposed success criteria

| ID | Objective | Evidence of success |
|---|---|---|
| PM-OBJ-001 | Establish intent and boundaries | Plan links actual agreement/objectives/scope/deliverables and identifies missing inputs |
| PM-OBJ-002 | Plan work realistically | Roadmap, milestones, tasks, owners, estimates/resources and schedule are traceable to plan; cost/effort where applicable |
| PM-OBJ-003 | Maintain visibility | Actual progress/status vs planned work, deviations and reasons are recorded without invented progress |
| PM-OBJ-004 | Control risks and corrective action | Risks, issues, responsible actions and follow-up are tracked to disposition |
| PM-OBJ-005 | Control changes | Impact, rationale, approval and baseline history are recorded; change does not silently alter commitments |
| PM-OBJ-006 | Support coordination and closure | Review commitments, delivery and genuine acceptance evidence can be retrieved |
| PM-OBJ-007 | Maintain quality/version oversight | Planned checks and controlled versions/deliverables are traceable; no claim of technical testing absent evidence |
| PM-OBJ-008 | Enable independent use | PM-only project can plan/track work with optional unresolved RE/SA IDs |
| PM-OBJ-009 | Publish consistent documents | Affected configured HTML/XLSX/DOCX regenerated from canonical Markdown and validated; stale exports reported |
| PM-OBJ-010 | Support tailoring and AI continuity | New session resumes from repository; solo/team, method and authorized delegation configurable |

## 4. Scope and capability proposals

P0 (initial pilot, lightweight): initiation and agreement intake; objectives/scope/deliverables; stakeholder/role mapping; plan/roadmap/milestones/tasks; basic scheduling/estimation/effort/resource/cost evidence; progress; risks/issues/corrections; decisions/review commitments; change impact and approval; reporting; delivery/acceptance and closure; version/quality oversight. PM.O1–O7 mapping in MAP-001. No default requirement to use Scrum, waterfall or sprint terminology. Roadmap, backlog and Kanban views are optional representations, not independent copies of source data. P1: advanced resource/capacity, budget forecasting, KPI and dashboards beyond basic views. Future: portfolio, program, external tools.

Candidate work products: Project Plan (including agreement references and delivery instructions), progress status record, meeting/review record, correction register, change request, acceptance record, validation evidence; Project-specific agreement is supplied or drafted for review, never fabricated as approved. Framework additions: individual objective/milestone/task/risk/issue/decision records and generated roadmap/status views. Consolidate small-project work products where semantics/traceability remain intact; exact IDs, required fields and lifecycle in PM Specification. Avoid duplicate authoritative task register and plan table. ISO work products may be logically represented by multiple Markdown records plus a generated consolidated deliverable.

## 5. Principles

PM-PRN-001 Human owns scope, commitments and approval. AI may create routine records within delegated scope, never forge approval or report completion without evidence.
PM-PRN-002 Methodology independent: map project lifecycle and vocabulary; iterative updates rather than mandated sequential phases.
PM-PRN-003 Evidence over assumptions: distinguish planned, estimated, actual and unknown values; record source and time.
PM-PRN-004 Independent domain: PM owns management records, not software requirement truth, architecture or technical implementation; optional IDs only.
PM-PRN-005 Proportionate documentation: preserve ISO-inspired outcome/evidence, allow tailoring with rationale; use minimum practical structure.
PM-PRN-006 Single source/multiple views: canonical Markdown records and Mermaid; regenerate affected configured deliverables; do not edit generated output as truth.
PM-PRN-007 Preserve baselines, signatures, decision history and user files. Project template/approval policy cannot override Core safety.
PM-PRN-008 Collaborative continuity: persist actual progress and open questions, coordinate concurrent writers/ID assignment, inspect changes before edit.

## 6. Roles and interaction

Map ISO PM roles in §6.3 (customer, project manager, technical leader, work team) to actual people/authorized organizational roles. One person can hold multiple roles in a solo project; distinguish decision authority and reviewer where applicable, never claim independence when absent. AI helps draft plans, propose breakdown/estimates, assess risks, update based on actual evidence, render and validate; not the accountable approver. Project defines routine delegation vs consequential approval, bounded by Core. Example conversation: Human asks to move milestone → AI inspects current approved plan and affected tasks → proposes impact → obtains applicable approval → edits canonical records → regenerates affected views → reports validation/failures. No automatic changes to RE even if referenced.

## 7. Non-goals

PM-NGL-001 Does not create or approve RE requirements, software architecture, implementation or test results.
PM-NGL-002 No mandatory other Domain Module, external tracker, database or AI provider.
PM-NGL-003 No automatic approval, scheduling promises, invented metrics or irreversible changes.
PM-NGL-004 No formal ISO conformity or certification claim from Foundation or generated files.
PM-NGL-005 No enterprise portfolio or full financial/HR management in pilot.
PM-NGL-006 No manual synchronization of parallel authoritative documents or generated files treated as independent truth.

## 8. Customization and outputs

Project may select methodology, roles, task status, workflow, approval matrix, reporting frequency, optional views, fields, styles and output templates within contract. Required evidence cannot be silently removed if claiming alignment. Markdown + JSON metadata is canonical, Mermaid source permitted; HTML audience views and XLSX/DOCX submissions generated per common publishing design. Roadmap graph/time estimates derive from known milestone/task records; unknown dates are shown as unknown. Customize header/footer, branding, typography, tables, sections and formats independently of content. Exact mapping/layout and tooling deferred. Signed/issued deliverables are immutable snapshots; working exports follow current revision.

## 9. Review and validation

Foundation decisions pending: exact artifact granularity, naming/prefixes, baseline vs living plan, lifecycle transitions, acceptance/authority matrix, default output sets per work product. Proposed pilot criteria: standalone PM; conversation creates/updates task and roadmap with evidence; risk/change handling; resume session; approved baseline and closure history; all required current outputs consistent; customized template without data change. No actual Module implementation or test performed. Version 0.1.0 initial draft.
