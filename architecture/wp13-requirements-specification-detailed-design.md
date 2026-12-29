# WP.13 Requirements Specification — Detailed Design

**Status:** Proposed — pending explicit User approval
**Work Product:** WP.13 Requirements Specification
**Process:** Software Implementation (SI), primarily SI.02 Software Requirements Analysis
**Basis:** ISO/IEC 29110-5-1-2:2025, Table 25 and SI.02 Table 6

## 1. Purpose and design boundary

WP.13 provides the software requirements, including functions, performance, design constraints and attributes. It is the controlled, agreed specification against which architecture/design, implementation, verification and validation can be traced. It must describe requirements in a way that each requirement is uniquely identified and is verifiable or can be assessed.

This is a logical content and control design. It is not a Project-specific requirements specification, generated `.fdocument`/`.fspreadsheet`, production template, approved requirements baseline, or evidence of ISO conformity. Project-specific elicitation, negotiation, feasibility assessment, customer approval and verification/validation remain necessary.

## 2. ISO source coverage

### 2.1 Table 25 — Requirements specification

Preserve the purpose and characteristics below:

- **Introduction:** general description of the software and its use within the Customer context.
- **Requirements description:**
  - Functional suitability: functional completeness, functional correctness and functional appropriateness.
  - Performance efficiency: time behaviour, resource utilisation and capacity.
  - Compatibility: co-existence and interoperability.
  - Usability: appropriateness recognizability, learnability, operability, user error protection, user interface aesthetics and accessibility.
  - Reliability: maturity, availability, fault tolerance and recoverability.
  - Maintainability: modularity, reusability, analysability, modifiability and testability.
  - Portability: adaptability, instability and replaceability.
  - Security: confidentiality, integrity, non-repudiation, accountability and authenticity.
  - Design and construction limitations/constraints imposed by the Customer.
  - Legal and regulative needs imposed by laws and regulations.
