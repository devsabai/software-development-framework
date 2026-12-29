# WP.13 and WP.21 Template Prototype Review

**Status:** Internal review completed; prototypes remain Draft for User review. This report does not approve the proposed template design or authorize production use.

**Review date:** 2026-12-27

**Baseline note:** This is a historical review of prototypes against Formora revision `740012e4ce9cc094c37d93477612d0d7f515443a`. It does not validate Collaboration Extension 1.0.0 or establish compatibility with the newly adopted revision `f1cf1549b281afa12e5cfe76b04652fd2724f187`. Revalidate prototype files and design assumptions before further use.

**Reviewed artifacts**
- `templates/prototypes/WP.13-Requirements-Specification.fdocument`
- `templates/prototypes/WP.21-Traceability-Record.fspreadsheet`
- `templates/prototypes/README.md`

**Baselines**
- ISO/IEC 29110-5-1-2:2025, Clause 9, Table 25 (WP.13) and Table 33 (WP.21); applicable PM/SI task tables.
- Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0 Draft at pinned revision `740012e4ce9cc094c37d93477612d0d7f515443a`.

## 1. Review method

The review compared prototype content with the ISO Work Product descriptions and task-table handoffs, checked the intended one-row-per-relationship semantics, and inspected the pinned Formora Draft structures and declared field types. A fictional logical data-entry fixture exercised two requirements, multiple target links, forward/backward lookup, evidence links, revision changes, and separation of ISO Work Product state from relationship coverage. The Formora repository was read-only throughout.

## 2. Findings and disposition

### F-01 — WP.13 quality characteristics were not explicit enough

**Observation:** The initial prototype used a generic quality-characteristics section and broad categories, but did not expose the full set of characteristic prompts from ISO Table 25.

**ISO evidence:** WP.13 Table 25 describes functional suitability (functional completeness, correctness, appropriateness), performance efficiency, compatibility, usability, reliability, maintainability, portability, security, design/construction limitations or constraints, and legal/regulative needs. It also states that each requirement is uniquely identified and verifiable or assessable.

**Disposition:** Corrected. The prototype now presents explicit prompts for all listed characteristics and retains unique requirement IDs and verifiability/assessability guidance. Prompts do not imply that every characteristic is applicable to every product.

### F-02 — WP.13 did not make Agreement-to-requirement traceability explicit

**Observation:** The original source/rationale prompt could record an Agreement source but did not require a stable Agreement requirement identifier.

**ISO evidence:** SI.02.03 requires traceability between requirements defined in the Agreement and the software Requirements Specification.

**Disposition:** Corrected. Each requirement now has an explicit Agreement requirement ID(s) prompt. Product Description and Project Plan references are also visible in document control/context.

### F-03 — WP.13 verification and validation handoffs needed clearer separation

**Observation:** The original review/validation section did not explicitly distinguish the SI.02.04 verification activity from SI.02.05 customer validation and their evidence Work Products.

**ISO evidence:** SI.02.04 covers correctness, testability, consistency with Product Description, completeness, unambiguity, and non-contradiction; verification results are recorded in WP.23. SI.02.05 validates the Requirements Specification and obtains customer approval; WP.22 records validation execution.

**Disposition:** Corrected. The prototype now names SI.02.03, SI.02.04 and SI.02.05 handoffs, with WP.23 verification and WP.22 validation evidence. Human approval authority remains explicit. The ISO applicable WP.13 states (verified, validated, baselined) are listed separately from the prototype's Draft status.

### F-04 — WP.21 wide-row structure conflicted with one-row-per-relationship

**Observation:** The original row had independent columns for Design Element, Software Component, a combined Test Case or Procedure, Test Result, and Validation Evidence. This made the README's one-row-per-relationship rule ambiguous and did not separate Test Case from Test Procedure.

**ISO evidence:** WP.21 Table 33 calls for forward and backward mapping of individual requirements to software design elements, software components, test cases, test procedures, and test results. SI.03.07 adds test cases and test procedures to the Traceability Record; SI.05.06 updates it with integration test cases and test results.

