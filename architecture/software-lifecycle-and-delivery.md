# AISDF Software Lifecycle and Delivery Architecture

**Status:** Proposed — design baseline for User review; not yet an active Project execution policy.
**Scope:** Project-based Delivery, SaaS, and Managed Service.
**Foundation:** ISO/IEC 29110-5-1-2:2025, with conditional AISDF extensions.

## 1. Purpose

This document defines the proposed lifecycle architecture through which AISDF supports software development, delivery, transition, operation, support, change, and exit. It establishes one common Core and selectable delivery variants rather than separate frameworks.

The architecture is a design-level specification. Detailed process tasks, role definitions, Work Product schemas, workflow states, quality criteria, and Formora `.fdocument` / `.fspreadsheet` structures are specified separately. This document does not claim ISO conformity or certification.

## 2. Governing principles

1. **ISO-preserving Core:** retain traceability to all applicable ISO/IEC 29110-5-1-2:2025 main-body clauses, PM/SI activities and tasks, roles, Work Products, tool considerations, and Annexes A–E. Do not remove or weaken baseline elements.
2. **One Core, multiple delivery variants:** Project-based, SaaS, and Managed Service share the same Core lifecycle and governance.
3. **Conditional extension:** add controls and Work Products when triggered by delivery responsibility, risk, contract, regulation, architecture, or customer needs.
4. **Tailoring is explicit:** applicability decisions record rationale, evidence, impact, authority, and review point. Not-applicable decisions never erase Framework mappings.
5. **Human authority:** AI may analyze, prepare, execute delegated work, and recommend; approval and acceptance remain with explicitly authorized humans or customer representatives.
6. **Evidence over document count:** each gate is satisfied by relevant, traceable evidence; avoid creating duplicate documents where a controlled Work Product can carry the evidence.
7. **Lifecycle continuity:** software product completion, customer acceptance, operational readiness, ongoing service, and service exit are distinct states and decisions.
8. **Proportionality:** extension depth scales with risk and contractual/operational obligations; a small project is not forced to adopt a full service-management system when no such service is provided.

## 3. Architecture model

```mermaid
flowchart TD
    CORE[ISO-preserving AISDF Core: PM + SI + shared governance] --> TAILOR[Tailoring and Applicability Assessment]
    TAILOR --> PB[Project-based Delivery]
    TAILOR --> SAAS[SaaS Service Variant]
    TAILOR --> MS[Managed Service Variant]
    PB --> EXT[Conditional Extension Catalogue]
    SAAS --> EXT
    MS --> EXT
    EXT --> GATES[Lifecycle Quality Gates and Evidence]
    GATES --> OUT[Delivery Acceptance / Operational Readiness]
    OUT --> SUPPORT[Support, Change and Service Review when applicable]
    SUPPORT --> EXIT[Transition, Handover or Service Exit]
```

### 3.1 Core lifecycle

The Core retains the ISO Project Management (PM) and Software Implementation (SI) process model. The following lifecycle stages are an AISDF coordination view over that base, not a replacement or renumbering of ISO processes:

| AISDF lifecycle stage | Main intent | ISO relationship |
|---|---|---|
| 1. Initiate and govern | Establish agreement, project plan, scope, roles, risks, quality and configuration controls | PM process |
| 2. Discover and define | Understand stakeholder needs, requirements, constraints and acceptance criteria | SI requirements tasks; PM planning/control |
| 3. Architect and design | Define software architecture and detailed design; address relevant quality attributes | SI design tasks |
| 4. Build and integrate | Construct software, manage configuration and integrate components | SI construction/integration tasks |
| 5. Verify and validate | Review and test the product against requirements and design; manage defects and evidence | SI testing/verification/validation tasks; PM quality control |
| 6. Assemble and prepare delivery | Assemble and baseline the product; verify delivery instructions and maintenance documentation | SI.06; PM configuration and delivery preparation |
| 7. Deliver and close | Deliver according to agreed instructions, support customer acceptance, record closure/acceptance | PM.04 Project Closure |
| 8. Operate and support | Provide ongoing service and support when contracted or owned by the provider | Conditional Support Process; Annex A SS.01–SS.03 |
| 9. Change, evolve and exit | Govern production changes, larger enhancements, transition, data return and retirement | Annex A PCM for production changes; larger changes governed as PM/SI projects; AISDF extensions for exit |

The stage names are intentionally descriptive. Detailed task specifications must preserve the original ISO identifiers and ordering where applicable.

### 3.2 Delivery variants

