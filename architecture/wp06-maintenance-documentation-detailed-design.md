# WP.06 Maintenance Documentation — Controlled Detailed Template Design

**Status:** Proposed — pending User approval
**Prepared:** 2026-12-29
**ISO baseline:** ISO/IEC 29110-5-1-2:2025 (EN), Table 18 (printed p.41; PDF p.49), Table 12 (printed pp.37–38; PDF pp.45–46), SI.06 task list (printed p.35; PDF p.43).
**Formora baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Core, Document, Spreadsheet and Collaboration Extension 1.0.0 Draft).

## 1. Purpose and authority

This document proposes the logical detailed design for WP.06 Maintenance Documentation. Its purpose is to give maintenance personnel an understandable, usable description of the software product and the environment used for its development and testing, including references to the product elements created during implementation.

WP.06 is not the project tool-selection register (WP.05), the product operational runbook (WP.08), or end-user instructions (WP.18). It is prepared against a specific Software Product baseline and should enable a maintenance person to understand what is being maintained, where the relevant implementation elements are, and what environment/tooling is needed to inspect, build, test and maintain it.

This is a controlled design proposal. User approval would approve the logical detailed design only; it would not approve a Project-specific maintenance manual, a generated Formora file, a production template, an Application workflow, or ISO conformity/certification.

## 2. ISO source baseline

### 2.1 Table 18 — Maintenance documentation

Table 18 identifies:
- WP ID/name: WP.06, Maintenance documentation.
- Source: Software implementation.
- Description: describes the software product and the environment used for development and testing (e.g. compilers, design tools, construction and tests).
- Possible characteristics:
  - Includes or refers to all software product elements developed during implementation.
  - Identifies the environment used for development and testing (e.g. compilers, design tools, construction and tests tools).
  - Is written in terms that maintenance personnel can understand.
- Applicable states: exactly `validated` and `baselined`.

Table 18 uses “may have the following characteristics”; the design preserves the listed characteristics and makes the intended maintenance use explicit. Project tailoring must identify applicability without silently omitting relevant product elements or environment information.

### 2.2 SI.06 task evidence

Table 10 (SI.06 task list) defines the maintenance-documentation flow:
- **SI.06.02 — Document the maintenance documentation.** Role DES; input Software Product [baselined]; output Maintenance documentation [initiated].
- **SI.06.03 — Verify and obtain approval of the maintenance documentation by the TL.** Roles DES and TL; inputs Maintenance documentation [initiated] and Software Product [baselined]. The TL verifies consistency with the Software Product, validates usability for the intended user to perform the tasks, and requires corrections until approved by TL. Results are documented in Verification Records [published]. Output is Maintenance documentation [verified].
- **SI.06.04 — Add the maintenance documentation to the baseline.** Role TL; inputs Software Product [baselined] and Maintenance documentation [verified]. Outputs include Software Product [verified] and Maintenance documentation [verified] in the product baseline.
- **SI.06.05** identifies final Work Product versions to store in the Project Repository and updates repository/traceability.
- **SI.06.06** assembles Work Products according to Delivery Instructions for internal delivery to PJM; formal customer delivery/acceptance is performed by PJM in PM.04.

The design must retain these task handoffs and not treat document creation, verification, validation, baselining, or customer delivery as interchangeable.

### 2.3 State terminology nuance requiring explicit preservation

There is a source-level terminology difference:
- Table 18 lists WP.06 applicable states as `validated` and `baselined`.
- SI.06.03 task output explicitly labels Maintenance Documentation `[verified]`; SI.06.04 also refers to the documentation as `[verified]` when adding it to the baseline.
- Table 12 defines `verified` as objective-evidence confirmation that specified applicable requirements are fulfilled. It defines `validated` as objective-evidence confirmation that requirements for intended use are fulfilled and the work product is approved by authorized stakeholders.

This design does not silently replace one term with the other, invent an equivalence, or add a new WP.06 state. It preserves Table 18's applicable states and records SI.06.03/SI.06.04 task labels as written. The relationship between the Table 18 state list and SI.06 task labels must be resolved by the governing project/process interpretation before implementation; until then, records should expose the evidence and task outcome separately so that neither source statement is lost.

## 3. Proposed logical structure

### 3.1 Document control and maintenance applicability

- Project and Software Product identity.
- WP.06 record identifier, title, version/revision, owner/maintainer and applicable product baseline/release.
- Intended maintenance audience, scope, product variants/configurations covered and exclusions.
- Applicable delivery/service model and maintenance responsibility boundaries.
- Date, author/contributors, review/verification/validation references, baseline reference and change history.
- Navigation/index of sections and controlled external references.

The document should be versioned against the exact Software Product baseline it describes. A later product baseline must trigger an impact assessment and update decision; do not silently reuse stale maintenance documentation.

### 3.2 Software Product overview and composition

