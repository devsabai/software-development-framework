# AISDF Work Product Catalogue and ISO Mapping

**Status:** Proposed — Phase 2 design baseline for User review; not yet an active Project execution policy.
**Baseline:** ISO/IEC 29110-5-1-2:2025, Clauses 6–10 and informative Annexes A–E.
**Related architecture:** [Foundation and Scope](foundation-and-scope.md), [ISO Base and Traceability](iso-base-and-traceability.md), [Software Lifecycle and Delivery](software-lifecycle-and-delivery.md).

## 1. Purpose and governing model

AISDF is **Human-led, AI-assisted, and Work-product-driven**. Its primary purpose is to organize collaboration between people and AI roles so that work is understood, planned, performed, reviewed, approved, traced, and delivered through controlled Work Products.

The catalogue is not merely a list of files. Each Work Product is managed as a shared information item with:
- an identified purpose and scope;
- an ISO source or an explicitly identified AISDF extension source;
- a responsible role and contributing roles;
- review, verification, validation, and approval responsibilities as applicable;
- lifecycle/status evidence and baseline history;
- relationships to requirements, tasks, decisions, other Work Products, and delivery items;
- a defined customer/stakeholder visibility and handover purpose.

Human users and AI roles collaborate on the same Project Work Products. AI may draft, analyze, update, cross-check, and prepare review material within delegated authority. AI must not infer customer acceptance, approval, or baseline authorization from silence, discussion, or file creation. The authorized human stakeholder retains the applicable decision.

## 2. Source interpretation and classification

### 2.1 ISO baseline

Clause 9 defines **23 Basic-profile Work Products (WP.01–WP.23)**. Their names, identifiers, source processes, and applicable states are retained below. The summaries in this document are original concise descriptions, not replacements for the standard's full descriptions.

The ISO process tables identify input and output Work Products for individual tasks. The process/source column in Clause 9 identifies the source process, not necessarily one single human author. AISDF role assignments therefore distinguish:
- **Process owner:** role accountable for ensuring the Work Product exists and is maintained within the relevant process.
- **Producer:** role(s) performing the relevant ISO task(s) or drafting/updating the content.
- **Reviewer / verifier:** role(s) assigned by the relevant task or Project quality approach.
- **Approver / authority:** the customer, project manager, technical leader, or other authorized stakeholder explicitly identified by the source task/Project governance.

Do not infer that the Clause 9 source process alone defines all approvals.

### 2.2 Informative annexes

Annexes A–E are informative and must remain identified as such:
- Annex A adds a software Support Process and four additional Work Products.
- Annex B adds testing tasks, the Tester role, and seven testing Work Products.
- Annex C adds accessibility tasks and two accessibility-related Work Products. The supplied edition labels these WP.D.01 and WP.D.02 in Tables C.7 and C.8; preserve these identifiers exactly as printed and retain the Annex C table references.
- Annex D adds security tasks and security-related content to existing Work Products, plus a Project risk treatment plan. Preserve the standard's printed identifiers, including WP.xxSA, without inventing a replacement identifier.
- Annex E describes deployment-package structure and examples; it does not define a new numbered Basic-profile Work Product catalogue.

Annex A support work products are not automatically required for every Project. Annex B–D are optional extensions to select where justified by Project risks, customer needs, contract, or applicable obligations. If an extension is selected or required, its relevant tasks and Work Products must be planned and evidenced.

## 3. Clause 9 — Basic-profile Work Product inventory

The states below are the states listed for each Work Product in Clause 9. They are not a universal AISDF workflow and must not be mechanically imposed on every artifact. ISO definitions of states remain authoritative.

