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