#### A. Project-based Delivery

**Default responsibility boundary:** the provider develops and delivers a defined software product/release; the customer normally operates it after acceptance. Actual responsibility is governed by the agreement.

Expected tailoring focus:
- delivery scope, delivery instructions, release identification and product baseline;
- user, operation and maintenance documentation appropriate to the product;
- installation/configuration and environment information when deployment is in scope;
- migration, rollback and recovery planning when data or customer environments are changed;
- customer acceptance criteria, acceptance evidence and unresolved-item disposition;
- knowledge transfer, ownership transfer, warranty period and support boundary;
- optional post-delivery support, with SLA and applicable Annex A controls where the provider continues to provide service.

Customer acceptance does not automatically mean that every optional warranty or support obligation has ended. The agreement defines those boundaries.

#### B. SaaS Service Variant

**Default responsibility boundary:** the provider operates the service and remains accountable for the service obligations it has accepted. Customer responsibilities, shared-responsibility controls, and third-party dependencies must be explicit.

Expected tailoring focus:
- service definition, service owner, customer onboarding and service boundaries;
- service levels and service reporting;
- production deployment/release, monitoring, alerting and observability;
- incident response, customer communication and escalation;
- production change control, including emergency change safeguards;
- identity/access, tenant isolation where applicable, security and privacy;
- backup, restore, continuity, capacity and resilience according to service criticality;
- data retention, export, portability, deletion and service termination;
- supplier/cloud dependency and shared-responsibility management.

SaaS operational readiness is a distinct decision from software verification and product assembly. A passing test suite alone does not establish readiness to operate a service.

#### C. Managed Service Variant

**Default responsibility boundary:** the provider operates or manages a customer-specific system/environment within a contracted boundary. The customer may retain ownership of the application, data, infrastructure, accounts, approvals, or some operational controls.

Expected tailoring focus:
- service boundary and customer/provider/third-party responsibility matrix;
- environment, infrastructure, application and data ownership;
- access provisioning, privileged access, approvals and audit trail;
- service levels, operational level agreements and vendor dependencies where applicable;
- monitoring, incident escalation, maintenance windows and customer change approvals;
- backup/restore and disaster recovery responsibilities;
- release/deployment authority and rollback coordination;
- service transition, knowledge transfer, exit and return of customer assets/data.

Managed Service must not be treated as SaaS by default. The contract and responsibility matrix determine which party controls each service component.

## 4. Conditional Extension Architecture

### 4.1 Extension catalogue domains

| Extension domain | Typical activation conditions | Candidate evidence / Work Products |
|---|---|---|
| Deployment and Environment | Provider or project performs installation/deployment, or environments must be controlled | Deployment plan, environment/configuration record, installation/rollback instructions |
| Service Level and Support | Provider has ongoing service/support obligations | SLA, service catalogue/boundary, service review record |
| Incident and Production Change | Provider handles incidents or changes in a live environment | Incident record, production change record, emergency change evidence |
| Operations and Observability | Production service requires monitoring or operational response | Runbook, monitoring/alert specification, operational dashboard/report |
| Security and Privacy | Data, exposure, threat, contract, or law requires controls | Security requirements/risk assessment, access record, security test/evidence, privacy records |
| Advanced Testing | Product risk, complexity, contract, or quality targets require expanded testing | Expanded test strategy, automation/performance/security test evidence |
| Accessibility | Applicable user needs, contract, policy, or regulation | Accessibility requirements and evaluation evidence |
| Data Management and Migration | Data conversion, retention, sensitive data, or migration is in scope | Data mapping, migration/reconciliation plan, retention/deletion evidence |
| Continuity and Recovery | Availability or recovery obligations exist | Backup/restore procedure, recovery objectives and test evidence, continuity plan |
| Performance and Capacity | Measurable performance, scale, latency, or capacity obligations exist | Performance requirements, test results, capacity model/report |
| Compliance and Audit | Regulatory, contractual, or customer audit obligations exist | Compliance mapping, control evidence, audit response record |
| Third-party and Cloud | External providers or managed dependencies are material | Supplier register, responsibility matrix, dependency/assurance evidence |
| Transition and Exit | Service handover, provider change, or termination is possible/in scope | Transition plan, knowledge-transfer record, data export/return, access revocation, decommission record |

These are AISDF candidate extension domains, not a claim that every listed artifact is required by ISO. ISO Annex B, C, D and E remain explicitly mapped to their relevant extension domains; their informative status is preserved.

### 4.2 Applicability classification