| ISO ID | Work Product | Source process | Concise purpose | Applicable ISO states |
|---|---|---|---|---|
| WP.01 | Acceptance record | Project Management | Records customer acceptance of the agreed deliverables, receipt, acceptance criteria, and open issues. | initiated, signed |
| WP.02 | Agreement | Customer; Project Management | Defines the development work, product/scope/objectives, general requirements, and deliverables. | approved, reviewed, baselined |
| WP.03 | Change request | Software Implementation; Customer; Project Management | Requests a software or documentation change and records purpose, requester, impact, criticality, and need date. | initiated, evaluated, accepted, rejected |
| WP.04 | Correction register | Project Management | Tracks corrective actions for deviations/problems affecting the Project Plan. | initiated, approved, completed |
| WP.05 | Implementation environment | Software Implementation | Describes the tools selected for development, design, construction, and testing. | established |
| WP.06 | Maintenance documentation | Software Implementation | Describes the product and development/test environment for maintenance personnel. | validated, baselined |
| WP.07 | Meeting record | Project Management | Records meeting purpose, participants, issues, agreements, and follow-up. | approved |
| WP.08 | Product operation guideline | Software Implementation | Explains installation and operation/management of the software for operations personnel. | verified, baselined |
| WP.09 | Progress status record | Project Management | Records actual Project status against plan, objectives, resources, cost, schedule, risks, and deviations. | published |
| WP.10 | Project plan | Project Management | Defines execution approach, lifecycle, tasks, resources, estimates, schedule, risks, quality approach, repository/version control, and delivery instructions. | validated, accepted, updated, reviewed |
| WP.11 | Project repository | Project Management | Provides controlled storage, retrieval, sharing, access, version/status visibility, and change traceability for Work Products. | recovered, updated |
| WP.12 | Project repository backup | Project Management | Supports backup and recovery of Project repository information. | recovered |
| WP.13 | Requirements specification | Software Implementation | Defines uniquely identified and verifiable/assessable software requirements and quality characteristics. | verified, validated, baselined |
| WP.14 | Software | Software Implementation | Integrated software item for the customer, including source and executable code as applicable. | tested, corrected, baselined |
| WP.15 | Software components | Software Implementation | Set of related code units. | unit tested, corrected, baselined |
| WP.16 | Software design | Software Implementation | Textual/graphical architecture and detailed design information supporting construction and testing. | verified, approved |
| WP.17 | Software product | Software Implementation | Uniquely identified and consistent release set containing the relevant software and associated engineering/delivery Work Products. | delivered, accepted |
| WP.18 | Software user documentation | Software Implementation | Explains user tasks, installation/de-installation, use, support, troubleshooting, and relevant warnings. | preliminary, verified, baselined |
| WP.19 | Test cases and test procedures | Software Implementation | Defines test inputs, expected outputs, environment/preconditions, and execution steps. | verified, baselined |
| WP.20 | Test report | Software Implementation | Documents test execution and defect information. | initiated, [defects] corrected, baselined |
| WP.21 | Traceability record | Software Implementation | Maps requirements forward/backward to design, components, test cases/procedures, and results. | verified, baselined, updated |
| WP.22 | Validation record | Software Implementation | Records validation participants, execution, results, pending items, defects, and relevant signatures. | initiated, approved |
| WP.23 | Verification record | Project Management; Software Implementation | Records verification participants, checks, results, pending items, defects, and author signature. | initiated, approved |

**Conditionality noted in the ISO process tasks:** Product operation guideline (WP.08) and Software user documentation (WP.18) are developed when listed in the Delivery Instructions. Other task-level conditional work (for example change/correction handling) is triggered by the conditions stated in the relevant task. Conditional execution does not remove the Work Product from the Framework catalogue.

## 4. Annex A — Support Process Work Products

Annex A is informative and states that the Support Process can be added to the Basic profile. It defines four additional Work Products not already defined in the Basic profile:

| ISO ID | Work Product | Source | Concise purpose | Applicable ISO states |
|---|---|---|---|---|
| WP.A.01 | Incident record | Software Support | Records incident identity, reporter/contact, affected product/component, details, and severity. | initiated, evaluated, approved, rejected |
| WP.A.02 | Production change request | Software Support | Requests a production software change, including purpose, requester, need date, affected product/component, and customer impact. | draft, approved, rejected |
| WP.A.03 | Production change schedule | Software Support | Lists approved production changes and planned dates, including customer business events to avoid. | draft, approved, rejected |
| WP.A.04 | Service level agreement | Software Support | Defines the support service, hours/contact channels, scope, incident types/severity, response/resolution targets, change types, escalation, and commercial arrangements. | initiated, approved, baselined |

The Support Process contains SS.01 Service Level Management, SS.02 Incident Management, and SS.03 Production Change Management. Its use is conditional on the Project/service context and agreed support scope. The Annex A service processes do not turn every AISDF Project into a managed service.

