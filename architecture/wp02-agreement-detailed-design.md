# WP.02 Agreement — Controlled Detailed Template Design

**Status:** Proposed — pending User review and approval  
**ISO baseline:** ISO/IEC 29110-5-1-2:2025 (EN), Table 14; Clause 5.2; PM process outcomes; PM.01 and PM.02 tasks  
**Formora working baseline:** devsabai/formora-spec revision 0faf93b2399b5705e21fbabd488e5371fdce557f (Core 1.0.0 Draft; Document 1.0.0 Draft)

## 1. Purpose and authority

WP.02 Agreement is the controlled description of the work to be done related to software development. It is provided by the Customer (internal or external) and is an input to Project Management. The Agreement is the entry basis for planning and the source against which the Project Plan and later software requirements are related.

This design preserves the ISO WP.02 identity and applicable states approved, reviewed, and baselined. These are not Formora collaboration states and must not be inferred from file existence, a Git commit, an AI-generated draft, or a typed name.

## 2. ISO source baseline

### 2.1 Table 14 — Agreement (printed p.39; PDF p.47)

ISO describes WP.02 as “Description of work to be done related to software development.” It may include:

- Product description: purpose and general customer requirements.
- Scope description: what is included and what is not included.
- Objectives of the project.
- List of Work Products to be delivered to the Customer (deliverables).
- Signatures of the Customer and Project Manager.

The applicable states are approved, reviewed, and baselined. The Table 14 list is expressed as “may include”; applicability and completeness must be assessed for the Project rather than treating every optional item as universally mandatory.

### 2.2 Process use and control

- Clause 5.2 (printed p.11; PDF p.19) states that the project agreement is documented, approved by VSE management and baselined before project start.
- Clause 5.3 / PM process description (printed pp.12–14; PDF pp.20–22) describes the Agreement as a Customer input to PM; the Project Plan is developed according to it and reviewed/accepted by the Customer. Changes affecting the Agreement are subject to Customer approval.
- PM.01.01 (printed p.15; PDF p.23): PJM/TL review the approved Agreement for the development cycle. Its notes state the Agreement is an entry condition and has been approved and baselined by VSE management before project start.
- PM.01.02 (printed p.15; PDF p.23): PJM/CUS define Delivery Instructions using the Agreement; these list the Work Products to be delivered as specified in the Agreement.
- PM.01.12 (printed p.17; PDF p.25): product description, scope, objectives and deliverables from the approved Agreement are added to the Project Plan.
- PM.01.14 (printed p.17; PDF p.25): Customer reviews and signs the Project Plan, checking that it matches the Agreement.
- PM.01.16 (printed p.18; PDF p.26): approved Agreement and Project Plan are stored in the Project Repository as baselined; changes to baselined Agreement and Project Plan are done by approving Change Requests.
- PM.02.02 note 3 states that a Change Request affecting the Agreement should be negotiated by Customer and PJM and refers to PM.02.04. Table 2 identifies PM.02.04 as a work-team review and PM.02.05 as a Customer review; PM.02.05 explicitly records agreements between Customer and PJM and says a change request affecting the Customer should be negotiated to reach acceptance of Customer and PJM. PM process outcome PM.O3 states that Change Requests impacting the Agreement are approved by the Customer. Preserve this source cross-reference as printed and validate its interpretation during Project tailoring rather than silently correcting the ISO text.
- Clause 5.3 baseline description (printed p.12; PDF p.20) identifies the requirements baseline as traceable to the Agreement approved by VSE management.

## 3. Proposed logical structure

The Agreement should be a single controlled .fdocument with the following sections. The order is a design proposal, not an ISO-mandated section sequence.

### 3.1 Document control and agreement identity

- Agreement title and unique Agreement ID.
- Version/revision identifier and document date.
- Customer organization/unit and authorized representative.
- Provider/VSE organization and authorized representative; identify the Project Manager responsible for the Agreement process.
- Project name/identifier and related contract/procurement reference where applicable.
- Document status/evidence references for review, approval and baseline events.

