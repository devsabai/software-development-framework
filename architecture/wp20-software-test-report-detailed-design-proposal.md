# WP.20 Software Test Report — Detailed Design Proposal

**Status:** Approved Detailed Design — User approved this exact proposal on 2026-12-29. This approval does not authorize Prototype creation.
**Date:** 2026-12-29
**ISO Work Product:** WP.20 — Test report
**AISDF display name:** Software Test Report
**ISO source:** Software implementation
**Primary representation proposed:** Formora Document (`.fdocument`)
**Related Work Products:** WP.05 Implementation Environment; WP.13 Requirements Specification; WP.14 Software; WP.15 Software Components; WP.19 Test Cases and Test Procedures; WP.21 Traceability Record; WP.22 Validation Record; WP.23 Verification Record; WP.01 Acceptance Record; WP.17 Software Product.

---

## 1. Purpose and authority

This proposal defines the logical content, organization, lifecycle interpretation, responsibilities, handoffs and quality controls for AISDF WP.20 Software Test Report.

WP.20 documents the execution of tests. It records actual execution outcomes and relevant defect/correction/retest evidence. It is not the specification of test intent/procedures (WP.19), the authoritative requirements/design/test relationship record (WP.21), a verification record (WP.23), a validation record (WP.22), or customer acceptance evidence (WP.01).

This is a **new Detailed Design Proposal** prepared under the User's authorization of 2026-12-29. No evidence establishes a previously approved WP.20 Detailed Design; this document is not a reconstruction and does not claim prior approval.

### 1.1 Governing basis

