# WP.08 Product Operation Guideline — Controlled Detailed Design

**Status:** Proposed — pending User approval
**Date:** 2026-12-29
**Governing logical design baseline:** `architecture/work-product-template-design-specification.md` revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`
**Formora reference baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Draft specifications)

## 1. Purpose and approval boundary

This document proposes the logical detailed design for AISDF Work Product WP.08, Product Operation Guideline. It translates the approved WP.08 direction into a structured, reviewable design while preserving the requirements and task relationships in ISO/IEC 29110-5-1-2:2025.

If approved, this proposal authorizes detailed design direction for WP.08 only. It does not approve a Project-specific operating procedure, an actual `.fdocument` or `.fspreadsheet`, a production template/prototype, a particular deployment architecture or tool, a Formora Application workflow, or ISO conformity/certification.

## 2. ISO source requirements and task context

### 2.1 Table 20 — Product operation guideline

ISO/IEC 29110-5-1-2:2025 Table 20 (printed p.42; PDF p.50) identifies WP.08 as a Software Implementation work product. It contains the necessary information to install and manage the software. Its characteristics may include:

- Criteria for operational use.
- A description of how to operate the product, including:
  - Operational environment required.
  - Supporting tools and material required (e.g. user manuals).
  - Possible safety warnings.
  - Start-up preparations and sequence.
  - Frequently asked questions (FAQ).
  - Sources of further information and help to operate the product.
- Certification and safety approvals.
- Warranty and replacement instructions.

It is written in terms that personnel responsible for operation can understand.

The applicable WP.08 states are exactly `verified` and `baselined`.

### 2.2 SI.05 task relationships

**SI.05.07 — Document the product operation guideline or update the current guideline.** (printed p.33; PDF p.41)
- Role: PR.
- Input: Software `[verified]`.
- Output: Product operation guideline `[initiated]`.
- Conditional task: develop the guideline if it is listed in the Delivery Instructions.

**SI.05.08 — Verify and obtain approval of the product operation guideline.** (printed p.33; PDF p.41)
- Roles: PR and DES.
- Inputs: Product operation guideline `[initiated]` and Software `[verified]`.
- Verify consistency of the guideline with the Software.
- Validate that the documentation is usable by the intended user to perform the tasks.
- Make corrections until the document is approved by DES.
- Outputs: Product operation guideline `[verified]` and Verification Record `[published]`.
- Results of verification are documented in the Verification Record.

**SI.05.11 — Incorporate software work products into the baseline.** (printed p.34; PDF p.42)
- Role: TL.
- Adds the verified Product operation guideline to the Software Product, with the other applicable software work products.
- Updates the Project Repository.
- The baseline name is defined in the version control strategy.

Preserve task-table labels and transitions separately from the applicable WP.08 states in Table 20. In particular, `[initiated]`, `[verified]`, and repository/baseline incorporation evidence must not be collapsed into a single status field or treated as synonyms for `baselined`.

## 3. Intended users, scope and applicability

### 3.1 Primary audience

The primary audience is the personnel responsible for installing, starting, operating, administering or otherwise managing the software in the operational context defined by the Project. Write procedures in operational language appropriate to those personnel, not as developer implementation notes or end-user feature tutorials.

Depending on the product and service model, the Project may identify separate operator, administrator, service desk, deployment, site reliability, support or customer operations audiences. These are contextual audience categories, not roles imposed by ISO.

### 3.2 Applicability

- Develop or update WP.08 when it is listed in the applicable Delivery Instructions, consistent with SI.05.07.
- Identify the exact software product, release/build and operational context covered by the guideline.
- State whether the instructions cover installation, initial configuration, start-up, routine operation, monitoring, shutdown, recovery or other management tasks; include only tasks relevant to the defined product and audience while retaining the Table 20 characteristic set as applicability prompts.
- If a Table 20 characteristic is not applicable, record the rationale or applicability decision rather than silently deleting the characteristic from the design/template prompts.
- Where Project delivery includes SaaS or Managed Service operations, the Project may tailor operational procedures to service responsibilities, tenancy, deployment topology and support boundaries. Such additions must not remove or weaken the ISO Table 20 content.

## 4. Proposed logical structure

### 4.1 Document control and operational context

- Work Product ID and title: WP.08 Product Operation Guideline.
- Project, product/service, system and release/build identifiers.
- Guideline identifier, revision, status, author/preparer, owner and dates.
- Intended operational audience and responsibilities.
- Scope, operational boundary, supported deployment/service model and environments covered.
- Applicable Delivery Instructions and exact Software baseline/revision.
- Related Work Products, reference documents and change/revision history.

### 4.2 Criteria for operational use

Define the conditions under which the product is considered ready and suitable for operational use, as applicable:
- Supported operational scenarios and intended operating conditions.
- Preconditions, prerequisites and required approvals before installation or operation.
- Required configuration, access, connectivity, capacity or other operational constraints.
- Operational readiness checks and observable success criteria.
- Unsupported conditions, limitations and conditions requiring escalation or suspension of operation.

Do not invent numeric thresholds or service levels. Reference an approved requirement, Agreement, Project Plan, service-level agreement or other authoritative source where the criteria are defined elsewhere.

### 4.3 Required operational environment

Describe or reference the environment required to install and manage the software:
- Environment type and purpose (e.g. production, staging, recovery or customer-managed installation), where applicable.
- Supported platform, infrastructure, runtime, network/connectivity and external dependencies.
- Required configuration and resource assumptions.
- Environment-specific differences and restrictions.
- Dependencies on third-party or customer-managed services.
- Exact version/release applicability and compatibility constraints.

Keep this operational view distinct from WP.05 Implementation Environment, which documents the selected tools for implementation. Reuse authoritative environment inventories/references where possible rather than copying conflicting tool or configuration details.

### 4.4 Supporting tools and materials

Identify the tools and materials required by operators, including user manuals where relevant:
- Tool/material name, purpose and supported version.
- When and by whom it is used.
- Access or acquisition reference and any required permissions.
- Related user/maintenance documentation, runbooks, dashboards, consoles, scripts or approved support resources.
- Dependencies and compatibility constraints.

Do not include credentials, secrets, private keys, tokens or license keys. Reference an approved secure access or secret-management procedure instead.

### 4.5 Safety warnings and operational cautions

- Safety warnings, hazards, precautions, prohibited actions and conditions requiring stop/escalation.
- Severity or classification only where defined by the Project's safety/risk governance.
- Required protective measures, approvals or qualified personnel.
- Clear placement adjacent to the affected procedure.
- Source and applicability of each warning.

Do not invent safety claims or certify safety. If the software is not safety-related, record the applicability assessment without removing the Table 20 prompt.

### 4.6 Installation and start-up preparations

Where installation/start-up is within scope:
- Prerequisites and readiness checks.
- Required installation media/packages and exact version/digest or authoritative source reference.
- Required permissions, approvals and maintenance window, if applicable.
- Pre-installation backup or recovery preparation and rollback reference, where applicable.
- Configuration and environment preparation.
- Dependencies and order constraints.
- Expected results and evidence to confirm readiness.

The guideline should reference authoritative release/package and backup records instead of duplicating their full contents.

### 4.7 Start-up sequence and operational procedures

For each applicable procedure, provide:
- Procedure ID and title.
- Purpose and scope.
- Preconditions, required role/competency and tools/material.
- Ordered steps and decision points.
- Expected/observable result for each critical step.
- Warnings and cautions at the relevant step.
- Verification/health checks and success criteria.
- Failure symptoms, safe stop/rollback guidance and escalation path.
- References to supporting evidence, screens or external authoritative runbooks.

Routine management tasks may include monitoring, routine administration, shutdown/restart, backup coordination, recovery invocation, maintenance windows and incident escalation where these are within the defined operational scope. Do not assume that every product requires every procedure.

### 4.8 Frequently asked questions (FAQ)

Provide concise operator-oriented questions and answers for recurring operational concerns. Each entry should identify the symptom/question, approved answer or action, relevant warning, and source/escalation reference. Do not turn an unverified workaround into an approved operational instruction.

### 4.9 Further information and help

- Support/help channels and responsible support function.
- Escalation conditions and information to provide when requesting help.
- Relevant documentation, knowledge sources and operational contacts or controlled contact references.
- Availability or support hours only where established by an authoritative agreement/service description.
- Known limitations and links to authoritative issue/incident records where applicable.

### 4.10 Certification and safety approvals

Identify applicable certifications, permits, safety approvals or other formal authorizations relevant to installation or operation:
- Approval/certificate name and issuing authority.
- Covered product, version, environment, site or operational scope.
- Validity period, conditions and restrictions.
- Evidence/reference and responsible owner.
- Renewal/expiry or revalidation needs, where known.

If none apply or applicability has not been established, state that explicitly. Do not claim certification or safety approval without verifiable evidence.

### 4.11 Warranty and replacement instructions

Where applicable, explain:
- Warranty coverage and conditions, referencing the authoritative Agreement/contract/warranty terms.
- How to request support, repair, replacement or return.
- Required information, evidence and authorization.
- Replacement prerequisites, compatibility checks and data/configuration preservation considerations.
- Responsibilities, exclusions and escalation route.

Do not invent warranty duration, entitlement or replacement commitments. Where not applicable, record the applicability decision and authoritative basis.

### 4.12 Verification, approval and baseline references

- Identify the exact Software version/revision against which the guideline was verified.
- Record review/verification findings and corrections through the Verification Record (WP.23), following SI.05.08.
- Record DES approval evidence and exact approved guideline revision.
- Preserve the Table 20 applicable state `verified` and subsequent `baselined` state as distinct lifecycle facts.
- Record baseline identity and repository location/revision when incorporated under SI.05.11.
- Maintain revision and supersession history; an update must be rechecked against the relevant Software version and operational context.

A document saved in the repository is not, by that fact alone, verified or baselined. A verification record is evidence of the verification activity, not a substitute for the guideline itself.

## 5. Cross-Work Product boundaries

| Related Work Product | Relationship and boundary |
|---|---|
| WP.05 Implementation Environment | Describes selected implementation tools for the Project; WP.08 describes the environment and tools needed by operational personnel. Reference authoritative facts without conflating implementation and operational environments. |
| WP.06 Maintenance Documentation | Describes the Software Product and development/testing environment for maintenance personnel; WP.08 gives operational installation and management instructions. |
| WP.08 Product Operation Guideline | Operational procedures, criteria, prerequisites, warnings, tools/materials, help, certifications and warranty/replacement guidance. |
| WP.10 Project Plan | Provides Project planning and delivery context; does not replace operational procedures. |
| WP.13 Requirements Specification | May define operational constraints/requirements; WP.08 translates applicable approved requirements into usable operational instructions. |
| WP.17 Software Product | Identifies the delivered/baselined product and applicable Work Products; WP.08 is included when required by Delivery Instructions. |
| WP.18 Software User Documentation | Explains how end users use the software through its user interface; WP.08 is written for personnel responsible for installing and managing the software. |
| WP.19 Software Test Specification / WP.20 Software Test Report | Define and record testing; WP.08 may reference validated operational checks but is not a test specification or test report. |
| WP.22 Validation Record / WP.23 Verification Record | Provide formal validation/verification evidence. SI.05.08 verification results are recorded in WP.23; neither WP.22 nor WP.23 replaces operational instructions. |
| WP.11 Project Repository / WP.12 Project Repository Backup | Store and protect controlled WP.08 revisions; backup/recovery of the repository is not the same as operational backup/recovery procedures for the software. |

## 6. Formora representation and constraints

### 6.1 Candidate representation

- **Primary candidate: `.fdocument`.** The guideline is a structured human-readable operational document containing headings, paragraphs, ordered procedures, warnings, FAQ entries, references and tables where useful.
- No companion `.fspreadsheet` is proposed by default. A separate operational inventory/register should be considered only where its independent lifecycle and authority are clear and it materially improves usability.
- External scripts, packages, binaries, diagrams or evidence remain in their authoritative locations and are referenced; do not embed unsupported payloads.
- File type remains a changeable Design Decision under `decisions/work-product-file-type-policy.md`, subject to representative validation.

### 6.2 Adopted Formora constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 remain Draft at pinned revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Use only defined Document structures for headings, paragraphs, lists, tables and references. Do not invent native operational workflow, approval, signature, certification, warranty, secrets-management or deployment constructs.
- Formora author metadata is descriptive; it is not proof of identity, authority, certification or approval.
- No native Formora Application workflow, access-control behavior, audit trail, secret storage or runtime deployment capability is assumed without independent Application-level evidence.
- Collaboration Suggest/Accept/Reject states are not WP.08 ISO states and do not establish DES approval, verification or baselining.
- Preserve unsupported content and references; do not silently discard information during conversion or round-trip processing.

## 7. Readiness gates and open design decisions

1. Define the operational audience(s), product/release scope and deployment/service context for each Project instance.
2. Determine WP.08 applicability from Delivery Instructions; preserve the conditional nature of SI.05.07.
3. Define operational criteria and identify their authoritative sources; avoid inventing thresholds or commitments.
4. Determine the operational environment, supporting tools/material, safety warnings, start-up procedures, FAQ/help, certification/safety approvals and warranty/replacement applicability.
5. Establish how WP.08 consistency with the exact Software revision and usability for intended operators will be verified under SI.05.08, including DES approval and WP.23 evidence.
6. Define how the exact verified revision is incorporated into the Software Product baseline and Project Repository under SI.05.11; preserve `verified` and `baselined` as separate states.
7. Validate the document with representative operational personnel and realistic operational tasks; retain findings and corrections.
8. Conduct representative Formora Document round-trip/preservation trials before generating production templates.
9. Do not claim an operational procedure is approved, a certification is valid, warranty coverage exists, or a guideline is baselined without the corresponding authority and evidence.

## 8. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.08 only. It will not approve a Project-specific operating guideline, operational procedure, certification or warranty claim, generated `.fdocument`/`.fspreadsheet`, production template/prototype, Formora Application behavior, or ISO conformity/certification.

No production template or prototype is created by this proposal.
