# WP.17 Software Product — Detailed Design

**Status:** Approved Logical Detailed Design
**Date:** 2026-12-29
**Basis:** ISO/IEC 29110-5-1-2:2025, Table 29, SI.06 Table 10 and PM.04 Table 4
**Related approved baselines:** WP.01–WP.17 individually approved directions; WP.10 Project Plan; WP.11 Project Repository; WP.13–WP.16 Detailed Designs; Work Product Template Design Specification revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`

## 1. Purpose and design boundary

WP.17 Software Product provides a **uniquely identified and consistent set of software products** assembled for delivery. It is the controlled product-level composition and identity of the specified software Work Products, with exact versions/revisions and the evidence needed to retrieve and deliver that set consistently.

WP.17 is not:
- WP.14 Software, the integrated software item;
- WP.15 Software Components, the related code units;
- WP.16 Software Design, the textual/graphical design information;
- WP.11 Project Repository, the storage and retrieval mechanism;
- WP.01 Acceptance Record, the customer acceptance evidence; or
- the Project Plan/Delivery Instructions, which define project planning and delivery expectations.

WP.17 identifies and assembles the product set; it does not replace the authoritative content of the included Work Products or imply that a product is accepted merely because the package has been assembled.

## 2. ISO source requirements preserved

### 2.1 Table 29 — Software product

- **WP ID:** WP.17
- **Name:** Software product
- **Source:** Software implementation
- **Description:** Provides a uniquely identified and consistent set of software products including:
  1. Requirements specification
  2. Software design
  3. Traceability record
  4. Software components
  5. Software
  6. Test cases and test procedures
  7. Test report
  8. Product operation guideline
  9. Software user documentation
  10. Maintenance documentation
- **Applicable states:** `delivered` and `accepted`.

The ten listed Work Products must remain represented in the WP.17 composition model. Their inclusion does not authorize merging their identities, removing their individual approval/state controls, or replacing their authoritative contents with summaries. Where a listed Work Product is conditional under the applicable task/delivery instructions (notably Software User Documentation under SI.05.10), record the applicability decision and its authority rather than silently omitting the item.

### 2.2 SI.06 — Software product assembly (Table 10)

SI.06 provides the software product to the Project Manager. Its activity description distinguishes internal delivery to PJM from formal delivery and acceptance by the Customer, which is conducted in PM.04.

| Task | ISO activity and WP.17 relationship |
|---|---|
| SI.06.01 | TL assigns tasks to work-team members under the approved Project Plan. |
| SI.06.02 | DES documents Maintenance Documentation from the baselined Software Product; output Maintenance Documentation `[initiated]`. |
| SI.06.03 | DES/TL verify Maintenance Documentation against the Software Product, validate its usability for maintenance personnel, correct until approved by TL; output Maintenance Documentation `[verified]` and Verification Record(s) `[published]`. |
| SI.06.04 | TL adds verified Maintenance Documentation to the baseline; Software Product output is `[verified]`. |
| SI.06.05 | TL identifies all Work Products to be stored in the product baseline using the approved Project Plan and Delivery Instructions, identifies final versions, and updates Project Repository; Software Product output is `[baselined]`. |
| SI.06.06 | TL assembles Work Products according to Delivery Instructions and internally delivers the assembled set to PJM; the Software Product remains `[baselined]`. Formal delivery to Customer is performed in PM.04 by PJM. |

### 2.3 PM.04 — Project closure (Table 4)

- **PM.04.01:** PJM obtains Customer signature of the Acceptance Record, using the approved Project Plan and Delivery Instructions and the Software Product `[baselined]`; output includes Acceptance Record `[approved]` and Software Product `[delivered]`.
- The Work Products listed in Delivery Instructions are assembled as the Software Product in SI.06.
- Delivery Instructions, signed by Customer and PJM, are used to conduct Customer acceptance.
- ISO notes that a completion process requiring a signed Acceptance Record may not apply to mass-market customers; Customer may be internal or external.
- **PM.04.02:** PJM stores the approved Acceptance Record in the Project Repository.

**State-label distinction:** Table 29's WP.17 applicable states are exactly `delivered` and `accepted`. SI.06 task-table labels include `[verified]` and `[baselined]`; PM.04.01 uses `[delivered]`. Do not silently promote these task outputs into additional Table 29 WP.17 states. Preserve the task-level sequence and define evidence for the two Table 29 states. In particular, `baselined` is the assembled product baseline before formal delivery; it is not synonymous with `delivered` or `accepted`.

## 3. Proposed logical structure

### 3.1 Product identity and release control
- WP ID/name and unique Software Product identifier.
- Product name, product version/release identifier and applicable project/customer context.
- Product-set revision, baseline name, baseline date and status history.
- Product scope, intended delivery variant/channel and delivery purpose.
- Responsible TL/PJM references and relevant approval/acceptance authority references.
- References to approved Project Plan version-control strategy and Delivery Instructions.
- Change/release history and links to applicable Change Requests and prior product baselines.

A product identifier must distinguish this exact set from other releases and from a mutable working tree. The naming/version scheme is project-defined and must be consistent with the approved Project Plan.

### 3.2 Product composition manifest

Maintain one composition entry for each of the ten Table 29 Work Product types:

| ISO composition item | Required manifest identity/reference |
|---|---|
| Requirements Specification | WP.13 ID, exact approved/baselined revision, repository reference |
| Software Design | WP.16 ID, exact approved/baselined revision, repository reference |
| Traceability Record | WP.21 ID, exact updated revision included in this product set |
| Software Components | WP.15 component-set ID, exact component revisions/source references |
| Software | WP.14 software-item ID, exact integrated software revision/artifact references |
| Test Cases and Test Procedures | WP.19 ID, exact verified revision and associated test scope |
| Test Report | WP.20 ID, exact published report revision and tested product identity |
| Product Operation Guideline | WP.08 ID, exact verified/baselined revision |
| Software User Documentation | WP.18 ID and exact verified revision, or explicit applicability/disposition record where the conditional SI.05.10 task does not apply |
| Maintenance Documentation | WP.06 ID, exact verified/baselined revision |

For every entry record:
- Stable Work Product ID and name/type.
- Exact version/revision/baseline identifier; do not rely only on a mutable filename or branch.
- Authoritative repository location and retrieval reference.
- Content digest/integrity identifier where supported by the repository/tooling.
- Inclusion status and applicability rationale/authority where conditional.
- Dependencies and relationships to other included items.
- Relevant state/evidence reference, without overwriting the Work Product's own state authority.

The manifest is a product-level index. It does not duplicate the complete content of the listed Work Products or replace their own records.

### 3.3 Consistency and composition checks

Before product baseline assembly, define checks that establish that the set is internally consistent, such as:
- All required composition entries are present, or a permitted conditional applicability decision is explicitly recorded.
- Every reference resolves to the exact retrievable Work Product revision.
- The Software and Software Components identities/revisions are compatible and the integrated Software is traceable to the included component set.
- Software Design and Requirements Specification revisions correspond to the traceability relationships recorded in WP.21.
- Test Cases/Procedures and Test Report identify the software revision and test scope to which results apply.
- Product Operation Guideline, Software User Documentation and Maintenance Documentation correspond to the included software version and intended audience.
- The baseline identifier, version-control strategy and repository contents agree with the Project Plan.
- No included artifact is silently replaced, omitted, or altered during assembly.

These are proposed AISDF consistency controls to make the ISO phrase “consistent set” operational. They must be tailored to project needs and supported by actual evidence; Table 29 does not prescribe a specific automated validation algorithm.

### 3.4 Baseline and repository record
- Exact product-baseline name and identity, consistent with the Project Plan's version-control strategy.
- Final revision of each included Work Product.
- Repository path/location and retrieval instructions.
- Baseline creation/assembly evidence and responsible role.
- Repository update/reference and integrity verification evidence where available.
- Superseded baseline references and retention/retrieval information.
- Links to the relevant WP.11 repository records and WP.12 backup/recovery evidence as appropriate.

SI.06.05 explicitly identifies final versions for storage and updates the Project Repository. WP.17 should make the resulting composition unambiguous and retrievable; it must not claim backup/recovery guarantees not established by WP.12 and the actual repository/backup service.

### 3.5 Internal handover and customer delivery/acceptance
Keep the following checkpoints distinct:
1. Product set assembled and baselined under SI.06.05–SI.06.06.
2. TL hands the assembled Work Products internally to PJM under SI.06.06.
3. PJM conducts formal Customer delivery and acceptance under PM.04 using Delivery Instructions and the applicable Acceptance Record.
4. PJM stores the approved Acceptance Record in Project Repository under PM.04.02.

Record internal handover evidence separately from external/customer delivery evidence. Customer may be internal or external. Where the mass-market note makes signed Acceptance Record inapplicable, record the applicable acceptance mechanism and project decision; do not fabricate a signature or claim acceptance without evidence.

## 4. State and evidence model

| ISO WP.17 state | Proposed evidence to associate |
|---|---|
| `delivered` | Identified, baselined product set was delivered to the designated Customer/recipient in accordance with approved Delivery Instructions; delivery date/channel/recipient and exact product identifier/revision are evidenced. |
| `accepted` | Customer acceptance is evidenced through the applicable PM.04 acceptance process and Acceptance Record or the documented mass-market/customer-specific acceptance mechanism; accepted product identifier/revision and any conditions/exceptions are explicit. |

This evidence mapping is an AISDF proposal, not additional wording from Table 29. SI.06 `[baselined]`, SI.06 `[verified]`, and PM.04 `[delivered]` remain task-level labels in their respective process contexts. The project must define the authority and evidence for WP.17 states without changing the ISO state names.

Acceptance is not inferred from delivery, silence, successful installation, internal PJM handover, repository commit, or an AI-generated statement. Only authorized Customer/project evidence can support the accepted state.

## 5. Representation proposal

Preferred logical composition:
- **One `.fdocument` WP.17 Software Product manifest/cover record** for product identity, release/baseline metadata, the composition manifest, consistency-check results, internal handover, delivery and acceptance references.
- The ten included Work Products remain separate authoritative files/records in the Project Repository, with their own identities, revisions and applicable ISO states.
- Actual source code, executables, installers, packages and other large binary deliverables remain in their authoritative repository/artifact store and are referenced by immutable identity/location; WP.17 does not need to embed duplicate payloads.
- Where delivery requires a physical archive/package, it is a delivery representation of the identified baseline and must be reproducible/reconciled to the manifest; the archive is not a replacement for the logical composition record.

The exact file type remains a changeable Design Decision under the approved AISDF file-type policy. This proposal prefers `.fdocument` for the manifest but does not lock the file type or approve a generated Formora file.

## 6. Cross-Work-Product controls

- **WP.10 Project Plan:** defines version-control strategy, baseline naming and Delivery Instructions; WP.17 must align with its approved revision.
- **WP.11 Project Repository:** stores/retrieves final Work Product versions and product baseline; WP.17 identifies exact locations/revisions.
- **WP.12 Project Repository Backup:** provides backup/recovery evidence; WP.17 does not claim backup success solely from baseline creation.
- **WP.13 Requirements Specification:** included as the authoritative requirements revision.
- **WP.16 Software Design:** included as the approved design revision.
- **WP.21 Traceability Record:** included as the updated relationship record among requirements, design, components, tests and results.
- **WP.15 Software Components:** included as the exact related code-unit set.
- **WP.14 Software:** included as the integrated software item.
- **WP.19 Test Cases and Test Procedures:** included as the applicable verified test definitions.
- **WP.20 Software Test Report:** included as the published test results for the identified software/product revision.
- **WP.08 Product Operation Guideline:** included as the verified operational guide.
- **WP.18 Software User Documentation:** included as required by the product/delivery context; SI.05.10 identifies its development as conditional when listed in Delivery Instructions.
- **WP.06 Maintenance Documentation:** developed/verified during SI.06.02–SI.06.04 and included in the product baseline.
- **WP.01 Acceptance Record:** evidence of formal customer acceptance under PM.04; it is not one of the ten Table 29 composition items but is a related closure Work Product.
- **WP.03 Change Request / WP.04 Correction Register:** product changes and corrective actions remain in their respective control records; WP.17 records links to the resulting approved revisions.

## 7. Formora constraints and implementation readiness

The adopted Formora specification revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft for Core, Document, Spreadsheet, Repository and Collaboration Extension. This proposal treats Formora as a candidate manifest format, not as proof of packaging, repository, approval or delivery workflow capability.

- Do not assume native multi-document transactions, cross-file referential integrity, immutable releases, package generation, digital signatures, access control, audit logs, workflow or delivery/acceptance processing.
- Use stable Work Product IDs and explicit immutable revision/location references; validate completeness and reference resolution externally if unsupported natively.
- Preserve all ten ISO composition categories and their authoritative artifacts; unknown/unsupported content and references must not be discarded.
- A Formora document manifest does not itself package binaries or guarantee the exact files delivered. Verify the actual delivery bundle against the manifest using supported repository/package tooling.
- Repository commit metadata or a collaboration author field is not Customer acceptance evidence.
- Before production template/prototype work, validate multi-file reference preservation, exact revision retrieval, manifest-to-package reconciliation, and retention of superseded product baselines. No production artifact or migration is approved here.

## 8. Open design decisions for later implementation

1. Project-specific product identifier, release/version convention and baseline naming consistent with WP.10.
2. Exact repository/artifact store and immutable revision/digest scheme for each Work Product and binary.
3. Which consistency checks are mandatory for each delivery variant and how results are evidenced.
4. Applicability and disposition of conditional Software User Documentation and any delivery-specific items.
5. Whether delivery uses repository references, a generated archive/package, physical media or a managed service/SaaS handover, while preserving the exact baseline identity.
6. Internal handover evidence from TL to PJM and Customer delivery/acceptance evidence under PM.04.
7. Customer acceptance mechanism for mass-market or other contexts where a signed Acceptance Record is not applicable.
8. Retention, rollback and retrieval policy for prior product baselines, aligned with WP.11/WP.12.

## 9. Explicit exclusions and approval boundary

This proposal does not approve a Project-specific release, product composition, source/binary content, repository or artifact-store configuration, package/build/release automation, delivery channel, Customer acceptance, generated Formora file, production template/prototype, Application capability, migration, or ISO conformity/certification.

**Requested decision:** approve or request revision of this WP.17 logical Detailed Design. Approval would authorize the next controlled design/validation step for WP.17 only, subject to the approved TDS, Project Plan and Formora readiness gates.