Provide an understandable product-level description and an inventory or authoritative index of the elements developed during implementation. Include or refer to all applicable elements, for example:
- Integrated software and deployable/executable artifacts.
- Software components, modules, packages, libraries and source-code units.
- Build, integration, packaging and deployment scripts/configuration that are part of the product or needed to maintain/reproduce it.
- Product-owned schemas, data definitions, migration assets and interface definitions, where applicable.
- Product documentation and relevant generated artifacts.
- External or third-party dependencies needed to understand/build/test the product, clearly distinguished from elements developed by the project.

For each element or element group, provide enough information to locate and identify the exact version: stable identifier/name, purpose, repository/path or controlled location, revision/tag/digest where applicable, relationships/dependencies, and reference to the authoritative Work Product or repository record. Do not duplicate full source code or binaries in the maintenance document when a controlled repository/package reference is more reliable.

The inventory must be complete for the product baseline in scope. If an element is not applicable, record the scope/rationale where needed rather than implying completeness without checking.

### 3.3 Architecture and implementation understanding

Provide maintenance-oriented explanation or controlled references for:
- Overall product structure and major subsystems/components.
- Responsibilities and relationships among components.
- Internal/external interfaces, APIs/protocols and integration boundaries.
- Relevant data flows, persistence, schemas and important data relationships.
- Material configuration points, feature variants and extension/customization points.
- Security-sensitive boundaries and relevant security design constraints without exposing credentials or secrets.
- Error handling, logging, diagnostics and recovery behavior relevant to maintenance.
- Known design constraints, technical debt or implementation limitations that materially affect safe changes.

Use WP.16 Software Design as the authoritative design reference where applicable; WP.06 should translate or index the information for maintenance use, not create a conflicting second design baseline.

### 3.4 Development and testing environment

Identify the environment used to develop and test the Software Product in terms maintenance personnel can understand. Include or reference, as applicable:
- Operating systems, hardware/platform assumptions, runtimes and toolchain prerequisites.
- Compilers, interpreters, SDKs, build systems, package managers, design tools, test tools and defect-tracking tools.
- Actual tool/product names, versions/releases, editions and relevant compatibility constraints.
- Dependencies, package sources/registries, version constraints and lockfiles/manifests.
- Environment configuration, profiles, feature flags and non-secret configuration needed to reproduce work.
- Build, integration and test environment distinctions where they materially differ.
- Setup/bootstrap references, scripts, commands and expected outcomes sufficient to prepare the environment.
- Test data/fixtures, simulators, stubs or other support elements where relevant.
- Known environment limitations, unavailable dependencies, platform-specific behavior and maintenance cautions.

Do not include passwords, tokens, private keys, license keys, production secrets or personal access credentials. Reference the approved secure access mechanism or controlled location instead. Do not claim a build or test environment is reproducible unless supporting evidence exists.

WP.05 identifies the Project's selected implementation tools/environment. WP.06 describes the product and environment information needed by maintenance personnel. Reuse stable references to WP.05 where it is adequate, but include the product-specific detail and instructions needed for maintenance; do not reduce WP.06 to a pointer to WP.05.

### 3.5 Maintenance workflows and operational handoff references

Provide or reference the maintenance-relevant procedures that allow the intended personnel to:
- Locate and check out the correct source/product baseline.
- Prepare or verify the development/build/test environment.
- Build, integrate and package the product, including required ordering and expected outputs.
- Run the relevant tests and interpret results at a maintenance level.
- Diagnose common failures and locate logs/diagnostic information.
- Make and review a controlled change, assess affected components/interfaces/tests, and update related documentation.
- Rebuild/retest and prepare a corrected product baseline.

These are maintenance-facing development/testing instructions, not a substitute for WP.08 product operation procedures or WP.18 end-user instructions. Detailed test cases/procedures and execution evidence remain in WP.19/WP.20; reference them rather than duplicating their authoritative content.

### 3.6 Dependencies, constraints and known maintenance issues

- External services, libraries, tools and interfaces that are material to maintenance.
- Version/compatibility constraints and upgrade considerations.
- Licensing/usage constraints by reference only; do not assert legal compliance without evidence.
- Known defects, workarounds, technical limitations and unresolved maintenance risks, with references to authoritative correction/change records.
- Product configuration and environment differences that can affect behavior.
- Required expertise, access prerequisites and ownership/contact roles where appropriate (without embedding personal secrets).

### 3.7 Traceability and change control

- Map product elements to WP.14 Software, WP.15 Software Components and WP.16 Software Design references as applicable.
- Reference WP.17 Software Product and exact product baseline/release identity.
- Link requirements, design elements, components and test evidence through WP.13, WP.19, WP.20 and WP.21 where applicable.
- Reference WP.03 Change Requests and WP.04 Correction Register items that materially affect maintenance, without duplicating their records.
- Record the affected product baseline, affected maintenance-document sections, rationale, effective version/date and responsible contributor for changes.
- On a product baseline change, determine whether the maintenance documentation remains valid for intended use; update and revalidate/review as required before it is relied on for that baseline.

