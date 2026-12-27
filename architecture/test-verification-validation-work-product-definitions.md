# Test, Verification and Validation Work Product Definitions

**Status:** Proposed — Phase 3 design baseline for User review; not an active Project execution policy.
**ISO baseline:** ISO/IEC 29110-5-1-2:2025, Clause 9 Tables 31, 32, 34 and 35; PM/SI task tables, especially SI.02, SI.03, SI.04 and SI.05.
**Related:** [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Priority Work Product Definitions](priority-work-product-definitions.md), [Project Management Work Product Definitions](project-management-work-product-definitions.md), [Software Implementation Work Product Definitions](software-implementation-work-product-definitions.md), [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md), [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 1. Purpose and interpretation

This document completes the detailed definitions for the remaining four Basic Profile Work Products:
- WP.19 Test cases and test procedures
- WP.20 Test report
- WP.22 Validation record
- WP.23 Verification record

The definitions preserve the ISO Clause 9 descriptions and states while explaining task-level handoffs. They do not replace the ISO task tables or establish an execution policy. The ISO standard remains authoritative; summaries below are concise paraphrases.

### 1.1 Four distinct concepts

| Concept | Primary question | Main evidence / Work Product | What it does not establish by itself |
|---|---|---|---|
| Test execution | Did the software/component behave as expected under defined test conditions? | WP.19 defines cases/procedures; WP.20 records execution and defects; WP.21 may link test results. | Overall fitness for intended use, customer acceptance, or release authorization. |
| Verification | Does a specified Work Product conform to its specified requirements/design and applicable review criteria? | WP.23 records verification execution; relevant task outputs may also update the reviewed Work Product. | That the product meets actual user needs in use, or that the customer accepted it. |
| Validation | Does the requirements/product satisfy user needs and agreed expectations, including intended use/usability where applicable? | WP.22 records validation execution. | That all technical requirements have been verified, every test passed, or formal product acceptance has occurred. |
| Customer acceptance | Has the authorized customer accepted the delivered product/work products under the Agreement and Delivery Instructions? | WP.01 Acceptance record and PM.04 evidence. | This is not replaced by WP.20, WP.22, WP.23, a successful build, or a technical baseline. |

The same session or test event may contribute evidence to more than one activity only when the relevant criteria, participants, authority and records are explicitly satisfied. Do not silently relabel a test as validation or a review as independent verification.

## 2. Shared role and authority rules

| AISDF role | Collaboration responsibility | Authority boundary |
|---|---|---|
| User / Customer / authorized Product Owner | Supplies user needs, intended-use context, acceptance criteria and validation participation; reviews outcomes and makes customer decisions. | Customer validation/approval/acceptance remains with the authorized human representative. |
| PM | Coordinates validation planning and evidence, ensures WP.22/WP.23 are stored and linked, tracks issues and customer decisions. | Does not replace technical verification or customer authority; does not sign on behalf of the customer. |
| BA / Analyst (AN) | Supports requirements verification/validation, prepares checklists and ensures requirements are understandable, complete and testable. | Does not independently approve customer needs unless authorized. |
| SA / Designer (DES) | Defines test cases/procedures from requirements/design; performs or coordinates design/test-artifact verification as assigned. | Must not treat authorship as independent verification of own work. |
| DEV / Programmer (PR) | Develops unit/integration test cases as assigned, executes tests, corrects defects and records results. | Does not fabricate execution evidence or self-approve where independent review is required. |
| QA / Tester / designated verifier | Prepares/reviews test artifacts, executes or witnesses tests, checks evidence and records defects; supports verification/validation. | Must have suitable competence and objectivity for the assigned activity; AI is not an independent verifier. |
| AI role | Drafts test cases/checklists, checks consistency and traceability, summarizes supplied execution evidence and identifies gaps. | Must not claim a test ran, invent results/defects/participants/signatures, or claim independent verification/validation/acceptance. |

Use the ISO task-table role assignments for each task. AISDF role labels are collaboration mappings and do not replace ISO roles such as CUS, PJM, AN, DES, PR, TL or WT.

## 3. WP.19 — Test cases and test procedures

**ISO Basic Profile · Candidate representation: Formora Document (.fdocument) for test specifications and/or Formora Spreadsheet (.fspreadsheet) for structured case/step data where supported.**

### 3.1 Purpose and outcome
Provides the elements needed to test code. Test cases specify what is to be tested and the inputs/expected outputs and conditions; test procedures specify how the tester performs the test. WP.19 is the definition of test intent and execution instructions, not the record that execution actually occurred.

### 3.2 Content and baseline definition

**ISO baseline content — Test cases may include:**
- Identification of the test case.
- Test items, including unit test cases and integration tests.
- Input specifications.
- Output specifications.
- Environmental needs.
- Special procedural requirements.
- Interface dependencies.

**ISO baseline content — Test procedures may include:**
- Test name, test description and test completion date.
- Potential implementation issues.
- Person who completed the test procedure.
- Prerequisites.
- Procedure steps, including step number, required tester action and expected results.

The applicable Clause 9 states are **verified** and **baselined**. Preserve these Clause 9 states. Task tables also use task-specific labels such as initiated, approved and verified; these describe handoffs in those tasks and do not silently replace the Clause 9 list.

**AISDF collaboration additions**
- Stable test case/procedure identifiers, title, purpose and linked requirement/design/component.
- Test level/type (e.g. unit or integration), scope, priority/risk and test objective.
- Preconditions, setup, test data, environment/configuration and interface/dependency assumptions.
- Explicit inputs, actions, expected results and observable pass/fail criteria.
- Positive, negative, boundary and error-path scenarios where required by risk and design.
- Traceability links to individual requirements, design elements, software components and WP.20/WP.21 results.
- Author, reviewer, version, baseline and change rationale.
- Automation reference/script identity only when such a script exists and is controlled; a script is not a substitute for the readable test intent/procedure.

**Conditional content**
- Security, accessibility, performance, resilience, compatibility, migration, recovery, usability and acceptance-test scenarios when required by risk, contract, regulation or selected Annex extension.
- Specialized test data handling, masking and retention controls where applicable.
- Annex B WP.T03 Test cases and WP.T04 Test procedures remain distinct informative Annex B Work Products. A Project may cross-reference or consolidate representations only if it preserves the identity, source distinction and required content of Basic WP.19 and Annex B items.

### 3.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer / verifier | Approval authority |
|---|---|---|---|---|
| Define integration test cases/procedures | DES per SI.03.06 | AN, PR, CUS (testing data if needed) | AN per SI.03.08; PR reviews completeness per SI.05.02 | AN approval in SI.03.08; subsequent task-specific verification status follows ISO table |
| Define unit test cases | PR per SI.04.04 | DES, QA | PR/TL or assigned reviewer | Project technical authority under task plan; preserve SI.04 output labels |
| Review and update integration tests | PR per SI.05.02 | DES, TL, QA | PR checks completeness as stated in task note | Work Product is output as verified per SI.05.02 |
| Maintain and baseline test specification | Assigned Work Product owner / TL coordination | DES, PR, QA | Designated reviewer | Authorized baseline authority under Project governance |

SI.03.08 assigns AN to verify and obtain approval of test cases/procedures and documents the results in WP.23. SI.05.02 assigns PR to review completeness and update integration tests as needed; it is a distinct later task and must not be confused with SI.03.08 approval.

### 3.4 Inputs and outputs
**Inputs:** WP.13 Requirements Specification [baselined/validated as applicable]; WP.16 Software Design [approved]; WP.05 Implementation Environment [established]; WP.21 Traceability Record [updated]; approved test scope/criteria and relevant data/interface constraints.
**Outputs:** WP.19 [verified, baselined]; unit and integration test case/procedure definitions; updated traceability references; input to WP.20 test execution.

### 3.5 Review and quality criteria
- Each case has a unique identity and a clear test objective/item.
- Inputs, expected outputs, environment, prerequisites and dependencies are sufficiently specified to repeat the test.
- Procedure steps are actionable and expected results are observable.
- Coverage/traceability links to requirements and design are adequate for the planned scope.
- Cases/procedures are consistent with the approved requirements/design and do not contradict one another.
- Test data and environment assumptions are controlled and safe for the intended environment.
- Review/verification and baseline evidence are recorded; drafting alone does not establish verified or baselined status.

### 3.6 Handoffs
SI.03.06 develops integration test cases/procedures from the Requirements Specification and Software Design; SI.03.07 updates WP.21; SI.03.08 verifies and obtains AN approval, recording results in WP.23. SI.04.04 develops unit test cases and SI.04.05 executes them. SI.05.02 reviews the test cases/procedures, establishes/updates the integration environment and tests as needed, and outputs verified test cases/procedures. SI.05.04 executes integration tests using WP.19; SI.05.05 corrects defects and repeats tests until exit criteria are achieved; SI.05.06 updates traceability with integration test cases/results.

## 4. WP.20 — Test report

**ISO Basic Profile · Candidate representation: Formora Document (.fdocument), with structured defect/test-result data in .fspreadsheet where supported.**

### 4.1 Purpose and outcome
Documents test execution. WP.20 is execution/defect evidence, not the test specification (WP.19), verification record (WP.23), validation record (WP.22), or customer acceptance record (WP.01).

### 4.2 Content and baseline definition

**ISO baseline content**
The report may include, for each defect:
- A summary of the defect.
- Related test case.
- Tester who found the defect.
- Defect severity.
- Affected function(s).
- Date the defect originated.
- Date the defect was resolved.
- Person who resolved the defect.

The applicable Clause 9 states are **initiated, [defects] corrected, baselined**. The bracketed qualifier is retained as printed in the supplied standard. SI.05.04 initiates the Test Report; SI.05.05 records defect correction/retesting and publishes the report. Do not treat an initiated report as proof that all tests passed or all defects were resolved.

**AISDF collaboration additions**
- Product/build/baseline identity, test environment and configuration.
- Test cycle/scope, execution dates, test case/procedure version and responsible tester.
- Per-case execution status and actual result/evidence reference (e.g. pass/fail/blocked/not run), without implying these are ISO Clause 9 lifecycle states.
- Defect identity, reproducible description, expected/actual behavior, severity/priority, affected function/component, origin date, reporter, owner, resolution date and resolution reference.
- Retest/regression result and linkage to original defect and test case.
- Summary of execution coverage, blocked/not-run tests, exit criteria and residual risks/known defects.
- Traceability to WP.19, WP.21, software/component baseline and relevant change/correction records.
- Report author/reviewer, revision and publication/baseline history.

**Conditional content**
- Automated test run identifiers, CI pipeline/build links, logs, screenshots, videos, coverage reports, performance/security/accessibility evidence, environment telemetry and external test-lab reports when used and permitted.
- Sensitive test data and security details must be access-controlled; do not embed secrets or personal data unnecessarily.

### 4.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Initiate report and document integration test execution | PR per SI.05.04 | CUS participation as task specifies, DES, QA | TL / QA reviewer | Task-assigned technical authority |
| Correct defects and retest | PR per SI.05.05 | DES, QA, TL | QA / designated reviewer | TL/Project authority controls disposition and exit criteria |
| Publish test report | PR per SI.05.05 | QA, TL | TL / QA | Authorized publication/baseline authority |
| Maintain result/trace links | PR per SI.04.06 and SI.05.06 | QA, DES | TL / QA | Project baseline authority |

### 4.4 Inputs and outputs
**Inputs:** WP.19 [verified]; WP.14 [implemented/verified as task context specifies]; WP.15 [verified]; WP.05 [established]; test environment and approved integration test scope; defect/correction evidence.
**Outputs:** WP.20 [initiated, defects corrected as applicable, baselined]; defect and retest evidence; published report; updates to WP.21; evidence input to release/readiness review.

### 4.5 Review and quality criteria
- Report identifies the software/build, test scope, environment and WP.19 revision used.
- Execution results are traceable to individual test cases/procedures and actual evidence.
- Defects include the ISO-listed information to the extent applicable and are linked to the affected function and test case.
- Corrected defects have a resolution owner/date and retest evidence; unresolved/deferred defects remain visible with authorized disposition.
- Report status does not conceal blocked, failed, skipped or unexecuted tests.
- Exit criteria and residual risk are explicit; publication does not imply customer acceptance.

### 4.6 Handoffs
SI.05.04 performs integration tests and initiates WP.20. SI.05.05 corrects detected defects and performs tests until defects are corrected/exit criteria achieved, then publishes WP.20. SI.05.06 updates WP.21 with integration test cases and results. SI.05.11 incorporates the published test report into the Software Product baseline. The report remains execution evidence; verification/validation/acceptance decisions are separate.

## 5. WP.22 — Validation record

**ISO Basic Profile · Candidate representation: Formora Document (.fdocument).**

### 5.1 Purpose and outcome
Documents the validation execution. Validation assesses whether the requirements/product satisfy user needs and agreed expectations, including intended use and usability where the relevant ISO task specifies them. WP.22 records the validation event and its outcomes; it is not a generic test log or a substitute for formal customer acceptance.

### 5.2 Content and baseline definition

**ISO baseline content — may include:**
- Participants.
- Date, place and duration.
- Validation checklist.
- Passed validation items.
- Failed validation items.
- Pending validation items.
- Defects identified during validation.
- Signature of the Project Manager.
- Signature of the customer.

The applicable Clause 9 states are **initiated** and **approved**. SI.02.04 outputs a published Validation Record and states that validation results are documented in it. Preserve the distinction between Clause 9 states and task-table output labels.

**AISDF collaboration additions**
- Validation purpose, scope, product/requirements version and intended-use context.
- User/customer needs, agreed expectations, user groups and validation criteria.
- Checklist item identity, method/scenario, evidence reference and pass/fail/pending outcome.
- Participant identity/role and whether the participant represents the intended user/customer group.
- Observations, usability issues, defects, impact, owner and disposition/follow-up reference.
- Constraints, assumptions, exclusions and any deviations from the planned validation approach.
- Decision summary, unresolved items and explicit customer/PM review/signature evidence as required by the source task and Project governance.
- Traceability to WP.13, WP.19/WP.20 where test evidence supports a validation item, WP.21, change requests and WP.01 where relevant.

**Conditional content**
- Representative user sessions, field trials, prototypes, operational scenarios, accessibility/user-group participation, domain/regulatory validation and service acceptance scenarios when applicable.
- Remote-session recordings, user feedback data and personal information only where necessary, authorized and appropriately protected.

### 5.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Prepare validation criteria/checklist | AN/BA with PM coordination | Customer, user representatives, DES, QA | PM / customer representative | Authorized customer approves agreed needs/criteria |
| Perform requirements validation | CUS and AN according to SI.02.04 task roles | User representatives, PM, AN | PM / designated reviewer | Customer participation/approval as specified by task; PM signs record as specified |
| Record validation execution | Project team/PM coordinates WP.22 | CUS, AN and actual participants | PM checks completeness | Clause 9 includes PM and customer signatures; signatures must be real and authorized |
| Resolve findings/change impact | Assigned owner through change/correction process | PM, AN, DES, DEV, QA, Customer | Relevant reviewer | Customer approval for scope/requirements changes where required |

### 5.4 Inputs and outputs
**Inputs:** WP.13 Requirements Specification [approved/baselined as task context specifies]; WP.21 [initiated/updated]; product description and agreed expectations; user needs/intended-use context; validation criteria/checklist and available product evidence.
**Outputs:** WP.22 [initiated, approved]; published validation execution record; passed/failed/pending items and defects; change/correction follow-ups where needed; input to requirements baseline and subsequent product decisions.

### 5.5 Review and quality criteria
- Validation criteria are tied to user needs and agreed expectations, not merely internal design details.
- Participants and their roles/user representation are recorded accurately.
- Date/place/duration and checklist outcomes are complete enough to understand the event.
- Passed, failed and pending items are all visible; defects and unresolved issues are not suppressed.
- Customer and PM signatures are present only when actually provided by authorized people.
- Validation conclusions distinguish evidence from assumptions and identify any limits in user coverage or intended-use scenarios.
- Requirements changes or significant deviations are handled through the applicable change process and approvals.
- Validation does not automatically establish formal delivery/acceptance of WP.17.

### 5.6 Handoffs
SI.02.04 validates the software requirements specification with customer/user needs and agreed expectations, including user-interface usability; its task note says results are documented in WP.22 and the task output includes a published Validation Record. The same task identifies a conditional Change Request when significant changes affecting schedule/cost/etc. are needed. Findings feed requirements corrections and subsequent design/implementation. Later product-level acceptance remains governed by PM.04 and WP.01, not by WP.22 alone.

## 6. WP.23 — Verification record

**ISO Basic Profile · Candidate representation: Formora Document (.fdocument).**

### 6.1 Purpose and outcome
Documents the verification execution. Verification checks a Work Product against specified requirements, design, consistency and assigned review criteria. WP.23 records the verification event and results. It is not the same as validation of user needs, test execution reporting, or customer acceptance.

### 6.2 Content and baseline definition

**ISO baseline content — may include:**
- Participants.
- Date, place and duration.
- Verification checklist.
- Passed verification items.
- Failed verification items.
- Pending verification items.
- Defects identified during verification.
- Signature of the author.

The applicable Clause 9 states are **initiated** and **approved**. Relevant SI task tables commonly identify the output as a published Verification Record. Preserve both the Clause 9 state list and task-level output labels in context.

**AISDF collaboration additions**
- Verified Work Product identity, version/baseline and source requirements/design.
- Verification objective, scope, method (review, analysis, inspection, test evidence examination, etc.) and acceptance criteria.
- Checklist item identity, requirement/reference, expected condition, observed evidence and outcome.
- Participant roles, author identity, verifier/reviewer identity and any independence/objectivity declaration required by Project quality arrangements.
- Findings/defects, severity/impact, owner, correction reference and re-verification result.
- Traceability to WP.13, WP.16, WP.19, WP.21 and relevant change/correction records.
- Open/pending items, limitations, assumptions and disposition authority.
- Author signature as Clause 9 describes; any additional reviewer/approver signature is an AISDF collaboration field only where authorized and must not be represented as a verbatim ISO requirement.

**Conditional content**
- Independent review, safety/security/privacy/accessibility assurance, compliance evidence, static analysis, formal methods, audit evidence or specialist sign-off where risk, contract, regulation or selected extension requires it.
- Independence level and organizational separation should be proportional to risk and the nature of the item; do not claim independence when the verifier authored the item or lacks objectivity.

### 6.3 Responsibility mapping

| Verification context | ISO task assignment / responsible | Evidence focus | Authority boundary |
|---|---|---|---|
| Requirements specification | SI.02.03 task roles include AN and DES; SI.02.04 performs validation separately | Correctness, testability, completeness, unambiguity, consistency with Product Description; results in WP.23 | Verification does not replace customer validation in SI.02.04 or approval in SI.02.05. |
| Software design | DES and AN per SI.03.05 | Correctness, feasibility, consistency with requirements, traceability adequacy | Design approval follows task; significant changes trigger Change Request where specified. |
| Test cases/procedures | AN per SI.03.08 | Consistency among requirements, design and test cases/procedures; traceability | AN verifies/approves; WP.23 records results. |
| Product operation guideline | DES per SI.05.08 | Consistency with Software and usability for intended operator tasks | Task includes verification and validation of documentation usability; WP.23 records verification results. |
| Software user documentation | AN/CUS per SI.05.10 | Consistency with verified Software; correction until CUS approval | Conditional on Delivery Instructions; customer approval remains explicit. |
| Other Project Work Products | Assigned author/reviewer/independent verifier under PM/SI task and Project quality plan | Conformance to specified criteria and objective evidence | Authority and independence are set by task/governance; AI cannot self-verify or sign. |

The ISO task tables assign different roles to different verification activities. Do not impose one universal verifier role on every Work Product. Where a task specifies author-side review, customer approval or technical approval, preserve that allocation. Where independent verification is required by the Project's risk/quality approach, the verifier must be sufficiently independent of the work being verified.

### 6.4 Inputs and outputs
**Inputs:** Work Product under verification; approved/baselined source requirements/design; applicable checklist/criteria; WP.21 traceability; review/test evidence and prior findings.
**Outputs:** WP.23 [initiated, approved]; published verification execution record; passed/failed/pending items and findings; corrections/re-verification and change requests where required; evidence for the related Work Product's verified/approved state.

### 6.5 Review and quality criteria
- The exact Work Product version and criteria being verified are identified.
- Each checklist item maps to a requirement, design element or explicit review criterion.
- Evidence supports each passed/failed/pending outcome.
- Participants, author, date/place/duration and defects are recorded.
- Findings are tracked to correction, authorized disposition or explicit pending status.
- Re-verification is performed when corrections affect the verified content.
- The verifier's objectivity/independence is appropriate to the risk and is not overstated.
- Verification conclusions are not presented as proof of user acceptance or fitness for intended use unless separate validation evidence supports that conclusion.

### 6.6 Handoffs
SI.02.03/SI.02.04 verify and validate the Requirements Specification through separate tasks and records. SI.03.05 verifies the Software Design; SI.03.08 verifies test cases/procedures; SI.05.08 verifies the Product Operation Guideline and checks its usability for intended operator tasks; SI.05.10 verifies Software User Documentation consistency with Software and obtains customer approval where conditional. Each task specifies WP.23 as the location for verification results. Findings feed corrections, Change Requests where significant, and the relevant Work Product's approved/verified state.

## 7. Cross-Work Product consistency and control rules

1. WP.19 defines test intent and repeatable steps; WP.20 records what actually happened during test execution.
2. WP.22 records validation execution against user needs/agreed expectations; WP.23 records verification execution against specified requirements/design/review criteria.
3. WP.20 is not WP.23: a test report may provide evidence used during verification, but it does not replace the verification checklist, participants, findings and author signature required by WP.23.
4. WP.20 is not WP.22: passing tests does not prove that the product satisfies user needs or is fit for intended use.
5. WP.22 is not WP.01: validation execution does not itself constitute formal acceptance of delivered WP.17.
6. WP.23 is not WP.22: conformance to requirements/design does not, by itself, prove that the requirements reflect user needs.
7. Preserve Clause 9 applicable states separately from task-table input/output labels and from AISDF project workflow states.
8. Keep Annex B WP.T03/WP.T04 and other WP.T01–WP.T07 informative Work Products distinct from Basic Profile WP.19/WP.20; do not silently merge or renumber them.
9. Link cases, procedures, results, defects and verification/validation findings through WP.21 and applicable change/correction records where appropriate.
10. Test execution, verification, validation, technical baseline, customer delivery and acceptance are separate events; record each only when performed by the responsible people/roles.
11. AI may prepare drafts, analyze provided evidence and identify gaps. It must not invent test runs, observed results, participants, dates, signatures, approval, independent verification, customer validation or acceptance.

## 8. Formora representation guidance and capability limits

| Work Product | Candidate representation | Rationale and limits |
|---|---|---|
| WP.19 | .fdocument and/or .fspreadsheet | Document supports explanatory test intent; Spreadsheet can hold structured cases/steps where supported. Avoid unsupported formula-driven test execution or automation. |
| WP.20 | .fdocument with optional .fspreadsheet result/defect register | Report narrative and structured execution/defect records can be linked; logs/artifacts remain external controlled evidence where appropriate. |
| WP.22 | .fdocument | Validation event, checklist outcomes, findings and authorized signatures/evidence references. |
| WP.23 | .fdocument | Verification event, checklist outcomes, findings and author signature/evidence references. |

Formora revision `f1cf1549b281afa12e5cfe76b04652fd2724f187` is the current AISDF Draft working contract: Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, Repository, and Collaboration Extension 1.0.0 remain Draft. Canonical formats are `.fdocument` and `.fspreadsheet`. Use only structures/semantics supported by that pinned specification; formulas only under the adopted Spreadsheet Formula Language contract. Collaboration suggestions are limited to the defined single-operation and stable-target model; human Accept atomically applies. Do not invent XML elements, attributes, signatures, workflow states, automation, external references or unsupported test execution features. Application UI/authentication and preservation-capable Writer behavior remain unverified. See [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 9. ISO source traceability and limitations

Primary source: user-supplied ISO/IEC 29110-5-1-2:2025 (English).
- Clause 9 Table 31 defines WP.19 purpose, possible test-case/test-procedure content and states.
- Clause 9 Table 32 defines WP.20 test execution/defect content and states.
- Clause 9 Table 34 defines WP.22 validation execution record content and states.
- Clause 9 Table 35 defines WP.23 verification execution record content and states.
- SI.02.03–SI.02.05 distinguish requirements verification, validation and customer approval; SI.02.04 records validation results in WP.22 and identifies WP.23 for verification results.
- SI.03.06–SI.03.08 develop, trace, verify and obtain approval of test cases/procedures; verification results are recorded in WP.23.
- SI.04.04–SI.04.06 develop and execute unit tests and update traceability with test results.
- SI.05.02 reviews/updates integration test cases/procedures; SI.05.04 executes integration tests and initiates WP.20; SI.05.05 corrects defects/retests and publishes WP.20; SI.05.06 updates traceability with integration test results.
- SI.05.08 and SI.05.10 specify verification of operation/user documentation and record results in WP.23; user documentation work is conditional when listed in Delivery Instructions.
- PM.04 and WP.01 govern formal customer delivery/acceptance; do not infer acceptance from test, verification or validation records.

This document is an AISDF proposal and mapping aid. It does not claim ISO conformity, that tests or reviews have been performed, or that any Work Product/customer has been approved or accepted.