Each extension and each conditional control is classified per Project:

- **Baseline:** required by the applicable ISO main-body baseline or another explicitly adopted mandatory requirement.
- **Required by condition:** triggered by an applicable contract, law, regulation, service responsibility, risk threshold, or architecture condition.
- **Selected:** deliberately adopted as a project quality practice even when not externally mandated.
- **Not applicable:** trigger conditions are absent; rationale and impact are recorded and approved at the designated authority level.

Avoid using a single generic `optional` status for controls that are contractually or legally mandatory. Record the source of obligation.

### 4.3 Tailoring assessment record

The Project tailoring assessment should capture at least:

| Field | Meaning |
|---|---|
| Element ID and source | Stable AISDF/ISO/extension identifier and source reference |
| Applicability | Baseline, required-by-condition, selected, or not-applicable |
| Trigger/source | ISO clause, law/regulation, contract, customer need, risk, or architecture |
| Rationale and impact | Why the decision applies and what residual risk remains |
| Required activities/evidence | Tasks, Work Products, records and acceptance criteria |
| Accountable owner | Role/person accountable for completion |
| Approval authority | Human authority required to accept tailoring or residual risk |
| Dependencies | Related requirements, controls, Work Products and gates |
| Review trigger | Lifecycle gate, material change, incident, contract change, or periodic review |

Tailoring is revisited when scope, architecture, data classification, delivery responsibility, service level, regulation, or risk materially changes.

## 5. Quality gates and lifecycle decisions

Gates coordinate decisions and evidence; they do not replace ISO task acceptance criteria or create automatic approval by AI.

| Gate | Applies to | Minimum evidence intent | Decision |
|---|---|---|---|
| G1 Requirements Baseline | All | Agreed scope, requirements, constraints, acceptance criteria, traceability and known assumptions | Authorize design/build baseline |
| G2 Architecture and Design Readiness | All | Design reviewed; material risks, interfaces, data, security/privacy/accessibility and operational needs addressed or tailored | Authorize construction/integration |
| G3 Verification and Validation Exit | All | Planned verification/validation evidence, test outcomes, defect disposition, traceability and residual-risk decision | Accept product quality for assembly/release consideration |
| G4 Release and Delivery Readiness | All | Product baseline, release identification, delivery instructions, required user/operation/maintenance documentation and applicable deployment/rollback materials | Authorize delivery or operational-readiness assessment |
| G5 Customer Acceptance | Project-based; also customer-facing SaaS onboarding/contract acceptance where defined | Agreed acceptance evidence, deviations/open items, handover and acceptance record | Customer/authorized representative accepts defined deliverable or milestone |
| G6 Operational Readiness | SaaS and Managed Service; Project-based only when provider deploys/operates | Service ownership, runbooks, monitoring, access, support coverage, SLA/OLA, incident/change/release, backup/restore and continuity evidence as applicable | Authorized service owner approves production operation |
| G7 Service Review | Ongoing service variants | SLA/service outcomes, incidents, changes, problems, risks, customer feedback and improvement actions | Continue, correct, or escalate service |
| G8 Transition / Exit | Service termination, provider transfer, or agreed project handover | Data return/export, knowledge transfer, asset/configuration handover, access revocation, retention/deletion and decommission evidence as contracted | Accept transition/exit and close obligations |

A Project may combine review meetings or evidence packages, but must retain distinct decisions where customer acceptance and operational readiness have different authorities or consequences.

## 6. Role and authority model

The existing ISO role model remains the base. AISDF may conditionally assign specialist responsibilities without requiring a unique person for every role.

| Responsibility area | Candidate role | Accountability boundary |
|---|---|---|
| Project governance | PM | Project plan, coordination, risk, status, closure and customer acceptance support |
| Business needs and requirements | BA | Elicitation, analysis, validation and requirement traceability |
| Architecture and design | SA | Architecture, technical decisions, interfaces and design quality |
| Construction | DEV | Implementation, integration and technical evidence |
| Verification/validation | QA or designated reviewer | Test strategy/execution, quality evidence and defect disposition |
| Service ownership and levels | Service Manager / Service Owner | Service definition, SLA, service review and escalation |
| Production reliability | Operations / SRE | Monitoring, runbooks, availability, capacity, recovery and operational response |
| Security/privacy | Security or Privacy Specialist | Specialist risk/control advice and evidence where applicable |
| Release/deployment | Release / Deployment Manager | Release coordination, deployment authorization and rollback coordination |

