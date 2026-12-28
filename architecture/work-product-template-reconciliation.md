# AISDF Work Product Template Reconciliation — WP.01–WP.23

**Status:** Reconciliation approved by User on 2026-12-28. This approves the reconciliation result only; it does not approve the overall Template Design Specification or any generated template artifact.
**Date:** 2026-12-28
**ISO baseline:** ISO/IEC 29110-5-1-2:2025, Basic Profile; Clause 9 Tables 13–35 (printed pages 39–51), Clause 6 PM tasks, Clause 7 SI tasks, and Clause 4.2 conventions.
**AISDF baseline:** Individually approved WP.01–WP.23 directions dated 2026-12-28; [Individual Approval Register](../decisions/work-product-template-approvals.md).
**Formora baseline:** Core/Document/Spreadsheet/Collaboration Extension 1.0.0 Draft at revision `0faf93b2399b5705e21fbabd488e5371fdce557f`; see [Formora Adoption Baseline](formora-spec-adoption.md).
**Related:** [Template Design Specification](work-product-template-design-specification.md), [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Definition Consistency Review](work-product-definition-consistency-review.md).

## 1. Purpose and reconciliation method

This report reconciles the 23 individually approved AISDF template directions against the ISO Basic-profile Work Product inventory and the applicable PM/SI process model. It checks identity, ISO source, Clause 9 purpose/content, applicable ISO states, representation/authority boundaries, and important handoffs. It is a design-level reconciliation, not an ISO conformity assessment, independent audit, or approval of templates.

The ISO conventions in 4.2 distinguish Clause 9 Work Product states from task-table input/output states and identify process inputs, outputs and internal Work Products. Therefore this report preserves those as separate dimensions. ISO task names and role assignments remain authoritative in the standard; the activity references below indicate the principal process area and are not a replacement for a complete task-by-task execution plan.

## 2. WP.01–WP.23 reconciliation matrix