1. ISO/IEC 29110-5-1-2:2025, Clause 9 Table 32 — Test report.
2. ISO/IEC 29110-5-1-2:2025, Clause 7.4.2.6 Table 9 — SI.05, especially SI.05.04, SI.05.05, SI.05.06 and SI.05.11.
3. Approved WP.20 Direction, recorded in `decisions/work-product-template-approvals.md` (2026-12-28).
4. Approved Logical Template Design Baseline, `architecture/work-product-template-design-specification.md`, exact revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`.
5. `architecture/test-verification-validation-work-product-definitions.md`, §4 WP.20 — Test report. This is a Proposed architecture definition, used as supporting design input and not treated as an approved execution policy.
6. Approved WP.19 Detailed Design, `architecture/wp19-software-test-specification-detailed-design.md`, for the test specification boundary only.
7. Adopted Formora Draft baseline `0faf93b2399b5705e21fbabd488e5371fdce557f`, subject to the exact supported Document contract and the limitations in §9.

Where an AISDF addition goes beyond the ISO source, it is labeled as an AISDF design addition or conditional content. The ISO standard remains authoritative.

## 2. ISO baseline preserved

### 2.1 Table 32 identity and purpose

| Attribute | ISO baseline |
|---|---|
| WP ID | WP.20 |
| Name | Test report |
| Source | Software implementation |
| Description | Documents the tests execution. |

### 2.2 Table 32 content characteristics

The report **may include**, for each defect:

- A summary of the defect.
- Identification of the related test case.
- Identification of the tester who found the defect.
- Identification of the severity for the defect.
- Identification of the affected function(s).
- The date when the defect originated.
- The date when the defect was resolved.
- Identification of the person who resolved the defect.

These are retained as ISO content prompts. The word “may” is not silently changed into a claim that every field is universally mandatory for every report or every defect. The report design should capture applicable information and make unavailable/not-applicable information explicit where needed rather than fabricate it.

### 2.3 Exact Clause 9 states

The applicable states are retained exactly as printed:

- `initiated`
- `[defects] corrected`
- `baselined`

The bracketed qualifier in `[defects] corrected` is preserved. It must not be rewritten as a different ISO state. Task-table output labels such as `published`, and execution outcomes such as Pass/Fail/Blocked/Not Run, are separate concepts and must not replace the Clause 9 states.

### 2.4 SI.05 task requirements and handoffs

| ISO task | Role(s) in Table 9 | Required activity / evidence | WP.20 consequence |
|---|---|---|---|
| SI.05.04 Perform software integration tests | PR, CUS | Perform software integration tests; results are documented in the Test Report. | Software output `[verified]`; Test Report output `[initiated]`. |
| SI.05.05 Correct the defects detected | PR | Correct detected defects and perform tests until defects are corrected. | Input includes Test Report `[initiated]`; output includes Test Report `[published]`. |
| SI.05.06 Update the traceability record | PR | Update WP.21 with integration test cases and integration test results, e.g. pass/fail. | WP.21 remains the traceability record; WP.20 is a source of execution evidence. |
| SI.05.11 Incorporate software work products to the baseline | TL | Incorporate verified test cases/procedures, Software, Traceability Record, published Test Report and applicable operation/user documentation into the Software Product; update Project Repository. | WP.20 is included as a published report in the Software Product baseline; repository is updated. |

The SI.05.04 and SI.05.05 task outputs are not extra Clause 9 WP.20 states. “Published” is a task output label; “baselined” remains a Clause 9 state and is evidenced through the applicable baseline process.

## 3. Design principles and boundaries

1. **Execution evidence, not test intent:** WP.19 defines the test cases/procedures and expected results; WP.20 records what actually happened when tests were executed.
2. **Evidence-based reporting:** Record only supplied or verifiably produced execution facts. Never invent execution, results, defects, participants, dates, signatures or approvals.
3. **Result transparency:** Failed, blocked, not-run, skipped and inconclusive tests remain visible; a summary must not conceal them.
4. **Defect lifecycle clarity:** Distinguish detection, correction, retest, closure and authorized deferral. A corrected defect is not assumed to have passed retest without evidence.
5. **Traceability separation:** WP.21 is authoritative for requirement/design/component/test-case/procedure/result relationships. WP.20 contains execution evidence and references the corresponding WP.21 record.
6. **Verification/validation/acceptance separation:** Test execution does not itself establish WP.23 verification, WP.22 validation, WP.01 customer acceptance or release authorization.
7. **Native evidence authority:** Logs, screenshots, videos, CI outputs, telemetry and test data remain in their controlled native systems. WP.20 references them with enough identity/version context; it does not become their substitute.
8. **No uncontrolled duplication:** If a companion Spreadsheet is later justified, its authoritative data scope and synchronization rules must be explicitly defined and separately approved.

## 4. Proposed logical document structure

The following is the proposed logical structure for one WP.20 `.fdocument`. It describes content, not a finalized Formora XML/schema or a Prototype.

### 4.1 Report identity and document control

Purpose: identify the report and distinguish it from other test cycles, builds and revisions.

Proposed content:

- Work Product ID and name: WP.20 — Test report / Software Test Report.
- Unique report identifier.
- Project and Software/Product identity.
- Report revision and preparation/publication dates, when known.
- Report owner/preparer and actual contributors/reviewers, where applicable.
- Report purpose and reporting scope.
- Current document/workflow status, explicitly separated from ISO Clause 9 state.
- Change/revision history.

### 4.2 Test basis, scope and execution context

Purpose: establish exactly what was tested and under which conditions.

Proposed content:

- Software item, component or integrated build identity.
- Version, source revision, package/build identifier or baseline reference.
- Test cycle/run identity and execution period.
- Test scope, objectives, inclusions and exclusions.
- Test level/type and applicable integration scope.
- Test environment identity and configuration, referencing WP.05 and environment records.
- Relevant platform, dependencies, interfaces, configuration and test-data references.
- WP.19 revision/baseline used, including references to the executed test cases and procedures.
- Applicable entry/exit criteria and their source.
- Known deviations from the approved test basis.

These fields are AISDF design additions that provide context for the ISO requirement to document test execution; they must not imply that every test report necessarily covers every test level.

### 4.3 Execution summary

Purpose: provide a concise, evidence-based overview of the execution represented by the report.

Proposed content:

- Total test cases/procedures in the defined reporting scope, if known.
- Counts by actual execution outcome (e.g. Pass, Fail, Blocked, Not Run, Skipped, Inconclusive), where the underlying records support calculation.
- Execution coverage and excluded/not-run items.
- Summary of detected defects by severity/status, where supported.
- Exit-criteria assessment and outstanding conditions.
- Summary conclusion, limitations and residual risks.

Execution outcome labels are AISDF reporting vocabulary, not ISO Clause 9 WP.20 states. Definitions and counting rules must be consistent within the consuming Project. Do not calculate percentages or totals from incomplete source data without identifying the limitation.

### 4.4 Test execution result records

Purpose: preserve the actual outcome of each executed test and its evidence context.

Each repeatable result record should identify, where applicable:

- Result record identifier.
- Related WP.19 test case identifier and revision.
- Related WP.19 procedure identifier and revision.
- Software/build/component under test.
- Test cycle/run and execution date/time.
- Actual tester/executor.
- Actual outcome (e.g. Pass, Fail, Blocked, Not Run, Skipped, Inconclusive).
- Actual result/observations compared with the WP.19 expected result.
- Evidence reference(s), including evidence identity, location and version/context.
- Related defect identifier(s), where a defect was raised.
- Notes, deviations or constraints.

A result record must not claim Pass merely because the procedure was executed, nor claim Fail without an observed mismatch or defined failure criterion. A test not run must not be represented as passed.

### 4.5 Defect register

Purpose: document defects detected during test execution and preserve the ISO Table 32 characteristics.

Each defect record should provide, as applicable:

- Defect identifier.
- Defect summary/description.
- Related test case (ISO Table 32 characteristic).
- Tester who found the defect (ISO Table 32 characteristic).
- Severity (ISO Table 32 characteristic).
- Affected function(s) (ISO Table 32 characteristic).
- Date the defect originated (ISO Table 32 characteristic).
- Date the defect was resolved (ISO Table 32 characteristic).
- Person who resolved the defect (ISO Table 32 characteristic).
- Actual/expected behavior and reproduction context (AISDF addition).
- Affected software/component/build and evidence reference (AISDF addition).
- Current defect disposition/status, with the status vocabulary defined by the consuming Project.
- Linked correction/change record, where one exists.
- Retest result and evidence reference (AISDF addition).
- Closure or deferral rationale and authorized disposition reference (AISDF addition).

ISO Table 32 characteristics remain recognizable in the record design; AISDF additions do not replace or weaken them. Missing values must be marked unknown/not recorded/not applicable as appropriate, not guessed.

### 4.6 Correction, retest and residual issue summary

Purpose: make SI.05.05 activity and the outcome of corrective testing understandable.

Proposed content:

- Defect(s) selected for correction.
- Correction reference and responsible resolver.
- Corrected software/build identity.
- Retest and regression test references.
- Retest outcome and evidence.
- Whether the defect is corrected, remains open, is rejected as not reproducible, or is deferred under an authorized decision.
- Outstanding defects and residual risks.
- Exit-criteria assessment after correction/retest.

This section records the evidence and references. It does not replace WP.04 Correction Register or WP.03 Change Request where those Work Products apply. It does not assert that every defect is closed merely because a correction was implemented.

### 4.7 Conclusions, limitations and recommendations

Purpose: state what the execution evidence supports and what remains unresolved.

Proposed content:

- Overall test conclusion bounded to the stated scope/build/environment.
- Exit-criteria result and rationale.
- Failed, blocked, skipped, not-run or inconclusive items.
- Open/deferred defects and residual risks.
- Test limitations, assumptions and deviations.
- Recommended follow-up actions and owners, if assigned.
- Explicit statement that this report does not itself constitute customer acceptance, product validation or independent verification.

### 4.8 Traceability and baseline handoff

Purpose: support SI.05.06 and SI.05.11 without duplicating WP.21.

Proposed content:

- References to the relevant WP.19 test cases/procedures and their revisions.
- References to WP.21 records updated with test cases and results.
- References to Software/component build and baseline identity.
- References to related correction/change records and supporting evidence.
- WP.20 publication/baseline identity and handoff to SI.05.11.
- Project Repository location/revision after baseline incorporation, when established.

WP.21 remains authoritative for forward/backward mapping. WP.20 does not become a second traceability matrix.

### 4.9 Revision and publication history

Purpose: preserve report evolution and distinguish working updates from published/baselined states.

Proposed content:

- Revision identifier/date.
- Summary of changes.
- Author/editor.
- Review/publication evidence and authorized authority where required by Project governance.
- Associated test cycle/build identity.
- Baseline reference and repository revision when incorporated.

A revision history is an AISDF control addition. It does not itself prove an authorized publication or baseline event.

## 5. Roles and authority

ISO Table 9 role assignments are preserved; AISDF role labels are collaboration mappings only.

| Activity | ISO role(s) | AISDF collaboration mapping / boundary |
|---|---|---|
| Perform software integration tests and record results in WP.20 (SI.05.04) | PR, CUS | DEV/PR executes as assigned; CUS participates as specified. QA/TESTER may support only where assigned by the Project. |
| Correct detected defects and perform tests until corrected (SI.05.05) | PR | DEV/PR performs correction and retesting; QA/TESTER may witness/review evidence where assigned. |
| Update WP.21 with integration test cases/results (SI.05.06) | PR | DEV/PR updates the authoritative traceability record; BA/SA/QA may contribute but do not silently take over the ISO role. |
| Incorporate published WP.20 into the Software Product baseline and update repository (SI.05.11) | TL | TL coordinates baseline incorporation and repository update under Project governance. |
| Prepare/summarize report content | Task-assigned producer; SI.05.04/.05 outputs are assigned to PR | PM coordinates status and handoff; AI may draft/summarize supplied evidence but may not claim execution, correction, approval or independent review. |

The source task table does not establish a universal separate approval/signature role for WP.20. Any additional review or approval authority must be defined by the consuming Project's governance and must not be attributed to ISO Table 32 without source support.

AI may organize and analyze evidence supplied by authorized actors. AI must not invent results, defect facts, test participants, resolution dates, signatures or approvals. AI role switching is not independent review.

## 6. Inputs, outputs and lifecycle

### 6.1 Inputs

- WP.19 Test Cases and Test Procedures [verified], with the exact revision/baseline used.
- Software [implemented] and relevant Software Components [verified] as required by the SI.05 task context.
- WP.05 Implementation Environment [established] and actual environment/configuration evidence.
- Approved integration test scope, test data, dependencies and entry/exit criteria.
- Actual execution observations and evidence produced by PR/CUS or other authorized participants.
- Defect correction and retest evidence.
- Relevant WP.21 Traceability Record [updated] references.

Input labels above reflect the cited task context and do not assert that a particular Project has supplied the artifacts.

### 6.2 Outputs

- WP.20 Test Report [initiated] from SI.05.04 execution.
- WP.20 Test Report [published] from SI.05.05 after correction/retest activity, as specified by Table 9.
- WP.20 [baselined] when incorporated through the applicable SI.05.11 Software Product baseline process and supported by baseline evidence.
- Defect and retest evidence/references.
- Input information for the WP.21 Traceability Record update under SI.05.06.
- Published WP.20 included in the Software Product baseline under SI.05.11.

### 6.3 State interpretation

| State / label | Source and meaning | Control |
|---|---|---|
| `initiated` | ISO Clause 9 WP.20 state; SI.05.04 initiates the report during test execution. | Does not mean all tests passed or all defects were resolved. |
| `[defects] corrected` | Exact bracketed ISO Clause 9 state text. | Evidence must support correction; do not infer successful retest or closure without records. |
| `baselined` | ISO Clause 9 WP.20 state. | Requires evidence of inclusion in the applicable Software Product baseline; file existence alone is insufficient. |
| `published` | SI.05.05 task output label in Table 9. | Keep separate from Clause 9 state list. |
| Pass/Fail/Blocked/Not Run/etc. | Execution outcome labels used in result records. | Keep separate from document/work-product lifecycle states. |
| Draft/Proposed/Approved | AISDF design/document governance labels. | Do not present these as ISO WP.20 states. |

The report may evolve from initiated execution records to a published report and later be included in a product baseline. Do not automatically promote one state to another; record the actual event and its evidence.

## 7. Review and quality criteria

A WP.20 report should be reviewed for the following, as applicable to its scope:

1. Report identity, software/build and test cycle are unambiguous.
2. Test scope, environment/configuration and WP.19 revision are identified.
3. Execution results correspond to actual test executions and preserve non-passing/unexecuted outcomes.
4. Result evidence is accessible by stable reference and has sufficient identity/version context.
5. Defects retain the applicable Table 32 characteristics, including related test case, finder, severity, affected function(s), origin date, resolution date and resolver.
6. Corrections and retests are supported by evidence; unresolved/deferred defects remain visible.
7. WP.21 references are consistent and WP.21 remains the authoritative traceability record.
8. Conclusions are bounded to the tested scope and do not imply validation, verification, acceptance or release authorization.
9. SI.05.05 publication and SI.05.11 baseline incorporation are distinguishable and supported by evidence.
10. No fabricated, inferred or silently defaulted execution data is present.

## 8. Cross-Work-Product boundaries

| Work Product / process | Authority and relationship to WP.20 |
|---|---|
| WP.19 Test Cases and Test Procedures | Defines test intent, cases, inputs, expected outputs, environment needs and procedures. WP.20 records actual execution. |
| WP.21 Traceability Record | Authoritative relationship between requirements, design elements, components, test cases/procedures and test results. Updated under SI.05.06; WP.20 supplies execution facts/references. |
| WP.04 Correction Register | Tracks corrective actions as applicable; WP.20 references correction and retest evidence without replacing the register. |
| WP.03 Change Request | Controls requested changes where applicable; a defect/correction does not automatically constitute an approved change. |
| WP.23 Verification Record | Records verification execution; test execution results alone do not establish verification. |
| WP.22 Validation Record | Records validation execution; test execution results alone do not establish validation. |
| WP.01 Acceptance Record / PM.04 | Records formal customer acceptance; WP.20 publication or successful tests do not establish acceptance. |
| WP.14 Software / WP.15 Software Components | The actual tested software/build/component artifacts remain authoritative in their native systems. |
| WP.17 Software Product | Includes published WP.20 in the product baseline under SI.05.11; it is distinct from customer delivery/acceptance. |
| Annex B WP.T05 Test Execution Documentation / WP.T06 Test Incident Report | Informative Annex B Work Products remain distinct from Basic Profile WP.20. Do not merge, rename or silently absorb their identities/content into WP.20. |

## 9. Representation and Formora constraints

### 9.1 Representation

The approved TDS maps WP.20 to a primary `.fdocument`: the Document summarizes execution and conclusions; detailed structured execution result data may be held in a companion Spreadsheet when justified.

This proposal selects a single `.fdocument` as the default logical representation. A companion `.fspreadsheet` is not required for the baseline design. If scale, filtering or structured analysis later justifies one, propose its data authority, links, duplication/synchronization controls and migration/validation impact for separate User decision before implementation.

### 9.2 Pinned Formora contract

The adopted Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft and is read-only for this work. A future Prototype may use only constructs explicitly defined by the pinned Core/Document specifications. This proposal does not prescribe unsupported metadata fields, table row identity, workflow, automation, signatures, access control, audit behavior or external-service integration.

If a proposed logical field has no supported dedicated construct, use a clearly documented supported content arrangement or record the gap; do not invent an extension or claim Application support. External execution evidence should be referenced, not embedded as uncontrolled binary payload.

The TDS readiness gates remain applicable: exact construct mapping, preservation-capable Reader/Writer evidence, validation, representative trial and Project tailoring. A successful static XML/schema check alone does not prove safe Application round-trip editing.

## 10. Conditional content and delivery applicability

Add specialized test evidence only when required by the Project's approved scope, risk, Agreement, Delivery Instructions, regulation or selected extension, for example:

- Automated test-run and CI/build identifiers.
- Logs, screenshots, videos, coverage reports and telemetry.
- Security, accessibility, performance, resilience, compatibility, migration or recovery test evidence.
- External test-lab reports or customer-witnessed test evidence.
- Sensitive test data handling, masking, access and retention controls.

Do not include secrets or unnecessary personal data. Conditional content does not change the WP.20 identity or remove any applicable Basic Profile content.

## 11. Explicit exclusions

This Detailed Design does not:

- Define or approve project-specific test cases/procedures (WP.19) or actual test execution.
- Create test results, defects, correction records, test data or evidence.
- Replace WP.21 traceability, WP.04 correction tracking or WP.03 change control.
- Establish WP.22 validation, WP.23 verification, WP.01 acceptance or release authorization.
- Merge Annex B WP.T05/WP.T06 into WP.20.
- Approve a companion Spreadsheet, file-type migration or new Formora extension.
- Establish Formora Application UI/workflow, Writer/Reader round-trip, authentication/authorization, audit, automated test execution or CI integration.
- Claim ISO conformity/certification or that a particular Project has completed any ISO state.

## 12. Approval scope and next gates

The User approved this exact proposal on 2026-12-29. It is now the logical Detailed Design for WP.20 and authorizes revalidation of readiness for a separate Template/Prototype Approach. It does not approve a generated `.fdocument`/`.fspreadsheet`, a Project-specific test report, Formora Application behavior, actual execution evidence, baseline promotion or ISO conformity.

The next gates remain separate:

1. User approval of this WP.20 Detailed Design.
2. Revalidate WP.20 Template/Prototype readiness against the approved Detailed Design, TDS and pinned Formora contract.
3. Present a WP.20 Template/Prototype Approach for separate User approval.
4. Only after that separate approval, create a Draft Prototype and validate it.
5. Review and approve the resulting artifact separately; do not infer production/baselined status.

---

## Review checklist

- [x] WP.20 direction approval and scope confirmed.
- [x] ISO Table 32 identity, purpose, content characteristics and exact states preserved.
- [x] SI.05.04, SI.05.05, SI.05.06 and SI.05.11 task handoffs reconciled.
- [x] WP.19, WP.21, WP.22, WP.23 and WP.01 boundaries explicit.
- [x] Annex B WP.T05/WP.T06 kept separate.
- [x] TDS representation and Formora Draft constraints reflected.
- [x] No Prototype or project-specific execution evidence created.
- [x] User review and approval of this exact Detailed Design Proposal (2026-12-29).
