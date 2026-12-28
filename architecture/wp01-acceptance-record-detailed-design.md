# WP.01 Acceptance Record — Controlled Detailed Template Design

**Status:** Proposed detailed logical design — pending User review
**Governing baseline:** AISDF Work Product Template Design Specification, approved as Logical Template Design Baseline on 2026-12-28
**WP direction:** WP.01 Acceptance Record, approved by User on 2026-12-28
**ISO source:** ISO/IEC 29110-5-1-2:2025 (EN), Table 13; PM.04.01–PM.04.02; SI.06.05–SI.06.06
**Formora source:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f`; Core 1.0.0 Draft and Document 1.0.0 Draft

## 1. Purpose and design boundary

WP.01 documents the customer's acceptance of the project deliverables: the list of Work Products to be delivered to the customer. It is an acceptance and receipt record, not the Agreement, Delivery Instructions, test report, validation record, or Software Product manifest. It must make the delivered scope and the customer's acceptance decision inspectable and preserve any open issues or reservations.

This document defines the logical content and Formora construct mapping only. It does not define a production XML instance, prove Formora Application support, provide digital-signature semantics, or establish ISO conformity.

## 2. Normative ISO baseline

### 2.1 WP.01 — Table 13

- **WP ID:** WP.01
- **Name:** Acceptance record
- **Source:** Project management
- **Description:** Documents the customer acceptance of the deliverables (i.e. list of Work Products to be delivered to customer) of the project.
- **Possible characteristics:**
  1. Record of receipt of the delivery.
  2. Identify the date received.
  3. Identify the delivered elements.
  4. Record validation of any customer acceptance criteria defined.
  5. Identify open issues, if applicable.
  6. Signed by customer and project manager.
- **Applicable states:** `initiated` and `signed`.
- **Notes:** The Acceptance Record includes the acceptance criteria. The development team asks for clarification if needed.

### 2.2 PM.04 Project closure

**PM.04.01 — Obtain signature of customer of the acceptance record**
- Roles: PJM and CUS.
- Inputs: Project Plan `[approved]` and Delivery Instructions.
- Outputs: Acceptance Record `[approved]` and Software Product `[delivered]`.
- Work Products listed in Delivery Instructions should have been assembled as the Software Product in SI.06.
- Delivery Instructions signed by Customer and PJM are used to conduct customer acceptance of the Work Products.
- The customer may be internal or external to the organization.
- The project-completion requirement that depends on signature of the Acceptance Record is stated as not applicable to mass-market customers.

**PM.04.02 — Store the acceptance record in the project repository**
- Input: Acceptance Record `[approved]`.
- Output: Project Repository `[updated]`.

### 2.3 SI.06 assembly boundary

- SI.06.05 identifies the final versions of Work Products to be stored in the product baseline and updates the Project Repository.
- SI.06.06 assembles Work Products according to Delivery Instructions and delivers the assembled Work Products to the PJM.
- The customer delivery is performed by the PJM in PM.04, not by the SI.06 internal handover.

### 2.4 State handling

The ISO states for WP.01 remain exactly `initiated` and `signed`. The PM.04 task output uses Acceptance Record `[approved]`. These terms are not interchangeable: the template must distinguish the WP state from the PM.04 task/output description and must not silently invent another ISO state. Any AISDF workflow label (for example, Draft or Ready for customer signature) is auxiliary metadata only and must not replace the ISO state.

## 3. Design principles and invariants

1. The authoritative deliverable scope comes from the signed Delivery Instructions and the assembled Software Product; WP.01 records the actual delivery and acceptance, it does not redefine the agreed scope.
2. Every delivered element must be identifiable, preferably by Work Product ID, name, revision/version, and repository/package reference where applicable.
3. Record the actual receipt date, not merely the planned delivery date or document creation date.
4. Acceptance criteria must be present in WP.01, either reproduced in a concise traceable form or referenced unambiguously to the controlling Delivery Instructions/Agreement. The record must capture the customer's evaluation against each applicable criterion.
5. Distinguish accepted, rejected/not accepted, and pending/reserved outcomes as AISDF recording values; these are not new ISO WP.01 states.
6. Open issues and reservations must remain visible and linked to the affected delivered item and acceptance criterion where possible.
7. Customer and PJM signature evidence must be distinguishable. A typed name, image of a signature without its required provenance, or Formora document edit is not by itself proof of a legally or organizationally valid signature. Where an external signing service is used, retain the exact signed-record artifact and its verification/audit evidence; a bare URL or reference is not a substitute for the signed record.
8. Preserve evidence of the final record revision stored in the Project Repository.
9. Do not treat delivery, repository commit, or software baseline creation as customer acceptance.

## 4. Proposed logical document structure

| Section | Required content | Purpose / source |
|---|---|---|
| 1. Document control | WP ID/name; Acceptance Record ID; project identifier; record revision; ISO state (`initiated` / `signed`); issue date; prepared by; related baseline/release identifier | AISDF control and traceability additions |
| 2. Acceptance context | Customer name and internal/external classification; PJM; delivery reference; Agreement reference; signed Delivery Instructions reference/revision/date; Software Product/release/baseline reference | PM.04.01 and SI.06 boundary |
| 3. Delivery receipt | Actual receipt date; delivery channel/location; receiving representative; receipt acknowledgement/reference; package or handover reference | Table 13 receipt/date characteristics |
| 4. Delivered Work Products | Itemized list: WP ID; Work Product name; delivered revision/version; delivery/package path or reference; expected vs received indicator; notes | Table 13 delivered elements; Delivery Instructions scope |
| 5. Acceptance criteria and evaluation | Criterion ID/reference; criterion text or controlled reference; applicable delivered item(s); evaluation result; evidence/reference; evaluator comments | Table 13 acceptance-criteria note and validation characteristic |
| 6. Acceptance decision | Overall customer decision; per-item outcome; accepted scope; not-accepted scope; conditions/reservations; decision date | Records customer acceptance explicitly; AISDF addition |
| 7. Open issues and reservations | Issue ID; description; affected WP/item and criterion; severity/impact if governed; owner; agreed disposition/target; acceptance impact; closure reference/status | Table 13 open issues characteristic |
| 8. Clarifications | Question/clarification requested; requester; response/decision; date; related item/criterion; reference to Meeting Record or Change Request where applicable | Table 13 Note 2; cross-WP traceability |
| 9. Customer and PJM authorization | Customer signatory name/role/organization; actual signature on the Acceptance Record or the exact signed-record artifact; date; PJM name/role; actual signature on the Acceptance Record or the exact signed-record artifact; date; signature method/system reference; exceptions | Table 13 signed characteristic; PM.04.01 |
| 10. Repository filing | Repository location; committed revision/tag or immutable record reference; stored date; person responsible; related Project Repository update evidence | PM.04.02 |

### 4.1 Delivered Work Products table

One row per delivered Work Product or separately identifiable deliverable item. Do not collapse multiple versions into one ambiguous entry. Suggested columns:

- Line number
- WP ID / deliverable identifier
- Work Product name
- Revision/version/baseline
- Delivery Instructions line/reference
- Package or repository reference
- Receipt result (received / missing / damaged / discrepancy)
- Customer outcome (accepted / not accepted / pending)
- Related issue or evidence reference

`Receipt result` and `Customer outcome` are separate: receipt does not imply acceptance.

### 4.2 Acceptance criteria table

One row per applicable acceptance criterion. Suggested columns:

- Criterion ID
- Criterion statement or authoritative source reference
- Related deliverable item(s)
- Evaluation (met / not met / not evaluated / not applicable, with rationale)
- Evidence/reference
- Customer comment

These evaluation values are proposed AISDF recording conventions, not ISO-defined WP.01 states. If criteria are maintained in the signed Delivery Instructions or Agreement, include enough text/context to make the criterion understandable without breaking the authoritative reference.

### 4.3 Open issues table

One row per issue/reservation. Suggested columns:

- Issue ID
- Description
- Affected deliverable and criterion
- Customer impact / acceptance impact
- Agreed disposition or reservation
- Responsible party
- Target date (if agreed)
- Related Change Request, Correction Register, Meeting Record, or evidence reference
- Closure status/reference

An open issue must not be represented as closed merely because the overall delivery was accepted with a reservation.

## 5. Applicability and mass-market handling

- **Internal or external customer:** both are supported by the ISO description; capture the customer classification without changing the Customer role.
- **Project/customer-specific delivery:** use the normal receipt, criteria evaluation, decision and Customer/PJM authorization sections.
- **Mass-market customer:** ISO explicitly states that project completion requiring signature of the Acceptance Record is not applicable to mass-market customers. Do not fabricate Customer/PJM signatures or mark the ISO state `signed` without actual applicable evidence. The consuming Project must define and approve the applicable alternative acceptance/closure evidence and how WP.01 applicability is recorded. This design does not invent a replacement ISO state or decide that mass-market transactions are signed acceptance.
- If no acceptance criteria were defined, record that fact and its source; do not imply that criteria were evaluated.

## 6. Formora mapping at the pinned revision

### 6.1 Exact source identity and maturity

- Repository: `devsabai/formora-spec`
- Revision inspected: `0faf93b2399b5705e21fbabd488e5371fdce557f`
- Core 1.0.0: Draft
- Document 1.0.0: Draft
- Collaboration Extension 1.0.0: Draft and optional
- This is the AISDF adopted working contract, not a claim of normative release readiness.

### 6.2 Supported construct mapping

| WP.01 content | Formora Document construct | Mapping assessment |
|---|---|---|
| Document identity/control | Document root `id`; Core metadata; headings and paragraphs | Supported structurally; project/WP identifiers and state are content values unless an agreed metadata vocabulary exists. Do not invent Core metadata keys. |
| Sections | `sections` / `section` / `body`; Heading and Paragraph blocks | Supported. Use headings for stable section hierarchy and paragraphs for explanatory/control values. |
| Delivered Work Products | Table with caption, columns and rows/cells | Supported as a visual/structured table. Table row and cell are not addressable by ID in Document 1.0; avoid workflows that require stable direct cell references. |
| Acceptance criteria/evaluation | Table and/or paragraphs/lists | Supported structurally. Criterion identity can be explicit text in the content; do not treat table cells as addressable Formora elements. |
| Open issues/clarifications | Tables, lists, paragraphs, internal references where targets support them | Supported structurally; references require eligible target IDs and must not point to table rows/cells. |
| Signature evidence | Paragraphs/table cells containing signatory details and evidence references | Signatory details and references can be recorded, but the Document specification does not define a digital-signature, identity-assurance, authorization, or legal-signature mechanism. The actual signed record must be signed through an accepted method; where external signing is used, retain the exact signed artifact and its verification/audit evidence. A reference alone is not the signature. |
| Repository filing | Paragraphs/hyperlinks to external repository references | Content/reference can be recorded; repository permissions and immutable audit evidence are external governance concerns. |

### 6.3 Structural constraints

- Document root is `doc:document` with mandatory UUID v4 `id`, `format-version`, and `core-version-range` attributes.
- Root child order is Core metadata, optional Core extensions, optional Document properties/styles/numbering/citation sources, then required Sections.
- Sections contain ordered properties/headers/footers/body/footnotes; body uses supported block vocabulary including Paragraph, Heading, List, Quote, Image, Text Box, Table and Page Break.
- A Table has optional caption, table properties, columns and one or more rows; at least one body row is required. Cell content is supported nested blocks.
- Paragraph and Heading support inline text and formatting. Use these for labels and explanatory notes rather than inventing custom XML elements.
- Element IDs are on-demand; eligible sections, paragraphs, headings and tables can be assigned IDs when they need references. Table rows and cells are not addressable in Document 1.0.
- Preserve unknown content and source ordering. Do not perform lossy rewrites; detect stale edits and refuse writes when preservation cannot be guaranteed.
- Collaboration Extension is optional. It is not needed to express WP.01 content. Its presence would not prove Application UI, identity, authorization, signature or audit support.

### 6.4 Mapping limitations / unresolved items

1. No native Formora semantic field type for WP ID, Acceptance Record state, acceptance outcome, issue status, signatory identity, or signature evidence was established by the inspected Document specification. Represent these as controlled document content unless a separately approved AISDF metadata convention is defined.
2. Table rows/cells cannot be directly addressed by ID. A collaboration/edit workflow targeting individual deliverable or criterion cells is therefore not supported by the Document 1.0 identity model as inspected.
3. Formora does not establish signature authenticity, signatory authority, access control, audit trail, or PM.04 approval workflow. These require an external authorized system/process and retained evidence.
4. The exact Core metadata vocabulary and any project-specific metadata extension must be verified against the Core schema and adopted conventions before XML authoring; this design intentionally does not invent metadata keys.
5. Rendering, pagination, page layout, table usability, and round-trip preservation must be proven through a later representative Formora Application trial; specification-level construct support alone is insufficient.

## 7. Cross-Work Product relationships

- **WP.02 Agreement:** source for agreed project scope/objectives and contractual/customer commitments; WP.01 records acceptance of actual deliverables and criteria, not the agreement itself.
- **Delivery Instructions:** controls the list of deliverables and acceptance conduct; signed by Customer and PJM per PM.04.01. WP.01 references the exact revision.
- **WP.17 Software Product:** identifies the assembled release/package and exact Work Product revisions; WP.01 records customer receipt and acceptance of the delivered scope.
- **WP.22 Validation Record:** may provide validation evidence, but customer acceptance in WP.01 remains a distinct decision.
- **WP.03 Change Request / WP.04 Correction Register / WP.07 Meeting Record:** referenced where an issue, agreed disposition, clarification, or change is recorded elsewhere; do not duplicate their full records.
- **WP.11 Project Repository:** stores the approved Acceptance Record under PM.04.02 and preserves its revision/history.

## 8. Readiness and validation gates before a production `.fdocument`

| Gate | Required evidence | Status |
|---|---|---|
| ISO content reconciliation | Table 13 characteristics, states and PM.04/SI.06 task boundaries retained | Reconciled in this design; User review pending |
| Formora construct mapping | Each section mapped to Document 1.0 supported constructs; no invented XML vocabulary | Initial mapping completed; schema-level review and trial pending |
| Metadata convention | Exact Core metadata usage verified; no invented keys | Open |
| Signature/authority | Authorized signature system/process and evidence reference defined by consuming Project | Open; external to Formora Document specification |
| Mass-market applicability | Project-approved applicability/alternative evidence policy without inventing ISO state | Open |
| Preservation/validation | Reader/Writer and unknown-content preservation demonstrated for actual authoring workflow | Open |
| Representative trial | Human and AI review/edit/render/round-trip trial; table usability and references checked | Open |
| Project tailoring | Customer, contract, service model, regulatory/security/accessibility obligations and delivery instructions applied | Project-specific |

## 9. Explicit non-goals

- No production `.fdocument` or sample instance is created by this design.
- No claim is made that Formora Application provides a native signature, approval, audit, Suggest/Review or acceptance workflow.
- No migration, conversion, or alteration of existing Work Products is authorized.
- No new ISO Work Product state is introduced.
- No ISO conformity or certification is claimed.

## 10. Review questions for User

1. Does the proposed section structure and the separation of receipt, criteria evaluation, acceptance decision, open issues, authorization evidence and repository filing meet the intended WP.01 usage?
2. For mass-market delivery, how should the consuming Project apply the ISO exception that project completion requiring signature of the Acceptance Record is not applicable to mass-market customers? A Project-specific supplementary non-signature acceptance record may be considered, but must remain distinct from ISO state `signed`; this design does not assume or impose that policy.
3. Should acceptance criteria be repeated in WP.01 for readability, or referenced to signed Delivery Instructions/Agreement with a concise evaluation table? The proposed default is to reference the authoritative source and reproduce only enough criterion text to make the evaluation intelligible.

---

## Source references

- ISO/IEC 29110-5-1-2:2025 (EN), Table 13 — Acceptance record, printed page 39 (attached PDF page 47).
- ISO/IEC 29110-5-1-2:2025 (EN), PM.04 Project closure and Table 4 — PM.04 task list, printed pages 21–22 (attached PDF pages 29–30).
- ISO/IEC 29110-5-1-2:2025 (EN), SI.06 Software product assembly and Table 10 — SI.06 task list, printed pages 34–35 (attached PDF pages 42–43).
- Formora Core 1.0.0 Draft, `core/1.0.0/specification.md`, inspected at revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Formora Document 1.0.0 Draft, `extensions/document/1.0.0/specification.md`, inspected at the same revision.
- AISDF `architecture/work-product-template-design-specification.md`, approved logical design baseline.
- AISDF `decisions/work-product-template-approvals.md`, WP.01 approved direction dated 2026-12-28.