## 5. Annex B — Additional testing Work Products

Annex B is informative. It adds testing tasks, a Tester role, and the following Work Products:

| ISO ID | Work Product | Source | AISDF mapping note |
|---|---|---|---|
| WP.T01 | Test plan | Project Management | Test objectives, strategy, scope, techniques, criteria, metrics, data/environment, resources, and schedule. |
| WP.T02 | Test status report | Project Management | Testing progress and status for a reporting period, blockers, measures, risks, and next-period plan. |
| WP.T03 | Test cases | Software Implementation | Preconditions, inputs/actions, expected results, and test objectives. |
| WP.T04 | Test procedures | Software Implementation | Ordered execution steps and dependencies for test cases. |
| WP.T05 | Test execution documentation | Software Implementation | Evidence and records of test execution. |
| WP.T06 | Test incident report | Software Implementation | Records test incidents, disposition, status, and related test evidence. |
| WP.T07 | Test environment | Software Implementation | Describes/provides the environment required to execute tests. |

Do not conflate Annex B's WP.T03 Test cases / WP.T04 Test procedures with Basic-profile WP.19 Test cases and test procedures. Preserve both catalogue entries and their source distinction. A Project may define an explicit relationship or consolidated representation only if it retains traceability to both source items and does not lose required content.

## 6. Annex C — Accessibility Work Products

Annex C is informative and adds accessibility tasks across Software Implementation activities. Tables C.7 and C.8 identify:
- **WP.D.01 — Accessibility testing guideline** (Software Implementation)
- **WP.D.02 — User analysis documentation** (Software Implementation)

The identifiers are reproduced exactly as printed in the supplied edition. Do not silently change these identifiers. Record the source annex/table whenever referring to them.

## 7. Annex D — Security additions to Work Products

Annex D is informative and adds security-related tasks and content to the Basic profile. Its work-product tables include:
- WP.02SM — Agreement (security-related additions)
- WP.07SM — Product operation guideline (security-related additions)
- WP.09SM — Project plan (security-related additions)
- WP.xxSA — Project risk treatment plan
- WP.12SM — Requirements specification (security-related additions)
- WP.15SM — Software design (security-related additions)

These are not six wholly independent replacements for the corresponding Basic Work Products. They extend security content and must be mapped as Annex D views/additions to the existing Basic items, preserving the base item and its identifier. The printed WP.xxSA placeholder is retained as printed; do not fabricate a sequential identifier.

## 8. Annex E — Deployment packages

Annex E is informative and describes a deployment package as a set of artefacts that helps a VSE implement selected practices; it is not a complete process reference model. The listed package topics include requirements analysis, architecture and detailed design, construction and unit testing, integration and test, verification and validation, version control, Project Management, product delivery, and self-assessment.

AISDF may use the deployment-package concept to organize guidance, examples, checklists, and templates. Such AISDF guidance is an extension/implementation aid, not a new ISO Basic Work Product and not evidence of conformity by itself.

## 8A. Detailed AISDF Work Product definitions

The proposed detailed definitions are maintained in separate architecture documents so the ISO catalogue remains concise and the collaboration design can evolve without changing ISO source identifiers:
- [Priority Work Product Definitions](priority-work-product-definitions.md): WP.02, WP.10, WP.13, WP.16 and WP.21.
- [Project Management and Project Control Work Product Definitions](project-management-work-product-definitions.md): WP.01, WP.03, WP.04, WP.07, WP.09, WP.11 and WP.12.
- [Software Implementation and Product Delivery Work Product Definitions](software-implementation-work-product-definitions.md): WP.05, WP.06, WP.08, WP.14, WP.15, WP.17 and WP.18.
- [Test, Verification and Validation Work Product Definitions](test-verification-validation-work-product-definitions.md): WP.19, WP.20, WP.22 and WP.23.
- [Work Product Definition Consistency Review](work-product-definition-consistency-review.md): cross-document coverage, authority, handoff, delivery-variant and Formora consistency review.

These definitions are AISDF proposals, not replacements for Clause 9 or the PM/SI task tables.

## 9. AISDF collaboration metadata — additions, not ISO replacements

