# AISDF Work Product Template Prototypes

**Status:** Draft prototypes for WP.13, WP.19, and WP.21 design trials only. These files are not approved templates, not baselined Project Work Products, and not an active execution policy.

## Files

- WP.13-Requirements-Specification.fdocument — Document-oriented requirements specification prototype.
- WP.19-Test-Cases-and-Test-Procedures.fdocument — document-oriented test case and test procedure specification prototype.
- WP.21-Traceability-Record.fspreadsheet — structured traceability matrix prototype.

## Review outcome

The first internal review refined both prototypes against ISO/IEC 29110-5-1-2:2025 and the pinned Formora Draft contract. See [WP.13 and WP.21 Template Prototype Review](../../architecture/work-product-template-prototype-review.md).

### WP.13

- Adds explicit prompts for the ISO Table 25 quality characteristics: functional suitability, performance efficiency, compatibility, usability, reliability, maintainability, portability, security, design/construction constraints, and legal/regulative needs.
- Adds an explicit Agreement requirement ID reference to support SI.02.03 traceability.
- Identifies the Product Description and Project Plan references and makes the SI.02.04 verification / SI.02.05 customer validation handoffs explicit, including WP.23 and WP.22 evidence.
- Lists the applicable ISO Work Product states: verified, validated, baselined. The prototype itself claims none of these states.

### WP.21

- Uses one row per requirement-to-related-item relationship. Repeat the Requirement ID for every related Design Element, Software Component, Test Case, Test Procedure, Test Result, and (for AISDF supplementary links) Evidence Record.
- Separates Related Item Type from Related Item ID; Test Case, Test Procedure, and Test Result are distinct types. `evidence-record` is an AISDF-only supplementary target for WP.22/WP.23 or other evidence records; it does not replace any ISO WP.21 target category.
- Uses Relationship and Coverage Status as AISDF collaboration values, not ISO-defined states.
- Separates the ISO Work Product state and record-level control evidence onto a distinct Record Control Sheet. Applicable ISO states are verified, baselined, and updated.
- The source Work Products remain authoritative; the matrix records links and coverage, not copies of source content.

## Relationship row convention

Each row represents exactly one relationship from one Requirement ID to one related item:
- Requirement ID and Requirement Revision identify the source requirement.
- Related Item Type, Related Item ID, Related Item Revision, and Related Work Product ID identify one target.
- Relationship describes the link; Coverage Status records the current AISDF coverage assessment.
- Evidence Reference, Change Impact / Notes, Review Disposition, and Last Reconciled support review and maintenance.

The relationship vocabulary (allocated-to, implemented-by, verified-by, tested-by, evidenced-by) and coverage values (pending, linked, covered, partial, gap, not-applicable) are proposed AISDF conventions. They do not alter the ISO definition of WP.21 or its applicable states.

### Relationship and target-type pairing

Use only the following pairings in this prototype:

| Relationship | Related Item Type | Meaning |
|---|---|---|
| allocated-to | design-element | Requirement is allocated to a design element. |
| implemented-by | software-component | Requirement is implemented by a software component. |
| verified-by | test-case or test-procedure | The test case/procedure defines how the requirement is verified. |
| tested-by | test-result | The test result records execution evidence for the requirement's verification. |
| evidenced-by | evidence-record | Supplementary evidence record (AISDF extension), such as WP.22 or WP.23. |

Do not use other combinations. A relationship row is directional from the Requirement ID to exactly one target item. The same target may be linked from multiple requirements; backward traceability is obtained by filtering the Related Item Type and Related Item ID (including revision and Work Product ID).

### Coverage Status meanings

- `pending`: relationship or coverage has not yet been assessed/reconciled.
- `linked`: a target link exists, but its adequacy has not been confirmed.
- `covered`: the target and supporting evidence have been reviewed and judged to satisfy the requirement for the stated scope/revision.
- `partial`: only part of the requirement or its acceptance conditions is covered; explain the uncovered part.
- `gap`: no adequate target/evidence exists or a known coverage failure remains; record owner and resolution action.
- `not-applicable`: an authorized human has approved non-applicability for this relationship/scope and the rationale/evidence is recorded. Do not use it to waive legal, contractual, or ISO requirements.

