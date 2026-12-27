# AISDF Work Product Template Prototypes

**Status:** Draft prototypes for the WP.13/WP.21 design trial only. These files are not approved templates, not baselined Project Work Products, and not an active execution policy.

## Files

- WP.13-Requirements-Specification.fdocument — Document-oriented requirements specification prototype.
- WP.21-Traceability-Record.fspreadsheet — structured traceability matrix prototype.

## Review outcome

The first internal review refined both prototypes against ISO/IEC 29110-5-1-2:2025 and the pinned Formora Draft contract. See [WP.13 and WP.21 Template Prototype Review](../../architecture/work-product-template-prototype-review.md).

### WP.13

- Adds explicit prompts for the ISO Table 25 quality characteristics: functional suitability, performance efficiency, compatibility, usability, reliability, maintainability, portability, security, design/construction constraints, and legal/regulative needs.
- Adds an explicit Agreement requirement ID reference to support SI.02.03 traceability.
- Identifies the Product Description and Project Plan references and makes the SI.02.04 verification / SI.02.05 customer validation handoffs explicit, including WP.23 and WP.22 evidence.
- Lists the applicable ISO Work Product states: verified, validated, baselined. The prototype itself claims none of these states.

### WP.21

- Uses one row per requirement-to-related-item relationship. Repeat the Requirement ID for every related Design Element, Software Component, Test Case, Test Procedure, and Test Result.
- Separates Related Item Type from Related Item ID; Test Case, Test Procedure, and Test Result are distinct types.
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

The Record Control Sheet uses one row per Work Product revision. The ISO Work Product State value represents the current applicable state for that revision; retain prior revisions and their evidence through the Project's approved version-control and repository practices.

## Formora contract

- Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0 Draft.
- Pinned source revision: 740012e4ce9cc094c37d93477612d0d7f515443a.
- Canonical extensions: .fdocument and .fspreadsheet.
- Uses only existing Document sections/headings/paragraphs and Spreadsheet sheets/tables/fields/enum options/table-data/grid views with field types declared in the pinned specification.
- No formulas, external references, charts, pivots, automation, or unsupported schema extensions are used.
- These are newly authored files. No preservation-capable Reader/Writer round-trip or Formora Application behavior is claimed.

## Validation

Validation evidence and limitations are recorded in the private AISDF task plan AWR-064.md and the published review report. Passing XML well-formedness or XSD checks alone does not establish full Formora conformance or preservation safety.

## Review questions for User

1. Does WP.13 cover the ISO requirements and quality-characteristic prompts without making AISDF additions appear ISO-mandated?
2. Is the WP.21 one-row-per-relationship approach practical?
3. Are the target item types and control fields sufficient for bidirectional coverage and change-impact review?
4. Which conditional extensions should remain optional sections versus linked specialist Work Products?