For each managed Work Product, AISDF should maintain a structured catalogue entry with the following fields where supported by the adopted Formora specification:

| Field | Purpose |
|---|---|
| Work Product ID | Stable AISDF catalogue identifier; preserve ISO WP IDs unchanged for ISO items. |
| Name / purpose | Human-readable identity and intended outcome. |
| Source classification | ISO main body, ISO informative annex (identify annex/table), or AISDF extension. |
| Source reference | Clause, activity/task, table, and source revision/page reference. |
| Lifecycle applicability | Lifecycle stage(s), project variant, and applicability condition. |
| Process owner | Role accountable for ensuring the item is maintained. |
| Producer / contributors | Role(s) drafting or supplying information; AI/human participation is recorded as appropriate. |
| Reviewer / verifier | Authorized role(s) performing review or verification. |
| Approver | Human or authorized stakeholder with decision authority; never inferred from AI authorship. |
| Inputs / outputs | Related Work Products and task handoffs. |
| Traceability | Requirements, design, implementation, tests, risks, decisions, changes, and delivery items as relevant. |
| Status / evidence | ISO state where applicable plus separate Project workflow/evidence fields only when supported and clearly distinguished. |
| Baseline / version | Approved baseline identity, revision, and change history. |
| Customer visibility | Internal, shared for review, contractual deliverable, or delivered; determine from Agreement and Delivery Instructions. |
| Applicability record | Applicable, conditionally applicable, not applicable, or pending assessment, with rationale and authority. |

The table describes AISDF catalogue semantics, not a Formora XML schema. Do not create unsupported XML elements, attributes, formulas, or status mechanisms. Until the adopted Formora Draft supports a field, keep the field as an open capability or represent it only through an already-supported structure.

## 10. Role collaboration and authority mapping

The following is the AISDF coordination model. ISO role abbreviations and task-level role assignments remain authoritative in the corresponding ISO task tables; AISDF role names are not a renaming of ISO roles.

| AISDF role | Work Product responsibilities | Authority boundary |
|---|---|---|
| PM | Coordinates Agreement, Project Plan, Progress Status Record, Meeting Record, Correction Register, Change Request coordination, Delivery Instructions, Acceptance Record, and Project closure evidence. | Coordinates and recommends; obtains customer/authorized approval where the ISO task or Project governance requires it. |
| BA | Supports elicitation, analysis, quality, clarification, and traceability of Agreement/Requirements Specification and customer-facing requirement information. | Does not approve customer scope or accept deliverables unless separately authorized. |
| SA | Leads/supports Software Design and architecture-related traceability; contributes to requirements/design consistency and technical review. | Does not unilaterally approve customer requirements or architecture decisions reserved to the User/customer. |
| DEV | Produces/updates Software Components and Software; supports implementation evidence, technical maintenance information, and defect correction. | Does not self-approve its own work where independent verification/review is required. |
| QA / Tester | Plans or performs verification, validation, test design/execution, test reporting, defect/test-incident evidence, and quality checks as assigned. | Reports evidence and recommends disposition; cannot declare customer acceptance without authority. |
| Customer / Product Owner | Supplies/clarifies needs, reviews agreed Work Products, participates in validation, approves changes and acceptance where required. | Holds customer decisions and acceptance authority as defined by Agreement/Delivery Instructions. |
| Technical Leader / independent reviewer | Coordinates technical work and performs designated reviews/approvals (including design, maintenance documentation, and assembly responsibilities in ISO task tables). | Approval is limited to the authority assigned by the relevant task and Project governance. |
| Service Manager / Support Team | For selected Annex A extensions, manages SLA, incident records, production change requests/schedules, support communications, and service evidence. | Acts only within the agreed support/service scope and customer authorization. |
| Security / Accessibility specialist | For selected Annex C/D extensions, contributes specialist analysis, controls, evidence, and review of relevant Work Products. | Specialist recommendations do not replace authorized risk acceptance or customer/legal decisions. |

**Important:** A single person may perform multiple roles under the ISO profile, but AISDF should preserve role context and avoid self-review where independence is needed. AI may perform one or more assigned roles but remains subject to human authority and approval boundaries.

## 11. Lifecycle and handoff mapping

