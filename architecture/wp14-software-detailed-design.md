# WP.14 Software — Detailed Design

**Status:** Approved Logical Detailed Design (User approval: 2026-12-29)
**Work Product:** WP.14 Software
**Process:** Software Implementation (SI), primarily SI.05 Software Integration and Tests; also SI.04 Software Construction and SI.06 Software Product Assembly
**Basis:** ISO/IEC 29110-5-1-2:2025, Table 26, SI.04 Table 8, SI.05 Table 9, SI.06 Table 10, SI.O4–SI.O7 and Clause 4.2 conventions

## 1. Purpose and design boundary

WP.14 represents the software item for a customer (who may be internal or external) produced by integrating software components. Its scope includes the relevant software source and executable code as applicable to the project. It is the integrated software item, not an inventory of isolated code units and not the complete delivery package.

This is a logical content and control design. It does not describe a particular project's software, prescribe a programming language/build system/release platform, or assert that source and executable artifacts are equivalent, reproducibly built, signed, deployed, or independently verified. Those claims require project-specific evidence.

## 2. ISO source coverage

### 2.1 Table 26 — Software

Preserve the ISO description: **Software item (e.g. software source and executable code) for a customer, constituted by a collection of integrated software components.**

The applicable WP.14 states are exactly:
- `tested`
- `corrected`
- `baselined`

Table 26 does not prescribe a complete state-transition model. AISDF must not replace these states with synonyms or infer that a state is achieved merely because a build, test, or repository action occurred. Project governance defines the evidence and authority for assigning each state while retaining the ISO state labels.

### 2.2 SI process relationship

SI.O4 establishes production of software components defined by the design, unit testing and traceability to requirements/design. SI.O5 establishes integrated software verified using test cases/procedures, test reporting, defect correction, and traceability to design. SI.O6 establishes the integrated, baselined software product in the project repository. SI.O7 requires verification/validation of required work products against defined criteria.

| ISO task | Role(s) / input-output relationship | WP.14 design implication |
|---|---|---|
| SI.04.03 | PR develops Software Components `[initiated]` from approved Software Design. | WP.14 consumes the resulting component set; it does not replace WP.15. |
| SI.04.05–SI.04.07 | PR executes unit tests and corrects defects; traceability is updated; TL adds verified components and traceability to the product baseline/repository. | Component-level unit-test evidence remains with WP.15 and test/traceability records. Do not label this alone as WP.14 integration testing. |
| SI.05.02 | PR reviews test cases/procedures and establishes/updates the testing environment. | WP.14 integration evidence references the applicable WP.05 environment and verified test procedures. |
| SI.05.03 | PR integrates Software Components `[verified]` into Software `[implemented]`; DES participates. | Record the integrated software item and its exact component composition. `implemented` is a task-table label, not an additional WP.14 applicable state. |
| SI.05.04 | PR/CUS perform software integration tests; Software `[implemented]` becomes Software `[verified]`; results enter Test Report `[initiated]`. | Preserve integration test scope, tested software identity, test evidence and outcomes. WP.14 Table 26 state `tested` remains distinct from task-table `[verified]`. |
| SI.05.05 | PR corrects defects detected and performs tests until defects are corrected; Test Report is published. | Maintain defect-to-correction-to-retest links. Preserve the WP.14 state label `corrected`; do not infer it solely from a changed file. |
| SI.05.06 | PR updates traceability with integration test cases/results. | Link the integrated software item to relevant requirements, design, tests and results in WP.21. |
| SI.05.11 | TL adds verified Software, test cases/procedures, traceability, test report and applicable documentation to the software product baseline/repository. | WP.14 baseline identity and exact version must be included in the relevant WP.17 product baseline composition. |
| SI.06.05–SI.06.06 | TL identifies final versions for the product baseline; TL assembles work products and internally delivers them to PJM. | WP.14 is one identified software item within WP.17; formal customer delivery/acceptance remains PM.04. |

### 2.3 Related ISO work products and boundaries