Formora Document root has a required UUID v4 identity and Core metadata. These do not replace the human-governed Agreement ID, revision, parties or approval evidence. Do not invent custom root attributes or metadata fields not defined by the pinned specification.

### 3.2 Product description

- Product / software / service description at the level needed to describe the agreed development work.
- Purpose and intended business or operational outcome.
- General Customer requirements and high-level needs.
- Intended users or stakeholder groups where relevant to defining the agreed work.
- Context, interfaces or operating context only where relevant to the agreed scope.

Detailed, uniquely identified and verifiable software requirements are elaborated in WP.13; WP.02 retains the Customer's general requirements and the agreed basis from which WP.13 is derived.

### 3.3 Scope and boundaries

- Included software, services, deliverables, activities or capabilities.
- Explicit exclusions and items not included.
- Project or delivery boundaries and dependencies that materially constrain the agreed work.
- Assumptions and constraints necessary to interpret the scope.
- External responsibilities/dependencies where they affect what work is included or excluded.

### 3.4 Project objectives

- Agreed objectives and intended outcomes.
- Measurable success conditions or target outcomes where agreed.
- Priority or ordering where agreed and relevant to scope.

### 3.5 Deliverables / Work Products

- List each agreed Work Product/deliverable with stable identifier, name/description, delivery form or version expectations where known, and applicability/conditions.
- Identify software, documentation, components, data, service handover or other items when they are agreed deliverables.
- Record explicit exclusions to prevent assumptions that an item is included.
- Keep the authoritative delivery list aligned with the Delivery Instructions prepared under PM.01.02; Delivery Instructions may further specify sequencing, releases, media and delivery requirements without silently changing the Agreement.

For traceable repeated entries, prefer individually identified list items or headings rather than relying on Formora table row/cell identity; Document 1.0 does not make table rows/cells addressable.

### 3.6 Responsibilities and working arrangements (AISDF supporting content)

- Customer responsibilities, inputs, decisions and approvals.
- Provider/VSE and Project Manager responsibilities.
- Other agreed stakeholder or third-party responsibilities.
- Communication, review and decision channels only to the extent agreed.

This section supports clarity of the work agreement; it must not imply that the ISO Table 14 list mandates a full RACI or that an AI role has human approval authority.

### 3.7 Constraints, assumptions and applicable terms (AISDF supporting content)

- Agreed technical, operational, regulatory, security, accessibility, service or procurement constraints where applicable.
- Assumptions, dependencies and conditions on which the Agreement relies.
- Applicable contract, statement of work or policy references and precedence where explicitly agreed.

Do not invent legal clauses or infer contract terms. Where a separate signed contract governs, reference the authoritative instrument and identify which source controls each obligation.

### 3.8 Review, approval and baseline evidence

- Review record: reviewer, role/authority, date, reviewed revision, comments/disposition and resulting revision.
- Approval record: Customer and authorized VSE management approval evidence required by applicable governance; capture the Project Manager signature where required by the Agreement/Project arrangement and Table 14.
- Baseline record: exact approved Agreement revision, repository location/reference, baseline identifier/date and change-control linkage.
- Retain the exact signed/approved artifact and authoritative signing/approval evidence.

reviewed, approved, and baselined remain distinct ISO states/events. The exact evidence source and sequencing must be defined by the consuming Project's governance. A Formora text field, Collaboration Extension author descriptor, Suggestion state, Git commit, or typed name is not by itself proof of identity, authority, signature or approval.

### 3.9 Change history and related Work Products

- Revision/change summary with reason and authorized Change Request reference.
- Links/references to WP.03 Change Request, WP.10 Project Plan, WP.13 Requirements Specification, PM.01 Delivery Instructions, and relevant contract/decision records.
- Identify which Agreement revision is the source for each requirements baseline and Project Plan revision.

Changes to a baselined Agreement must follow approved Change Request control; do not silently overwrite the baseline.

## 4. Cross-WP and process boundaries

