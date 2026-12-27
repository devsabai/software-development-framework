# Project Management and Project Control Work Product Definitions

**Status:** Proposed — Phase 3 design baseline for User review; not an active Project execution policy.
**ISO baseline:** ISO/IEC 29110-5-1-2:2025, Clause 9 Tables 13, 15, 16, 19, 21, 23 and 24; PM.02, PM.03 and PM.04 task tables.
**Related:** [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Priority Work Product Definitions](priority-work-product-definitions.md), [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md), [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 1. Purpose and interpretation

This document defines seven Project Management and project-control Work Products:
- WP.01 Acceptance record
- WP.03 Change request
- WP.04 Correction register
- WP.07 Meeting record
- WP.09 Progress status record
- WP.11 Project repository
- WP.12 Project repository backup

The definitions complement the first five priority definitions in the Priority Work Product Definitions document (WP.02, WP.10, WP.13, WP.16 and WP.21).

Each item separates ISO baseline content/states, AISDF collaboration additions, and conditional content. The summaries are concise paraphrases; the standard remains authoritative. AISDF role mapping does not replace ISO task-level roles. Applicable ISO states are not a universal AISDF workflow.

## 2. Shared role and authority rules

| AISDF role | Collaboration responsibility | Authority boundary |
|---|---|---|
| User / Customer / authorized Product Owner | Clarifies changes, participates in reviews, confirms customer decisions and acceptance. | Retains customer decisions and acceptance authority assigned by Agreement and ISO task. |
| PM | Coordinates monitoring, status, change/correction handling, meetings, repository controls and closure evidence. | Approves only within authority assigned by the relevant ISO task and Project governance. |
| Technical Leader (TL) | Contributes technical/cost/schedule impact assessment, project-control review and repository recovery verification. | Technical review does not itself authorize customer scope changes or acceptance. |
| Work Team (WT) | Supplies actual progress, problems, risks, impact information, corrective actions and meeting inputs. | Supplying evidence does not confer approval authority. |
| BA / SA / DEV / QA | Analyze impacts and provide requirements, design, implementation, test and quality evidence. | Recommend and evidence; approvals remain with explicitly authorized humans. |
| AI role | Drafts records, reconciles information, identifies gaps and prepares impact/status summaries. | Must not fabricate signatures, infer approval from silence, self-approve or change baselines without authorization. |

The ISO task table's role assignments govern each task. Where the ISO task explicitly assigns approval to the customer, preserve that decision point. Read Clause 9 applicable states and task-table input/output state labels in their own contexts; do not silently normalize differing terms. A record is not signed, approved, published or accepted merely because AI created it.

## 3. WP.01 — Acceptance record

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 3.1 Purpose and outcome
Documents customer acceptance of Project deliverables — the Work Products listed for delivery to the customer. It records the acceptance event and outcome; it does not replace the Agreement, Delivery Instructions, Validation Record or delivered Software Product.

### 3.2 Content definition

**ISO baseline content**
- Record receipt of delivery and date received.
- Identify delivered elements.
- Record validation against defined customer acceptance criteria.
- Identify open issues, if applicable.
- Signed by customer and Project Manager, subject to the ISO note for mass-market customers.
- The ISO description notes that the Acceptance Record includes the acceptance criteria and that the development team asks for clarification if needed. Clause 9 lists initiated and signed as applicable states; PM.04.01 labels its task output Acceptance Record [approved]. Preserve this source-context distinction.

**AISDF collaboration additions**
- Record identity/revision and references to Agreement, approved Delivery Instructions and exact delivered Software Product/release baseline.
- Map each delivered item to its identity/revision and receipt evidence.
- Record per-criterion outcome and supporting evidence without redefining criteria after delivery.
- Identify open issues, disposition, owner and follow-up, distinct from accepted scope.
- Record human customer representative and PM, signature evidence, date and approved revision.
- Project reporting labels such as accepted with open issues may be used only when supported by the authorized customer decision; these are not new ISO states.

**Conditional content**
- Separate evidence for staged/partial deliveries where defined by Agreement/Delivery Instructions.
- Electronic-signature, witness, warranty or service-transition evidence when contractually applicable.
- For mass-market customers, use the applicable acceptance mechanism; do not impose an individual signature where the ISO note says it cannot be applicable.

### 3.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Prepare delivery/acceptance package | PM | TL, DEV, QA, BA | Designated Project reviewer | PM coordinates; follows approved Delivery Instructions |
| Confirm receipt and delivered elements | PM records | Customer, delivery personnel | PM / reviewer | Customer representative confirms receipt as applicable |
| Evaluate acceptance criteria | Customer | QA, BA, DEV, TL provide evidence | Customer-designated reviewer | Customer / authorized representative |
| Sign and store record | PM coordinates and stores | Customer | PM checks completeness | Customer and PM sign as specified, except mass-market note |

### 3.4 Inputs and outputs
**Inputs:** WP.10 including Delivery Instructions; WP.02; baselined WP.17; delivered Work Product list; customer criteria and validation evidence; receipt evidence; open issues.
**Outputs:** Initiated/signed WP.01; receipt and acceptance evidence; open issues/follow-up; updated WP.11 containing the approved record.

### 3.5 Review and quality criteria
- Delivered items match authorized Delivery Instructions and identify revisions/baselines.
- Receipt date and delivered elements are clear.
- Each defined criterion has evidence-backed outcome or is explicitly unresolved.
- Open issues are not concealed or represented as accepted without customer decision.
- Required customer/PM signatures are evidenced, with mass-market handling consistent with the ISO note.
- The exact delivery and record revision are identifiable; approved record is stored in WP.11.

### 3.6 Handoffs
PM.04.01 obtains the customer signature and conducts acceptance using signed Delivery Instructions; the task notes that the Software Product is assembled in SI.06. PM.04.02 stores the approved Acceptance Record in WP.11. Delivery or AI-generated status is not acceptance.

## 4. WP.03 — Change request

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 4.1 Purpose and outcome
Identifies a software or documentation problem or desired improvement and requests modifications. It records a controlled request and its impact/decision; initiation does not itself authorize implementation.

### 4.2 Content definition

**ISO baseline content**
- Purpose of change.
- Request states: initiated, evaluated, accepted and rejected. PM.02.03 task output uses approved/rejected wording; retain the Clause 9 states and do not silently treat the task-table label as a renamed Work Product state.
- Requester contact information (e.g. customer or PM).
- Impacted Software Product/component.
- Impact on operation of existing software.
- Impact on associated documentation.
- Criticality and date needed.

**AISDF collaboration additions**
- Stable identity/revision and source category (problem, improvement, requirement, technical or operational change).
- Links to affected requirements, design, components, tests, releases, Work Products, risks, incidents and decisions.
- Impact analysis covering scope, architecture, security/privacy, accessibility, data, integration, quality, testing, deployment, operations, cost, resources and schedule as relevant.
- Options, recommendation and rationale; distinguish facts, estimates and assumptions.
- Decision authority, date, evidence and conditions.
- Implementation owner, verification/validation evidence and closure reference.
- Links to Agreement or Project Plan changes where required.

**Conditional content**
- Production impact, outage window, rollback, customer communications and emergency controls for live services.
- Regulatory, security, privacy, accessibility, migration, supplier and contractual impact where applicable.
- Urgency model/response target only when defined by Project or service governance.

### 4.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Initiate request | Customer or internal requester, including PJM/TL/WT as noted in PM.02.02 | BA, SA, DEV, QA | PM checks completeness | Initiation is not approval |
| Analyze/evaluate | PM coordinates; BA/SA/DEV/QA/TL provide analysis | Customer and affected owners | TL / designated reviewers | Per relevant ISO task and Project governance |
| Negotiate Agreement change | PM with customer | Relevant delivery/commercial roles | PM / reviewer | Customer and PM negotiate customer acceptance where Agreement is affected |
| Approve/reject | PM obtains and records decision | Customer, TL, affected roles | PM checks evidence | PM.02.03 specifies customer or PM approval; PM.03.04 requires customer approval for requirements/Project Plan changes |
| Implement/verify | Assigned delivery role | BA, SA, DEV, QA, TL | Independent reviewer as required | Authorized authority accepts completion; customer approval remains where required |

### 4.4 Inputs and outputs
**Inputs:** Request information; current WP.02, WP.10, WP.13, WP.16, WP.21 and product/component/documentation baselines; WP.09 and relevant risk/incident information.
**Outputs:** Initiated/evaluated/accepted/rejected WP.03; impact and decision evidence; approved changes to plan/requirements as needed; updated affected Work Products and traceability after authorized implementation.

### 4.5 Review and quality criteria
- Purpose/requester, affected product/component and documentation are identifiable.
- Operational impact, criticality and need date are addressed.
- Impact analysis is proportionate; assumptions and unknowns remain visible.
- Decision state and authority are explicit; customer approval is obtained where required.
- Approved changes link to implementation, verification and affected baselines; rejected requests retain rationale.
- Initiated/evaluated requests are not treated as authorization.

### 4.6 Handoffs
PM.02.02 evaluates cost, schedule and technical impact; PM.02.03 obtains approval/rejection and updates WP.10 if needed. PM.02.05 negotiates customer-affecting changes. PM.03.03/PM.03.04 address changes from project assessment and require customer approval for requirements or Project Plan changes. Approved changes feed affected requirements, design, implementation, tests, traceability and planning.

## 5. WP.04 — Correction register

**ISO Basic Profile · Candidate format: Formora Spreadsheet (.fspreadsheet)**

### 5.1 Purpose and outcome
Identifies activities established to correct a deviation or problem concerning accomplishment of the Project Plan. It records corrective actions and follow-up. It differs from WP.03: a correction addresses a deviation/problem in plan accomplishment; a change request proposes modification to software/documentation or requirements/Project Plan.

### 5.2 Content definition

**ISO baseline content**
- Initial problem and defined solution.
- Corrective actions taken.
- Person responsible for completing actions.
- Open date and target closure date.
- State indicator and follow-up actions.
- Applicable ISO states: initiated, approved and completed.

**AISDF collaboration additions**
- Stable item identity and link to originating WP.09, WP.07, risk or other evidence.
- Problem/deviation, detection date, impact and affected plan objective/task/result.
- Root-cause/contributing-factor analysis where proportionate; distinguish confirmed cause from hypothesis.
- Action owner, due date, dependencies, status/completion evidence.
- Review of action effectiveness and residual issue.
- Link to WP.03 when action requires product, documentation, requirement or plan change.
- Closure decision/authority separate from action-owner self-report.

**Conditional content**
- Formal root-cause analysis, CAPA taxonomy, risk treatment, customer notification or audit evidence where required.
- Incident/problem-management linkage for SaaS/Managed Service.

### 5.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Identify deviation/problem | PM, TL or WT | Relevant roles | PM / TL | Identification is not approval |
| Define corrective actions | PM coordinates; action owners define | TL, WT, BA, SA, DEV, QA | TL / reviewer | As assigned by ISO task and Project governance |
| Perform actions | Named action owner | Affected roles | Designated reviewer | Evidence reviewed; avoid self-verification where independence is needed |
| Track/close | PM coordinates | Owners, TL, WT | Effectiveness reviewer | Authorized Project authority accepts closure |

### 5.4 Inputs and outputs
**Inputs:** WP.09 [evaluated]; WP.07 findings; WP.10 [approved]; identified risks/problems/deviations; relevant WP.03 and verification evidence.
**Outputs:** Initiated/approved/completed WP.04 entries; assigned corrective actions/follow-up; closure/effectiveness evidence; linked WP.03 when controlled change is required.

### 5.5 Review and quality criteria
- Initial problem/deviation and relationship to plan accomplishment are clear.
- Actions have responsible person, target date and completion evidence.
- Follow-up and overdue/open actions remain visible.
- Changes to software/documentation/requirements/plan route through WP.03 and relevant approvals.
- Completion is not equated with effectiveness unless reviewed.
- ISO states remain distinct from additional AISDF workflow labels.

### 5.6 Handoffs
PM.02.04 may initiate WP.04 when a problem is detected in work-team review. PM.03.02 establishes actions for deviations/problems/risks and tracks closure. Significant changes route through WP.03. Open actions feed WP.09.

## 6. WP.07 — Meeting record

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 6.1 Purpose and outcome
Records agreements established with customer and/or work team. It records meeting outcomes, issues, open matters and agreements; it does not replace WP.03, an Agreement amendment, approval record or WP.01.

### 6.2 Content definition

**ISO baseline content**
- Meeting purpose, attendee names, date and place.
- Reference to previous minutes.
- What was accomplished.
- Issues raised and open issues.
- Agreements and next meeting, if any.
- Signed by customer and PM as described in the Work Product characteristics.
- Applicable ISO state: approved. PM.02.04/PM.02.05 task outputs label Meeting Record [published], while PM.03.04 refers to Meeting Record [approved]; retain the task context and Clause 9 state separately.

**AISDF collaboration additions**
- Stable record identity, meeting type and Project reference.
- Agenda/expected decisions where used.
- Attendee organization/role and attendance; distinguish statements from decisions.
- Actions with owner, due date and status.
- Decision entries with decision-maker authority, subject/version, rationale and evidence.
- Links to affected Work Products, risks, requirements, change requests and correction items.
- Review/approval history and controlled corrections to minutes.

**Conditional content**
- Confidentiality/distribution classification, customer-specific signatures, workshop outputs or audit evidence where applicable.
- Remote platform/recording/transcript reference only where lawful, authorized and necessary.

### 6.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Convene/facilitate | PM or facilitator | Customer, TL, WT, specialists | PM | PM administers meeting, not customer decisions |
| Capture/draft | PM/recorder; AI may assist | Attendees confirm facts/agreements | PM and attendees | Customer and PM sign/approve as applicable |
| Confirm decisions/actions | Decision/action owners | Participants | PM checks traceability | Authority assigned to each decision |
| Approve/retain | PM coordinates | Customer/work team | Designated reviewer | Human signatories/authority; never AI |

### 6.4 Inputs and outputs
**Inputs:** Meeting purpose/agenda; WP.10; previous WP.07; WP.09; open WP.03/WP.04; relevant requirements, risks and decisions.
**Outputs:** WP.07 with approval evidence; agreements/actions/open issues; WP.03 or WP.04 entries where applicable; inputs to WP.09 and affected Work Products.

### 6.5 Review and quality criteria
- Purpose, date, attendees and previous record are identifiable.
- Accomplishments, issues, open issues and agreements are distinguishable.
- Decisions identify what was agreed and by whom; AI summaries are not approval.
- Actions have owners/due dates where assigned.
- Controlled changes link to WP.03 and affected baselines.
- Required approval/signature evidence is present; corrections do not silently rewrite approved decisions.

### 6.6 Handoffs
PM.02.04 and PM.02.05 use meeting records for work-team/customer review outcomes, problems, agreements and follow-up. Customer-affecting changes route to WP.03; problems may initiate WP.04. Decisions/actions feed WP.09.

## 7. WP.09 — Progress status record

**ISO Basic Profile · Candidate format: Formora Document (.fdocument) and/or Spreadsheet (.fspreadsheet)**

### 7.1 Purpose and outcome
Records Project status against the Project Plan. It provides a dated view of actual performance versus approved plan commitments; it is not a revised plan or authorization to change scope, schedule, resources or budget.

### 7.2 Content definition

**ISO baseline content**
- Actual tasks against planned tasks.
- Actual results against objectives/goals.
- Actual resource allocation against planned resources.
- Actual cost against budget estimates.
- Actual time against planned schedule.
- Actual risk and mitigation against previously identified risks.
- Deviations from planned tasks and reasons.
- PM signature.
- Applicable ISO state: published.

PM.02.01 specifies recording actual tasks, results, resources/effort, cost, elapsed time and defects. PM.03.01 evaluates actual tasks, results, resource allocation, cost, time and risks against the approved Project Plan.

**AISDF collaboration additions**
- Reporting period, publication date, Project Plan baseline/revision and data cut-off.
- Status indicators only where meanings/thresholds are defined by the Project.
- Variances, explanations, source evidence and confidence/data gaps.
- Risks/issues/deviations with owners, impact, trend and next action.
- WP.03 and WP.04 items raised/updated as a result.
- Forecasts/estimates-to-complete distinct from actuals and approved baseline.
- PM review/signature evidence and publication revision.

**Conditional content**
- Earned-value measures, service/operational metrics, release metrics, security/quality trends or customer reporting views when selected.
- Cost/resource detail restrictions and customer-specific reporting formats when required.

### 7.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Capture actuals | PM coordinates; WT supplies task/result/resource/effort data | DEV, QA, BA, SA, TL | PM / TL | Source owners confirm their data |
| Evaluate progress/variances | PM with TL and WT | All role owners | Project reviewer | PM publishes; customer decisions remain separate |
| Identify corrective actions/changes | PM coordinates | TL, WT, BA, SA, DEV, QA | Relevant reviewers | PM/TL/customer according to task |
| Publish | PM | Contributors validate data | PM / reviewer | PM signature/publication as required |

### 7.4 Inputs and outputs
**Inputs:** WP.10 [approved]; actual task/milestone data; work results; resource/effort/cost/time data; defects; risks/mitigations; WP.07; WP.03 and WP.04.
**Outputs:** Evaluated/published WP.09; variance/risk information; initiated/updated WP.04; initiated WP.03 for significant deviations/required changes; project review/customer communication inputs.

### 7.5 Review and quality criteria
- Reporting period and Project Plan baseline are explicit.
- Actuals and forecasts are distinct.
- Planned-versus-actual comparison covers relevant ISO-listed dimensions.
- Deviations/reasons are visible; missing data are disclosed.
- Risks/mitigations reflect current evidence.
- Corrective actions and changes link to WP.04/WP.03 rather than silently altering the plan.
- PM signature and published state are evidenced.
- Status does not imply customer approval, change approval or acceptance.

### 7.6 Handoffs
PM.02.01 monitors execution and records actuals. PM.03.01 evaluates progress; PM.03.02 initiates corrective actions; PM.03.03 identifies changes and PM.03.04 obtains customer approval when requirements or Project Plan changes are involved. WP.09 feeds WP.07, WP.04, WP.03 and planning decisions.

## 8. WP.11 — Project repository

**ISO Basic Profile · Candidate implementation: controlled Project repository; not a Formora Work Product file**

### 8.1 Purpose and outcome
An electronic container to store Project Work Products and deliverables. It supports storage, retrieval, browsing, sharing and access control, preserves released versions, supports status visibility and tracks Work Product changes to Change Requests. It is a Project capability/container, not a single Formora file.

### 8.2 Content and capability definition

**ISO baseline content/capabilities**
- Stores Project Work Products and released Work Products.
- Storage/retrieval and browsing.
- Content listing with attribute descriptions.
- Sharing/transfer between affected groups.
- Effective access controls.
- Maintains Work Product descriptions.
- Recovery of archive versions.
- Work Product status reporting.
- Tracks Work Product changes to Change Requests.
- Applicable ISO states: recovered and updated.

**AISDF collaboration additions**
- Repository identity/location, owner/administrator and access mechanisms.
- Controlled catalogue of Work Product IDs, descriptions, revisions, owners, source classification and status.
- Version/baseline identity and change history linked to WP.03.
- Least-privilege access, authorized sharing and access review.
- Working/review/approved/baselined/released areas or equivalent controls where supported.
- Integrity, retention/archival and retrieval evidence.
- Status/reporting view and recovery verification linked to WP.12.
- Separation of Project repository content from private AISDF Framework execution records.

**Conditional content**
- Branching/merge controls, signed commits, immutable release storage, artifact attestations, encryption/key management, audit logs, data residency, legal hold and supplier/cloud controls when required.
- Customer export/handover and exit arrangements for SaaS/Managed Service or Project closure.

### 8.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Establish repository strategy | PM coordinates in WP.10 | TL, WT, security/privacy roles | TL / reviewer | Authorized Project authority |
| Administer access/storage | Repository administrator / assigned role | PM, TL, Work Product owners | Security/Project reviewer where required | Access owner under Project governance |
| Store/update Work Products | Work Product owners; tooling records changes | Contributors/reviewers | Relevant Work Product reviewer | Each Work Product's own approval authority |
| Track change/release | PM / configuration role | Change owner, TL, QA, owners | Designated reviewer | Authorized change/release authority |
| Recover archive | Administrator / TL as assigned | PM and affected owners | TL verifies as assigned | Project authority accepts recovery evidence |

### 8.4 Inputs and outputs
**Inputs:** WP.10 repository/version-control strategy; Work Products/deliverables; approved WP.03; metadata/status; access authorization; WP.12.
**Outputs:** Controlled WP.11; stored/retrievable Work Products/releases; content listing/status; change traceability; recovered/updated repository evidence.

### 8.5 Review and quality criteria
- Location/access mechanisms are defined in WP.10.
- Authorized users can store, retrieve, browse and share intended Work Products.
- Access controls protect Project information.
- Released/baselined items and archive versions are identifiable/retrievable.
- Descriptions/status can be reported.
- Changes are traceable to WP.03 where applicable.
- Project repository and private Framework execution records remain separate.
- Archive recovery is tested/evidenced, not assumed.

### 8.6 Handoffs
PM.01.15 establishes the repository using the version-control strategy. PM.01.16 and PM/SI tasks incorporate Work Products. PM.02.06 adds Project Management artifacts to backup; PM.02.07 verifies recovery using WP.12 and updates WP.11 as recovered. PM.04.02 stores the approved WP.01. The repository does not replace individual Work Product approval governance.

## 9. WP.12 — Project repository backup

**ISO Basic Profile · Candidate implementation: backup/recovery repository or mechanism**

### 9.1 Purpose and outcome
A repository used to back up WP.11 and, if necessary, recover the information. It protects the ability to restore Project information and is distinct from the primary Project Repository.

### 9.2 Content and capability definition

**ISO baseline content/capabilities**
- Backs up the Project Repository.
- Supports recovery of repository information when necessary.
- Applicable ISO state: recovered. PM.02.06 labels the task output Project Repository Backup [established], while Clause 9 lists recovered as its applicable state; PM.02.07 then verifies recovery. Preserve these distinct contexts.
- PM.02.06 adds Project Management artifacts to the repository backup using the version-control strategy.
- PM.02.07 verifies recovery using the backup and checks that Work Products which should be backed up can be recovered.

**AISDF collaboration additions**
- Backup scope/exclusions and source repository identity.
- Method, schedule/frequency, retention and storage location.
- Responsible operator and access/security controls.
- Completion/failure evidence and exception handling.
- Recovery procedure, prerequisites, dependencies and verification evidence.
- Test scope/date/result, restored revision and integrity checks.
- RPO/RTO only where selected by Project risk, contract or service requirements; these are not asserted as ISO WP.12 fields.
- Links to WP.11 and corrective/incident records for failures.

**Conditional content**
- Off-site/immutable copies, encryption/key recovery, geographic separation, disaster recovery, automated monitoring and quantified RPO/RTO where justified.

### 9.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Define backup approach | PM coordinates in WP.10 | TL, repository administrator, security/privacy roles | TL / reviewer | Authorized Project authority |
| Perform backup | Repository administrator / operator | PM, repository tooling | Operational reviewer | Completion is evidenced, not self-certified as recoverable |
| Verify recovery | TL with administrator as assigned by PM.02.07 | PM and affected owners | Independent reviewer where required | Authorized Project authority accepts recovery evidence |
| Handle failure | PM coordinates | TL, operator, affected owners | Security/quality reviewer as needed | Authorized authority approves corrective action/residual risk |

### 9.4 Inputs and outputs
**Inputs:** WP.11; approved WP.10/version-control strategy; backup scope/schedule; content inventory; recovery procedure; access/key information where applicable.
**Outputs:** WP.12; backup evidence; recovered WP.11 evidence after PM.02.07 verification; identified gaps/corrective actions.

### 9.5 Review and quality criteria
- Backup source and scope are identifiable.
- Project Management artifacts and required Work Products are included according to Project strategy.
- Completion and exceptions are evidenced.
- Recovery is verified for Work Products that should be backed up, as required by PM.02.07.
- Recovered content is checked for identity, revision and integrity.
- Backup access is controlled.
- RPO/RTO claims exist only when defined, measured and applicable.
- Backup existence alone is not proof of successful recovery.

### 9.6 Handoffs
PM.02.06 adds Project Management artifacts to backup. PM.02.07 verifies recovery using WP.12 and updates WP.11 as recovered. Failures feed WP.04 corrective actions and, where repository/service changes are needed, WP.03 or the applicable service process.

## 10. Cross-Work Product consistency rules

1. WP.09 compares actual performance with approved WP.10; it does not silently revise the plan.
2. WP.03 controls requested software/documentation/requirement/plan modifications; WP.04 tracks corrective actions for deviations/problems in plan accomplishment. Link them when correction requires controlled change.
3. WP.07 records agreements and issues; formal change/acceptance approvals remain in the appropriate Work Product/task.
4. WP.01 records customer acceptance; delivery or repository upload alone is not acceptance.
5. WP.11 stores Work Products/versions; it does not own their semantic approval.
6. WP.12 supports backup/recovery; only actual verification demonstrates recoverability.
7. Approved WP.03 changes are reflected in affected requirements, design, software, tests, traceability, plan and delivery information.
8. Apply ISO states according to source definitions; do not infer state from file creation or AI activity.
9. Customer/PM signatures and decisions are human evidence; AI cannot fabricate or self-approve.
10. Repository access/status, Work Product content, approval evidence and delivery/acceptance are distinct dimensions.

## 11. Formora representation guidance and capability limits

| Work Product | Candidate representation | Rationale and limits |
|---|---|---|
| WP.01 | Document (.fdocument) | Narrative delivery/receipt/criteria/outcome record; do not invent signature workflow semantics. |
| WP.03 | Document (.fdocument) | Decision and impact narrative; structured register may be maintained separately where useful. |
| WP.04 | Spreadsheet (.fspreadsheet) | Structured corrective actions, owners, dates, states and follow-up. Formula-derived counts/aging may use only the pinned Formula Language contract; source action data remain authoritative. |
| WP.07 | Document (.fdocument) | Narrative meeting record. |
| WP.09 | Document (.fdocument) plus optional Spreadsheet (.fspreadsheet) | Human-readable report and structured actual/plan comparisons. Formulas only under the pinned contract; cached values are not authoritative. |
| WP.11 | Repository capability / Project configuration | Not a Formora file; stores Formora Work Products and other controlled assets. |
| WP.12 | Backup/recovery capability and evidence | Not a Formora file; behavior belongs to selected repository/infrastructure controls. |

Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, and Collaboration Extension 1.0.0 are Draft at revision f1cf1549b281afa12e5cfe76b04652fd2724f187; canonical extensions are .fdocument and .fspreadsheet. Spreadsheet formulas are supported only under the explicit Formula Language 1.0.0 contract, including defined functions and same-Spreadsheet cross-Sheet reference rules. Formula source is authoritative; cached values are not. Collaboration suggestions are limited to the defined single-operation model and require human Accept; do not invent XML elements, attributes, workflow semantics, formula functions, repository capabilities or backup behavior. Application UI/authentication remains unverified. See [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 12. ISO source traceability and limitations

Primary source: user-supplied ISO/IEC 29110-5-1-2:2025 (English).
- Clause 9 Tables 13, 15, 16, 19, 21, 23 and 24 define the seven Work Product names, descriptions and applicable states.
- PM.02 covers monitoring, change evaluation/approval, work-team/customer review meetings, backup incorporation and recovery verification.
- PM.03 covers progress assessment, corrective actions, change identification and customer approval of changes to requirements/Project Plan.
- PM.04 covers customer acceptance signature and storage of the Acceptance Record in the Project Repository.
- Summaries are original paraphrases. The licensed standard remains authoritative for full wording, task tables, notes, role abbreviations and interpretation.

This document is an AISDF proposal and mapping aid. It does not claim ISO conformity, customer approval or implementation of repository/backup tooling.
