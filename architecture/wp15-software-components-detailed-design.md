# WP.15 Software Components — Detailed Design

**Status:** Approved Logical Detailed Design (User approval: 2026-12-29)
**Date:** 2026-12-29
**Basis:** ISO/IEC 29110-5-1-2:2025, Table 27 and SI.04 (Table 8)
**Related approved baseline:** WP.14 Software Detailed Design; Work Product Template Design Specification revision d89dca29775a7a3ecac1e157537169b91ed7d53e

## 1. Purpose and design boundary

WP.15 represents **a set of related code units**. It captures the identifiable software components developed from the detailed part of the approved Software Design, together with enough identity, relationship, traceability, unit-test and baseline information to control those components through construction and hand-off to integration.

WP.15 is not:
- WP.16 Software Design, which defines architecture, component structure, interfaces and detailed construction design;
- WP.14 Software, the customer software item constituted by integrated software components (e.g. source and executable code);
- WP.17 Software Product, the uniquely identified and consistent delivery set of Work Products.

The actual source code and other executable/build artifacts remain in their authoritative source/build repositories. WP.15 records and links to those controlled artifacts; it must not create a competing copy or imply that a descriptive inventory alone is the code deliverable.

## 2. ISO source requirements preserved

### 2.1 Table 27 — Software components

- **WP ID:** WP.15
- **Name:** Software components
- **Source:** Software implementation
- **Description:** A set of related code units.
- **Applicable states:** unit tested, corrected, baselined.

These are the exact WP.15 states. They must remain distinct and must not be replaced by generic lifecycle states or inferred from repository metadata.

### 2.2 SI.04 — Software construction (Table 8)

The design must support the task flow and its explicit work-product relationships:

| Task | ISO activity relevant to WP.15 |
|---|---|
| SI.04.01 | TL assigns work-team tasks under the approved Project Plan. |
| SI.04.02 | PR and DES review the approved Software Design for completeness and lack of ambiguity; traceability is updated. |
| SI.04.03 | PR develops Software Components from the detailed part of the approved Software Design; output Software Components [initiated]. |
| SI.04.04 | PR develops unit test cases to verify components implement the detailed Software Design; output Test Cases and Test Procedures [initiated], including unit test cases; Traceability Record [updated]. |
| SI.04.05 | PR executes unit test cases and corrects detected defects; input includes initiated Software Components and unit test cases; output Software Components [verified] and Traceability Record [updated]. |
| SI.04.06 | PR updates traceability with Software Components, test cases and test results (e.g. pass/fail). |
| SI.04.07 | TL adds verified Software Components and the updated Traceability Record to the Software Product as part of the baseline; Software Components become [baselined] and are stored in the Project Repository. The product-baseline name is defined in the Project Plan's version-control strategy. |

**State-label distinction:** SI.04.05 uses the task output label [verified], while Table 27 lists WP.15 applicable states as unit tested, corrected, and baselined. The design preserves both source labels in their own contexts; it does not silently equate verified with unit tested or corrected. Project-level state-transition/evidence rules must make the relationship explicit.

## 3. Proposed logical structure

### 3.1 Component set identity and control
- WP ID, title, project/product context, unique component-set identifier and version.
- State, state history, applicable dates and responsible role/person references.
- Parent Software Design reference and the approved design revision used for construction.
- Scope statement describing the component set and its inclusion/exclusion boundary.
- Construction iteration/release or work-package context where applicable.

### 3.2 Component register
One record per identifiable code unit or controlled component grouping:
- Stable component ID and name.
- Brief responsibility/purpose.
- Component kind/type and implementation technology/language where useful.
- Source repository identity, immutable revision/commit and repository-relative path(s); artifact digest or other integrity identifier where available.
- Component version/revision and relationship to the containing component set.
- Dependencies, consumers, and related components.
- References to the corresponding Software Design elements and defined interfaces.
- Build/package outputs only as references to authoritative artifacts, where applicable.

A component grouping may contain multiple code units, but the inventory must retain enough granularity to identify the actual units and trace them to design and tests. Do not invent a mandatory decomposition granularity beyond the Project's design and construction needs.

### 3.3 Interfaces and dependencies
- References to interface definitions/contracts in WP.16.
- Provided/required interfaces and dependency relationships, where relevant to understanding the set.
- External services/libraries/platform dependencies only to the extent needed to identify and reproduce component construction and integration.
- Compatibility/version constraints and known construction constraints, if applicable.

This section records implementation identity and links; it does not redefine or supersede the approved architecture or detailed design.

### 3.4 Unit-test and correction evidence
- References to unit test cases and procedures under the applicable test Work Product(s), including stable test identifiers.
- Execution evidence: test run identifier/date/environment, result (e.g. pass/fail), and result location.
- Defect/correction references and affected component IDs.
- Re-test/regression evidence where correction requires it.
- Outstanding limitations or known defects, with status and authorized disposition references.

The component record links to test definitions/results; it does not replace the test case/procedure or test report Work Products. SI.04.05's correction of defects and SI.04.06's traceability update must remain visible.

