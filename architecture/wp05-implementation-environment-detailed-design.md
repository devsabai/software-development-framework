# WP.05 Implementation Environment — Controlled Detailed Template Design

**Status:** Proposed — pending User approval
**Prepared:** 2026-12-28
**ISO baseline:** ISO/IEC 29110-5-1-2:2025 (EN), Table 17 (printed p.40; PDF p.48), SI.01 task list (printed p.25; PDF p.33), and Table 37 (printed p.52; PDF p.60).
**Formora baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Core, Document, Spreadsheet and Collaboration Extension 1.0.0 Draft).

## 1. Purpose and authority

This document proposes the logical detailed design for WP.05 Implementation Environment. It records the tools selected for a Project to support software implementation. It is not a software installation guide, a Project Repository definition, a backup record, or a description of the deployed Software Product's operational environment.

This is a controlled design proposal. The User retains approval authority. Approval of this design would not approve a particular Project's tool choices, licenses, procurement, installation, security configuration, generated Formora file, or ISO conformity.

## 2. ISO source baseline

### 2.1 Table 17 — Implementation environment

Table 17 identifies WP.05 as **Implementation environment**, source **Software implementation**. Its description is: “Describes the tools selected (e.g. compilers, design tools, construction and tests) for the project.” The applicable state is exactly `established`.

Table 17 does not prescribe a mandatory field list, tool categories beyond examples, tool versions, license evidence, environment topology, installation procedure, or approval/signature workflow. Any additional fields below are AISDF supporting design content to make the selected environment identifiable and reproducible; they are not represented as extra ISO requirements.

### 2.2 SI.01 task evidence

The SI.01 activity establishes the implementation environment. Table 5 identifies:
- SI.01.01: PJM, TL and WT review the current approved Project Plan to establish common understanding and commitment.
- SI.01.02: TL and WT set up the implementation environment. Input: Project Plan `[approved]`. Output: Implementation Environment `[established]`.

The WP.05 record should therefore describe the selected tools and environment established for the Project, with a traceable relationship to the approved Project Plan. It should not claim that tools were installed/configured or available unless the Project has evidence of that setup.

### 2.3 Tool categories and related Work Products

Table 37 lists Software Implementation tools by activity, including documentation tools, requirements specification tools, software design tools, construction tools, test tools and defect tracking tools. WP.05 is the selected-tools description for the Project. Detailed maintenance-oriented description of the development/testing environment belongs to WP.06 Maintenance Documentation, while test-environment setup and execution evidence belongs to the applicable test Work Products/process tasks. Avoid duplicating those records; reference them where useful.

## 3. Proposed logical structure

### 3.1 Project and environment identity

- Project identifier/name and applicable Project Plan baseline/version.
- WP.05 record identifier, version and record owner.
- Environment name/identifier (for example, development, build/integration or test), where the Project uses more than one.
- Scope and intended implementation activities supported.
- Establishment date and evidence/reference for the established environment.

### 3.2 Selected tools register

For each selected tool or toolchain component, record as applicable:
- Tool category and supported activity (documentation, requirements, design, construction/build, integration, testing, defect tracking, or other justified Project tool).
- Tool/product name and purpose/use in this Project.
- Supplier, publisher or source; distribution/source channel where relevant.
- Selected version/release/build and relevant edition.
- Target platform/operating system/runtime and compatibility constraints.
- License or usage model and a reference to applicable entitlement/approval evidence where needed; do not store secrets or license keys in WP.05.
- Selected configuration/profile, relevant plugins/extensions and material dependencies.
- Integration/interface with other selected tools, repositories or services.
- Responsible owner/administrator and access/availability approach.
- Selection rationale, alternatives considered and known constraints where material.

The register should identify the actual selected tool, not merely list candidate products or generic categories. If a category is not used, the Project may mark it not applicable with rationale rather than inventing a selection.

### 3.3 Environment setup and establishment evidence

- Environment instance/type and hosting/location model (local, managed, cloud or hybrid), at a level appropriate to the Project.
- Required platform/runtime prerequisites and material configuration baseline.
- Setup/configuration reference or automation/script repository reference, if used.
- Evidence that the environment was set up and made available for the intended activities (for example, setup checklist, build/test execution reference, or environment verification record where applicable).
- Known limitations, deviations, unavailable tools or temporary arrangements.

WP.05 describes the tools selected and the established environment. It need not embed full installation instructions, credentials, infrastructure diagrams or operational runbooks. Reference controlled supporting records instead.