- Additional attributes may be included; the ISO list is not a closed list.
- Each requirement is identified (example: Req. #01), unique, and verifiable or assessable.
- Applicable WP.13 states are exactly **verified**, **validated** and **baselined**.

### 2.2 SI.02 Software requirements analysis — Table 6

The activity analyses agreed Customer requirements and establishes validated Project requirements. It includes task assignment, elicitation/analysis/specification, agreement, verification and validation, version control, and traceability between Agreement requirements and the Requirements Specification.

| Task | Role / responsibility | Design implication |
|---|---|---|
| SI.02.01 | TL assigns tasks to WT members in accordance with roles and approved Project Plan. | Record requirement-analysis task ownership in the Project Plan/task tracking; do not treat this as requirement approval. |
| SI.02.02 | AN documents the specification with CUS; analyses Agreement requirements for scope and feasibility; consults Customer, users, prior products and documents for new/missing requirements. | Capture source, elicitation, analysis, scope/feasibility and Customer context. Agreement may be internal or external. |
| SI.02.03 | AN documents traceability between Agreement requirements and the software Requirements Specification. | Maintain explicit, reviewable source-to-requirement links; coordinate with WP.21. |
| SI.02.04 | AN and TL verify and obtain approval of the specification from AN; correct until approved; check correctness, testability and consistency with Product Description; review completeness, ambiguity and contradiction. | Preserve verification findings and approval evidence; publish WP.23 Verification Record. Initiate WP.03 Change Request conditionally when significant changes are needed. |
| SI.02.05 | CUS and AN validate and obtain Customer approval; correct until Customer approval. | Preserve validation findings and Customer approval evidence; publish WP.22 Validation Record. Initiate WP.03 conditionally for significant changes. |
| SI.02.06 | AN documents preliminary Software User Documentation when listed in Delivery Instructions. | Cross-reference WP.18; conditional on Delivery Instructions. |
| SI.02.07 | AN and TL verify/approve preliminary user documentation when listed in Delivery Instructions. | WP.18 and WP.23 linkage; conditional. Not a WP.13 approval task. |
| SI.02.08 | TL adds the Requirements Specification, Traceability Record and applicable Software User Documentation to the Software Product specification baseline. | Record baseline membership and exact versions for WP.13, WP.21 and conditional WP.18. |

SI.02.02 note 2 states that the listed attributes do not limit the content (e.g. additional attributes such as dependability may be added). SI.02.05 note 2 requires the specification to satisfy needs and agreed expectations, including user-interface usability. The validation results are documented in the Validation Record. The verification results are documented in the Verification Record.

## 3. Proposed document composition

### 3.1 Document control and approval context

- Work Product ID/name, Project/product identity, document identifier, version/revision, status, dates and owner.
- Related Agreement and approved Project Plan identifiers/versions; Product Description reference.
- Review/verification, Customer validation/approval, and baseline history with named role holders and evidence references.
- Change history and superseded-version references; no silent replacement of an approved/baselined version.

### 3.2 Introduction and product context

- Purpose, intended use and operating context of the software.
- Product scope, system boundary, major capabilities and exclusions.
- Customer, user groups, external systems and relevant operational context.
- Definitions, acronyms, references and assumptions/constraints, clearly distinguishing confirmed facts from assumptions requiring confirmation.

### 3.3 Requirements catalogue

Each requirement shall have a stable, unique identifier and a single unambiguous requirement statement. Recommended supporting fields:

- requirement ID and concise title;
- category/attribute from the ISO list (multiple categories where justified);
- normative statement and rationale/business or user need;
- source and source reference (Agreement clause, Customer/user, regulation, interface, existing product, etc.);
- priority/criticality and release/scope applicability where agreed;
- preconditions, trigger, expected outcome and relevant business rules where applicable;
- measurable acceptance/verification criteria, method and required evidence;
- dependencies, conflicts, risks and related requirements;
- traceability links to Agreement, Product Description, design, test cases, validation and verification evidence;
- lifecycle status and change history, with status semantics defined by the Project governance.

The supporting fields are design recommendations; they do not replace or narrow the ISO-required content. A requirement may be assessed qualitatively where a quantitative test is not suitable, but the assessment basis must be stated.

### 3.4 Attribute-specific requirement sections

Use structured subsections or catalogue views to ensure every applicable Table 25 attribute is considered. Record applicability and rationale for exclusions rather than silently omitting a category. Preserve the Table 25 subcharacteristics as prompts, not as an assertion that every subcharacteristic is mandatory for every product.

- Functional suitability — completeness, correctness, appropriateness.
- Performance efficiency — time behaviour, resource utilisation, capacity; specify workload and conditions where relevant.
- Compatibility — co-existence, interoperability and exchanged information/interfaces.
- Usability — specified users, goals and context; include accessibility and user error protection where applicable.
- Reliability — maturity, availability, fault tolerance, recoverability.
- Maintainability — modularity, reusability, analysability, modifiability, testability.
- Portability — adaptability, instability, replaceability.
- Security — confidentiality, integrity, non-repudiation, accountability, authenticity, with access expectations appropriate to authorization levels.
- Customer-imposed design/construction constraints.
- Legal/regulatory requirements, jurisdiction and source references where known.
- Additional agreed quality attributes, e.g. dependability, may be included.

### 3.5 Interfaces, data and external dependencies

Capture relevant external interfaces, systems, data exchanges, compatibility/co-existence needs and constraints within the requirements. Detailed architecture and design decisions remain in WP.16; do not turn this document into a design specification.

### 3.6 Traceability and completeness views

Provide a source-to-requirement view for Agreement requirements and relevant Product Description needs, with explicit disposition of each source item (mapped, clarified, deferred, excluded with rationale, or unresolved). Link to WP.21 as the controlled cross-work-product Traceability Record; avoid maintaining conflicting independent copies. Requirements without a source may be recorded with the origin and justification.

## 4. Requirement quality and review controls

Before verification/approval, review each requirement for:

- unique identity and stable reference;
- clear, singular, unambiguous and non-contradictory wording;
- completeness and consistency with Agreement and Product Description;
- feasibility within agreed scope, constraints, schedule and resources;
- testability or a stated assessment method and criteria;
- traceable source or documented rationale;
- measurable performance/quality conditions where measurement is appropriate;
- no premature design solution unless it is a Customer-imposed constraint.

Maintain an issue/clarification list for unresolved ambiguity, conflict, missing information and assumptions. Do not mark unresolved items as agreed requirements. Significant changes affecting delivery schedule, cost or other Project commitments trigger the conditional SI.02 Change Request path and applicable Customer/Project governance.

## 5. Verification, validation and baseline lifecycle

Keep three ISO WP.13 states distinct and use exactly these names:

1. **verified** — technical verification of correctness, testability, completeness, unambiguity, non-contradiction and consistency with Product Description, with results recorded in WP.23.
2. **validated** — Customer-facing validation that requirements satisfy needs and agreed expectations, including UI usability; results recorded in WP.22.
3. **baselined** — controlled inclusion of the approved Requirements Specification in the Software Product specification baseline through SI.02.08, with exact version and related WP.21 and conditional WP.18 references.

Table 6 also uses intermediate task output labels such as `[approved]` and `[initiated]`. Preserve those task-table labels in process evidence; do not redefine them as WP.13 applicable states or assume that they are interchangeable with `verified`, `validated` or `baselined`. Record verification and validation separately, including findings, corrections, responsible role holders and approval evidence.

## 6. Cross-Work-Product boundaries

- **WP.02 Agreement:** authoritative agreed scope/objectives/customer requirements; WP.13 elaborates software requirements and must trace back to Agreement.
- **WP.10 Project Plan:** approved plan, roles, tasks, schedule, resources and governance; significant changes follow approved change control.
- **WP.16 Software Design:** design realizes requirements; WP.13 states what is required, not the detailed design solution.
- **WP.19 Software Test Specification:** test cases/procedures derive from verifiable requirements; WP.13 does not replace test specifications.
- **WP.21 Traceability Record:** controlled traceability across work products; WP.13 provides stable requirement IDs and source links.
- **WP.22 Validation Record:** records validation results; not replaced by Customer comments or a document status field alone.
- **WP.23 Verification Record:** records verification results; not replaced by author self-check or a Formora review marker.
- **WP.18 Software User Documentation:** preliminary documentation is conditional on Delivery Instructions under SI.02.06–SI.02.08; it is not part of WP.13 content itself.
- **WP.03 Change Request:** formal path for significant changes; editing a requirement does not itself approve a Project change.

## 7. Formora representation and constraints

At adopted Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f`, the candidate primary representation is a `.fdocument` using supported document structures for controlled sections and requirement records. A linked `.fspreadsheet` may be evaluated for large requirement catalogues, attribute coverage, or traceability views only if stable IDs, references, validation, portability and preservation are demonstrated. File type remains a changeable Design Decision under the approved AISDF policy; no format is permanently mandated by this proposal.

Do not assume native Formora features for formulas, relational links, workflow, identity, role authorization, signatures, approval, audit history, baseline management, test management or traceability enforcement. Formora author metadata is not proof of identity or approval authority. Preserve unsupported content or refuse unsafe edits; validate round-trip and canonical content preservation before relying on a representation.

## 8. Security and accessibility considerations

Table 25 already includes security and accessibility-related usability characteristics. Annex C and Annex D add profile-specific task guidance for accessibility and security. Treat those additional tasks as applicable when the Project adopts the relevant profile/needs; do not silently assert that all Annex C/D tasks are universally mandatory for every Basic Profile Project. Where adopted, link the resulting accessibility/security requirements and supporting records to WP.13 and the relevant work products. Do not omit applicable legal/regulatory or Customer security/accessibility requirements.

## 9. Risks and unresolved Project decisions

- Requirement granularity and catalogue layout depend on product complexity and Project tailoring.
- Quantitative thresholds, measurement environments and verification methods must be agreed per requirement; do not invent them in a generic template.
- Requirement priority, release allocation and lifecycle sub-statuses require Project governance; they are not additional ISO WP.13 states.
- Customer approval authority and evidence method must be established by the Project; Formora metadata alone is insufficient.
- Annex C/D applicability and any additional domain-specific obligations require Project determination.
- Formora Application and `.fdocument`/`.fspreadsheet` behavior must be validated before production use.

## 10. Readiness and acceptance gates for this design

Before producing a representative WP.13 artifact:

1. Confirm all Table 25 content and exact WP.13 states are represented.
2. Confirm SI.02.01–SI.02.08 process responsibilities, inputs, outputs and conditional tasks are represented without conflating WP.13 with WP.18/WP.21/WP.22/WP.23.
3. Validate requirement identity, uniqueness, verifiability/assessability and traceability using representative records.
4. Validate cross-WP references and baseline/version behavior.
5. Validate Formora round-trip and unsupported-content preservation; do not assume Application workflow capabilities.
6. Determine Project-specific Customer authority, applicable Annex C/D tasks, legal/regulatory obligations and acceptance criteria.

## 11. Approval boundary

User approval of this document, if granted, approves only the logical detailed design for WP.13. It does not approve a Project-specific Requirements Specification, actual requirements, generated Formora file, production template/prototype, Formora Application capability, migration, or ISO conformity/certification.

## 12. ISO source references

- ISO/IEC 29110-5-1-2:2025, SI.02 Software requirements analysis and Table 6, printed pp. 25–27 (PDF pp. 33–35).
- ISO/IEC 29110-5-1-2:2025, Table 25 — Requirements specification, printed p. 45 (PDF p. 53).
- ISO/IEC 29110-5-1-2:2025, Table 12 for work product state definitions and the relevant Annex C/D task tables where the Project adopts those additional tasks.
