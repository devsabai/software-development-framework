# WP.16 Software Design — Detailed Design

**Status:** Approved Logical Detailed Design (User approval: 2026-12-29)
**Date:** 2026-12-29
**Basis:** ISO/IEC 29110-5-1-2:2025, Table 28 and SI.03 (Table 7)
**Related approved baselines:** WP.13 Requirements Specification Detailed Design; WP.14 Software Detailed Design; WP.15 Software Components Detailed Design; Work Product Template Design Specification revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`

## 1. Purpose and design boundary

WP.16 Software Design is the controlled body of **textual and graphical information on the software structure**. It covers architectural/high-level design and low-level/detailed design as applicable to the product and project. It provides the design information needed to identify software components and their relationships, define interfaces, and enable construction and testing.

WP.16 is design, not implementation:
- WP.13 Requirements Specification is the authoritative statement of software requirements.
- WP.16 analyses those requirements and describes architecture, components, interfaces and detailed construction design.
- WP.15 Software Components identifies the related code units developed from the detailed design.
- WP.14 Software is the integrated software item.
- WP.19 owns test cases and test procedures; WP.21 owns traceability relationships; WP.23 records verification execution.

This design does not prescribe a particular architecture pattern, programming language, modelling notation, tool, deployment topology or technology stack.

## 2. ISO source requirements preserved

### 2.1 Table 28 — Software design

- **WP ID:** WP.16
- **Name:** Software design
- **Source:** Software implementation
- **Description:** Textual and graphical information on the software structure.

Table 28 says the structure **may include** the following parts; applicability is determined by the actual software/project and must not be treated as a requirement to invent irrelevant content.

**Architectural or high-level software design**
- Describes the overall software structure.
- Identifies the required software components.
- Identifies relationships between software components.
- Gives consideration to any required:
  - software performance characteristics;
  - hardware, software and human interfaces;
  - security characteristics;
  - database design requirements;
  - error handling and recovery attributes.

**Low-level or detailed software design**
- Includes details of software components to facilitate their construction and test within the programming environment.
- Provides detailed design, which may be represented as a prototype, flow chart, entity-relationship diagram, pseudo-code, etc.
- Provides format of input/output data.
- Provides specification of data storage needs.
- Establishes required data naming conventions.
- Defines the format of required data structures.
- Defines data fields and purpose of each required data element.
- Provides specifications of the program structure.

The exact applicable WP.16 states are **`verified`** and **`approved`**. Preserve these labels exactly.

### 2.2 SI.03 — Software architectural and detailed design (Table 7)

SI.03 creates software architecture and identifies/designs software components required to deliver requirements. The activity provides architecture/components/interfaces, detailed design, review of requirements, software design verification and correction, verified integration test cases/procedures, requirements-to-design/test traceability, and version control for design Work Products.

| Task | ISO activity and WP.16 relationship |
|---|---|
| SI.03.01 | TL assigns tasks to work-team members under the approved Project Plan. |
| SI.03.02 | AN and DES review the baselined Requirements Specification for correctness, completeness, lack of ambiguity and contradictions; Traceability Record is initiated/updated as shown in Table 7. |
| SI.03.03 | DES/AN document Software Design from the baselined Requirements Specification; analyse requirements to generate architecture, define components and internal/external interfaces, describe interface appearance/behaviour sufficiently for implementation planning, and detail components/interfaces to allow construction. Software Design output is `[initiated]`. |
| SI.03.04 | Update Traceability Record with relationships between requirements and Software Design. |
| SI.03.05 | DES verifies correctness, feasibility and consistency of Software Design against the Requirements Specification; verifies adequate requirement-to-design traceability; corrects until approved by DES. Outputs include Software Design `[approved]`, Verification Record `[published]`, and updated Traceability Record. If significant changes are needed, initiate a Change Request as a conditional task. |
| SI.03.06 | Develop integration Test Cases and Test Procedures based on Requirements Specification and approved Software Design; unit and integration tests are developed; Customer provides test data if needed. |
| SI.03.07 | Add Test Cases and Test Procedures to Traceability Record and update it. |
| SI.03.08 | AN verifies consistency among Requirements Specification, Software Design, Test Cases and Test Procedures; correct until approved by AN. Outputs include Test Cases and Test Procedures `[approved]`, Verification Record `[published]`, and updated Traceability Record. |
| SI.03.09 | TL incorporates approved Software Design, verified Test Cases and Test Procedures, and updated Traceability Record into Project Repository. |

**State-label distinction:** Table 28 lists WP.16 applicable states `verified` and `approved`. SI.03 task tables also use work-product status labels such as `[initiated]`, `[approved]`, `[published]`, `[updated]`, and `[verified]` for task inputs/outputs. Do not silently treat every task-table label as a new Table 28 state or collapse the two dimensions. The project must define how the required verification and approval evidence is recorded while retaining the exact ISO state names.

## 3. Proposed logical structure

### 3.1 Design document control and context
- WP ID/name, unique Software Design identifier, version/revision and status.
- Project/product/system context, purpose, scope and design boundaries.
- Applicable delivery/deployment variant and assumptions/constraints.
- Author/designer, reviewers/approvers and their roles as project-defined references.
- Change history, baseline/revision history and links to relevant Change Requests.
- References to the exact baselined Requirements Specification and related source Work Products.

### 3.2 Architectural / high-level design
- System context and boundary, external actors/systems and relevant environment.
- Overall software structure and decomposition into required software components.
- Component responsibilities and relationships/dependencies, including interaction and control/data flows where relevant.
- Architectural views/diagrams appropriate to explain the structure; identify notation and legend where used.
- Rationale and significant design decisions, including alternatives/trade-offs where useful.
- Performance characteristics and design considerations when required by the requirements.
- Hardware, software and human interfaces, including external/internal boundaries as applicable.
- Security characteristics and trust boundaries when applicable.
- Database design requirements and high-level data organisation when applicable.
- Error handling, fault response and recovery attributes when applicable.

### 3.3 Interface design
For each relevant internal or external interface:
- Stable interface identifier and name.
- Provider/consumer or communicating components/systems.
- Purpose, boundary, interaction pattern and direction.
- Inputs, outputs, data formats and semantics.
- Protocols, constraints, timing/performance expectations and failure behaviour where applicable.
- Authentication/authorization or other security characteristics where required.
- Version/compatibility considerations and related requirements.
- Interface appearance and behaviour described in enough detail to plan implementation resources, as required by SI.03.03.

Do not duplicate authoritative external API specifications; reference their controlled identity/version and capture the design decisions necessary to understand this Software Design.

### 3.4 Low-level / detailed component design
For each component or design element requiring detailed specification:
- Stable design element/component ID and name.
- Responsibility, behaviour and relationship to architecture.
- Mapping to the relevant WP.13 requirement IDs.
- Detailed logic/algorithm and program structure, represented with appropriate text, prototype, flow chart, pseudo-code or other suitable design notation.
- Input/output data formats and validation/constraints.
- Data storage needs and relevant persistence behaviour.
- Required naming conventions.
- Data structure formats, fields/elements and the purpose of each data element.
- Error handling, exceptional conditions and recovery behaviour where applicable.
- Interface contracts and dependencies needed to construct and test the component.
- References to planned/related WP.15 Software Components and test coverage in WP.19.

Do not force every component to have every subsection. Detail must be sufficient for construction and test within the programming environment; applicability and depth depend on the component.

### 3.5 Design decisions, constraints and unresolved matters
- Significant decisions and their rationale.
- Design constraints imposed by requirements, environment, interoperability, performance, security or operational context.
- Assumptions, dependencies, unresolved questions and risks.
- Explicit links to approved Change Requests where a significant requirement/design change requires controlled change.
- Identify items needing further design before construction; do not present unresolved design as approved.

### 3.6 Verification, approval and baseline references
- Verification scope/criteria and reference to WP.23 Verification Record.
- Review findings, defects/corrections and re-verification references.
- Designer approval evidence required by SI.03.05 and Analyst approval evidence required for test cases/procedures under SI.03.08; keep the authority for Software Design approval distinct from test-case approval.
- Exact design revision incorporated into the Project Repository under SI.03.09.
- Traceability Record revision and links to requirements, design elements, test cases and procedures.

The document records references and evidence; it does not claim a verification or approval occurred merely because a field is present.

## 4. State and evidence model

| ISO WP.16 state | Proposed evidence to associate |
|---|---|
| `verified` | Identified Software Design revision reviewed against the baselined Requirements Specification; correctness, feasibility, consistency and requirement-to-design traceability checked; findings corrected or dispositioned; WP.23 Verification Record and re-verification references available. |
| `approved` | Explicit approval of the identified Software Design revision by the role/authority specified by the applicable SI.03 task and project governance; approval date and evidence linked; exact approved revision is identifiable and retrievable. |

This evidence mapping is an AISDF proposal to make the ISO states auditable; it is not additional wording from Table 28. SI.03.05 specifies verification and approval of Software Design by DES. Do not assume that a repository commit, reviewer comment, AI-generated assessment or an approval field alone establishes the required human/role decision.

## 5. Representation proposal

Preferred logical representation: **one controlled `.fdocument` Software Design** containing the document-control information, structured narrative, design decision records, interface/component descriptions and embedded or linked graphical design material where supported.

- Use textual sections for rationale, constraints, interfaces and detailed component descriptions.
- Use graphical information where it communicates structure, relationships, flows, data models or program structure more clearly.
- Diagrams, prototypes, flow charts, entity-relationship diagrams and pseudo-code are examples explicitly contemplated by Table 28; they are not all mandatory and no single notation is prescribed.
- If a diagram or prototype is stored as an external asset, maintain a stable identifier, version/revision, relationship to the design section and a controlled reference. Preserve asset references and verify round-trip behaviour before using Formora image/asset features.
- A separate `.fspreadsheet` may be considered later for large interface/component catalogues only if it improves management without fragmenting the authoritative design. The file-type decision remains changeable under the approved AISDF file-type policy; this proposal does not lock it permanently.

## 6. Cross-Work-Product controls

- **WP.13 Requirements Specification:** authoritative requirements; WP.16 references stable requirement IDs and does not silently redefine requirements.
- **WP.15 Software Components:** actual related code units are developed from the detailed design; WP.15 records implementation identity/mapping, not design authority.
- **WP.14 Software:** integrated software item; WP.16 is not source code or an executable deliverable.
- **WP.19 Test Cases and Test Procedures:** SI.03.06 develops integration test cases/procedures based on requirements and approved design; test definitions remain in WP.19.
- **WP.21 Traceability Record:** authoritative mapping of requirements to design and test cases/procedures; update under SI.03.02/.04/.07/.08 as applicable.
- **WP.23 Verification Record:** records verification execution and findings; WP.16 links evidence and does not replace the record.
- **WP.11 Project Repository:** stores approved Software Design, verified test cases/procedures and updated traceability under SI.03.09.
- **WP.03 Change Request:** significant changes requiring controlled change are initiated/evaluated through the applicable process; WP.16 change history links the request and resulting revision.
- **WP.05 Implementation Environment:** relevant design/construction tools and environment are referenced where needed, but WP.16 does not redefine the tool inventory.
- **WP.17 Software Product:** includes the applicable approved Software Design as part of the uniquely identified and consistent product set.

## 7. Formora constraints and implementation readiness

The adopted Formora specification revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft for Core, Document, Spreadsheet, Repository and Collaboration Extension. This proposal therefore treats Formora as a candidate document representation, not as proof of supported design-authoring features.

- Do not assume native diagram editors, drawing/shape models, embedded prototype execution, cross-document links, spreadsheet relational integrity, workflow, signatures, access control or audit capabilities unless separately demonstrated.
- If graphical content is stored as images/assets, follow the adopted external-image asset contract and preserve project-relative asset references; verify that the actual Formora Application can display/edit/round-trip them before relying on that workflow.
- Keep stable IDs for requirements, design elements, components, interfaces and decisions in the content itself; validate references externally if the file format/application does not enforce them.
- Preserve unsupported/unknown content and asset references; do not perform lossy conversion or rewrite.
- No Formora Application capability or ISO conformity is claimed by this logical design.

## 8. Open design decisions for later implementation

1. Which architectural views and modelling notations are useful for the consuming Project; Table 28 does not mandate a notation.
2. Which performance, security, database, interface, error-handling and recovery topics apply based on actual requirements and risks.
3. The design-element/component/interface ID convention and level of decomposition.
4. Whether diagrams/prototypes are embedded, external assets or separately controlled Work Products, subject to verified Formora capability.
5. Which design elements require detailed design and how construction/test sufficiency is reviewed.
6. Project-specific roles/authority and evidence requirements for `verified` and `approved`, retaining SI.03.05's stated DES approval responsibility.
7. How design revisions and significant changes are baselined and linked to WP.03, WP.11 and WP.21.

## 9. Explicit exclusions and approval boundary

This proposal does not approve a Project-specific architecture or technology selection, design for a particular software product, generated `.fdocument`/ `.fspreadsheet`, production template/prototype, diagramming or Formora Application capability, source code, build/deployment design, migration, or ISO conformity/certification.

**Approval record:** User approved this logical WP.16 Detailed Design on 2026-12-29. Approval scope and exclusions are recorded in `decisions/work-product-template-approvals.md`. Production artifacts and implementation remain subject to the approved TDS and Formora readiness gates.