**Disposition:** Corrected. The Traceability Sheet now uses one target relationship per row, with Requirement ID/Revision, Related Item Type, Related Item ID/Revision, Related Work Product ID, Relationship, Coverage Status, evidence, change impact, review disposition, and reconciliation date. Design Element, Software Component, Test Case, Test Procedure, and Test Result are distinct target types. Repeating a Requirement ID across rows represents multiple relationships; filtering by target item supports backward navigation.

### F-05 — WP.21 ISO Work Product states were not represented

**Observation:** The original Spreadsheet contained coverage status values but did not separately identify the applicable ISO states of the Work Product.

**ISO evidence:** WP.21 Table 33 lists applicable states as verified, baselined, and updated.

**Disposition:** Corrected. A separate Record Control Sheet provides a current ISO Work Product State field with exactly those values and supporting revision/evidence references. Coverage Status remains an AISDF relationship-level assessment and is not presented as an ISO state.

### F-06 — Formora Draft validation capability is constrained in this environment

**Observation:** The Formora Draft schema/specification files are available in the local read-only Formora repository, but the configured validator could not be executed because `lxml` is unavailable. No `xmllint`, `xmlstarlet`, Java, or Saxon executable was available in PATH.

**Disposition:** Limitation recorded. Python standard-library XML parsing and focused structural/content assertions passed. This is not XSD, Schematron, full Formora conformance, preservation, or Application behavior evidence. The prior prototype validation results do not automatically validate these modified files.

### F-07 — WP.21 relationship vocabulary and coverage values needed operational semantics

**Observation:** The first logical data-entry trial found that `evidenced-by` had no compatible target type, and that the allowed Relationship × Related Item Type combinations and Coverage Status meanings were not defined. This could result in ambiguous or invalid traceability rows.

**Disposition:** Corrected in the prototype guidance. Added the AISDF-only `evidence-record` target type for supplementary WP.22/WP.23 evidence; defined the permitted relationship/target pairings, directional row semantics, bidirectional lookup convention, and Coverage Status meanings. Added a revision-change rule requiring affected links to be reconciled before they are considered covered. The five ISO WP.21 target categories remain intact; `evidence-record` is an AISDF extension only.

## 3. Formora structure review

The revised files use only structures already present in the pinned Draft prototype contract:
- Document: Document root, metadata, sections, section, body, headings, and paragraphs.
- Spreadsheet: Spreadsheet root, Sheets, schema Tables, typed Fields, inline enum options, table-data containers, and Grid Views.
- Field types used are from the published initial set: text, enum, and date.

No formula, external reference, automation, chart, pivot, or custom XML extension was introduced. The Formora source repository was not modified. The current local Formora HEAD is `a436a327c8eaa2ff825bcf0872e7ca426b58c2d4`; compared with the AISDF pin `740012e...`, only maintainer tooling documentation/dependency files differ. The specification index remains Draft, so AISDF retains the explicitly pinned revision.

## 4. Validation results

| Check | Result | Evidence / limitation |
|---|---|---|
| WP.13 XML parsing | PASS | Python standard-library ElementTree |
| WP.13 explicit ISO characteristic prompts | PASS | Focused content assertions |
| WP.13 SI.02.03–SI.02.05 and WP.22/WP.23 references | PASS | Focused content assertions |
| WP.21 XML parsing | PASS | Python standard-library ElementTree |
| WP.21 unique XML IDs | PASS | 47 unique IDs across Spreadsheet |
| WP.21 Sheet/Table/Data/View references | PASS | Focused structural assertions |
| WP.21 field types and enum option IDs | PASS | Focused structural assertions |
| WP.21 five ISO target item types | PASS | Focused content assertions |
| WP.21 ISO states | PASS | Exactly verified, baselined, updated |
| WP.21 relationship/target pairing and Coverage Status semantics | PASS | Pairing matrix and status meanings exercised with fictional fixture |
| WP.21 forward/backward navigation | PASS | Multiple links and shared target across two requirements |
| WP.21 revision change impact | PASS | Retained prior revision links; new revision links queued as pending |
| WP.21 ISO state vs relationship coverage | PASS | Independent fields and states exercised |
| XSD validation | NOT RUN | `lxml` unavailable |
| Schematron validation | NOT RUN | `lxml` unavailable |
| Formora Reader/Writer preservation round-trip | NOT RUN | No demonstrated preservation-capable runtime |
| Formora Application open/edit/save | NOT RUN | Application behavior not tested |
| Git diff whitespace check | PASS | `git diff --check` |