When a requirement or target revision changes, preserve historical records according to Project configuration management, create/update the affected relationship rows for the new revision, set affected coverage to `pending` until reconciled, and record change impact and evidence. Do not silently overwrite historical traceability.

The Record Control Sheet uses one row per Work Product revision. The ISO Work Product State value represents the current applicable state for that revision; retain prior revisions and their evidence through the Project's approved version-control and repository practices.

### WP.19

- WP.19 Test Cases and Test Procedures — AISDF display name: Software Test Specification. The Draft `.fdocument` prototype is a document-oriented test design specification; it is not an execution log or approved/baselined Project Work Product.
- Preserves the ISO/IEC 29110-5-1-2:2025 Basic Profile Table 31 states exactly: `verified`, `baselined`. The prototype's Draft status is separate from those Work Product states.
- Includes specification control, test basis/scope and environment references, repeatable Test Case and Test Procedure records, ordered tester actions with expected results, verification evidence, baseline control, revision history, and cross-Work-Product boundaries.
- Table 31 characteristics are prompted: test-case identification, test items, input/output specifications, environmental needs, special procedural requirements, interface dependencies; procedure name/description/completion date, potential implementation issues, person completing, prerequisites, numbered tester actions, and expected results.
- Uses stable human-readable logical IDs such as `WP19-TC-001` and `WP19-TP-001` as document content, distinct from Formora UUID v4 XML element IDs. WP.21 remains authoritative for relationship records; WP.20 remains authoritative for execution outcomes and defects.
- Annex B informative WP.T03 Test Cases and WP.T04 Test Procedures remain separate catalogue items and are not merged into this Basic Profile WP.19 prototype.
- No actual project test case, execution result, defect, human approval, or baseline evidence is pre-populated.

### WP.19 prototype validation (2026-12-29)