| Item | WP.02 Agreement responsibility | Boundary |
|---|---|---|
| WP.10 Project Plan | Supplies agreed product description, scope, objectives and deliverables. | WP.10 plans tasks, estimates, resources, schedule, risks, version control and Delivery Instructions; it must match the Agreement. |
| WP.13 Requirements Specification | Supplies general Customer requirements and agreed product/scope context. | WP.13 analyses and elaborates software requirements; it is not a duplicate Agreement. |
| WP.03 Change Request | Agreement changes are initiated/evaluated and negotiated/approved through applicable change control. | WP.03 records the requested change and decision; approved change updates the controlled Agreement and related baselines. |
| Delivery Instructions | Agreement identifies the agreed deliverables. | PM.01.02 defines detailed delivery instructions with Customer; do not use it to silently expand or remove agreed deliverables. |
| WP.01 Acceptance Record | Agreement identifies what is expected to be delivered. | WP.01 records receipt and Customer acceptance at project closure; Agreement approval is not delivery acceptance. |

## 5. Formora Document 1.0.0 mapping and limitations

Pinned source reviewed read-only at revision 0faf93b2399b5705e21fbabd488e5371fdce557f; extensions/document/1.0.0/specification.md identifies Document 1.0.0 as Draft.

| Proposed content | Supported Document construct | Mapping notes / limits |
|---|---|---|
| Major sections | doc:section with doc:heading | Use headings for navigable structure; assign stable IDs to headings/paragraphs that must be referenced. |
| Narrative descriptions | doc:paragraph and inline content | Suitable for purpose, requirements, scope, objectives, responsibilities, constraints and explanatory text. |
| Included/excluded scope and deliverables | doc:list / doc:list-item | Individually identified list items can support references; avoid depending on row/cell identity. |
| Summary matrices | doc:table | Table structure is supported, but rows/cells are not addressable in Document 1.0. Use only for presentation, not stable item identity or traceability targets. |
| Related Work Products / contract references | Supported generic references/cross-references to addressable elements | External file/system reference conventions must be defined by the Project; do not invent URI semantics. |
| Review/approval/baseline evidence | Narrative sections and references to authoritative external evidence | Document spec does not define digital signatures, identity assurance, authorization, audit or approval semantics. |
| Revision metadata | Core metadata plus explicit document-control content | Core metadata is not a substitute for Agreement-specific identity, version or governance evidence. |

The Document root requires a UUID v4 id, format-version, core-version-range, Core metadata and a Sections container in the specified order. Optional IDs are assigned to eligible content when it becomes a reference target; existing IDs must be preserved. Only supported Document structures and declared extensions may be used. Unknown extension content/attributes must be preserved.

The Collaboration Extension does not provide human authorization proof: its author is descriptive, and collaboration Suggest/Accept/Reject state is not equivalent to ISO reviewed, approved or baselined. Human approval and signing require the consuming Project's authorized external process/evidence.

## 6. Open design decisions / readiness gates

1. **Parties and approval authority:** consuming Project must identify the Customer representative and VSE management authority, including whether Customer and PJM signatures are both required by the governing contract/process.
2. **External contract precedence:** define which instrument is authoritative if Agreement, contract, purchase order, proposal or statement of work overlap.
3. **Deliverable granularity:** agree how to identify software, service, documentation and non-file deliverables and how the list maps to PM.01.02 Delivery Instructions.
4. **Requirement granularity:** define a practical boundary between general Customer requirements in WP.02 and uniquely identified software requirements in WP.13.
5. **Baseline evidence:** select the repository/baseline mechanism and authoritative approval/signature evidence source; Formora alone does not supply these semantics.
6. **Document layout:** validate section/list/reference patterns against a preservation-capable Formora Reader/Writer and representative human/AI editing before production authoring.
7. **Applicability:** Project-specific security, regulatory, accessibility, service, procurement and other obligations must be assessed; the template must not make applicable mandatory obligations optional.

## 7. Approval boundary

This document is a Proposed logical detailed design for WP.02 and is submitted for User review. It does not approve a production .fdocument, prototype, contract text for any particular Project, Formora Application capability, legal sufficiency, or ISO conformity/certification.