- **WP.15 Software Components:** a set of related code units. It is the component-level output of construction; WP.14 is the integrated software item constituted by a collection of integrated components.
- **WP.16 Software Design:** textual/graphical information on software structure, architecture, components and interfaces. WP.14 is the implemented software, not its design description.
- **WP.17 Software Product:** the broader product/delivery baseline assembled under SI.06. It may include WP.14, WP.15 and required documentation, test and traceability work products. WP.14 must not be treated as the entire WP.17 package.
- **WP.05 Implementation Environment:** records selected implementation tools/environment. WP.14 references relevant environment/build information; it does not duplicate the environment register or imply that the environment is reproducible.
- **WP.19 Software Test Specification / WP.20 Software Test Report:** preserve test design/procedures separately from execution results. WP.14 references both rather than embedding or replacing them.
- **WP.21 Traceability Record:** maintains relationships from requirements and design to components, integrated software and tests/results.
- **WP.22 Validation Record / WP.23 Verification Record:** retain their distinct validation and verification evidence. A test result does not automatically establish either record's approval.
- **WP.06 Maintenance Documentation, WP.08 Product Operation Guideline and WP.18 Software User Documentation:** separate documentation work products, included in WP.17 only when applicable under the Project's Delivery Instructions.
- **WP.11 Project Repository / WP.12 Project Repository Backup:** repository storage/version control and recovery assurance remain distinct responsibilities; a repository commit alone is not backup/recovery evidence.

## 3. Proposed logical content structure

### 3.1 Software item identity and control

- Work Product ID/name (`WP.14 Software`), Project/customer/product identity and software item identifier.
- Product/system context, intended delivery scope and applicable platform/variant.
- Item version/revision, lifecycle state (using only applicable ISO states), date, responsible role and change history.
- Related approved Agreement, Project Plan, WP.13 Requirements Specification, WP.16 Software Design and WP.17 product-baseline references.

### 3.2 Integrated software composition

For each software item/release candidate, record:
- software item name and stable identifier;
- included WP.15 component identifiers and exact versions/revisions;
- integration/composition manifest or equivalent authoritative description;
- internal/external interface or configuration references needed to identify the integrated item;
- optional shared libraries, runtime packages, data/schema assets or third-party dependencies where they form part of or are required to identify the software item;
- exclusions and separately delivered items, with rationale and references.

The manifest is an identification/control aid, not a claim that every dependency is bundled or that all dependency relationships are automatically discovered.

### 3.3 Source and executable artifacts

Identify the applicable artifact forms separately, where they exist:
- source-code location and immutable revision/commit reference;
- executable/package/binary artifact location and exact filename/version;
- build or packaging identifier and relevant build configuration reference;
- artifact size and cryptographic digest (e.g. SHA-256) where captured by the Project's controlled process;
- relationship between source revision, component versions, build record and produced executable/package;
- platform/architecture/target runtime and variant applicability.

A source commit, tag, branch name, package label or checksum alone does not prove that a binary was built from that source. Record a source-to-build-to-artifact relationship only when supported by actual build evidence. Do not store secrets, credentials, private signing keys or license keys in WP.14.

### 3.4 Integration and test evidence references

- Integration candidate identity and component set under test.
- Applicable WP.19 test cases/procedures and integration test environment reference (WP.05).
- WP.20 Test Report reference, including the tested software version, outcomes, unresolved failures/deviations and retest links.
- Defect/correction references, affected artifact versions and retest evidence.
- WP.21 traceability links to requirements, design elements, components, test cases and results.
- Applicable WP.22/WP.23 evidence references where required by the Project's process; do not collapse validation and verification into a generic test status.

### 3.5 Baseline and repository record

- Exact WP.14 version/revision included in the product baseline.
- Baseline identifier and approval/evidence reference, baseline date and responsible role.
- Authoritative repository/artifact locations and immutable references where available.
- Relationship to the containing WP.17 Software Product baseline and its Delivery Instructions.
- Superseded baseline, change request and recovery references as applicable.

A branch is mutable and must not be the sole identity of a baselined software item. A commit hash identifies a repository snapshot but does not by itself identify an external binary artifact or prove its provenance.

## 4. State and evidence control

| ISO WP.14 state | Design interpretation and minimum evidence expectation |
|---|---|
| `tested` | The identified integrated software item has undergone the applicable planned integration testing. Reference the exact tested item, approved/verified test cases and procedures, environment, execution results and Test Report. Do not infer from component unit tests alone. |
| `corrected` | Defects identified for the software item have been corrected in an identified revision and the required retesting/evidence has been recorded. Preserve defect, correction, changed-item and retest links. The ISO state name is retained exactly. |
| `baselined` | The approved, exact software item version has been included in the controlled product baseline and stored in the Project Repository in accordance with the Project's version-control strategy. Record baseline identity and membership evidence. |