| Lifecycle stage | Main ISO Work Product flow (illustrative, not exhaustive) | Human-AI collaboration outcome |
|---|---|---|
| Initiate and govern | Agreement → Project Plan initiated; Implementation Environment established | PM/BA clarify purpose, scope, deliverables, constraints, and planning assumptions with the User/customer. |
| Discover and define | Agreement; Requirements Specification; Meeting Record; Traceability Record | BA and User refine needs; unresolved items remain visible; authorized stakeholders approve/baseline where required. |
| Architect and design | Software Design; Traceability Record; Verification Record | SA/DEV prepare design and rationale; independent review and required approval are recorded. |
| Build and integrate | Software Components; Software; Implementation Environment; Change Request; Traceability Record | DEV produces implementation; changes remain linked to approved requirements/design and evidence. |
| Verify and validate | Test Cases and Test Procedures; Test Report; Verification Record; Validation Record; Traceability Record | QA/Tester and relevant stakeholders provide objective evidence; failed/pending items remain explicit. |
| Assemble and prepare delivery | Maintenance Documentation; Product Operation Guideline (when required); Software User Documentation (when required); Software Product | Technical Leader/DEV assemble the agreed release set against Delivery Instructions; PM receives internal handoff. |
| Deliver and close | Project Plan / Delivery Instructions; Software Product; Acceptance Record; Project Repository | PM supports customer acceptance and records the authorized acceptance/closure evidence. |
| Operate and support (selected extension) | SLA; Incident Record; Production Change Request; Production Change Schedule; applicable existing WP.08/WP.10/WP.13/WP.16 etc. | Support roles work only within the agreed service scope; operational artifacts remain conditional extensions. |
| Change, evolve and exit | Change Request; updated Project Plan/Traceability/Design/Software/Product; selected Annex A/B/D evidence | Impact is assessed, authority is obtained, Work Products are updated and re-verified; service transition/exit artifacts are AISDF extensions when needed. |

This mapping does not redefine the ISO process sequence. In particular, SI.06 is internal product assembly/handoff to PM; formal customer delivery and acceptance of Work Products are conducted in PM.04.

## 12. Delivery views: common baseline with conditional extensions

The same ISO Core catalogue is retained for both delivery variants. The Agreement, Project Plan, and Delivery Instructions determine which Work Products are delivered to the customer and which are internal evidence.

### 12.1 Project-based Delivery

- Retain the Basic-profile Work Product baseline.
- Identify the deliverable set in the Agreement and Delivery Instructions.
- Include WP.08 Product operation guideline and WP.18 Software user documentation when required/listed by the Delivery Instructions.
- Include maintenance documentation and other required handover information as specified by the relevant ISO tasks and Agreement.
- Record customer acceptance using WP.01 Acceptance record (subject to the ISO note concerning mass-market customers).

### 12.2 SaaS

- Retain the same Basic-profile catalogue; do not replace it with an operations-only catalogue.
- Select Annex A Support Process where the provider has an ongoing support/service commitment.
- Select relevant Annex B testing, Annex C accessibility, and Annex D security additions according to risks, customer needs, contract, and obligations.
- Add AISDF-specific service/operational artifacts only as separately identified extensions (for example service operations model, service review evidence, continuity/recovery evidence, tenant/data exit plan) when the service context requires them.

### 12.3 Managed Service

- Retain the same Basic-profile catalogue.
- Select Annex A and relevant security/testing/accessibility extensions according to the contracted managed boundary.
- Define customer/provider/third-party responsibility and approval boundaries in the Agreement and applicable service documentation.
- Add AISDF-specific transition, access, operational handover, and exit artifacts only when justified by the managed-service scope.

These delivery views are not three separate ISO profiles. They are AISDF applicability/extension views over one preserved ISO baseline.

## 13. Applicability and status are separate dimensions

AISDF Project configuration should distinguish at least:
- **Applicability:** Applicable / Conditionally applicable / Not applicable / Pending assessment.
- **Work Product progress/state:** ISO-defined state where the ISO item defines one; otherwise a clearly identified AISDF Project workflow state.
- **Approval/baseline authority:** who approved and when, with evidence.
- **Delivery status:** Internal / Shared for review / Included in delivery / Delivered / Accepted, as applicable.