## 5. Remaining risks and decisions for User review

1. The one-row-per-relationship model passed a logical trial with representative requirements and linked design/component/test/evidence records; actual Formora Application data entry remains untested.
2. The Relationship and Coverage Status vocabularies are proposed AISDF conventions and remain subject to User approval.
3. The Record Control Sheet represents Work Product-level state separately from relationship-level coverage. Historical state transitions depend on Project version-control and evidence-retention practices.
4. Trial data was fictional and kept private; no sample data rows were inserted into the published prototypes.
5. Neither prototype is approved, baselined, or authorized for Project execution. The template design specification remains Proposed.

## 6. Recommendation

Ask the User to review the revised prototypes, especially:
- WP.13 characteristic prompts and the Agreement requirement ID mapping.
- WP.21 normalized one-row-per-relationship layout and controlled vocabularies.
- The separate Work Product Control Sheet and the handling of state history.

Do not create the remaining 21 templates or promote the design until the User reviews and explicitly approves the design baseline. A future Formora validator / preservation-capable Reader-Writer test remains a separate technical gate.


## 7. Revalidation against adopted Formora Collaboration Extension 1.0.0

**Revalidation date:** 2026-12-28
**Adopted Formora source:** `devsabai/formora-spec`, `main`, revision `f1cf1549b281afa12e5cfe76b04652fd2724f187`. The Formora repository was inspected read-only and remained at this revision with a clean worktree.

### 7.1 Findings

**F-08 — Existing prototypes did not declare the adopted optional Collaboration extension**

- WP.13 contained an empty `core:extensions` element but did not declare Collaboration 1.0.0 and had no `collab:collaboration` payload.
- WP.21 had neither an extension manifest nor a Collaboration payload.
- The adopted contract requires a Collaboration payload to be declared in `core:extensions`; the payload is a sibling immediately after `core:extensions` and before canonical Document/Spreadsheet content. The reference fixtures use namespace `urn:formora:collaboration:1`, version range `>=1.0.0 <2.0.0`, `required="false"`, and payload `format-version="1.0.0"`.
- **Disposition: Corrected.** Both prototypes now declare the optional extension and include an empty Collaboration payload. No Pending/Accepted/Rejected suggestion is fabricated; canonical Work Product content remains unchanged. The extension is optional and a consumer that does not support it must not silently discard it when writing.

**F-09 — Collaboration attachment did not require canonical-content changes**

- AWR-071 compared each updated prototype with its committed pre-change source using XML canonicalization (C14N), excluding only the newly inserted root-level extension manifest and Collaboration payload.
- All original non-extension root children compared equal; every pre-existing `id` remained unchanged.
- **Disposition: PASS for this narrowly scoped insertion.** This demonstrates that the edit itself did not alter the existing canonical content or IDs. It is not evidence that an independent Formora Reader/Writer will preserve the payload during a later open/save cycle.

### 7.2 Revalidation results

| Check | WP.13 | WP.21 | Evidence boundary |
|---|---|---|---|
| XML well-formedness | PASS | PASS | Parsed with lxml from the existing Formora virtual environment. |
| Owning-format XSD | PASS | PASS | Document 1.0.0 / Spreadsheet 1.0.0 schema from the adopted revision. |
| Owning-format Schematron | PASS | PASS | Document / Spreadsheet Schematron from the adopted revision. |
| Owning-format semantic validator | PASS | PASS | Formora maintainer reference validators. |
| Collaboration payload XSD | PASS | PASS | Collaboration Extension 1.0.0 schema. |
| Collaboration Schematron | PASS | PASS | Includes manifest declaration, payload version, suggestion structure and target/operation rules. |
| Manifest and attachment order | PASS | PASS | Optional declaration precedes the payload; payload immediately follows `core:extensions`. |
| Existing canonical content C14N | PASS | PASS | All prior non-extension root children unchanged. |
| Existing IDs | PASS | PASS | All original IDs preserved exactly and in order. |
| Formora Collaboration reference tests | PASS | PASS | 31 tests passed using the Formora repo's existing `.venv`; this is specification/reference-adapter evidence, not Application testing. |
| Formora Application open/edit/save | NOT RUN | NOT RUN | No Application UI test performed. |
| Independent Reader/Writer preservation round-trip | NOT RUN | NOT RUN | No independent preservation-capable implementation tested. |
| Authentication / authorization / audit identity | NOT ESTABLISHED | NOT ESTABLISHED | The extension's `author` is descriptive metadata only. |