| ISO WP | ISO Clause 9 identity / source / states | Approved AISDF direction and representation | Main process relationship and reconciled boundary |
|---|---|---|---|
| WP.01 | Acceptance record; PM; `initiated`, `signed` | `.fdocument`; record receipt, delivered elements/versions, acceptance criteria, open issues and customer/PM signatures where applicable | PM.04 closure. Formal customer acceptance of deliverables; apply the ISO PM.04 note that a signed acceptance record may not apply to mass-market customers. Not SI.06 internal handover, WP.22 validation, or WP.17 release-set status. |
| WP.02 | Agreement; Customer and PM; `approved`, `reviewed`, `baselined` | `.fdocument`; product/purpose, scope/exclusions, objectives, general requirements, deliverables, parties/authority and customer/PM signatures | Customer input to PM planning; controls agreed work and deliverables. Requirement-level elaboration belongs in WP.13; changes impacting Agreement require authorized change control. |
| WP.03 | Change request; SI, Customer and PM; `initiated`, `evaluated`, `accepted`, `rejected` | `.fdocument`; request, requester, purpose, criticality/need date, affected software/docs, operational/documentation impact, decision and links | PM.03/change management with SI impact analysis. Records requested change; does not substitute for WP.04 corrective actions for plan deviations. |
| WP.04 | Correction register; PM; `initiated`, `approved`, `completed` | `.fspreadsheet`; deviation/problem, source, impact, corrective action, owner, due date, approval, follow-up and completion evidence | PM.03 corrective action/control. Tracks remediation of plan problems/deviations; not a customer-requested product change record. |
| WP.05 | Implementation environment; SI; `established` | `.fdocument`; selected development/design/construction/test tools, versions/configuration, purpose, dependencies/access and establishment evidence | SI.01 initiation/environment readiness and later SI execution. Describes tools selected; distinguish from WP.06 maintenance-oriented environment description and WP.08 operational environment. |
| WP.06 | Maintenance documentation; SI; `validated`, `baselined` | `.fdocument`; product elements/structure and development/test environment knowledge for maintenance personnel | SI.06 product assembly/handover. Technical maintenance audience; not end-user instructions (WP.18) or operations guidance (WP.08). |
| WP.07 | Meeting record; PM; `approved` | `.fdocument`; purpose, attendees, date/place, prior record, outcomes, issues, agreements, open issues, next meeting and sign-off where applicable | PM.02/PM.03 review meetings and agreement tracking. Decisions/actions should link to affected WPs; a meeting record does not itself authorize a controlled change unless the authorized decision is explicit. |
| WP.08 | Product operation guideline; SI; `verified`, `baselined` | `.fdocument`; operational-use criteria, environment, tools/material, warnings, start-up/operation, FAQ/help, warranty/replacement as applicable | SI.06 assembly; conditional task/delivery applicability must be respected. Operations personnel audience; do not merge with WP.06 or WP.18. |
| WP.09 | Progress status record; PM; `published` | `.fdocument`; reporting period, actual vs plan, objectives, resources, cost, schedule, risks, deviations, corrective actions and next period | PM.03 assessment/control. Reports observed project status against WP.10; it is not the plan or correction register. |
| WP.10 | Project plan; PM; `validated`, `accepted`, `updated`, `reviewed` | `.fdocument`; lifecycle, scope, deliverables, tasks/dependencies, duration, resources, effort/cost, team, schedule, risks, quality/verification, repository/version control, backup/recovery and Delivery Instructions | PM.01 planning; baseline for PM/SI execution and PM.03 monitoring. May link a structured Sheet for detailed schedule/resource/task data, with one declared authority per fact. |
| WP.11 | Project repository; PM; `recovered`, `updated` | Native GitHub Project repository as primary controlled storage/version history; companion `.fdocument` only if useful | PM repository establishment/incorporation. The repository itself is the Work Product; companion description cannot replace repository capabilities, access control, content, version history or recovery. |
| WP.12 | Project repository backup; PM; `recovered` | Git repository and committed history are accepted as backup/recovery mechanism; restore of committed revision via Git counts as Restore; working clones are additional copies; no separate dedicated backup repository mandated | PM.01/PM repository strategy and recovery. Keep WP.12 distinct from WP.11. Evidence must address synchronization/copy currency, uncommitted/untracked exclusions, recoverability and restore result; a single copy without recovery evidence is an assurance gap. |
| WP.13 | Requirements specification; SI; `verified`, `validated`, `baselined` | `.fdocument`; unique, clear, verifiable/assessable requirements; quality-characteristic prompts, constraints, Agreement requirement traceability and product/project context | SI.02 requirements analysis; SI.02.04 verification via WP.23 and SI.02.05 customer validation/approval via WP.22. Preserve ISO states and distinguish verification from validation. |
| WP.14 | Software; SI; `tested`, `corrected`, `baselined` | Authoritative native integrated source/build/package artifacts; optional companion `.fdocument` Build & Integration Manifest | SI.04 construction, SI.05 integration/test and SI.06 assembly. Integrated Software item; not an inventory of separate components (WP.15) or complete delivery set (WP.17). |
| WP.15 | Software components; SI; `unit tested`, `corrected`, `baselined` | Authoritative code units/source modules/packages; optional companion `.fspreadsheet` Component Inventory/Manifest | SI.04 construction and SI.05 integration. Describes actual related code units; no assumed microservices, language, package manager or build technology. |
| WP.16 | Software design; SI; `verified`, `approved` | `.fdocument`; architecture and detailed design including components/relationships, interfaces, performance, security, database, error/recovery, I/O/storage, data structures and program structure | SI.03 architecture/detailed design; trace to WP.13 and forward to WP.15/WP.14 and test design. No mandatory architecture pattern or notation. |
| WP.17 | Software product; SI; `delivered`, `accepted` | `.fdocument` Release Manifest/Package Index plus authoritative release package; identifies baseline, Delivery Instructions, exact WP/artifact revisions/states, components/docs, consistency and delivery channel | SI.06 assembly and internal handover to PM; PM.04 performs formal customer delivery/acceptance with WP.01. WP.17's ISO state is not evidence of customer signature by itself. |
| WP.18 | Software user documentation; SI; `preliminary`, `verified`, `baselined` | `.fdocument`; user procedures, installation/de-installation, concept of operations, resources/environment, access/exit, commands/messages, warnings, troubleshooting and support | SI.06 assembly; conditional task/delivery applicability must be respected. End-user audience and plain understandable language; distinct from WP.06 and WP.08. |
| WP.19 | Test cases and test procedures; SI; `verified`, `baselined` | `.fdocument`; test cases and ordered procedures, items, inputs/outputs, environment, prerequisites, interface dependencies, actions and expected results | SI.05 integration/test. Test design/specification, not execution results. Annex B WP.T03/WP.T04 are separate additional testing Work Products and must not replace or rename Basic WP.19. |
| WP.20 | Test report; SI; `initiated`, `[defects] corrected`, `baselined` | `.fdocument`; actual execution, tested item/version, test outcomes, defect summary/details, severity/function/test-case links, origin/resolution and retest/correction evidence | SI.05 execution and defect correction. Distinct from WP.19 specification and WP.21 mapping. Annex B test execution documentation/incident report are additional Annex artifacts, not silent replacements. |
| WP.21 | Traceability record; SI; `verified`, `baselined`, `updated` | `.fspreadsheet`; forward/backward mappings from requirements to design, components, test cases/procedures and results; coverage/gaps and evidence references | SI.02–SI.06 traceability updates. Structured relationship record; it does not replace source Work Products or test evidence. |
| WP.22 | Validation record; SI; `initiated`, `approved` | `.fdocument`; participants, date/place/duration, validation checklist, passed/failed/pending items, defects and PM/customer signatures | SI.02.05 requirements validation/approval and applicable SI validation tasks. Confirms intended-use/customer needs; not WP.23 conformance verification or WP.01 acceptance of delivered set. |
| WP.23 | Verification record; PM and SI; `initiated`, `approved` | `.fdocument`; participants, date/place/duration, verification checklist, passed/failed/pending items, defects and author signature; linked item/requirement/evidence identifiers | PM/SI verification tasks, notably SI.02.04 requirements verification and verification of other Work Products. Confirms specified requirements are fulfilled; not validation or customer acceptance. |

