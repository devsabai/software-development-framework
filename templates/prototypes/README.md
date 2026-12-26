# AISDF Work Product Template Prototypes

**Status:** Draft prototypes for the WP.13/WP.21 design trial only. These files are not approved templates, not baselined Project Work Products, and not an active execution policy.

## Files

- WP.13-Requirements-Specification.fdocument — Document-oriented requirements specification prototype.
- WP.21-Traceability-Record.fspreadsheet — structured traceability matrix prototype.

## Design boundaries

Both prototypes retain the ISO Basic Profile Work Product identity and purpose. AISDF collaboration content is presented separately from ISO baseline content; conditional requirements are explicitly conditional. Approval authority remains human and must be established by the consuming Project's governance.

WP.13 includes uniquely identified requirement statements, verifiability/assessability, relevant quality characteristics, sources/rationale, acceptance conditions, assumptions, constraints, dependencies, validation, review, baseline, and handoff content.

WP.21 provides rows for requirement-to-design, component, test, result, and validation-evidence relationships, with coverage status, evidence, change impact, and review disposition. Each row represents one traceability relationship; repeat a requirement ID across rows for multiple links. This is a proposed usage convention, not an automatically enforced Formora rule.

## Formora contract

- Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0 Draft.
- Pinned source revision: 740012e4ce9cc094c37d93477612d0d7f515443a.
- Canonical extensions: .fdocument and .fspreadsheet.
- No formulas, external references, charts, pivots, automation, or unsupported schema extensions are used.
- These are newly authored files. No preservation-capable Reader/Writer round-trip or Formora Application behavior is claimed.

## Validation

Validation results are recorded in the private AISDF task plan AWR-063.md. Passing XML well-formedness or XSD checks alone does not establish full Formora conformance or preservation safety.

## Review questions

1. Does WP.13 cover Basic Profile requirements without making AISDF additions appear ISO-mandated?
2. Is the WP.21 one-row-per-relationship approach practical?
3. Are the fields sufficient for bidirectional coverage and change-impact review without overloading the matrix?
4. Which conditional extensions should remain optional sections versus linked specialist Work Products?
