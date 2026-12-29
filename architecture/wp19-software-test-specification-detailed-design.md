# WP.19 Software Test Specification — Detailed Design

**Record status:** Recovered — Controlled Reconstruction of previously approved Detailed Design
**Reconstruction date:** 2026-12-29
**Prior approval:** User approval of WP.19 Detailed Design is recorded in the AISDF Project conversation history and Project Memory `work_product_template_wp19_design`; this reconstruction does not request or create a new design approval.
**ISO work product name:** Test cases and test procedures
**AISDF display name:** Software Test Specification
**Primary source:** ISO/IEC 29110-5-1-2:2025, Table 31; SI.03 design activity/task list; SI.05 Table 9; supporting task detail in Annex B.
**Related approved baselines:** WP.13 Requirements Specification; WP.16 Software Design; WP.10 Project Plan / Test Plan and Delivery Instructions; WP.21 Traceability Record; WP.14 Software; WP.15 Software Components; WP.20 Software Test Report; WP.23 Verification Record; WP.11 Project Repository; Work Product Template Design Specification revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`.

> **Controlled reconstruction notice:** The previously approved WP.19 Detailed Design file could not be located in the current repository or recoverable Git history. This document reconstructs the approved logical design from the surviving approved WP.19 direction/approval history, Project Memory, approved TDS/reconciliation and the attached ISO/IEC 29110-5-1-2:2025. It is not claimed to be a byte-for-byte recovery of the missing original. Its creation records the recovery of an already approved design, not a new design proposal, scope change or new User approval. Where the missing original's exact wording cannot be established, this document states only the minimum design necessary to preserve the known approved scope and ISO requirements.

## 1. Purpose and design boundary

WP.19 provides the elements needed to test code. It defines test cases and test procedures in a form that supports repeatable execution, objective expected results, review, traceability and incorporation into the product baseline.

The ISO work product consists of two related but distinct content groups:
- **Test cases:** specify what is to be tested, the test inputs and expected outputs, relevant test items, environment and special/interface dependencies.
- **Test procedures:** specify how a tester performs the test, including prerequisites and ordered actions with expected results.

WP.19 is a test-design specification, not evidence that tests were executed and not a report of test outcomes. Preserve these boundaries:
- **WP.13 Requirements Specification** and **WP.16 Software Design** provide test basis and expected behavior/design constraints.
- **WP.19 Test Cases and Test Procedures** defines test conditions and execution instructions.
- **WP.20 Software Test Report** documents test execution results and defects; it is not replaced by WP.19.
- **WP.21 Traceability Record** links requirements/design/features to test cases and procedures; it does not replace their detailed content.
- **WP.23 Verification Record** records verification results for work products, including applicable reviews of WP.19; it is not a test execution report.
- **WP.14 Software** and **WP.15 Software Components** are the software under test at their respective integration/unit levels; WP.19 does not contain or baseline the software implementation itself.
- **WP.10 Project Plan / Test Plan** establishes project-level testing strategy, resources, schedule, environment and applicable delivery instructions; WP.19 elaborates individual test cases and procedures within that approved basis.

## 2. ISO source requirements preserved

### 2.1 Table 31 — Test cases and test procedures

- **WP ID:** WP.19
- **Name:** Test cases and test procedures
- **Source:** Software implementation
- **Description:** Provides elements needed to test code.
- **Test cases may include:**
  1. Identification of the test case.
  2. Test items, including unit test cases and integration tests.
  3. Input specifications.
  4. Output specifications.
  5. Environmental needs.
  6. Special procedural requirements.
  7. Interface dependencies.
- **Test procedures may include:**
  1. Test name, test description and test completion date.
  2. Potential implementation issues.
  3. Person who completed the test procedure.
  4. Prerequisites.
  5. Procedure steps, including step number, required tester action and expected results.
- **Exact applicable states:** `verified`, `baselined`.

The source uses “may include”. The design therefore treats these characteristics as the ISO content set to be considered and made applicable per test case/procedure, not as a requirement to populate every field with artificial values in every circumstance. Any omitted/not-applicable characteristic must be justified where it affects test completeness or reproducibility.

### 2.2 SI.03 — Software design and test specification

The SI.03 design work establishes the test basis and prepares the test specification alongside software design. WP.19 development is based on the Requirements Specification and Software Design, and test design is connected to the test plan, traceability and verification activities.

The task details available in the ISO task material distinguish the following activities:
- Test cases are developed from the approved test basis and test plan.
- Test cases are reviewed for completeness and corrected until approved by the designated project authority; verification results are recorded in a Verification Record.
- Test procedures order test cases according to dependencies/preconditions/postconditions and other testing requirements; identify test data and environment needs not already covered by the test plan; and prioritize procedures.
- Procedures may require additional detail when executed using tools, including elaboration into automated test scripts.
- Verification checks consistency among Requirements Specification, Software Design, test cases and test procedures; the Verification Record is published and Traceability Record updated when necessary.
- Verified test cases and procedures are incorporated into the relevant design/project baseline and repository under the applicable version-control strategy.

The exact task IDs and role assignments must be taken from the governing ISO activity/task tables and the Project Plan for the specific Project. This logical design does not redefine those roles or replace the approved process task assignments.

### 2.3 SI.05 — Software integration and tests (Table 9)

SI.05 ensures that integrated software components satisfy software requirements. The tasks directly involving WP.19 are:

| Task | ISO activity and WP.19 relationship |
|---|---|
| SI.05.02 | PR reviews approved Test Cases and Test Procedures for completeness; sets or updates the testing environment; updates integration tests in the test cases/procedures if needed. Output: Test Cases and Test Procedures `[verified]`; integration tests updated as applicable. |
| SI.05.03 | PR integrates software using verified Software Components and verified Test Cases and Test Procedures; DES participates because DES is responsible for test cases and procedures. |
| SI.05.04 | PR/CUS perform software integration tests using implemented Software and verified Test Cases and Test Procedures, including integration tests; results are documented in WP.20 Software Test Report. |
| SI.05.11 | TL incorporates verified work products, including Test Cases and Test Procedures, into the product baseline and updates the Project Repository. |

SI.05.02 review and environment setup/update are not a substitute for the earlier test-design and verification work. SI.05.04 execution results belong in WP.20, not in WP.19's state history.

### 2.4 State model and task labels

Table 31 defines exactly two applicable WP.19 states:
- `verified` — the test cases and procedures have undergone the applicable review/verification, corrections have been addressed, and the required approval/evidence is recorded.
- `baselined` — the verified WP.19 content has been incorporated into the applicable controlled baseline and Project Repository under the Project's version-control strategy.

Do not add `initiated`, `approved`, `completed`, `passed` or `failed` as Table 31 WP.19 states. Such terms may occur as task labels, review outcomes, execution outcomes or local workflow metadata, but they do not replace the two ISO states. In particular, a test case passing during execution is a WP.20 execution result, not a WP.19 state.

## 3. Proposed logical structure

The logical WP.19 specification is organized as one controlled work product containing a test-case catalogue and a test-procedure catalogue. A procedure references one or more test cases; each test case and procedure has a stable unique identifier. A Project may choose one document or a linked set of documents according to the approved file-type decision and TDS representation map, while preserving a single identifiable WP.19 version/baseline.

### 3.1 Document and specification control

- WP ID/name and unique specification identifier.
- Project, product, release/build and applicable software/component version(s).
- Specification version/revision, status (`verified` or `baselined`), owner/preparer and dates.
- Test scope, test levels/items covered (e.g. unit and integration), exclusions and applicability rationale.
- Test basis references: exact WP.13 Requirements Specification, WP.16 Software Design, approved Test Plan/Project Plan and relevant change requests.
- Test environment references and dependencies, including the authoritative Implementation Environment record where applicable.
- Review/verification evidence, approval authority and Verification Record references.
- Traceability Record references and baseline/repository identifiers.
- Revision history and change impact summary.

### 3.2 Test case record

Each test case should contain the following fields as applicable:

| Field | Design intent |
|---|---|
| Test Case ID | Stable, unique identifier retained across revisions where the test's identity remains the same. |
| Title / objective | Concise statement of the behavior, requirement or design condition being tested. |
| Test item / level | Unit, component, integration or other explicitly applicable test item; identify the software/component/interface under test. |
| Test basis | Requirement, design element, feature, risk/control or other approved basis references. |
| Preconditions | Required system state, data, configuration, account/permission and prior conditions. |
| Input specifications | Values, data sets, events, parameters and relevant boundary/invalid values needed to execute the test. |
| Expected output specifications | Observable results, state changes, messages, responses, calculations or other pass criteria. |
| Environment needs | Hardware/software/platform, configuration, services, tools, data stores, connectivity and versions needed for valid execution. |
| Special procedural requirements | Timing, ordering, setup/teardown, isolation, reset, repeatability or other constraints. |
| Interface dependencies | APIs, modules, components, external services, protocols or interfaces required by the test. |
| Related procedure(s) | One or more WP.19 Test Procedure IDs that execute this case. |
| Traceability | Relevant WP.21 links to requirements/design/features and, where applicable, defects or change requests. |
| Applicability / rationale | Applicable, not applicable or conditional fields with reason; avoid fabricated values. |

The case states the expected result clearly enough to judge execution. It should not encode the observed actual result or defect disposition; those belong in WP.20.

### 3.3 Test procedure record

Each procedure should contain the following fields as applicable:

| Field | Design intent |
|---|---|
| Procedure ID | Stable, unique identifier. |
| Test name / description | Purpose and concise description of the procedure. |
| Related Test Case IDs | Explicit reference to the test cases being executed. |
| Completion date | Date the procedure definition/revision was completed, distinguished from execution date in WP.20. |
| Author / procedure preparer | Person responsible for preparing the procedure. |
| Potential implementation issues | Known implementation-dependent conditions, limitations or risks that may affect execution. |
| Prerequisites | Required environment, configuration, data, permissions, starting state and dependent procedures/cases. |
| Ordering / dependencies | Sequence and dependency rationale, including preconditions/postconditions and priority where relevant. |
| Procedure steps | Numbered steps, each with tester action and expected result. |
| Test data / environment setup | Specific data and environment needs not already defined in the Test Plan. |
| Tool/script references | Tool instructions or automated test script references where tools are used; maintain traceability to the human-readable procedure. |
| Cleanup / reset | Required restoration of test data/environment after execution, where applicable. |

A procedure is not complete merely because it lists actions: each step must state the expected result or observable checkpoint needed to determine whether the test behaved as specified.

### 3.4 Procedure step structure

Each numbered step should include:
1. Step number and, where useful, a short step title.
2. Required tester action, including exact inputs, UI/API interaction or command as applicable.
3. Expected result/observable checkpoint.
4. Optional note, warning, evidence instruction or branch condition where needed.

Branching, retries, setup, teardown and conditional paths must be explicit and deterministic. If a step delegates to an automated script, identify the script/version and state the expected outcome and evidence it produces. A script does not replace the test case/procedure specification.

## 4. Verification and baseline lifecycle

### 4.1 Preparation and review
- Develop WP.19 from the approved Requirements Specification, Software Design and Test Plan, not from unapproved assumptions about implementation behavior.
- Review coverage and completeness, including the applicable Table 31 characteristics, test basis, inputs/outputs, environment, dependencies, preconditions and expected results.
- Check that procedures execute the intended cases in a dependency-aware order and include required setup/data/environment details.
- Correct identified omissions or inconsistencies and preserve review findings/resolution.

### 4.2 Verified (`verified`)
- Verify consistency among Requirements Specification, Software Design, Test Cases and Test Procedures.
- Confirm each in-scope requirement/design feature has appropriate test coverage or a documented disposition, with links maintained in WP.21 where applicable.
- Confirm case/procedure identifiers, references, input/expected-output consistency, procedure ordering, environment and interface dependencies.
- Record the verification outcome and corrections in WP.23 Verification Record (or the applicable Verification Record governed by the Project process); update WP.21 when traceability changes.
- Preserve the exact reviewed WP.19 revision, test basis revisions, reviewer/approver evidence, findings and resolutions.
- Only after the applicable verification/approval criteria are satisfied may WP.19 be assigned Table 31 state `verified`.

The precise reviewer/approver role and authority must follow the ISO task assignment and approved Project Plan. AI review or generation alone is not independent verification or human approval.

### 4.3 Baselined (`baselined`)
- TL incorporates the verified WP.19 Test Cases and Test Procedures into the applicable controlled baseline under SI.05.11 / the governing baseline activity.
- Record the exact WP.19 revision, baseline identifier/name, repository reference and incorporation evidence.
- Ensure linked test scripts, test data references and environment references are versioned or immutably identified where required for reproducibility; do not imply those assets are part of WP.19 if they are separately controlled work products/assets.
- Update the Project Repository and preserve the verified source revision and its baseline relationship.
- Subsequent changes require controlled change impact analysis, revision, re-verification as appropriate and a new baseline update; never overwrite historical test specifications used for prior test execution.

`verified` and `baselined` are separate states. A verified specification is not baselined merely because it is saved in the repository or attached to a test run.

## 5. Test levels, applicability and delivery variants

- WP.19 may contain unit test cases, integration tests and other test items appropriate to the project scope and approved Test Plan.
- Test case/procedure content should be organized by test level, feature/component, interface or execution sequence where that improves retrieval and traceability.
- Integration test cases are reviewed/updated during SI.05.02 when needed to reflect the actual integration environment and verified components. Such updates remain controlled WP.19 revisions and must preserve the test basis and verification history.
- Unit-level test cases may be designed and executed during software construction; the WP.19 specification can cover those cases while the execution artifacts/results remain controlled according to the applicable process and WP.20 boundaries.
- For SaaS/managed-service or other delivery variants, tailor test environments, external service dependencies, user roles, connectivity and deployment assumptions to the actual architecture and Test Plan. Do not assume an on-premises installation environment or omit external interface dependencies without rationale.
- Project-specific scope, test levels, risk-based coverage, test data and environment are determined by the approved Project Plan/Test Plan and Requirements/Design baselines; this reconstruction does not prescribe a universal test strategy.

## 6. Cross-Work-Product controls

- **WP.10 Project Plan / Test Plan:** establishes scope, test strategy, resources, schedule, environment and baseline/version-control strategy. WP.19 elaborates tests within that approved plan.
- **WP.13 Requirements Specification:** primary source of functional/non-functional requirements and acceptance expectations; test basis references exact requirement identifiers/revisions.
- **WP.16 Software Design:** supplies architecture, component, interface and detailed design information used to derive tests; design references must be revision-specific.
- **WP.15 Software Components:** unit/component test items and verified component baselines inform the applicable WP.19 cases and execution context.
- **WP.14 Software:** integration test target; SI.05.03/.04 use verified WP.19 cases/procedures with implemented Software.
- **WP.20 Software Test Report:** records execution, actual outcomes, defects, severity, affected functions, dates and resolution; never place execution results as WP.19 state/content substitutes.
- **WP.21 Traceability Record:** records traceability among test basis, feature sets, test cases and test procedures (and/or automated test scripts) as appropriate.
- **WP.23 Verification Record:** documents verification of WP.19 and resolution of findings; it is distinct from WP.20 test execution reporting.
- **WP.05 Implementation Environment:** records the selected project tools/environment; SI.05.02 sets or updates the testing environment and references the applicable established environment.
- **WP.11 Project Repository / WP.12 Project Repository Backup:** store/retrieve and protect exact verified/baselined WP.19 revisions and associated references/evidence.
- **WP.03 Change Request / WP.04 Correction Register:** changes to requirements/design or corrective actions that affect test scope trigger impact assessment and controlled update of relevant cases/procedures.

## 7. Formora and representation constraints

The adopted Formora specification revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft for Core, Document, Spreadsheet, Repository and Collaboration Extension. This recovered logical design retains `.fdocument` as the preferred candidate representation consistent with the approved TDS direction for document-oriented work products; it does not claim Formora is production-ready or that its Application provides test-management functionality.

- Represent the specification using only structures supported by the adopted Formora Document specification; do not invent schema constructs, execution engines or test-management APIs.
- Stable test case/procedure identifiers and explicit references are required regardless of the chosen physical file format.
- Large structured test inventories may warrant a future WP-specific file-type decision (e.g. `.fspreadsheet` or another supported representation), but the approved file-type policy requires rationale, alternative comparison, impact analysis and explicit User approval before changing an approved WP direction or artifact.
- Do not assume Formora supplies execution, result capture, test scheduling, test data management, automated script execution, access control, review/approval workflow, immutable baselines, audit trails or traceability automation.
- If Collaboration Extension is used, AI suggestions remain non-canonical until human acceptance according to the adopted Draft contract; this does not replace WP.19 verification/approval or prove Application UI support.
- Before any generated template/prototype is considered, validate that the chosen representation preserves case/procedure identity, nested step structure, expected results, references, state metadata and revision/baseline evidence without loss. Schema validation alone does not verify test completeness or correctness.

## 8. Open implementation decisions (not resolved by this reconstruction)

1. Project-specific test strategy, coverage criteria, test levels and risk prioritization in the approved Test Plan.
2. Actual test case/procedure identifiers, content, test data, environments, interfaces and automation scripts.
3. Whether the WP.19 physical representation remains `.fdocument` or requires a separately approved file-type decision for a particular Project.
4. Project-specific reviewer/approver assignment and human evidence mechanism under the ISO task assignments and Project Plan.
5. Repository/baseline naming, immutable references and retention arrangements for test scripts/data/environment definitions.
6. Tool integration and execution/result capture mechanisms, if any.

## 9. Explicit exclusions and reconstruction boundary

This document does not recreate the exact missing original wording, approve a new WP.19 direction, alter the previously approved WP.19 Detailed Design scope, define project-specific test cases or procedures, authorize test execution, approve test results, configure tools/environments, generate a Formora file/template/prototype, approve Formora Application capabilities, change the WP.19 file type, migrate existing artifacts, or claim ISO conformity/certification.

**Record of outcome:** This artifact is the controlled reconstruction of the previously approved WP.19 logical Detailed Design. The prior User approval remains the approval basis; the reconstruction itself is not a new approval event. Any material deviation from the surviving approved scope must be submitted separately for User decision.