### 7.3 Preservation and operation constraints

- The Collaboration payload is an optional extension, not part of the ISO WP.13/WP.21 content baseline. Its presence does not imply that a human has reviewed or approved anything.
- Suggestions must use UUID v4 identifiers, a timezone-qualified creation timestamp, descriptive non-empty author, a supported typed stable target, a SHA-256 snapshot digest, and exactly one Insert/Delete/Replace/Format operation.
- Document text-range targets are limited to plain-text Paragraph/Heading content with deterministic Unicode code-point offsets. Spreadsheet cell targets must identify stable Sheet, Record, and Field IDs; coordinates are not stable targets.
- Suggest creates Pending without changing canonical content. Human Accept checks the current target and snapshot, then atomically applies the operation with Accepted status. Reject changes suggestion state only. Stale/ambiguous targets conflict without mutation.
- One suggestion carries one operation; there is no native group transaction. Do not split dependent changes into independently acceptable suggestions unless each is independently safe and meaningful.
- Unsupported extension content must be preserved or editing refused. The prototype edit was a text-level insertion and did not invoke a Writer; no round-trip preservation claim is made.
- The extension does not provide proof of authenticated identity, authorization, Application UI, audit evidence, or independent Reader/Writer support.

### 7.4 Overall disposition

Both Draft prototypes are now structurally aligned with the optional Collaboration Extension 1.0.0 attachment contract at the adopted revision. The existing WP.13 and WP.21 content, IDs, and ISO mappings were not changed. The only XML changes are the extension manifest declaration and empty payload. This closes the attachment-structure gap for these prototypes, but does not approve the template design, promote either prototype to a baseline, or clear the Formora Application / independent preservation gates.

The earlier F-06 statement that `lxml` was unavailable describes the 2026-12-27 validation environment and is superseded for this revalidation: the Formora repository's existing `.venv` provided `lxml` on 2026-12-28, so the owning-format and Collaboration XSD/Schematron checks were run. No packages were installed and the Formora repository was not modified.

## 8. Revalidation addendum — Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (2026-12-28)

### 8.1 Scope and baseline

After User approval of DEC-022, both existing prototypes were revalidated against the exact adopted Formora `main` revision `0faf93b2399b5705e21fbabd488e5371fdce557f`. The Formora repository was read-only, at that exact revision, and clean. This addendum supplements the historical review above; it does not rewrite the historical review evidence or change either prototype's Draft status.

### 8.2 Results

| Check | WP.13 | WP.21 | Result / boundary |
|---|---|---|---|
| XML parse | PASS | PASS | Both files parsed successfully. |
| Owning-format XSD | PASS | PASS | Document 1.0.0 and Spreadsheet 1.0.0 schemas accepted their respective files. |
| Core Schematron | PASS | PASS | Both passed Core rules. |
| Owning-format Schematron | PASS | PASS | Document and Spreadsheet rules passed. |
| Owning-format semantic validation | PASS | PASS | Zero diagnostics for each prototype. |
| Collaboration manifest declaration | PASS | PASS | Exactly one optional declaration in `core:extensions`. |
| Collaboration payload placement | PASS | PASS | Exactly one payload, immediately after `core:extensions`. |
| Collaboration XSD | PASS | PASS | Both empty Collaboration payloads validated. |
| Collaboration Schematron | PASS | PASS | Both root documents passed Collaboration integrity rules. |
| XML ID uniqueness | PASS | PASS | WP.13: 2 IDs; WP.21: 47 IDs; no duplicates. |
| In-memory parse/serialize/reload C14N | PASS | PASS | Canonical XML including comments was identical after round-trip in memory. This is not an independent Formora Reader/Writer test. |
| Document Image asset path | N/A | N/A | WP.13 contains no Image elements; WP.21 is a Spreadsheet and contains no Document Image asset. |
| Prototype file mutation | NONE | NONE | Both original prototype files were only read; no prototype XML edits were made. |