A Work Product can be applicable but not yet created; created but not verified; verified but not approved; approved but not baselined; or baselined but not delivered. These are not interchangeable. Do not invent a new ISO state to represent AISDF workflow.

## 14. Formora representation boundary

Formora Document (`.fdocument`) and Spreadsheet (`.fspreadsheet`) are the two primary native Work Product formats:
- Use Document for narrative artifacts such as Agreement, Project Plan narrative, Requirements Specification, Software Design, meeting/acceptance records, and reports where the Draft Document specification supports the needed structure.
- Use Spreadsheet for structured records such as catalogue indexes, task/role mappings, traceability, test cases/results, schedules, and status registers where the Draft Spreadsheet specification supports the needed structure. A Sheet is a container inside a Spreadsheet, not a separate file type.

This is a content-to-format recommendation only. The catalogue does not prescribe XML structures. Record the exact Formora specification revision and supported capabilities in any implementation. Do not invent schema elements, lifecycle semantics, or unsupported relationships. Preserve IDs and unknown content when editing existing files.

## 15. Traceability and validation requirements

Phase 2 mapping must be considered complete only when:
1. All 23 Clause 9 Basic Work Products are present with their original WP IDs, names, source process, and applicable states.
2. Annex A's four additional Work Products are present and marked informative/conditional.
3. Annex B's seven testing Work Products and Tester role are retained.
4. Annex C's two accessibility Work Products are retained with the printed identifiers and source table references.
5. Annex D's security additions and Project risk treatment plan are retained without replacing Basic Work Products or fabricating the printed placeholder identifier.
6. Annex E's deployment-package guidance is retained as guidance, not misclassified as a new numbered Work Product.
7. Every Work Product is linked to its source process/task/table where available, and main-body vs informative-annex status is explicit.
8. AISDF additions are visibly separate from ISO items.
9. Producer/reviewer/approver responsibilities are traceable to ISO task roles or explicitly labelled AISDF proposals.
10. Project applicability, implementation status, approval, baseline, and delivery status remain separate.
11. The mapping does not claim conformity or certification.
12. The Formora representation uses only capabilities defined by the adopted Draft specifications.

## 16. Open specifications for subsequent work

- Full machine-readable mapping of every PM/SI task input/output to the WP catalogue.
- Detailed ISO-role-to-AISDF-role crosswalk for all task tables, including role multiplicity and independence rules.
- Exact Work Product templates/content checklists, quality criteria, and review checklists.
- Project applicability decision workflow and evidence requirements.
- Formora `.fdocument`/`.fspreadsheet` concrete layouts after capability-by-capability validation against the exact adopted Draft revision.
- Detailed SaaS/Managed Service conditional-extension catalogue and service/customer RACI.
- Handling of the printed Annex C WP.D.01/WP.D.02 identifiers in catalogue references without changing ISO source identifiers.
- Detailed security Annex D cross-reference, including WP.xxSA as printed.
- Delivery package composition rules by Agreement and Delivery Instructions.

## 17. Source reference

Primary source: user-supplied **ISO/IEC 29110-5-1-2:2025 (English)**, 102-page PDF supplied in this Project.
- Clause 4 conventions: Work Product states, source/input/output/internal definitions, and task-table interpretation (standard pages 8–10).
- Clauses 6–7: PM and SI process/activity/task tables (standard pages 13–36).
- Clause 8: roles (standard pages 36–37).
- Clause 9: Work Product state definitions and WP.01–WP.23 descriptions (standard pages 37–51).
- Clause 10: software tools (standard pages 51–52).
- Annex A: Support Process and WP.A.01–WP.A.04 (standard pages 53–61).
- Annex B: additional testing tasks, Tester role, and WP.T01–WP.T07 (standard pages 62–73).
- Annex C: accessibility tasks and Tables C.7–C.8 (standard pages 74–81).
- Annex D: security additions and Tables D.7–D.12 (standard pages 82–89).
- Annex E: deployment package guidance (standard pages 90–91).

This document contains original summaries and mappings only. The licensed standard remains authoritative for full wording, diagrams, tables, and interpretation.

The proposed [Work Product Template Design Specification](work-product-template-design-specification.md) provides the representation map and logical template composition for WP.01–WP.23, while preserving ISO baseline content and separating informative Annex Work Products. It remains Proposed pending User review.
