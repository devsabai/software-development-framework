# Software Implementation and Product Delivery Work Product Definitions

**Status:** Proposed — Phase 3 design baseline for User review; not an active Project execution policy.
**ISO baseline:** ISO/IEC 29110-5-1-2:2025, Clause 9 Tables 17, 18, 20, 26, 27, 29 and 30; SI.01–SI.06 task tables.
**Related:** [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Priority Work Product Definitions](priority-work-product-definitions.md), [Project Management and Project Control Work Product Definitions](project-management-work-product-definitions.md), [Software Lifecycle and Delivery Architecture](software-lifecycle-and-delivery.md), [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 1. Purpose and interpretation

This document defines seven Basic Profile Work Products concerned with implementation setup, engineering components, the integrated software item, product assembly and supporting documentation:
- WP.05 Implementation environment
- WP.06 Maintenance documentation
- WP.08 Product operation guideline
- WP.14 Software
- WP.15 Software components
- WP.17 Software product
- WP.18 Software user documentation

The definitions complement the already detailed PM/control and priority Work Products. ISO summaries below are concise paraphrases; the standard remains authoritative. AISDF role mapping coordinates collaboration and does not replace ISO task-level roles or approval assignments.

Clause 4.2 Note 1 makes tasks conditional when their associated Work Product is required by the customer and listed in Delivery Instructions. In particular, SI.05.07–SI.05.08 for WP.08 and SI.02.06–SI.02.07 / SI.05.09–SI.05.10 for WP.18 are conditional. Preserve this condition; do not infer that every Project must produce these documents. WP.06 maintenance documentation is addressed by SI.06.02–SI.06.04 and is not marked conditional in those tasks.

## 2. Shared role and authority rules

| AISDF role | Collaboration responsibility | Authority boundary |
|---|---|---|
| User / Customer / authorized Product Owner | Supplies user/operational context, confirms intended use and requirements, reviews customer-facing content and delivery scope. | Customer decisions and acceptance remain with the authorized human representative. |
| PM | Coordinates approved plan, delivery instructions, dependencies, repository and delivery package; records status and formal customer delivery/acceptance. | Does not replace TL/AN/DES verification responsibilities or customer approval. |
| TL | Coordinates work-team implementation, establishes environment, controls product baseline/repository assembly and technical handoffs. | Technical baseline/assembly authority follows SI tasks; does not imply customer acceptance. |
| BA / Analyst (AN) | Elicits and checks user requirements; develops and verifies user documentation where conditional. | Does not approve customer acceptance on behalf of the customer. |
| SA / Designer (DES) | Designs components/interfaces; develops and verifies operation guidance and maintenance documentation. | Design/document review is limited to the assigned task; customer approval remains explicit where specified. |
| DEV / Programmer (PR) | Builds components/software, executes unit and integration tests, records defects and traceability. | Cannot self-approve product acceptance; verification independence must be respected. |
| QA / designated verifier | Provides objective evidence, checks defined criteria and traceability, supports verification/validation. | Must have sufficient organizational freedom and authority for objective evaluation; AI is not an independent verifier. |
| AI role | Drafts and reconciles content, identifies gaps, prepares evidence indexes and traceability suggestions. | Must not invent execution evidence, claim tests ran, fabricate signatures, self-approve or baseline without authorized human/task action. |

Use the ISO task-table roles for each task. In particular, SI.01.02 assigns TL/WT to establish the Implementation Environment; SI.04 construction and SI.05 integration/test assign Programmer with Designer participation where specified; SI.06 assigns Designer/TL for maintenance documentation and TL/PJM for assembly. The AISDF role labels above are coordination mappings, not a substitution for AN, DES, PR, PJM, TL, WT or CUS.

## 3. WP.05 — Implementation environment

**ISO Basic Profile · Candidate representation: Project environment definition / controlled configuration record; optionally .fdocument with structured inventory in .fspreadsheet where useful.**

### 3.1 Purpose and outcome
Describes the tools selected for the Project, including compilers, design tools, construction tools and test tools. SI.01.02 establishes the environment based on the approved Project Plan. The applicable ISO state is **established** (the tool/environment is operational).

### 3.2 Content definition

**ISO baseline content**
- Selected tools for design, construction and testing, with compilers as an example.
- Environment established for the Project (state: established).

**AISDF collaboration additions**
- Environment purpose and scope (development, design, build, unit test, integration test, documentation).
- Tool/product name, version, edition, configuration and intended use.
- Runtime/platform, operating system, SDK/compiler/build tool, dependencies and integration points as applicable.
- Access/ownership, licensing constraints, provisioning instructions and responsible maintainer.
- Configuration references, reproducibility notes and known limitations.
- Mapping to tasks, software components, test environments and product baselines.
- Establishment evidence (successful setup/build/smoke check) and date/owner.

**Conditional content**
- Container/image digests, infrastructure-as-code references, SBOM, signing, secrets-handling controls, network topology, cloud account/environment identifiers and compliance evidence when applicable.
- Separate environment profiles for development, test, staging and production where the delivery model requires them. Do not conflate WP.05 with the live production operations design unless the Project scope includes it.

### 3.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Select tools/environment | TL coordinates; WT establishes per SI.01.02 | PR, DES, AN, QA, PM | TL / designated technical reviewer | Project authority approves material cost/licensing/scope decisions |
| Configure and verify setup | Assigned WT/tool owner | TL, PR, QA | TL or designated reviewer | TL confirms established state per task |
| Maintain environment record | TL / environment owner | WT and tool owners | PM / TL | Authorized Project authority for baseline-impacting changes |

### 3.4 Inputs and outputs
**Inputs:** WP.10 [approved]; task assignments; requirements/design/test approach; available resources, infrastructure and tool constraints.
**Outputs:** WP.05 [established]; configured implementation/test environment; setup evidence and references; inputs to SI.03–SI.05.

### 3.5 Review and quality criteria
- Tools selected are identifiable and fit planned design, construction and test activities.
- Relevant versions/configuration and dependencies are recorded sufficiently to reproduce or understand use.
- Environment is operational, not merely proposed or licensed.
- Access/licensing and ownership constraints are visible.
- Test/build evidence supports the established state.
- Changes that affect product reproducibility or baseline are controlled and traceable.

### 3.6 Handoffs
SI.01.02 establishes WP.05 from the approved Project Plan. SI.05.02 uses the established Implementation Environment when reviewing/updating integration test cases and procedures. Material changes feed WP.03 where they affect approved scope, cost, schedule or product baseline.

## 4. WP.06 — Maintenance documentation

**ISO Basic Profile · Candidate format: Formora Document (.fdocument)**

### 4.1 Purpose and outcome
Describes the Software Product and the environment used for development and testing, in terms understandable to maintenance personnel. It supports understanding and maintenance of the delivered product; it is not the end-user guide or the operations runbook.

### 4.2 Content definition

**ISO baseline content**
- Describes the Software Product and development/test environment (including tools such as compilers, design, construction and test tools).
- Includes or refers to all Software Product elements developed during implementation.
- Identifies the environment used for development and testing.
- Written in terms maintenance personnel can understand.
- Applicable Clause 9 states: **validated, baselined**. SI.06.03 task output labels the document **verified** before SI.06.04 baseline incorporation; retain the Clause 9 state vocabulary and task-table handoff label in their respective contexts rather than silently replacing one with the other.

**AISDF collaboration additions**
- Product identity, version/baseline and scope of maintained software.
- Product structure/component inventory and links to WP.14, WP.15, WP.16 and WP.17.
- Architecture/design references, module responsibilities, interfaces, dependencies and data/storage concepts as useful for maintenance.
- Build, test and development environment references linked to WP.05.
- Repository locations, source/build instructions, configuration and dependency management guidance.
- Known constraints, technical debt, diagnostics, extension points and maintenance cautions.
- Links to relevant requirements, traceability, test cases/reports and verification evidence.
- Intended maintainer audience, assumptions and document revision.

**Conditional content**
- Secure maintenance procedures, signing/release controls, migration/rollback, data handling, vulnerability response and third-party support arrangements where applicable.
- Service-specific operations and support procedures belong in WP.08 or conditional service Work Products; do not duplicate them without clear ownership.

### 4.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Draft maintenance documentation | DES per SI.06.02 | TL, PR, QA, AN | TL | TL approves after verification |
| Verify consistency/usability | TL per SI.06.03 | DES, PR, maintenance representative | TL / designated independent reviewer where feasible | TL obtains approval per task |
| Incorporate into product baseline | TL per SI.06.04 | PM, DES | Configuration/repository reviewer | TL performs baseline update under version-control strategy |

### 4.4 Inputs and outputs
**Inputs:** WP.17 [baselined] as referenced by SI.06.02–SI.06.04; WP.05; WP.14/WP.15/WP.16; source/build/test environment information; WP.21; test and verification evidence.
**Outputs:** WP.06 [validated, baselined]; updated WP.17 baseline and WP.11 repository; WP.23 verification evidence.

### 4.5 Review and quality criteria
- Covers or references all Software Product elements developed during implementation.
- Describes the actual development and test environment, not an assumed or obsolete setup.
- Is understandable and useful to the intended maintenance personnel.
- References match the delivered product baseline and repository revisions.
- Verification confirms consistency with the Software Product and usability for intended maintenance tasks.
- Required corrections are completed before baseline incorporation.

### 4.6 Handoffs
SI.06.02 documents WP.06 from the baselined Software Product. SI.06.03 verifies consistency and intended-user usability and records results in WP.23. SI.06.04 adds verified WP.06 to the Software Product baseline and updates WP.17/WP.11.

## 5. WP.08 — Product operation guideline

**ISO Basic Profile · Conditional Work Product · Candidate format: Formora Document (.fdocument)**

### 5.1 Purpose and outcome
Contains the information necessary to install and manage the software, written for personnel responsible for operation. It is distinct from WP.18, which explains use of the software to end users, and WP.06, which supports maintainers.

### 5.2 Content definition

**ISO baseline content**
- Criteria for operational use.
- How to operate the product, including required operational environment, supporting tools/material, possible safety warnings, start-up preparations and sequence, FAQ, and sources of further operational help.
- Certification and safety approvals, warranty and replacement instructions where applicable.
- Written in terms understandable by operations personnel.
- Applicable states: **verified, baselined**.

**AISDF collaboration additions**
- Product/version and intended operational context.
- Supported deployment topology and prerequisites; installation/configuration sequence.
- Start-up, shutdown, health checks and routine operational tasks.
- Required accounts, permissions, supporting tools and dependencies (never embed secrets).
- Configuration parameters and safe handling of environment-specific values.
- Monitoring/diagnostic references, log locations and escalation/help paths where in scope.
- Operational constraints, safety/security warnings, backup/restore references and recovery prerequisites where applicable.
- Verification evidence that instructions are consistent with the integrated software and usable by the intended operator.
- Clear links to WP.17 release and applicable service/operations documentation.

**Conditional content**
- SaaS/Managed Service operational procedures, SLO/SLA, incident escalation, maintenance windows, tenant administration, capacity, backup/DR, production change and service exit where contractually selected.
- Regulatory certifications, safety approvals, warranty/replacement steps and customer-specific deployment details when applicable.

### 5.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Draft/update guideline | PR per SI.05.07 | TL, DES, Ops/SRE, Security | DES | DES obtains approval after verification |
| Verify software consistency and operational usability | DES per SI.05.08 | PR, Ops representative, QA | Designated technical reviewer | DES approves per task |
| Baseline and package | TL / PM under delivery instructions | PR, DES, Ops | PM / TL | Authorized Project release authority |

### 5.4 Inputs and outputs
**Inputs:** WP.14 [verified]; WP.05; WP.10 Delivery Instructions; deployment/configuration knowledge; operational requirements and safety/security constraints.
**Outputs:** If required, WP.08 [verified, baselined]; WP.23 verification evidence; WP.17 release contents; operator handoff information.

### 5.5 Review and quality criteria
- WP.08 is produced only when required and listed in Delivery Instructions (SI.05.07).
- Instructions match the actual integrated Software version and supported environment.
- Intended operators can perform the described installation/operation tasks using the instructions.
- Safety warnings, prerequisites, supporting tools and help sources are addressed where relevant.
- Verification evidence is recorded; corrections are completed before baseline inclusion.
- It is not confused with user-facing instructions (WP.18) or maintainer internals (WP.06).

### 5.6 Handoffs
SI.05.07 conditionally creates/updates WP.08 from verified Software. SI.05.08 verifies consistency and validates usability for intended operators; results are recorded in WP.23. SI.05.11 incorporates verified WP.08 into the Software Product where required by Delivery Instructions.

## 6. WP.14 — Software

**ISO Basic Profile · Candidate representation: source repository/build output and controlled software artifact; not necessarily a single Formora file**

### 6.1 Purpose and outcome
Represents the Software item for the customer: a collection of integrated software components, such as source and executable code. It is distinct from WP.15 (related code units/components) and WP.17 (the uniquely identified complete Software Product/release set).

### 6.2 Content and baseline definition

**ISO baseline content**
- Software item for the customer, e.g. source and executable code.
- Constituted by a collection of integrated Software Components.
- Applicable Clause 9 states: **tested, corrected, baselined**. SI.05 task outputs use **verified** for the Software item after integration testing; this is a task-table label and should not silently replace the Clause 9 list.

**AISDF collaboration additions**
- Product/repository identity, version, commit/tag/build identity and supported target platforms.
- Source code and generated executable/package artifacts as required by Agreement/Delivery Instructions.
- Build configuration, dependency lock information and reproducible build references where feasible.
- Integration boundaries, configuration defaults and artifact checksums/signatures where applicable.
- Links to WP.15 components, WP.16 design, WP.19 test procedures, WP.20 test report and WP.21 traceability.
- Defect/correction status and evidence; distinguish corrected defects from accepted residual defects/known limitations.
- Baseline identity and repository location; preserve exact correspondence between source and delivered binaries.

**Conditional content**
- SBOM, provenance/attestation, signing, vulnerability scan evidence, license notices, deployment images/packages, platform-specific builds and release-channel metadata when required.
- Runtime configuration/secrets are not embedded in source or artifacts unless explicitly designed and safely managed.

### 6.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Develop components/code | PR per SI.04.03 | DES, TL | Peer reviewer / DES | Assigned technical authority |
| Unit test and correct defects | PR per SI.04.04–SI.04.05 | QA, DES | TL / designated verifier | Verification authority confirms evidence |
| Integrate software | PR per SI.05.03 | DES | TL / QA | Task-assigned technical authority |
| Execute integration tests/correct defects | PR with CUS participation as Table 9 specifies | QA, DES, TL | Independent verifier where feasible | Customer participation is not blanket acceptance |
| Baseline software | TL under SI.05.11 | PR, QA, PM | Configuration/release reviewer | TL performs baseline action; PM handles customer delivery/acceptance |

### 6.4 Inputs and outputs
**Inputs:** WP.15 [verified]; WP.16 [approved]; WP.05 [established]; WP.19 [verified]; WP.21 [updated]; approved requirements and implementation tasks.
**Outputs:** WP.14 [tested, corrected, baselined]; WP.20 [initiated/published]; updated WP.21; WP.17 product baseline/release contents.

### 6.5 Review and quality criteria
- Integrated software corresponds to the approved design and required components.
- Unit and integration tests are executed using approved/verified test procedures.
- Defects are corrected and test evidence is recorded in WP.20.
- Traceability links requirements/design to components/software and test results.
- Baseline identity ties source, build and executable artifacts together.
- The delivered software artifact is reproducible/identifiable to the extent required by the Project.
- Customer delivery and acceptance are not inferred from a technical baseline.

### 6.6 Handoffs
SI.04.03–SI.04.07 produce, unit-test, trace and baseline WP.15 and update the Software Product. SI.05.03–SI.05.06 integrate and test WP.14, correct defects, publish WP.20 and update WP.21. SI.05.11 incorporates the verified Software and associated evidence into WP.17. SI.06.06 assembles the product for PM; formal customer delivery and acceptance occur in PM.04.

## 7. WP.15 — Software components

**ISO Basic Profile · Candidate representation: source modules/packages plus component inventory; structured inventory may use .fspreadsheet**

### 7.1 Purpose and outcome
A set of related code units developed from the detailed Software Design. It is the implementation-level component set, not the integrated Software item (WP.14) or the complete release package (WP.17).

### 7.2 Content and baseline definition

**ISO baseline content**
- A set of related code units.
- Applicable Clause 9 states: **unit tested, corrected, baselined**. SI.04 task outputs use **verified** for Software Components after unit testing; preserve the Clause 9 state list and task-table output label in context.

**AISDF collaboration additions**
- Component identity/name, version and source location.
- Responsibility/purpose, interfaces, dependencies and relationship to design elements.
- Build/package boundaries and ownership.
- Unit test cases/results and defect/correction references.
- Traceability to requirements/design and forward/backward links through WP.21.
- Component baseline/revision and inclusion in the integrated Software.
- Third-party/open-source status and license/security metadata where relevant.

**Conditional content**
- Component API contracts, SBOM detail, cryptographic hashes/signatures, vulnerability/license scan evidence and independent component release metadata where applicable.
- Do not assume a microservice or deployable artifact architecture; a component may simply be a related code unit.

### 7.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Define component boundaries | DES through WP.16 | AN, TL, PR | TL / architecture reviewer | Design approval authority |
| Develop components | PR per SI.04.03 | DES, TL | Peer reviewer | Technical reviewer |
| Develop/execute unit tests and correct defects | PR per SI.04.04–SI.04.05 | QA, DES | TL / designated verifier | Verification authority confirms evidence |
| Trace and baseline | PR updates WP.21; TL baselines per SI.04.06–SI.04.07 | DES, QA | TL / configuration reviewer | TL under version-control strategy |

### 7.4 Inputs and outputs
**Inputs:** WP.16 [approved]; WP.05 [established]; WP.19 unit test cases; approved requirements; existing component standards/dependencies.
**Outputs:** WP.15 [unit tested, corrected, baselined]; updated WP.21; inputs to integration and WP.14/WP.17.

### 7.5 Review and quality criteria
- Components are based on detailed design and have identifiable boundaries.
- Unit tests verify implementation against detailed design.
- Defects found by unit tests are corrected and results are recorded.
- Component-to-design and component-to-test traceability is updated.
- Baseline identity and repository location are unambiguous.
- Component status is not mistaken for integrated Software test status.

### 7.6 Handoffs
SI.04.03 develops WP.15; SI.04.04–SI.04.05 develop and execute unit tests and correct defects. SI.04.06 updates WP.21. SI.04.07 adds components and traceability to the product baseline/repository. SI.05.03 uses verified components to integrate WP.14.

## 8. WP.17 — Software product

**ISO Basic Profile · Candidate representation: controlled release manifest/package and linked native Work Products; not necessarily one Formora file**

### 8.1 Purpose and outcome
Provides a uniquely identified and consistent set of software product elements. It is the assembled release/delivery set, not merely source code or a binary. SI.06 assembles the set according to Delivery Instructions and internally hands it to PM; PM.04 performs formal customer delivery and acceptance.

### 8.2 Content and baseline definition

**ISO baseline content**
Clause 9 Table 29 enumerates the set as including:
- Requirements specification.
- Software design.
- Traceability record.
- Software components.
- Software.
- Test cases and test procedures.
- Test report.
- Product operation guideline.
- Software user documentation.
- Maintenance documentation.

The applicable states are **delivered, accepted**. WP.08 and WP.18 remain conditional where required/listed by Delivery Instructions; do not make them mandatory in every release merely because they appear in the Table 29 list.

**AISDF collaboration additions**
- Unique product/release identity, version, release date and baseline identifier.
- Release manifest listing included items, exact revisions, artifact identities/checksums and applicability/omission rationale.
- Links to the Agreement, approved Delivery Instructions and customer acceptance criteria.
- Consistency check across software, components, design, requirements, traceability, tests and documentation.
- Build/release provenance and supported environment/platform information where applicable.
- Known issues, limitations, deferred items and their authorized disposition.
- Internal assembly/handoff evidence to PM, distinct from customer delivery/acceptance.
- Customer delivery receipt and acceptance references to WP.01 after PM.04.

**Conditional content**
- Deployment packages, installation media, SBOM, signatures/attestations, license notices, release notes, migration scripts, data packages and service transition materials where applicable.
- SaaS/Managed Service activation, tenant configuration and operational readiness evidence are conditional delivery/operations extensions, not implied by the Basic Profile alone.

### 8.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Identify final items/baseline | TL per SI.06.05 | PM, Work Product owners | PM / configuration reviewer | TL identifies baseline contents under approved Delivery Instructions |
| Assemble product set | TL with PJM per SI.06.06 | WT, QA, DES, PR, AN | PM checks package against Delivery Instructions | TL assembles/internal handoff; PM performs formal customer delivery |
| Customer delivery/acceptance | PM under PM.04 | Customer, TL, QA | PM checks evidence | Customer/authorized representative accepts; PM signs/records as ISO specifies |

### 8.4 Inputs and outputs
**Inputs:** WP.10 [approved] and Delivery Instructions; WP.13; WP.16; WP.21; WP.14; WP.15; WP.19; WP.20; WP.06; WP.08/WP.18 when required; WP.11 repository baselines.
**Outputs:** Assembled WP.17; internal handoff to PM; formal delivered/accepted product status through PM.04; WP.01 acceptance record and repository evidence.

### 8.5 Review and quality criteria
- Product/release has a unique identity and consistent baseline.
- Every required Delivery Instruction item is included with exact revision/identity.
- Conditional documents are included when required; omissions are justified against approved instructions.
- Software, components, tests, traceability and documentation refer to the same release baseline.
- Required maintenance documentation has been verified and incorporated.
- Assembly and internal PM handoff are evidenced.
- Delivered/accepted state is assigned only through formal PM/customer delivery and acceptance; assembly alone is not delivery or acceptance.

### 8.6 Handoffs
SI.06.05 identifies final Work Product versions; SI.06.06 assembles WP.17 and hands it internally to PM. The task explicitly says customer delivery occurs in PM.04. PM.04.01 delivers according to signed Delivery Instructions and obtains customer acceptance; PM.04.02 stores WP.01 in WP.11. Preserve this boundary.

## 9. WP.18 — Software user documentation

**ISO Basic Profile · Conditional Work Product · Candidate format: Formora Document (.fdocument)**

### 9.1 Purpose and outcome
Describes how users perform tasks using the software/user interface, in terms understandable by users. It is distinct from WP.08 (operations personnel) and WP.06 (maintenance personnel).

### 9.2 Content definition

**ISO baseline content**
- User procedures for specified tasks.
- Installation and de-installation procedures.
- Brief description of intended use/concept of operations.
- Supplied and required resources and needed operational environment.
- Availability of problem reporting and assistance.
- Procedures to access and exit the software.
- Explanation of software commands and messages.
- Risk-appropriate warnings, cautions, notes and corrections.
- Troubleshooting and error-correction procedures.
- Written in terms understandable by users.
- Applicable states: **preliminary, verified, baselined**.

**AISDF collaboration additions**
- Intended user groups, supported tasks and scope of the guide.
- Product/version and UI/workflow revision to which instructions apply.
- Task-oriented procedures, prerequisites, expected outcomes and recovery from common user errors.
- Clear explanation of commands, messages, navigation and user-visible configuration.
- Accessibility/usability considerations and terminology appropriate to user context.
- Support/problem reporting route and known limitations.
- Links to approved requirements and validation evidence; screenshots/visuals only when current and permitted.
- Revision history and review evidence from representative users where feasible.

**Conditional content**
- Localization, role-specific guides, accessible alternative formats, regulated warnings, domain-specific instructions, administrator/user separation and customer-specific help content when required.
- Installation/de-installation content where relevant to the supplied product and Delivery Instructions.

### 9.3 Responsibility mapping

| Activity | Producer / responsible | Contributors | Reviewer | Approval authority |
|---|---|---|---|---|
| Draft preliminary user documentation | AN per SI.02.06 when conditional | Customer/user representatives, DES, PM | AN / designated reviewer | Not approved merely by drafting |
| Verify consistency/usability | AN with TL per SI.02.07; AN/CUS per SI.05.10 as task assigns | DES, QA, users | TL / customer-designated reviewer | Customer approval at SI.05.10 where specified |
| Baseline and package | TL under SI.02.08/SI.05.11 | AN, PM, QA | PM / configuration reviewer | Authorized Project baseline authority |

### 9.4 Inputs and outputs
**Inputs:** WP.13 [approved]; WP.14 [verified] for SI.05.09–SI.05.10; user interface and user-task information; Delivery Instructions; validation findings and support information.
**Outputs:** If required, WP.18 [preliminary, verified, baselined]; WP.23 verification evidence and WP.22 validation evidence as applicable; inclusion in WP.17.

### 9.5 Review and quality criteria
- WP.18 is created/verified when required and listed in Delivery Instructions.
- Content accurately describes the actual Software version and user interface.
- Intended users can understand and perform specified tasks.
- Installation/access/exit, commands/messages, help and troubleshooting are addressed where relevant.
- Warnings are appropriate to identified risk.
- Verification and customer review/approval evidence follows the assigned SI tasks.
- The user guide is not substituted by an operator runbook or maintenance document.

### 9.6 Handoffs
SI.02.06 conditionally creates a preliminary version; SI.02.07 verifies it against requirements and SI.02.08 includes it in the specification baseline when listed. SI.05.09 conditionally updates it against verified Software; SI.05.10 verifies consistency and obtains customer approval as specified. SI.05.11 incorporates verified user documentation into WP.17 where required.

## 10. Cross-Work Product consistency rules

1. WP.05 describes the implementation/test tools and environment; environment is established only when operational.
2. WP.06 is for maintenance personnel; WP.08 is for operations personnel; WP.18 is for software users. Keep audiences and ownership distinct.
3. WP.15 is the set of related code units; WP.14 is the integrated Software item; WP.17 is the uniquely identified assembled product/release set.
4. WP.14 test/correction evidence is supported by WP.19, WP.20 and WP.21; do not infer tested/corrected status from a successful build alone.
5. WP.15 unit-tested status is distinct from WP.14 integration-tested status.
6. WP.17 includes only the exact revisions required by Delivery Instructions; conditional WP.08/WP.18 are included when required/listed.
7. SI.06.06 assembly/internal handoff to PM is not formal customer delivery or acceptance; PM.04 owns that boundary.
8. A baseline requires approval and upload to the repository as defined in ISO Clause 4.2 Note 4; AI file creation alone is not baselining.
9. ISO states are applied according to their definitions and task context; do not invent additional ISO states or treat AISDF workflow labels as ISO states.
10. AI can draft, compare and prepare evidence but cannot claim tests, reviews, approvals, signatures, delivery or acceptance that have not occurred.

## 11. Formora representation guidance and capability limits

| Work Product | Candidate representation | Rationale and limits |
|---|---|---|
| WP.05 | Environment configuration record; .fdocument and optional .fspreadsheet inventory | A tool/configuration inventory may be structured, but operational configuration and secrets are not assumed to fit a Formora file. |
| WP.06 | Document (.fdocument) | Narrative maintenance-facing documentation and references. |
| WP.08 | Document (.fdocument) | Conditional operator-facing installation/operation guidance. |
| WP.14 | Source repository/build artifacts | Executable/source software is not a Formora Document or Spreadsheet. |
| WP.15 | Source modules/packages; optional .fspreadsheet inventory | Code units are implementation artifacts; a spreadsheet may catalogue components but does not replace them. |
| WP.17 | Release manifest/package with linked Work Products | Complete release set is not necessarily a single Formora file; do not invent package XML semantics. |
| WP.18 | Document (.fdocument) | Conditional user-facing documentation. |

Formora Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, and Collaboration Extension 1.0.0 remain Draft at adopted revision f1cf1549b281afa12e5cfe76b04652fd2724f187. Canonical extensions are .fdocument and .fspreadsheet. Spreadsheet computed Fields and formulas may be used only under the pinned Formula Language 1.0.0 contract; formula source is authoritative and cached values are not. Collaboration suggestions are limited to the defined single-operation model and stable targets; human Accept atomically applies. Do not invent XML elements, attributes, package structures, workflow semantics or unsupported capabilities. Application UI/authentication remains unverified. See [Formora Specification Adoption Baseline](formora-spec-adoption.md).

## 12. ISO source traceability and limitations

Primary source: user-supplied ISO/IEC 29110-5-1-2:2025 (English).
- Clause 9 Tables 17, 18, 20, 26, 27, 29 and 30 define the seven Work Product names, descriptions and applicable states.
- SI.01.02 establishes WP.05.
- SI.04.03–SI.04.07 develop, unit-test, trace and baseline WP.15.
- SI.05.03–SI.05.06 integrate/test WP.14, correct defects, publish WP.20 and update WP.21.
- SI.05.07–SI.05.08 conditionally develop and verify WP.08.
- SI.02.06–SI.02.08 and SI.05.09–SI.05.11 conditionally develop, verify and baseline WP.18 when listed in Delivery Instructions.
- SI.06.02–SI.06.06 verify WP.06, identify final baseline contents and assemble WP.17 for internal handoff to PM; PM.04 performs formal customer delivery and acceptance.
- Summaries are original paraphrases. The licensed standard remains authoritative for full wording, task tables, notes, role abbreviations and interpretation.

This document is an AISDF proposal and mapping aid. It does not claim ISO conformity, customer approval or that implementation/testing/delivery evidence exists.
