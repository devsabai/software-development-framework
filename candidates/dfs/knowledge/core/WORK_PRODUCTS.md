# Work products — ownership and delivery

Status: DEC-079 draft cross-domain guidance. Selected module artifact and process specifications remain authoritative. This document is a routing/catalog guide, not a new artifact schema, a new module or a validator.

## Four layers

1. Framework knowledge: roles, module process/rules, artifact specifications and blank templates in .aisdf/. Never store filled customer documents here.
2. Project-owned canonical work products: records or actual source/evidence owned by Project, governed by the selected module; use existing approved mapping. One authoritative record per stable ID/revision; references are not copies. PM and RE default roots are documents/markdown/project-management/records/ and documents/markdown/requirement-engineering/records/ respectively.
3. Derived views and deliverables: human-readable plans, registers, timeline/Gantt, matrices, reports, customer documents and approved issued snapshots composed from canonical inputs. Views are not a second source of truth. Use the existing approved output location (e.g. documents/generated/); do not create folders just to conform. If a new location is needed, agree it.
4. Optional tools: format, calculate, present, import/export or verify approved work products. See [Tooling](TOOLING.md). Tools do not own canonical facts or make decisions.

## Currently available pilot outputs

| Work product / view | Owner | Existing canonical types / deliverable composition |
|---|---|---|
| Agreement and project plan | PM | AGR, PLN, OBJ, MLS, TSK, RSK; pm-project-plan |
| Schedule, roadmap, task tracking | PM | PLN/MLS/TSK; pm-roadmap, pm-task-register |
| Progress report | PM | PRG and baseline/evidence; pm-progress-report |
| Risks and issues | PM | RSK, ISS and linked actions; pm-risk-issue-register |
| Meeting and decisions | PM | MTG, DEC; pm-meeting-decisions |
| Change, review and baseline | PM | PMC, PMV, PMB; pm-change-review |
| Delivery/acceptance record | PM | ACC; pm-acceptance (actual customer disposition only) |
| Product context, needs, requirements, business rules, SRS | RE | CTX, NED, REQ, BRL, SRS; re-specification |
| Requirement register and traceability | RE | REQ/NED/SRS references; re-requirement-register, re-traceability |
| Requirement review and changes/baseline | RE | RER, REC, REB; re-review, re-change-baseline |

Consult the selected module's ARTIFACT_SPECIFICATION.md, PROCESS_SPECIFICATION.md, VALIDATION.md and templates for the exact fields and scope. These are draft pilots; compositions are documented, not evidence that a renderer exists. A review of a Project plan or requirement is not a software-wide independent test. Proposed formats MD/HTML/XLSX/DOCX and optional PDF are delivery choices, not a required runtime.

## Implemented-pending-pilot domains (selectable with acknowledged limits)

SD (architecture, components, interfaces, flows, decisions, design reviews, changes, baselines) and UX (research context, journey, screen specification, prototype, screen flow, review, handoff) have published-candidate documentary contracts. These are selectable in actual Projects via Adopt/Update after disclosed limits and explicit approval; promotion still requires actual evidence and Owner readiness approval. See [Module catalog](MODULE_CATALOG.md) for status; no implicit dependency. [Customer Confirmation Package](CUSTOMER_CONFIRMATION.md) combines actual authorized sources in a derived view, not a second canonical record. Use selected authorized PM/RE and SD/UX contracts in actual work; if SD/UX are unselected or missing, use clearly labeled informal design/UX or approved existing Project sources.

## Future domains (not implemented)

Product vision and prioritization (PD); code change and review evidence (IMP); test strategy/cases/results/defect/test summary (VV); configuration records (CM); release notes/deployment/rollback (RM); threat model/security review (SEC); data model/dictionary (DM); support/incident/runbook/maintenance (OM). See [Module catalog](MODULE_CATALOG.md). These are proposed work-product categories only; do not use as canonical templates, invent prefixes or mark them compliant. If requested, notify Human and offer a clearly labeled informal working draft or ordinary task under Core within scope.

## Customer delivery and review

Determine audience, purpose, agreed deliverable, source revisions/IDs, required format, confidentiality and acceptance criteria. Draft from actual evidence; expose missing fields and unresolved findings, never invent approvals, estimates, test results or customer signatures. Verify content and references using selected module contracts. Mark working/draft versus approved/baseline versus issued; preserve exact issued copy and provenance if authorized, do not silently regenerate a historical issue. Customer-facing report/export/transmission is distinct from drafting; require applicable Human approval before publication or external delivery. Redact secrets/private content and avoid unnecessary internal fields. Do not claim format conversion, tool execution, customer acceptance or independent review that did not occur.

## DEC-083 completion standard

[Delivery](DELIVERY.md) defines three project levels within the four existing layers: canonical source, full human-readable Markdown, deliverable DOCX when verified host capability supports it. Default for delegated document work, unless Human requests a different format/scope. Compose from one actual source selection; no mandatory Publisher. Missing requested format is partial/blocked, not done. [Project execution](PROJECT_EXECUTION.md) integrates role ownership, useful drafts, decision and monitoring, change/staleness and exact issue evidence. Keep existing record contracts and authority.