These are the ISO applicable states, not an assertion that every software item must follow one universal linear transition. The SI task tables also use labels such as `[implemented]` and `[verified]`; retain them as task/workflow labels where they occur and do not silently equate them with Table 26 states. In particular, SI.05.04 outputs Software `[verified]`, while Table 26 lists WP.14 `tested`, `corrected` and `baselined`.

## 5. Formora and representation strategy

- WP.14 is fundamentally software source/executable content plus controlled references and evidence. Formora `.fdocument`/`.fspreadsheet` should represent the descriptive register, composition manifest, artifact references and state/baseline metadata only where useful.
- Do not embed source trees, executables, packages, credentials or large binary payloads in a Formora document as a default. Keep code and binary artifacts in their authoritative source/artifact repositories and reference immutable identifiers/locations.
- Candidate representation: a concise `.fdocument` for software item identity, context, state/baseline explanation and controlled references; an optional `.fspreadsheet` for multi-component/artifact/dependency inventories. A controlled combination is not mandatory for every Project.
- This representation is a candidate, not a fixed file-type decision. The approved Work Product File-Type Design Decision policy applies: assess content/semantics, workflow, migration, traceability, version history, integrations and compatibility before proposing any change to an approved selection.
- Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft. No Formora Application capability is assumed for source-code management, binary storage, build execution, CI/CD, artifact signing, dependency scanning, immutable storage, authorization, approval, audit, or external repository integration.

## 6. Cross-WP consistency and controls

1. WP.14 component membership must agree with the relevant WP.15 versions and WP.16 design decomposition/interfaces.
2. The tested software identity in WP.20 must match the WP.14 item/version actually tested; test outcomes must remain linked through WP.21.
3. Defect corrections must identify changed WP.14/WP.15 versions and relevant retests; approved changes to baselined requirements/design/product follow WP.03 and Project change governance.
4. WP.14's baselined version must be an explicit member of WP.17, not a substitute for the complete product baseline or Delivery Instructions.
5. Repository references must distinguish source revision, generated executable/package artifact, and containing product baseline. WP.11 history does not by itself prove WP.12 recovery capability.
6. Documentation is separately identified and included in WP.17 only according to applicable Project Delivery Instructions; WP.14 does not absorb WP.06, WP.08 or WP.18.
7. Preserve the exact ISO states `tested`, `corrected` and `baselined`; supporting readiness/evidence indicators are not additional ISO states.

## 7. Readiness gates before producing a Project artifact or template

- Confirm the Project's software item boundaries, customer delivery scope, target platforms/variants and applicable Agreement/Delivery Instructions.
- Confirm authoritative source and artifact repositories, stable identifiers, versioning conventions and access/retention controls in the actual Project environment.
- Define the evidence needed to link component versions, source revision, build/package output and test candidate; validate the process with representative artifacts.
- Confirm how WP.15, WP.16, WP.19, WP.20, WP.21 and WP.17 references are maintained without duplicate or contradictory records.
- Validate any proposed Formora `.fdocument`/`.fspreadsheet` mapping against the adopted Draft Formora specification and representative round-trip/preservation tests. Do not infer Application support from schema support.
- Define Project-specific authority and evidence for assigning WP.14 states and baselining; do not infer approvals from metadata or commits alone.

## 8. Approval scope and exclusions

User approval on 2026-12-29 establishes this logical detailed design only. It does not approve a Project-specific software item, source-code or binary content, build/release process, artifact repository configuration, dependency inventory, signing/provenance/security controls, generated Formora artifact, production template/prototype, Formora Application capability, migration, or ISO conformity/certification. Actual evidence and Project tailoring remain required.

## 9. ISO source references

- ISO/IEC 29110-5-1-2:2025, Clause 7.2, SI.O4–SI.O7 (printed pp. 23–24; PDF pp. 31–32).
- Clause 7.4.2.5, Table 8 — SI.04 Software construction (printed p. 31; PDF p. 39).
- Clause 7.4.2.6, Table 9 — SI.05 Software integration and tests (printed pp. 32–34; PDF pp. 40–42).
- Clause 7.4.2.7, Table 10 — SI.06 Software product assembly (printed pp. 34–35; PDF pp. 42–43).
- Clause 9, Table 26 — Software and Table 27 — Software components (printed p. 46; PDF p. 54).