## 3. Reconciled cross-Work Product rules

### 3.1 Identity, sources and states

- All 23 ISO IDs, names, Clause 9 source processes and applicable states are retained exactly as listed in the Work Product Catalogue.
- Clause 9 states are not conflated with task-table states (for example `initiated`, `updated`, `verified`, `baselined`) or AISDF collaboration workflow statuses. Keep each state in its source context.
- A Clause 9 source-process label does not, by itself, determine the individual producer, reviewer or approver. Task-level role assignments, Agreement and Project governance determine authority.
- A baseline is an approved configuration item fixed at a point in time; file creation or AI drafting is not baseline approval.

### 3.2 Core boundaries and handoffs

1. WP.02 Agreement → WP.10 Project Plan → PM/SI execution; WP.13 requirements are elaborated from and traceable to the approved Agreement.
2. WP.03 records requested change; WP.04 records corrective action for deviations/problems against the plan. They may cross-reference but are not merged.
3. WP.11 is the repository; WP.12 addresses backup/recovery of repository information. A repository's version history and an independently recoverable copy are distinguishable evidence concerns.
4. WP.05 describes the selected implementation tools; WP.06 documents technical maintenance context; WP.08 documents operation/management; WP.18 guides end users.
5. WP.13 requirements → WP.16 design → WP.15 components/WP.14 integrated software → WP.19 test specification → WP.20 execution/report, with WP.21 maintaining forward/backward links and results.
6. WP.23 verification, WP.22 validation, WP.17 release assembly/handover, and WP.01 customer acceptance are separate evidence and decision points. Passing one does not imply the next.
7. SI.06 assembles and hands the product internally to PM; PM.04 performs formal customer delivery and records customer acceptance.
8. Native code, executable/package bytes, repository contents, and backup data remain in their authoritative systems. Companion Formora documents/sheets describe or index them; they do not replace the artifact.

### 3.3 Conditionality and Annex boundaries

- All 23 Clause 9 Work Products remain in the Basic-profile catalogue. Conditional task outputs (notably WP.08 Product operation guideline and WP.18 Software user documentation where customer-required and listed in Delivery Instructions) are conditional in execution, not deleted from the catalogue.
- Annex A is the informative Support Process and adds support-specific Work Products; Annex B adds testing tasks/roles/Work Products; Annex C adds accessibility tasks/Work Products; Annex D adds security tasks/Work Products. Annex E is informative deployment-package guidance. These do not replace or renumber Basic WP.01–WP.23.
- Annex B WP.T03/WP.T04 and Basic WP.19 are related but distinct information items. Annex B WP.T05/WP.T06 are not synonyms for WP.20.

## 4. Reconciliation findings and disposition