The Core XSD was also tried directly against each Document/Spreadsheet root and rejected those roots because it declares Core vocabulary rather than the owning extension root. This is not a prototype failure: the owning-format XSDs passed, and Core Schematron rules passed for both documents.

### 8.3 Formora reference test evidence

Using the existing Formora repository `.venv` (no packages installed):

- Schematron-focused suite: 10/10 passed.
- Collaboration conformance and semantics suites: 31/31 passed.
- Document semantic suite: 19/19 passed.
- Spreadsheet semantic suite: 19/19 passed.
- Full `tools/validate_repo.py`: PASS for index, JSON Schema/registry/coverage, 38 XML-family files, five XSDs, five Schematron sets, validation reports, and positive/negative fixtures.

These are specification/tooling and reference-adapter tests. They do not establish Formora Application UI behavior, authentication/authorization/audit integration, independent Reader/Writer preservation, or full conformance.

### 8.4 Disposition

No Formora-driven XML change is required for either prototype under revision `0faf93b`. Both prototypes pass the applicable static validation checks, and their existing XML content and IDs remain unchanged. WP.13 has no Image element, so the newly adopted Project-level `images/` asset rule does not require a migration or edit.

The prototype guidance and this report were updated to identify `0faf93b2399b5705e21fbabd488e5371fdce557f` as the current adopted baseline while preserving earlier review history. Both files remain Draft prototypes only; this revalidation does not approve their template design, baseline either Work Product, or close Application/independent Reader-Writer capability gaps.

## 9. WP.21 revalidation after Template / Prototype Approach approval (2026-12-29)

### 9.1 Scope and authority