### 3.5 Traceability and baseline
- Bidirectional references between component IDs and Software Design elements.
- Links to requirements through WP.21 Traceability Record, without duplicating WP.21 as the authoritative traceability matrix.
- Links to unit test cases/results and corrections.
- Baseline identity/name, immutable repository revision(s), included component IDs, and baseline date/authority evidence.
- Project Repository location and retrieval references.
- Change history linking post-baseline changes to the applicable Change Request and new version/baseline.

baselined must refer to the exact approved product-baseline context and stored component set, not merely a Git branch name or a mutable working directory.

## 4. State and evidence model

| ISO WP.15 state | Proposed evidence to associate |
|---|---|
| unit tested | Identified component set and unit-test execution evidence linked to the relevant test cases; results and failed cases are visible. |
| corrected | Identified defects addressed, changed component revisions recorded, and required re-test evidence linked. |
| baselined | Exact component set/revisions included in the named Software Product baseline, with repository and traceability references. |

This evidence mapping is a proposed AISDF control design, not additional wording from Table 27. The project must define who is authorized to determine each state and what evidence is sufficient. Do not infer that one passing test run proves all components are defect-free.

## 5. Representation proposal

Preferred logical composition:
- **.fspreadsheet** for the component register, dependency/interface references, unit-test/correction links and baseline membership where structured records are useful.
- **.fdocument** for scope, construction context, state/evidence explanation, constraints and baseline declaration where narrative is needed.

A single .fdocument may be sufficient for a small/simple component set; a paired document and sheet may be more practical for larger sets. The exact file-type choice remains a changeable Design Decision and is not fixed by this proposal.

Source code, binaries, packages and build outputs are not embedded as duplicated payloads in these Formora Work Products. They remain in authoritative repositories/artifact stores and are referenced by immutable identity. The component register itself is not a substitute for the code units.

## 6. Cross-Work-Product controls

- **WP.13 Requirements Specification:** requirements source; do not copy requirements as a second authority.
- **WP.16 Software Design:** authoritative architecture, detailed component design and interface definitions; WP.15 records implementation mapping.
- **WP.19 Software Test Specification / Test Cases and Test Procedures:** authoritative test definitions; WP.15 links unit-test coverage and execution references without absorbing test specifications.
- **WP.20 Software Test Report:** authoritative consolidated test results as applicable; SI.04.05 unit-test evidence and task outputs must remain traceable to the relevant testing records.
- **WP.21 Traceability Record:** authoritative relationship between requirements, design elements, components, test cases/procedures and results; WP.15 links to it.
- **WP.14 Software:** integrated customer software item; consumes verified components during SI.05 integration.
- **WP.17 Software Product:** delivery/baseline container including Software Components and other listed Work Products.
- **WP.11 Project Repository:** controlled storage/retrieval; WP.15 records repository locations and immutable revision identifiers.
- **WP.03 Change Request / WP.04 Correction Register:** changes and corrective actions remain in their respective records; WP.15 records references, not duplicate approval or corrective-action workflows.

## 7. Formora constraints and implementation readiness

The currently adopted Formora specification revision is 0faf93b2399b5705e21fbabd488e5371fdce557f; Core, Document, Spreadsheet, Repository and Collaboration Extension are Draft. This proposal uses only the approved AISDF adoption baseline as a working contract.

- .fdocument and .fspreadsheet are candidate canonical formats; do not assume spreadsheet formulas, relational integrity, database-like constraints, workflow, signatures, access control or audit semantics unless separately demonstrated.
- Use stable IDs and explicit references in the records; validate referential integrity outside unsupported native behavior where necessary.
- Preserve unknown content, IDs, references and order. Refuse lossy rewrites if preservation cannot be guaranteed.
- Repository author/commit metadata is not, by itself, evidence of a human approval or authorized WP state transition.
- No Formora Application workflow, native code repository, source-code editor, CI/CD, build, package management, test runner or artifact registry capability is assumed.
- Before creating a production template/prototype, validate representative .fdocument/.fspreadsheet round-trips, reference preservation, larger component sets, and source-repository linking. No migration or production artifact is approved here.

## 8. Open design decisions for later implementation

1. Whether a Project uses one combined WP.15 document or a document plus component-register sheet.
2. The component granularity and stable-ID convention appropriate to the Project's architecture and codebase.
3. Which source repository/artifact store is authoritative and how immutable revisions/digests are captured.
4. Which unit-test evidence is recorded directly versus referenced from test tooling and WP.20.
5. State authority, review/verification independence where applicable, and acceptance criteria for unit tested, corrected and baselined.
6. How component sets are versioned when only part of the set changes, and how prior baselines remain retrievable.

## 9. Explicit exclusions and approval boundary

This proposal does not approve a Project-specific component inventory, source code changes, build/release configuration, repository or CI/CD setup, security controls, generated Formora files, production templates/prototypes, Application capabilities, data migration, or ISO conformity/certification.

**Approval record:** User approved this logical WP.15 Detailed Design on 2026-12-29. Approval scope and exclusions are recorded in `decisions/work-product-template-approvals.md`. The next controlled step is WP.16 Software Design Detailed Design; production artifacts and implementation remain subject to the TDS and Formora readiness gates.