- XML well-formedness and root/section/extension attachment checks: PASS (Python standard-library XML parser).
- XML ID uniqueness and UUID v4 checks: PASS (2 unique IDs: Document and Section).
- Table 31 content and WP.20/WP.21/WP.23 / Annex B boundary assertions: PASS (21 focused assertions).
- Parse/serialize/reload expanded-name structural equivalence: PASS (Python standard-library XML parser; this is not an independent Formora Writer/Reader round-trip).
- Formora Document semantic validator: PASS (zero diagnostics from the adopted revision's `tools/document_semantics.py`).
- XSD and Schematron validation: NOT RUN. The current runtime does not have `lxml` or `xmllint`/`xmlstarlet`/Java/Saxon/Jing available; the existing Formora `.venv` interpreter link points to an unavailable former runtime path. No dependencies were installed and the Formora repository was not modified.
- Formora Application open/edit/save, authentication/authorization, and independent Reader/Writer preservation: NOT RUN / NOT ESTABLISHED.
- Overall result: limited static prototype checks passed; this is not full Formora conformance, production readiness, ISO conformity, human verification, or baseline approval.

## Formora contract

- Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0 Draft.
- Pinned source revision used when these prototypes were authored: 740012e4ce9cc094c37d93477612d0d7f515443a (historical).
- Current AISDF adoption is Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f`, including Collaboration Extension 1.0.0 (Draft). The original authoring and first Collaboration attachment validation used earlier revisions; see the dated revalidation addendum in the review report.
- Both prototypes now declare the optional Collaboration extension in `core:extensions` (`required="false"`, version range `>=1.0.0 <2.0.0`) and contain an empty `collab:collaboration format-version="1.0.0"` payload immediately after the manifest. No suggestion records or approvals are pre-created.
- The attachment enables the file structure to carry future suggestions; it does not prove Formora Application Suggest/Review UI, identity, authentication, authorization, audit, or Reader/Writer preservation support.
- Canonical extensions: .fdocument and .fspreadsheet.
- Uses only existing Document sections/headings/paragraphs and Spreadsheet sheets/tables/fields/enum options/table-data/grid views with field types declared in the pinned specification.
- No formulas, external references, charts, pivots, automation, or unsupported schema extensions are used.
- These are newly authored files. No preservation-capable Reader/Writer round-trip or Formora Application behavior is claimed.

## Validation

The logical data-entry trial is recorded in AWR-065.md and the published review report. The initial Collaboration attachment validation (against the then-adopted baseline) is recorded in AWR-071.md (private plan) and the historical review report:
- Both prototypes pass XML parsing, Document/Spreadsheet XSD, Document/Spreadsheet Schematron, and Formora semantic validators.
- Both Collaboration payloads pass Collaboration XSD and Schematron, and their extension manifest and attachment ordering are checked.
- Canonical content and every pre-existing `id` were compared against the committed pre-change files using XML canonicalization; all were unchanged. Only the optional manifest declaration and empty Collaboration payload were added.
- The Formora Collaboration reference suite passed 31 tests using the existing Formora repository virtual environment. These tests exercise the published reference adapter and fixtures; they do not test these prototypes in the Formora Application or prove independent Reader/Writer interoperability.

The initial Collaboration attachment validation is recorded in AWR-071.md and the historical review report. The latest revalidation against the currently adopted Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f` is recorded in AWR-098.md and the dated revalidation addendum in the review report. Both prototype XML files remain unchanged by that revalidation; their owning-format and Collaboration schemas/rules and semantic validators pass. The latest checks do not establish Application UI/authentication behavior or preservation by an independent Reader/Writer.

## Review questions for User

1. Does WP.13 cover the ISO requirements and quality-characteristic prompts without making AISDF additions appear ISO-mandated?
2. Is the WP.21 one-row-per-relationship approach practical?
3. Are the target item types and control fields sufficient for bidirectional coverage and change-impact review?
4. Which conditional extensions should remain optional sections versus linked specialist Work Products?

## WP.20 — Software Test Report

- `WP.20-Software-Test-Report.fdocument` — Draft `.fdocument` Prototype created under the User-approved WP.20 Template / Prototype Approach on 2026-12-29.
- Primary representation: Formora Document. No companion `.fspreadsheet` is included.
- This is a blank report structure only; it contains no project-specific test execution, defect, correction, retest, publication, approval or baseline evidence.
- Review status: Draft; static XML parsing, focused content assertions, Formora Document 1.0.0 XSD and Schematron validation passed. Formora Application Writer/Reader round-trip is not established.

### WP.21 approach-approved revalidation (2026-12-29)

The User approved the WP.21 Template / Prototype Approach on 2026-12-29, with the explicit limitation that it had not been compared with an approved WP.21 Detailed Design. The existing `WP.21-Traceability-Record.fspreadsheet` was revalidated against that Approach, ISO WP.21 content/task handoffs, TDS Baseline, and Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.

- Static XML/content assertions: PASS, including two Sheets, 27 unique addressable UUID v4 IDs, ISO target categories, AISDF relationship/coverage values, exact ISO states, Table/Data/View bindings, and no unsupported formula/styles/rules constructs.
- No Prototype XML change was needed; the file remains Draft and contains no project-specific traceability records.
- Fresh XSD, Schematron, and Formora semantic validation: NOT RUN because the configured Python environment is unavailable and the current runtime lacks `lxml`. No dependencies were installed.
- Formora Application open/edit/save and independent Reader/Writer round-trip: NOT RUN.
- The approved WP.21 Detailed Design comparison remains outstanding. See [WP.13 and WP.21 Template Prototype Review](../../architecture/work-product-template-prototype-review.md), section 9, for evidence and limitations.

## WP.22 — Validation Record (Draft Prototype)

- `WP.22-Validation-Record.fdocument` — blank, event-oriented Draft Prototype created under the User-approved WP.22 Template / Prototype Approach on 2026-12-29.
- Primary representation: Formora Document. No companion Spreadsheet is included.
- Retains every optional information prompt in ISO/IEC 29110-5-1-2:2025 Table 34 and exact applicable states `initiated` and `approved`; AISDF-only prompts are identified by context.
- Contains no actual validation results, defects, participant signatures or customer approval. The Prototype is **not approved**. `published` is an SI.02.05 task output, not a Clause 9 lifecycle state.
- WP.22 remains distinct from WP.23 verification, WP.20 test execution, WP.01 acceptance and PM.04 formal delivery/acceptance. See the WP.22 entry in the prototype review report for checks and limitations.