Role assignment does not itself grant approval authority. The Project authority matrix identifies who may accept requirements, approve designs/releases, accept residual risk, authorize production changes, accept deliverables, and approve service exit. Where independence is required, the author cannot be the sole reviewer/approver.

## 7. Work Product and traceability architecture

Maintain a single ISO-to-AISDF Work Product crosswalk and extend it with AISDF-specific artifacts. Each Work Product definition should identify:

- stable identifier, canonical name and source (ISO clause/task/role/work-product or AISDF extension);
- purpose, scope, lifecycle stage and applicability conditions;
- accountable owner, creator, reviewer and approver responsibilities;
- required inputs, outputs, content and quality/acceptance criteria;
- related requirements, decisions, risks, tasks, tests, releases and other Work Products;
- status/baseline/change governance owned by AISDF/Project processes;
- evidence required at relevant gates and retention expectations;
- applicable Formora type (`.fdocument` or `.fspreadsheet`) only where the adopted Formora specification supports the needed structure.

Formora remains the primary native collaboration format under the existing AISDF decisions. This architecture does not define new Formora XML elements, attributes, schemas, formulas, or lifecycle semantics. If a required structure is not supported by the adopted Formora specification, record the limitation and resolve it through a separately governed interoperability/specification decision; do not invent a format extension.

Traceability should connect, as applicable:

`Stakeholder Need → Requirement → Design Element → Implementation / Configuration → Test Case → Test Result / Defect → Release Baseline → Delivery / Acceptance → Incident or Change → Follow-up Release / Exit Evidence`.

## 8. Service process relationship to ISO

ISO/IEC 29110-5-1-2:2025 Annex A is informative and describes a Support Process that can be added to the Basic profile. Its SS.01 Service Level Management, SS.02 Incident Management, and SS.03 Production Change Management are the principal ISO reference points for ongoing support.

AISDF should map service extensions to these identifiers when adopted, while clearly distinguishing:
- ISO main-body PM/SI baseline requirements;
- Annex A informative Support Process guidance selected for the Project;
- additional AISDF controls for monitoring, reliability, security, continuity, supplier management, service transition and exit.

Larger enhancements or changes that constitute a new/expanded software project should be governed through the applicable PM/SI project processes, not treated as routine incident resolution or an uncontrolled production change. Emergency production changes still require defined authorization, testing proportional to urgency/risk, evidence and post-change review.

## 9. Lifecycle governance and change triggers

Reassess applicability and gates when any of the following materially changes:
- scope, requirements, architecture, interfaces or deployment topology;
- data classification, personal/sensitive data use, or data residency;
- delivery model or customer/provider/third-party responsibility;
- SLA, availability, recovery, support hours or customer commitments;
- security threat, incident severity, audit finding or regulatory obligation;
- major release, migration, supplier/cloud provider, or service termination.

The human authority matrix determines who approves the changed tailoring, residual risk, release, production change, acceptance or exit. AI must surface the impact and prepare evidence, not infer approval.

## 10. Implementation sequence

1. Approve or revise this architecture proposal.
2. Build the complete ISO-to-AISDF process/role/Work Product crosswalk.
3. Define the extension catalogue with activation rules and minimum evidence.
4. Define role catalogue and responsibility/authority matrix.
5. Define task specifications, workflows, states and gate transition rules.
6. Define Work Product specifications using supported Formora structures.
7. Validate through at least one Project-based case and one service case (SaaS or Managed Service), then revise using evidence.

## 11. Open specifications

The following are intentionally not fixed here:
- numeric risk scoring and thresholds;
- detailed service-level metric catalogue and SLA templates;
- precise RACI for each customer/provider/cloud responsibility pattern;
- exact workflow states, transition permissions and approval routing;
- detailed Work Product schemas and Formora structures;
- regulatory control catalogues by jurisdiction/industry;
- detailed warranty, support, enhancement and major-change contract boundaries.

These require separate specifications and, where relevant, Project/customer decisions.

## 12. Source and interpretation notes

- ISO/IEC 29110-5-1-2:2025: main-body PM process (including PM.04 Project Closure), SI process (including SI.06 Software Product Assembly), role and Work Product descriptions, and informative Annexes A–E.
- Annex A Support Process: informative guidance; not represented here as a mandatory main-body requirement.
- Annexes B–E: retained as reference/extension inputs; detailed activation and mapping remain to be specified.
- Existing AISDF foundation and architecture documents remain authoritative for human authority, ISO preservation, Project tailoring, Formora collaboration, and Framework/Project workspace separation.