| ID | Finding | Disposition |
|---|---|---|
| R-01 | ISO Clause 9 identity, source and state coverage is complete across WP.01–WP.23. | Reconciled; retain catalogue inventory as the canonical ISO list. |
| R-02 | Several Work Products share lifecycle vocabulary, but Clause 9 states, task-table states and AISDF workflow statuses have different meanings. | Reconciled by explicit state separation; do not collapse into one universal status field. |
| R-03 | WP.17 `delivered`/`accepted`, PM.04 delivery/acceptance and WP.01 signed acceptance can be misread as one event. | Reconciled as distinct SI assembly/release state and PM customer acceptance evidence. |
| R-04 | WP.11/WP.12 Git-based model must not imply that an uncommitted workspace or a lone inaccessible copy is recoverable backup. | Approved direction retained; make synchronization, copy currency, exclusions and restore evidence explicit. Residual implementation assurance remains. |
| R-05 | WP.08/WP.18 are in Clause 9 but their tasks may be conditional on customer requirement and Delivery Instructions. | Reconciled: keep catalogue identity; include execution/content only when applicability is established. |
| R-06 | Basic WP.19/WP.20 can be confused with Annex B's expanded test artifacts. | Reconciled: keep Basic Work Products intact and separately classify Annex B additions. |
| R-07 | Companion Formora representations for native code/repository/backup/release artifacts could be mistaken for the artifacts themselves. | Reconciled: authoritative native artifact/system remains primary; Formora companion is an index/manifest only. |
| R-08 | The approved WP.13/WP.21 directions use Formora Document/Spreadsheet under a Draft specification; Application and preservation-capable Reader/Writer evidence are not established. | No change to approved directions; retain implementation readiness gates and limitations. |

The User approved this reconciliation result on 2026-12-28. No finding in this pass is treated as authority to change an individually approved direction. If subsequent implementation reveals a substantive conflict, submit a scoped change proposal under the approved Work Product file-type/design-decision policy and preserve prior approval evidence.

## 5. Design decisions retained (not re-opened)

- The user's approved direction for each WP.01–WP.23 remains controlling; this report does not re-approve or amend them.
- WP.11 GitHub repository and WP.12 Git-based backup/restore approach remain as individually approved; residual operational evidence is recorded above.
- `.fdocument` / `.fspreadsheet` choices and native artifact boundaries remain as approved. The general file-type policy permits future changes only through explicit impact analysis and User approval.
- Project-based Delivery, SaaS and Managed Service continue to share one Basic-profile template baseline with conditional sections driven by Agreement, delivery instructions, service boundary and applicability assessment.
- Formora remains Draft at the pinned revision. No Application UI, auth, atomic workflow, Reader/Writer preservation or independent interoperability capability is inferred from schema/fixture validation.

## 6. Open implementation and approval gates

1. User review of this reconciliation and the consolidated Template Design Specification.
2. After approval of the overall design, implement detailed template specifications and/or prototypes in controlled increments; individual WP approval remains scoped to its approved direction.
3. Validate each generated Formora artifact against the pinned Core/Document/Spreadsheet schemas and semantics; preserve unknown content, IDs, order and references.
4. Establish independent Reader/Writer round-trip and preservation evidence before relying on Formora for loss-sensitive production edits.
5. Test human review/approval and deployed Application behavior separately; the Draft extension alone does not establish Application UI/auth behavior.
6. Confirm Project-specific applicability and delivery instructions for conditional WP.08/WP.18 and any Annex additions.
7. Collect WP.11/WP.12 recovery evidence demonstrating that required committed history and any additional copies can be restored within the agreed Project needs.

## 7. Source references

- ISO/IEC 29110-5-1-2:2025, Clause 4.2 (printed pp. 8–10): process/work product notation, source/destination, task tables and baseline convention.
- Clause 5 (printed pp. 11–12): Basic-profile processes, outcomes and PM/SI relationship.
- Clause 6 (printed pp. 12–22): PM process purpose/outcomes/activities/tasks and repository incorporation.
- Clause 7 (printed pp. 22–35): SI process purpose/outcomes/activities/tasks and repository incorporation.
- Clause 9, Tables 13–35 (printed pp. 39–51): all Basic-profile WP descriptions, sources and applicable states.
- Annexes A–E (printed pp. 53–91): informative support/testing/accessibility/security/deployment extensions; separately classified.
- AISDF [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Individual Approval Register](../decisions/work-product-template-approvals.md), and [Work Product File-Type Policy](../decisions/work-product-file-type-policy.md).