### 3.4 Change and maintenance of the environment description

- Change history identifying changed tool/version/configuration, reason, effective date and responsible person.
- Impacted activities, deliverables and related Work Products.
- Compatibility, migration and reproducibility considerations for material changes.
- Reference to applicable change-control records where a change affects an approved Project Plan commitment or other baselined Work Product.

### 3.5 State

Record the WP.05 state exactly as `established` when the implementation environment has been set up for the Project. Do not create additional ISO WP.05 states. AISDF may include clearly labelled internal readiness/checklist indicators as supporting information, but these do not replace or extend the ISO state.

## 4. Cross-WP boundaries and traceability

| Related item | Boundary / relationship |
|---|---|
| WP.10 Project Plan | Approved plan is SI.01.02 input; trace tool/environment choices to relevant project activities and resources. |
| WP.06 Maintenance Documentation | Describes the software product and environment used for development/testing for maintenance personnel; WP.05 is the Project's selected implementation tools/environment record. Cross-reference rather than duplicate. |
| WP.11 Project Repository | Stores controlled Project Work Products and references; not the implementation environment itself. |
| WP.12 Project Repository Backup | Backup of repository content; not a tool inventory or environment setup record. |
| WP.19 Software Test Specification | Specifies testing approach/tools as relevant; WP.05 identifies selected Project tools. |
| WP.20 Software Test Report | Records test execution/results, not the WP.05 selected-tools baseline. |
| WP.08 Product Operation Guideline | Describes operation of the delivered product; distinguish operational environment from implementation environment. |

## 5. Formora mapping and limitations

### 5.1 Candidate representations

- **`.fspreadsheet` candidate:** a structured tool register, with one Record per selected tool and Fields for category, name, version, activity, platform, license model, owner, configuration and references. A separate environment or dependency table may be used where the adopted Spreadsheet constructs support stable IDs and references. Avoid encoding relationships only through row/column positions.
- **`.fdocument` candidate:** a narrative environment description with sections for scope, environment overview, selected tool groups, setup/establishment evidence, constraints and change history. Tables and references may be used for a compact inventory.
- A combined approach may be considered if one authoritative record is clearly identified and cross-file references are stable. Avoid maintaining conflicting duplicate inventories.
- Final file-type choice remains a Design Decision under `decisions/work-product-file-type-policy.md`; this proposal does not mandate a permanent type. A representative trial must establish maintainability, traceability and preservation before production authoring.

### 5.2 Constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 are Draft at pinned revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Document supports structured sections, headings, paragraphs, lists, tables, references and other defined content constructs. Spreadsheet supports Tables, Fields and Records with stable identifiers/references as defined by its specification. Use only exact supported structures.
- Do not assume Formora provides environment provisioning, tool discovery, package management, secret storage, license compliance, CI/CD execution, or native approval/audit workflows; these are outside the demonstrated file-format contract.
- Do not put passwords, tokens, private keys, license keys or other secrets into WP.05. Reference an approved secret-management or access-control location where applicable.
- Preserve IDs, references, order and unknown content. If preservation-capable read/write behavior is not established, do not generate or rewrite production files.
- Collaboration Extension suggestion states are separate from WP.05 ISO state `established` and do not prove deployed Application workflow support.

## 6. Open design decisions and readiness gates

1. Determine the appropriate granularity for a selected tool versus a toolchain/platform component, avoiding an unmaintainable inventory of every transient dependency.
2. Confirm which environment classes the consuming Project needs to identify (e.g. development, build, integration, test) without confusing them with the delivered product's operational environment.
3. Establish a minimum evidence approach for `established` that is proportionate to Project scale and does not assert verification unsupported by evidence.
4. Define how version/configuration changes are reviewed and traced to affected activities and Work Products.
5. Validate whether `.fspreadsheet`, `.fdocument`, or a controlled combination best preserves tool-to-activity and environment-to-tool relationships.
6. Perform representative Formora validation and round-trip/preservation trials before production template creation.
7. Do not claim ISO conformity, license compliance, security approval or successful environment setup without the corresponding evidence.

## 7. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.05 only. It will not approve any Project-specific tool selection, procurement/license entitlement, installation/configuration, production `.fdocument`/`.fspreadsheet`, generated template/prototype, Formora Application behavior, or ISO conformity/certification.

No production template or prototype is created by this proposal.