## 4. Cross-WP boundaries and traceability

| Related Work Product | WP.06 relationship and boundary |
|---|---|
| WP.05 Implementation Environment | Project's selected implementation tools/environment. WP.06 describes product-specific development/testing environment information for maintenance personnel; reference WP.05 but do not duplicate or omit maintenance-critical detail. |
| WP.08 Product Operation Guideline | Operational procedures for running/operating the delivered product. WP.06 focuses on maintaining the product, its implementation elements and development/testing environment. |
| WP.13 Requirements Specification | Requirements context and stable requirement references; WP.06 does not restate the requirements baseline. |
| WP.14 Software | Integrated Software Item and its authoritative artifacts/revisions; WP.06 indexes and explains the product elements for maintenance. |
| WP.15 Software Components | Component identity and implementation artifacts; WP.06 describes component relationships and maintenance context. |
| WP.16 Software Design | Authoritative architecture/detailed design; WP.06 provides a maintenance-oriented explanation and references it. |
| WP.17 Software Product | Product release/baseline identity and assembled delivery package; WP.06 must identify the exact product baseline it describes. |
| WP.18 Software User Documentation | End-user procedures for using the product through its UI; not a maintenance manual. |
| WP.19 Software Test Specification | Test cases/procedures; WP.06 explains environment preparation and references authoritative test definitions. |
| WP.20 Software Test Report | Actual test execution/results and defects; WP.06 references relevant evidence and maintenance implications. |
| WP.21 Traceability Record | Relationships among requirements/design/components/tests/results; WP.06 uses stable references rather than duplicating the traceability matrix. |
| WP.23 Verification Record | Evidence of the SI.06.03 verification/approval activity; WP.06 references the record rather than treating this document as its own verification evidence. |

## 5. Formora mapping and limitations

### 5.1 Candidate representation

- **Primary candidate: `.fdocument`.** WP.06 is a maintenance-oriented explanatory document with structured sections, prose, lists, tables and controlled references. A Document is the natural candidate for the human-readable maintenance narrative.
- A companion `.fspreadsheet` may be considered only if the product-element/environment inventory becomes large and needs independent structured maintenance. If used, it must have a clear authority relationship to WP.06 and stable IDs/references; avoid conflicting duplicate inventories.
- Native source code, build scripts, lockfiles, binaries, packages and other product artifacts remain in their authoritative repository/package locations. WP.06 should reference exact controlled revisions/paths/digests rather than embed them as document payloads.
- Final file type and any companion inventory remain changeable Design Decisions under `decisions/work-product-file-type-policy.md`; representative validation is required before production authoring.

### 5.2 Formora constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 are Draft at pinned revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Use only defined Document structures for sections, headings, paragraphs, lists, tables and references; use Spreadsheet Tables/Fields/Records only where a companion structured inventory is justified.
- Do not invent a Formora attachment, executable, code repository, package, environment provisioning, secret vault, build/test runner or native verification/approval construct. External artifacts and evidence must be referenced using supported, stable content/reference mechanisms and validated against the actual specification.
- Formora file-format support does not prove that the Formora Application can render, navigate, preserve or collaborate on every construct as intended. No Application behavior is assumed without independent evidence.
- Preserve IDs, references, ordering and unknown content. If preservation-capable read/write behavior is not established, do not generate or rewrite production files.
- Collaboration Extension suggestion states are distinct from WP.06 ISO states and do not prove that a Formora Application supports the SI.06 review/approval workflow.

## 6. Open design decisions and readiness gates

1. Define the maintenance audience and expected tasks for each consuming Project/service, including differences between internal development maintenance and supplier/customer handoff.
2. Determine the product-element inventory granularity and completeness evidence appropriate to the product baseline.
3. Determine how product-specific environment details can reference WP.05 without leaving maintenance personnel unable to reproduce build/test activities.
4. Establish the level of build/test procedure detail required in WP.06 versus references to WP.19/WP.20 and external automation.
5. Resolve or explicitly govern the source terminology difference between Table 18 states (`validated`, `baselined`) and SI.06 task labels (`verified`) without silently changing ISO wording.
6. Define validation evidence demonstrating that the intended maintenance personnel can use the documentation to perform representative maintenance tasks; SI.06.03 specifically requires validation of usability for the intended user.
7. Validate product/document revision linkage and stale-document detection when the Software Product baseline changes.
8. Perform representative Formora Document round-trip/preservation and reference-resolution trials before creating production templates.
9. Do not claim that every product element is covered, an environment is reproducible, documentation is validated, or a baseline is established without the corresponding evidence and authorized decisions.

## 7. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.06 only. It will not approve a Project-specific maintenance document, product element inventory, development/testing environment, production `.fdocument`/`.fspreadsheet`, generated template/prototype, Formora Application behavior, or ISO conformity/certification.

No production template or prototype is created by this proposal.
