# AISDF Work Product Template Design Specification

**Status:** Proposed — template design specification for User review; not an active Project execution policy.
**ISO baseline:** ISO/IEC 29110-5-1-2:2025, Basic Profile Clause 9 and applicable PM/SI task tables; informative Annexes A–E remain separately classified.
**Formora baseline:** Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, and Collaboration Extension 1.0.0 Draft at revision `0faf93b2399b5705e21fbabd488e5371fdce557f`. The WP.13/WP.21 Draft prototypes were revalidated for the optional Collaboration 1.0.0 attachment on 2026-12-28; see the prototype review report. Application and independent Reader/Writer preservation remain unverified.
**Related documents:** [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [WP.01–WP.23 Template Reconciliation](work-product-template-reconciliation.md), [Work Product Definition Consistency Review](work-product-definition-consistency-review.md), [WP.13 and WP.21 Template Prototype Review](work-product-template-prototype-review.md), [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md), [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 1. Purpose and design boundary

This specification translates the proposed definitions of Basic-profile Work Products WP.01–WP.23 into a reusable template design. It describes logical content composition, representation choices, shared conventions, and implementation constraints. It does not create template files, prescribe a new ISO process, or establish a mandatory Project workflow.

The design preserves three distinct content classes in every applicable template:
1. **ISO baseline** — preserve the Work Product definition and applicable PM/SI task outputs. Treat each Clause 9 item introduced by “may include” as an informative content prompt, not automatically as a mandatory field; determine mandatory content from applicable task requirements, Agreement/Delivery Instructions, and Project obligations.
2. **AISDF collaboration additions** — information that helps people and AI roles collaborate, trace, review, and hand over work.
3. **Conditional extensions** — content included only when justified or required by delivery context, risk, contract, regulation, architecture, or an approved tailoring decision.

An AISDF template may organize or make the ISO content easier to produce; it must not remove, weaken, or silently replace it. Where a template is not a suitable container for the actual artifact (for example source code, executable software, repository history, or backups), the template is a companion record or manifest, not a substitute for that artifact.

All definitions and this specification remain **Proposed** pending User review and approval. The User approved the WP.01–WP.23 reconciliation on 2026-12-28; that decision approves the reconciliation result only and does not approve this specification or authorize template artifact generation.

## 2. Governing design principles

- **ISO identity is stable:** retain WP.01–WP.23 identifiers, names, source distinctions, and applicable ISO states.
- **One logical Work Product, fit representation:** select Document or Spreadsheet according to the information's dominant structure; use a companion view only where it adds value and is supported.
- **Evidence is not assertion:** distinguish planned, drafted, reviewed, verified, validated, approved, baselined, delivered, and accepted facts; record evidence and authority.
- **Human authority is explicit:** identify the authorized human approver/decision-maker from the applicable task, Agreement, or Project governance. AI authorship or review never constitutes approval.
- **No duplicate lifecycle authority:** Project Work Product status and transitions belong to AISDF/Project governance, not Formora.
- **Conditionality is explainable:** record applicability, trigger/source, rationale, owner, decision authority, dependencies, and review trigger where conditional content is used.
- **Traceability is proportional:** link relevant requirements, tasks, decisions, risks, changes, tests, evidence, releases, and other Work Products without requiring meaningless links.
- **Preserve source artifacts:** source code, binaries, packages, repository contents, backups, raw logs, and external system records remain in their appropriate native systems.
- **No unsupported serialization:** this document defines logical content patterns only; it does not define XML elements, attributes, extension points, formulas, or custom schemas.

## 3. Representation policy

### 3.1 Primary native formats

AISDF's current native Work Product formats are:
- **Formora Document — `.fdocument`:** narrative, agreement, specification, design description, report, procedure, record, guideline, and explanatory manifest content.
- **Formora Spreadsheet — `.fspreadsheet`:** structured records, registers, matrices, schedules, inventories, traceability, test data, and other tabular information.

A Spreadsheet can contain multiple Sheets. A Sheet is not a separate primary file type. Gantt/Kanban are possible AISDF views over structured data, not assumptions about native Formora features.

### 3.2 Companion representations

A Work Product may have one primary native representation and companion evidence where appropriate. The catalogue must identify which item is authoritative for each fact. Avoid maintaining the same editable fact independently in both Document and Spreadsheet.

Examples:
- WP.10 Project Plan: Document is the governing narrative and plan; a Spreadsheet may hold detailed schedule/resource/task data where supported and explicitly referenced.
- WP.21 Traceability Record: Spreadsheet is the primary structured matrix.
- WP.17 Software product: the release package and its actual artifacts are authoritative; a Document manifest may describe the package and its contents.
- WP.20 Test report: Document summarizes execution and conclusions; detailed structured result data may be held in a companion Spreadsheet when justified.

### 3.3 Non-Formora artifacts and evidence

Do not force the following into Formora:
- WP.11 Project repository: the controlled repository and its native version history/access controls are the Work Product; a Formora record may describe location, governance, and recovery procedures but is not the repository.
- WP.12 Project repository backup: backup media/service, snapshots, and recovery evidence remain in the selected backup system; a Formora record may document backup policy and recovery test results.
- WP.14 Software and WP.15 Software components: source, object, executable, libraries, packages, and build outputs remain in their native source/build/package systems.
- WP.17 Software product: the delivered release/package and its constituent files remain in the delivery/package system; Formora may provide a release manifest or handover guide.
- Raw operational/test logs, screenshots, signed external records, binary files, database snapshots, and service-provider evidence remain in their originating systems where that is the authoritative source. Link or identify them only through structures supported by the adopted Formora specification and Project conventions.

## 4. Shared template composition

The following are logical content sections, not proposed Formora XML fields or mandatory metadata attributes. Include only information relevant to the Work Product and supported by the adopted file-format specification.

### 4.1 Identity and source
- Work Product ID and name; preserve the ISO identifier exactly.
- Purpose, scope, and intended audience.
- Source classification: ISO main body (clause/task/table), informative annex (annex/table), or AISDF extension.
- Source standard edition/revision and Project-specific tailoring reference, where applicable.

### 4.2 Ownership and collaboration
- Process owner and responsible human role.
- Producer/contributors, including human and AI role participation where useful to understand provenance.
- Reviewer/verifier and the scope of their review.
- Approver/decision authority and the source of that authority.
- Customer/stakeholder visibility and intended handoff.

### 4.3 Content and evidence
- ISO baseline content first, with explicit AISDF additions separated.
- Conditional extension content labeled with applicability/trigger.
- Inputs, outputs, dependencies, assumptions, constraints, and unresolved items.
- Evidence references and traceability to relevant Work Products, requirements, tasks, decisions, risks, changes, tests, and delivery items.
- Review criteria and recorded findings/disposition where applicable.

### 4.4 Status, revision, and change
- ISO state(s), where the Work Product definition specifies them, kept distinct from any Project workflow status.
- Project status only where an approved Project workflow defines it.
- Revision/baseline identity and change summary.
- Review/approval/baseline evidence and dates only when known and authorized.
- Open issues, deviations, and next handoff.

Do not infer a status from a filename, AI completion, a conversation, or the presence of a signature-like text. Do not add an approval section that implies authority where the source task or Project governance has not identified an approver.

## 5. Reusable content patterns

These patterns are conceptual reusable arrangements. They are not separate ISO Work Products and do not imply a particular Formora element or serialization.

| Pattern | Typical use | Expected content |
|---|---|---|
| Agreement / controlled specification | WP.02, WP.13, WP.16 | Purpose and scope; agreed or specified content; constraints; assumptions; responsibilities; review/approval; baseline/change history; related items. |
| Plan / schedule | WP.10 | Objectives and scope; lifecycle/process; tasks and dependencies; resources/estimates; schedule; risks; quality/verification approach; repository/version control; delivery instructions; approvals and updates. |
| Register / matrix | WP.04, WP.21 and selected supporting views | Stable item identity; description; owner; status/disposition; source/target links; dates/evidence; change history. Spreadsheet preferred for repeated comparable records. |
| Request / decision record | WP.03 | Requester and need; requested change; reason; affected items; impact analysis; decision and authority; implementation/verification evidence; closure. |
| Meeting / event record | WP.07 | Purpose; date/participants; topics; facts and issues; decisions/agreements; actions, owners and due dates; approval where required. |
| Progress / result report | WP.09, WP.20 | Reporting scope/period; planned vs actual; measures/evidence; deviations/defects; risks/open items; conclusions; recommendations; next actions. |
| Verification / validation record | WP.22, WP.23 | Objective and criteria; participants/roles; items and versions; method/activities; evidence/results; deviations/defects; pending items; conclusion; authorized approval. |
| Guideline / procedure | WP.06, WP.08, WP.18, WP.19 | Audience and purpose; prerequisites; ordered or organized instructions; expected outcomes; warnings/constraints; references; review/baseline. |
| Artifact manifest / inventory | WP.05, WP.14, WP.15, WP.17 and WP.11/12 companion records | Artifact identity/location; version; purpose; relationships/dependencies; integrity/evidence; ownership; applicable handling instructions. Actual artifacts remain in native systems. |

## 6. Work Product template design map — Basic Profile

This table accounts for every Basic-profile Work Product exactly once. Representation is a design recommendation, not a change to ISO content or a claim that a Formora template has already been implemented.

| ISO ID | Work Product | Primary representation | Template pattern and required composition focus |
|---|---|---|---|
| WP.01 | Acceptance record | `.fdocument` | Acceptance record: delivered items and versions; agreed acceptance criteria; customer review/decision; accepted/rejected items; open issues/reservations; date and authorized customer evidence. Delivery alone is not acceptance. |
| WP.02 | Agreement | `.fdocument` | Agreement/specification: parties and authority; development work; product/scope/objectives; general requirements; deliverables; responsibilities; constraints; review/approval/baseline and change control. |
| WP.03 | Change request | `.fdocument` | Request/decision record: requester; purpose and requested change; need date/criticality; affected Work Products/software; impact and feasibility; accept/reject decision by authority; implementation and verification links. Keep distinct from WP.04. |
| WP.04 | Correction register | `.fspreadsheet` | Register: each deviation/problem affecting the Project Plan; source; impact/priority; corrective action; owner; approval; due date; completion evidence and status. Keep distinct from WP.03 change requests. |
| WP.05 | Implementation environment | `.fdocument` | Environment/inventory pattern: selected development, design, construction and test tools; versions/configuration; purpose and usage; dependencies/access constraints; environment establishment evidence. A companion inventory Sheet is optional only when it adds structured value. |
| WP.06 | Maintenance documentation | `.fdocument` | Maintenance guideline: product structure/behavior relevant to maintenance; development and test environment; build/configuration knowledge; maintenance procedures and references; technical handoff. Do not conflate with operations or end-user guidance. |
| WP.07 | Meeting record | `.fdocument` | Meeting record: purpose; participants; topics/issues; agreements/decisions; actions, owners and due dates; approval where required; links to affected items. |
| WP.08 | Product operation guideline | `.fdocument` | Operations guideline: installation/deployment prerequisites; operating and management procedures; monitoring/backup/recovery references where applicable; warnings; escalation/support interfaces. Apply when required/listed by Delivery Instructions; service extensions remain conditional. |
| WP.09 | Progress status record | `.fdocument` | Progress report: reporting period; actual vs approved plan; objectives/resources/cost/schedule; risks/deviations; corrective actions; decisions needed; next period. Optional structured metrics Sheet must not become a second authority for narrative conclusions. |
| WP.10 | Project plan | `.fdocument` | Plan/schedule: execution approach and lifecycle; tasks/dependencies; resources/estimates; schedule; risks; quality/verification approach; repository/version control; delivery instructions; review, validation, acceptance and updates. A linked Spreadsheet may hold detailed schedule/resource/task data. |
| WP.11 | Project repository | Native repository/system; companion `.fdocument` only if useful | Repository itself: controlled storage, retrieval, sharing, access, version/status visibility and change traceability. Companion record documents repository identity, governance, access/backup conventions and recovery evidence references; it is not a substitute repository. |
| WP.12 | Project repository backup | Native backup/storage system; companion `.fdocument` only if useful | Backup/recovery record: backup scope, policy, location/system, schedule/retention, responsibility, integrity checks, recovery procedure and recovery-test evidence. Actual backup data remains external. |
| WP.13 | Requirements specification | `.fdocument` | Requirements specification: uniquely identified requirements; descriptions and verifiable/assessable acceptance conditions; quality characteristics; constraints and assumptions; source/priority; review/validation and baseline; traceability links. |
| WP.14 | Software | Native source/build/package artifacts; companion manifest only if useful | Integrated software item: source and executable code as applicable, build identity, configuration and dependencies. Native artifacts and build evidence are authoritative; Formora is not a code or binary container. |
| WP.15 | Software components | Native source/package artifacts; companion inventory only if useful | Component inventory/manifest: related code units; component identity/version; interfaces/dependencies; unit-test and correction/baseline evidence. Actual code units remain in source/package systems. |
| WP.16 | Software design | `.fdocument` | Design description: architecture and detailed design; textual/graphical design content supported by Document; components/interfaces/data/behavior as relevant; rationale/constraints; review/verification/approval; links to requirements and implementation. |
| WP.17 | Software product | Native release/delivery package; companion `.fdocument` manifest | Release manifest/handover: uniquely identified consistent release set; constituent software and associated engineering/delivery Work Products; versions/integrity; installation/use/maintenance references; delivery evidence and customer acceptance links. Package remains authoritative for delivered bits. |
| WP.18 | Software user documentation | `.fdocument` | User guidance: user tasks; installation/de-installation; use; support/troubleshooting; warnings; audience and version applicability. Apply when required/listed by Delivery Instructions. |
| WP.19 | Test cases and test procedures | `.fdocument` | Test specification/procedure: test objective and requirement links; preconditions/environment; inputs/actions; expected outputs; ordered execution steps; pass/fail criteria; version/baseline. Annex B WP.T03/WP.T04 remain separate catalogue items. |
| WP.20 | Test report | `.fdocument` | Test report: tested item/version; scope and environment; execution summary; results and evidence; defects and retest/correction disposition; limitations; conclusions and baseline. A companion Spreadsheet may hold detailed structured execution results. |
| WP.21 | Traceability record | `.fspreadsheet` | Traceability matrix: requirement identifiers mapped forward/backward to design, components, test cases/procedures and results; coverage/gaps; change impact; evidence references; review/baseline. Formula use is optional and only within the pinned formula contract. |
| WP.22 | Validation record | `.fdocument` | Validation record: user needs/intended use; validation criteria; participants; items/versions; activities; results/evidence; pending items/defects; conclusion and authorized approval. Validation is not customer acceptance. |
| WP.23 | Verification record | `.fdocument` | Verification record: conformance criteria; participants; items/versions; checks/reviews; results/evidence; pending items/defects; conclusion and author/authorized approval evidence. Verification is distinct from validation and acceptance. |

### 6.1 Annex Work Products and extensions

The table above is deliberately limited to the 23 Basic-profile Work Products. Do not fold informative Annex Work Products into Basic-profile templates or silently renumber them.

- **Annex A WP.A.01–WP.A.04:** if the Support Process is selected, design separate incident, production-change request, production-change schedule, and SLA templates using the request/decision, register/schedule, or agreement patterns. Preserve the Annex A identifiers.
- **Annex B WP.T01–WP.T07:** if selected, design separate test plan, test status, test cases, test procedures, test execution documentation, test incident report, and test environment templates. Preserve distinction from WP.19 and retain traceability between related items.
- **Annex C WP.D.01 and WP.D.02:** if selected, design accessibility testing guideline and user analysis documentation templates. Preserve identifiers and Annex C table references exactly as printed.
- **Annex D WP.02SM, WP.07SM, WP.09SM, WP.xxSA, WP.12SM, WP.15SM:** treat as security additions to their corresponding Basic Work Products or as the distinct Annex D risk treatment plan where defined. Preserve printed identifiers/placeholders; do not invent new IDs.
- **Annex E:** deployment package guidance may group instructions, examples, checklists, and templates; it does not create a new numbered Basic-profile Work Product.

## 7. Cross-Work Product consistency rules

1. WP.03 Change request records a requested change; WP.04 Correction register tracks corrective action for Project Plan deviations/problems.
2. WP.11 is the repository; WP.12 is its backup/recovery support.
3. WP.06 serves maintenance personnel; WP.08 serves operations personnel; WP.18 serves end users.
4. WP.14 is the integrated Software item; WP.15 is the set of related code units; WP.17 is the complete release/delivery set.
5. WP.19 specifies test cases/procedures; WP.20 records test execution; WP.23 records verification; WP.22 records validation; WP.01 records customer acceptance.
6. Test execution or successful verification does not by itself establish validation, customer acceptance, or release authorization.
7. SI.06 assembly/internal handoff is distinct from formal customer delivery and acceptance under PM.04.
8. Requirements and change identifiers remain stable across revisions; do not reuse identifiers for different items.
9. Every referenced artifact must identify enough context (item identity/version or baseline) to avoid ambiguous evidence links.
10. A companion representation must declare which file/system is authoritative for each information item; avoid uncontrolled duplicate editing.

### 7.1 WP.01–WP.23 reconciliation

The individually approved Work Product directions have been reconciled against ISO/IEC 29110-5-1-2:2025 Clause 9 Tables 13–35 and the applicable PM/SI process model. The detailed matrix, cross-Work Product boundaries, conditionality, Annex classification, findings and remaining gates are maintained in [WP.01–WP.23 Template Reconciliation](work-product-template-reconciliation.md).

The reconciliation is a Proposed design review record. It does not amend individual approvals, approve this overall specification, approve generated template artifacts, or establish ISO conformity or Formora Application capability.

## 8. Delivery-variant applicability

Project-based Delivery, SaaS, and Managed Service share the same Basic-profile template baseline. Do not create divergent copies of every template for each delivery model.

Applicability of additional content is determined centrally by [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md), Agreement/contract, customer needs, provider responsibility, risks, architecture, and applicable obligations:
- Project-based Delivery emphasizes agreed deliverables, customer acceptance, handover, warranty/support boundaries, and customer operational responsibility.
- SaaS emphasizes provider-operated service responsibilities, service levels, monitoring, incidents, production changes, tenant/data controls where applicable, continuity, and service exit.
- Managed Service emphasizes the contracted customer-specific operating boundary, customer/provider/third-party responsibilities, access and approval controls, operational evidence, and exit.

A template includes only the conditional sections triggered by the selected and approved applicability assessment. The Work Product definition itself remains intact. Do not mark legally or contractually mandatory content as optional.

## 9. Formora Draft implementation constraints

The pinned Formora Draft is the working contract, not a claim of normative release readiness.

- Use only Document 1.0.0 and Spreadsheet 1.0.0 structures and semantics defined by the pinned revision.
- Document content is organized through the supported Document model; this design does not prescribe unsupported heading, table, metadata, approval, signature, or hyperlink constructs.
- Spreadsheet structured data uses supported Spreadsheet concepts (Sheets, Tables, Fields, Records, Values, Views, and supported field types/references). This design does not prescribe unsupported data validation, workflow, or automation features.
- Spreadsheet formulas may be used only with the exact Formula Language 1.0.0 contract: supported formula syntax, A1/range references, same-Spreadsheet cross-Sheet references with required `formula-view-ref`, and the explicitly listed function catalog. Formula source is authoritative; cached values are not.
- Do not use arbitrary external references, live external-service entities, automation, named styles, style inheritance, conditional formatting, charts, pivots, or reserved `styles` / `rules` containers.
- A formula must not be used to impersonate workflow automation, approvals, external data synchronization, or authoritative evidence.
- The logical shared sections in this specification are not automatically supported as dedicated Formora metadata fields. If no exact supported construct exists, do not invent one; record the gap and use a documented, supported content arrangement or keep the information in the appropriate external system.
- Formora's release readiness remains Not ready for normative release. Independent AI interoperability and preservation-capable Reader/Writer evidence remain pending. XSD/Schematron or repository fixture success alone does not prove safe round-trip editing.
- For existing files, preserve IDs, references, order, unknown content and other required constructs. If safe preservation cannot be guaranteed, refuse destructive edits and provide read-only analysis or request a decision.

## 10. Consolidated design decisions and approval scope

The following is the consolidated design proposed for approval. It reflects existing individual WP direction approvals and the approved reconciliation; it does not silently create new WP approvals.

| Decision area | Proposed consolidated rule | Approval boundary / evidence |
|---|---|---|
| ISO inventory | Preserve all Basic-profile WP.01–WP.23 identities, names, source distinctions and applicable states. Keep Annex A–E additions separately identified. | ISO baseline; reconciliation matrix and individual approval register. |
| ISO content interpretation | Preserve applicable process/task outputs and the full meaning of each WP definition. Clause 9 “may include” lists are content prompts, not a claim that every listed item is universally mandatory. | Applicability and mandatory content are established by task, Agreement, Delivery Instructions and Project obligations. |
| Primary representation | Retain the individually approved `.fdocument`, `.fspreadsheet`, or native-system representation for each WP as listed in Section 6. | No format migration or change to an approved WP direction without a separate impact analysis and explicit User approval. |
| Native artifacts | Repository, backup data, source code, components, executable/package and delivered release bytes remain authoritative in their native systems. Formora companions are descriptions, indexes or manifests only. | Exact authority for each fact/artifact must be identifiable; do not treat a manifest as the artifact. |
| Shared composition | Use identity/source, ownership/authority, content/evidence, traceability, status/revision/change and handoff information only where relevant and supported. | Logical design guidance only; not a Formora schema or mandatory metadata model. |
| Authority and collaboration | User/human authority controls approvals. AI may draft, analyze and propose; AI role switching is not independent review. Formora suggestion metadata is not identity or authorization evidence. | Human approver and evidence source must come from the applicable ISO task, Agreement or Project governance. |
| Lifecycle and status | Keep ISO WP states, task-table states, Project workflow states and Formora collaboration states distinct. | No inferred approval/baseline from file presence, AI completion or unverified signatures. |
| Delivery variants | One shared Basic-profile template baseline for Project-based Delivery, SaaS and Managed Service; conditional sections are selected by an approved applicability assessment. | Do not remove Basic-profile WP content because a task/section is conditional in a particular Project. |
| Formora contract | Pin the adopted Draft revision and use only structures/semantics defined there; preserve unknown content or refuse unsafe edits. | No assumption of Application UI, authentication/authorization, audit, atomic workflow, or preservation-capable Reader/Writer. |
| Implementation | Template generation and production use remain gated by construct mapping, preservation, validation and human trial evidence. | This TDS approval alone does not approve any generated `.fdocument`/`.fspreadsheet`, prototype, workflow or ISO conformity claim. |

### 10.1 What User approval of this specification will mean

If the User approves this exact TDS revision, the approval will establish the consolidated **logical template design baseline** for subsequent detailed template design and controlled implementation planning. It will not: (a) approve individual generated template files or their content; (b) prove Formora Application capabilities; (c) authorize lossy conversion or format migration; (d) establish ISO conformity/certification; or (e) waive Project-specific tailoring, contractual, regulatory, security, accessibility or service obligations.

### 10.2 Required review focus

The User's review should confirm: completeness and interpretation of ISO content; the representation map and native-artifact boundaries; shared composition and authority model; delivery-variant conditionality; Formora Draft constraints; and the implementation readiness gates. Any requested change to an individually approved WP direction must be raised as a separate change proposal and must preserve its prior approval evidence.

## 11. Template implementation readiness gates

Do not generate production template files until the User reviews this design and the following gates are addressed:

| Gate | Required evidence | Owner / authority |
|---|---|---|
| T1 — Design approval | User review and approval of this Proposed design and its representation map. | User |
| T2 — ISO content check | Each template's ISO baseline reconciled to Clause 9 and applicable task tables; annex content separately labeled. | AISDF role assigned by Project governance; human authority for acceptance |
| T3 — Formora construct mapping | Each proposed content section mapped to exact supported Document/Spreadsheet constructs at the pinned revision; unsupported items removed or explicitly handled. | Formora specification owner evidence; AISDF design review |
| T4 — Preservation and validation | Reader/Writer capability declared; validation evidence and lossless preservation strategy demonstrated for relevant operations. | Implementation owner and independent reviewer |
| T5 — Template trial | Representative templates created and opened/edited by Human and AI workflows; no independent interoperability pass assumed before evidence exists. | User/Project-authorized reviewers |
| T6 — Project tailoring | Delivery variant, conditional extensions, customer/contract/regulatory obligations and approval authority recorded for the consuming Project. | Project authority / User |

## 12. Open decisions and limitations

- Whether each Work Product should be a single file or a coordinated Document plus Spreadsheet remains a Project-level decision based on supported structures and usability; this design identifies the primary representation only.
- Exact Document constructs for reusable section hierarchy, tables, links, metadata and review evidence must be confirmed against the pinned specification before template XML is authored.
- Exact Spreadsheet constructs for multi-Sheet register layouts, reference fields, formula use and record identity must be confirmed against the pinned specification before template XML is authored.
- External artifact reference conventions (URI/path, repository revision, package digest, log/evidence identifiers) require Project governance and must not be represented through unsupported Formora extensions.
- Signature, identity assurance, access control, electronic approval and audit-trail semantics are not supplied merely by creating a Formora document; use the authorized Project/customer system and evidence.
- The logical template design in this specification is approved as the AISDF baseline by the User on 2026-12-28 at revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`. Approval does not establish a mandatory Formora Application workflow, prove implementation capability, or claim ISO conformity.

## 13. Review checklist

- [x] User explicitly approved this exact TDS revision (`d89dca29775a7a3ecac1e157537169b91ed7d53e`) as the logical template design baseline on 2026-12-28.
- [x] No generated template artifact, Formora Application workflow, ISO conformity claim, or file migration is inferred from that approval.
- [ ] All WP.01–WP.23 remain present and correctly identified.
- [ ] ISO baseline content and task-level evidence remain intact.
- [ ] Annex A–E items remain separately classified and correctly identified.
- [ ] Shared content patterns are mapped only to supported Formora constructs.
- [ ] External artifacts remain in their authoritative native systems.
- [ ] Project-based/SaaS/Managed Service applicability is governed centrally.
- [ ] Human approval authority, review evidence, and AI boundaries are explicit.
- [ ] Template trials and preservation evidence pass the applicable readiness gates.