The User approved the WP.21 Template / Prototype Approach on 2026-12-29, explicitly acknowledging that the approach had not been compared with an approved WP.21 Detailed Design. This revalidation therefore checks the existing Draft Prototype against that approved Approach, the ISO/IEC 29110-5-1-2:2025 WP.21 requirements and task handoffs, the approved TDS Baseline, and the adopted Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f`. It does not claim Detailed Design alignment.

The AISDF repository was clean at `78af51523154a941061d9cabb1662a3024c4ee73` before review. The Formora `formora-spec` repository was clean at the exact adopted revision `0faf93b2399b5705e21fbabd488e5371fdce557f`. Formora remained read-only.

### 9.2 Existing prototype review

Inspected `templates/prototypes/WP.21-Traceability-Record.fspreadsheet` and the WP.21 guidance in this README. No prototype content change was required for the approved Approach.

| Check | Result | Evidence / boundary |
|---|---|---|
| XML parse and Spreadsheet root/version | PASS | Python standard-library ElementTree; Spreadsheet 1.0.0 root. |
| Optional Collaboration manifest and payload | PASS | Manifest exists and one empty payload is attached at the expected root location. |
| Sheet structure | PASS | Exactly `Traceability` and `Record Control`. |
| Addressable IDs | PASS | 27 addressable IDs are UUID v4 and unique. Enum option tokens are not addressable UUID IDs. |
| Traceability field model | PASS | 12 fields: source Requirement identity/revision, target type/identity/revision/WP, relationship, coverage, evidence, change, review, reconciliation date. |
| ISO target categories | PASS | Design Element, Software Component, Test Case, Test Procedure, Test Result are distinct enum values. |
| AISDF supplementary target | PASS | `evidence-record` is additive and does not replace ISO target categories. |
| Relationship vocabulary | PASS | Existing enum contains allocated-to, implemented-by, verified-by, tested-by, evidenced-by. README specifies allowed target pairings. |
| Coverage vocabulary and meanings | PASS | pending, linked, covered, partial, gap, not-applicable; semantics and human approval constraint are documented. |
| ISO Work Product states | PASS | Record Control contains exactly `verified`, `baselined`, `updated`, separately from relationship Coverage Status. |
| Table/Data/View bindings | PASS | Each Sheet has one Table, matching table-data, and a Grid View bound to the Table. |
| Revision/history guidance | PASS | README requires retaining historical links and reconciling affected new revisions; no silent overwrite. |
| Unsupported Spreadsheet constructs | PASS | No formulas, reserved styles, or rules containers in the prototype. |
| XSD validation | NOT RUN | Current Python 3.13 runtime has no `lxml`; configured Formora `.venv/bin/python` symlink points to a missing interpreter. No `xmllint`, `xmlstarlet`, Java, Saxon, or Jing executable was available. No package was installed. |
| Schematron validation | NOT RUN | Same unavailable `lxml`/validator environment. |
| Formora semantic validator | NOT RUN | Validator imports `lxml`; could not execute. |
| Formora Application open/edit/save | NOT RUN | Not performed. |
| Independent Formora Reader/Writer round-trip | NOT RUN | Not performed; preservation interoperability remains unestablished. |
| Project-specific traceability data | NOT RUN | Prototype remains blank; no project records or coverage claims were created. |

The static assertions were run against the exact AISDF prototype file and checked root/version, Collaboration attachment, Sheet names, UUID v4 uniqueness, field sets, ISO target types, AISDF relationship and coverage values, exact ISO states, Table/Data/View references, and absence of formulas/styles/rules. A first assertion attempt incorrectly treated enum option tokens as UUIDs; the check was corrected to validate only addressable object IDs and then passed. No file was changed by that check.

### 9.3 Disposition

- The existing WP.21 Draft Prototype matches the User-approved Template / Prototype Approach at the static structure/content level; no refinement is required at this stage.
- The prototype file was not modified.
- The WP.21 Detailed Design comparison remains explicitly outstanding; this report does not assert that the Prototype conforms to a missing Detailed Design.
- XSD, Schematron and Formora semantic validation are **NOT RUN** in this session because the current validation runtime is unavailable. Historical passes recorded in earlier review addenda remain historical evidence and are not represented as a fresh pass.
- Formora Application behavior and independent Reader/Writer preservation remain unverified.
- The prototype remains **Draft**. No project-specific data, ISO state, approval, baseline, or conformity claim is created by this review.

### 9.4 Follow-up gates

1. Restore an approved/authoritative WP.21 Detailed Design or obtain User direction for a new proposal, then perform an explicit comparison before claiming design alignment.
2. Rerun Spreadsheet XSD, Schematron and semantic validation using a working validator environment without changing the adopted Formora repository.
3. Perform a preservation-capable Formora Reader/Writer round-trip and Application open/edit/save test when such an implementation is available.
4. Keep the Prototype Draft until the User separately reviews the complete evidence and decides whether to promote it.

## 10. WP.22 Validation Record — Draft Prototype review (2026-12-29)

### 10.1 Basis and scope

- User approved the WP.22 Template / Prototype Approach and explicitly authorized creation and checks of a Draft .fdocument Prototype; the User explicitly withheld Prototype approval.
- Exact attached ISO/IEC 29110-5-1-2:2025 PDF was reopened through Project Files. Table 34 is on PDF page 58 (printed page 50). It identifies WP.22 Validation record, purpose “Documents the validation execution,” and these optional characteristics: Participants; Date; Place; Duration; Validation checklist; Passed items of validation; Failed items of validation; Pending items of validation; Defects identified during validation; Signature of project manager; Signature of customer. Applicable states are exactly initiated, approved.
- SI.02.05 was inspected on PDF pages 34–35 (printed pages 26–27): CUS and AN validate and obtain customer approval of the Software Requirements Specification; corrections continue until customer approval; significant changes affecting schedule/cost etc. may conditionally initiate a Change Request; requirements should satisfy needs and agreed expectations, including user interface usability; validation results are documented in WP.22. SI.02.05 output includes Validation Record [published] and, conditionally, Change Request [initiated].
- TDS baseline remains d89dca29775a7a3ecac1e157537169b91ed7d53e; its WP.22 mapping selects .fdocument and distinguishes validation from WP.23 verification, WP.20 test execution and WP.01 acceptance.
- Formora source checkout /home/sarankon/serena/project/formora/formora-spec was inspected read-only; HEAD is exactly 0faf93b2399b5705e21fbabd488e5371fdce557f, with clean worktree. Document 1.0.0 XSD and Schematron are present. The WP.22 Detailed Design remains unavailable; no Detailed Design alignment is claimed.

### 10.2 Prototype structure

- Created templates/prototypes/WP.22-Validation-Record.fdocument as a blank event-oriented Draft Prototype: 14 sections and 47 paragraphs.
- Sections cover Document Control and Validation Identity; Purpose/Scope/Intended Use; Validation Basis/User Needs/Agreed Expectations; Participants; Date/Place/Duration; Validation Checklist; Passed; Failed; Pending; Defects; Conclusions/Limitations/Follow-up; Project Manager Signature; Customer Signature; Traceability/Revision/Related Rounds.
- Every Table 34 characteristic is an explicit prompt. AISDF additions include record/round identity, product and requirements revision, intended-use and user-group context, stable checklist IDs, requirement/criterion links, evidence references, defect ownership/follow-up, assumptions/exclusions, related rounds and revision history.
- The Prototype contains placeholders only. No project-specific validation results, defects, actual participants, signatures, customer approval or ISO lifecycle-state transition was populated.
- published is explicitly distinguished as an SI.02.05 task output, not a Clause 9 WP.22 lifecycle state. WP.22 is explicitly distinguished from WP.23, WP.20, WP.01 and PM.04.

### 10.3 Validation results and limitations

| Check | Result | Evidence / limitation |
|---|---|---|
| XML parsing | PASS | Python standard-library ElementTree parsed the complete file. |
| Root/version and namespaces | PASS | Formora Document namespace, format version 1.0.0 and Core version range checked. |
| Addressable IDs | PASS | 15 UUID IDs, all valid and unique. |
| Structure | PASS | 14 Sections and 47 Paragraphs. |
| ISO Table 34 prompts and Clause 9 states | PASS | All 11 prompts and exact states initiated, approved asserted. |
| SI.02.05 and cross-WP boundaries | PASS | Task output / conditional Change Request and WP.23/WP.20/WP.01/PM.04 distinctions asserted. |
| Blank Draft guard | PASS | Placeholders only; no signature, validation outcome or approval evidence populated. |
| git diff --check | PASS | No whitespace errors. |
| Formora Document XSD | NOT RUN | Exact pinned XSD is present, but lxml is unavailable in the active Python runtime; no xmllint, Java, Saxon, Jing or XMLStarlet validator is available. No dependencies were installed. |
| Formora Document Schematron | NOT RUN | Same runtime/tooling limitation; no Schematron engine available. |
| Formora semantic validator | NOT RUN | Its XML validation dependency cannot run in this environment. |
| Formora Application open/edit/save | NOT RUN | Not performed. |
| Independent Reader/Writer preservation round-trip | NOT RUN | Not performed; interoperability/preservation is unestablished. |

### 10.4 Disposition

- The Prototype has passed the available static structure and content checks; this does not establish full Formora schema/Schematron validity, Application compatibility, preservation interoperability, ISO conformity or certification.
- The Prototype remains **Draft and NOT APPROVED**, as expressly directed by the User. No ISO state is asserted as achieved.
- The WP.22 Detailed Design comparison remains outstanding because no approved Detailed Design artifact was located. This Prototype is based on the approved Approach, ISO Table 34/SI.02.05 and TDS baseline only.
- Further promotion requires separate User review and decision, plus XSD/Schematron/semantic validation and Application Reader/Writer preservation tests when suitable tooling is available.

### 10.5 User disposition (2026-12-29)

- User decision: **Keep the WP.22 Draft Prototype unchanged**; additional comments: none.
- The Prototype status remains `Draft` and **NOT APPROVED**. Do not change it to `Approved` or imply approval unless and until the User gives a separate, explicit approval for the Prototype.
- This disposition does not close the outstanding technical validation gates listed in 10.3, and does not establish any ISO lifecycle state as achieved.
