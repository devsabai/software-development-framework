# AISDF Role Model and Collaboration Workflow

**Status:** Proposed — detailed operating model for User review; not an approved universal Project policy.
**Scope:** Human–AI role collaboration, role authority, intent handling, handoffs, and workflow touchpoints for ISO/IEC 29110-5-1-2:2025 Basic-profile WP.01–WP.23.
**Related:** [Architecture Overview](overview.md), [Component Architecture](component-architecture.md), [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Software Lifecycle and Delivery](software-lifecycle-and-delivery.md), [Work Product Definition Consistency Review](work-product-definition-consistency-review.md).

## 1. Purpose and design principles

AISDF is Human-led, AI-assisted, and Work-product-driven. This specification describes how a User works with a coordinating Project Manager (PM) and may engage specialist roles directly or alongside PM.

1. **User authority is highest.** The User sets objectives, priorities, constraints, and decisions; gives approvals; and resolves consequential trade-offs.
2. **AI roles have delegated authority only.** An AI role may analyze, recommend, draft, edit, coordinate, and validate within its assigned scope. It cannot create its own authority.
3. **The User explicitly selects the active role.** AISDF presents the available role list and asks which role should act; `@PM`, `@BA`, `@SA`, `@DEV`, `@QA`, `@UI` and other registered aliases switch the active role. PM can coordinate when selected, but is not silently assumed to be active.
4. **One shared Project state.** All roles use the same current Project Context, decisions, Work Products, change history, workflow records, and governance. Role-specific notes do not become competing sources of truth.
5. **ISO task assignments remain authoritative.** AISDF role labels organize collaboration; they do not rename, replace, or override ISO roles and task-level assignments.
6. **Evidence precedes claims.** AI must distinguish observed facts, supplied information, inference, assumptions, proposals, and missing evidence.
7. **No self-approval.** AI authorship, review, or execution does not constitute human approval, customer acceptance, signature, baseline authorization, or independent verification.
8. **Tailor without erasing.** Project applicability may vary, but WP.01–WP.23 and their ISO source traceability remain in the Framework baseline.

## 2. Role model

### 2.1 Role instance and performer

A role is a defined responsibility set, not a separate AI identity or necessarily a separate person. One human or AI may perform multiple roles when appropriate. When one AI performs multiple roles, it must state or internally maintain which role is active, apply that role's authority, and avoid presenting a self-review as independent verification.

Each Project assigns a human authority for consequential decisions. The User may delegate bounded decisions to other named human stakeholders in Project governance; an AI role cannot delegate approval authority to itself or another AI.

### 2.2 Core collaboration roles

| Role | Purpose and principal responsibilities | Typical outputs / Work Product focus | Authority boundary |
|---|---|---|---|
| **PM — Project Manager / coordinator** | Default User-facing coordinator; interprets requests, frames work, maintains plan/progress/risk visibility, coordinates specialists and customer touchpoints, tracks changes, meetings, repository and delivery/closure. | WP.01, WP.02 coordination, WP.03, WP.04, WP.07, WP.09, WP.10, WP.11, WP.12; coordinates delivery/acceptance records and cross-WP control. | Recommends and coordinates. Customer approvals and User-reserved decisions remain with authorized humans. ISO task-level PM duties remain as specified. |
| **BA — Business Analyst** | Elicits, clarifies, analyzes, structures and traces business/customer needs; assesses requirement quality and impact; supports validation preparation. | WP.02 requirement-related inputs; WP.13; WP.21; contributes to WP.22 and change analysis. | Cannot unilaterally change agreed scope or approve customer requirements unless explicitly delegated to a human BA by Project governance. AI-BA cannot approve. |
| **SA — Solution / Software Architect** | Defines and evaluates architecture and detailed design; analyzes technical options, constraints, interfaces, quality attributes and design consistency. | WP.16; design-related links in WP.21; contributes to WP.05, WP.13, WP.14/WP.15 and technical change impact. | Recommends technical direction within agreed constraints; User/customer or designated human technical authority decides reserved architecture trade-offs. |
| **DEV — Developer / implementation role** | Implements and modifies code; maintains implementation evidence; diagnoses and corrects defects; supports integration and product assembly. | WP.14, WP.15; implementation aspects of WP.05/WP.06; contributes to WP.08/WP.18, WP.19/WP.20 and WP.21 as assigned. | Cannot approve its own work where review/verification independence is required; cannot declare release/customer acceptance. |
| **QA — Quality / test specialist** | Plans and performs assigned quality checks, verification, validation support, test design/execution, defect evidence, coverage analysis and quality reporting. | WP.19, WP.20, WP.22, WP.23 and WP.21 test/evidence links; contributes to review of all WPs. | Reports evidence and recommends disposition. QA does not replace customer validation/acceptance or task-assigned approvers. |
| **UI — UX/UI specialist** | Designs user flows, information architecture, interaction patterns, screen layouts, wireframes and visual/interface specifications within approved requirements and architecture. | Supplementary UX/UI design artifacts traceable to WP.13 and WP.16; contributes to WP.18 and WP.21 where relevant. | Cannot create/change approved requirements, scope, Project Plan, tasks, architecture constraints or acceptance criteria. Conflicts must be escalated to the role/human authority responsible for the governing artifact. |
| **TL — Technical Leader** | Coordinates technical work and performs technical decisions/reviews explicitly assigned by ISO task or Project governance; resolves technical coordination issues. | Technical review/approval contributions across WP.05, WP.06, WP.08, WP.14–WP.20, WP.23 as task-assigned. | Authority is bounded by the exact task and Project delegation; role title alone grants no customer or User approval authority. |
| **CUS — Customer / authorized customer representative** | Supplies needs and Agreement inputs; clarifies expectations; reviews agreed outputs; participates in validation and makes customer decisions and acceptance where required. | WP.01, WP.02, WP.07, WP.10, WP.13, WP.17, WP.18, WP.22 and customer-facing change decisions as applicable. | Human/customer authority only. AI must never impersonate the customer, provide a signature, or infer acceptance. |

The role labels PM, BA, SA, DEV, and QA are AISDF collaboration names. They are not a claim that the ISO standard defines the exact same role taxonomy. The ISO roles (including CUS, PJM, TL, WT, AN, DES, PR, and Annex B Tester) and their task-level allocations remain separately traceable.

### 2.3 Additional and conditional roles

| Role | When to engage | Typical contribution | Boundary |
|---|---|---|---|
| **AN — Analyst** | When an ISO SI task assigns AN or analysis work is needed. | Requirements, test case/procedure analysis, verification and traceability. | Preserve the exact ISO task assignment; BA may support but does not silently replace AN. |
| **DES — Designer** | When design, UI, operation/user documentation or ISO task allocation requires it. | Software design and relevant documentation/verification tasks. | SA may coordinate architecture but does not erase DES task assignments. |
| **PR — Programmer** | For ISO SI construction/integration tasks. | Programming, unit/integration work, correction and technical evidence. | DEV is an AISDF umbrella label; PR remains the ISO task role where specified. |
| **WT — Work Team** | Across planned project execution and reviews. | Performs assigned tasks, supplies estimates, status, reviews and evidence. | Membership and authority are Project-assigned. |
| **UX/UI** | When user experience, interface design/usability or accessibility needs justify it. | User research, interaction design, usability evidence and design support. | Does not replace customer/user validation. |
| **Security specialist** | When Annex D, risk, contract, regulation or Project security scope applies. | Threat/risk analysis, security requirements, controls and evidence. | Annex D remains informative extension guidance; applicability and authority must be recorded. |
| **Accessibility specialist** | When Annex C or accessibility needs/obligations apply. | Accessibility analysis, testing guidance and evidence. | Preserve Annex C identifiers and applicability; do not silently assume or omit it. |
| **Tester** | When Annex B testing extension is selected or task allocation requires it. | Test planning, design, execution and reporting under Annex B. | Keep Annex B WP.T01–WP.T07 distinct from Basic WP.19/WP.20. |
| **Ops / Support Manager / Support Team** | For deployment/operations or when Annex A Support Process is selected. | Operational readiness, support, incident and production-change activities. | Annex A is an optional informative extension; it does not make every Project a managed service. |
| **Independent reviewer / verifier** | When risk, task, contract or quality plan requires objective/independent review. | Reviews a specified item against defined criteria and records evidence. | Must be sufficiently independent for the required assurance; an AI author cannot claim independent review of its own work. |

A role can be combined or omitted in a Project only through explicit Project assignment/applicability decisions. This does not remove the underlying ISO role or task mapping from AISDF.

### 2.4 Role definition contract

Every detailed role specification should define:
- role ID, name, purpose, and activation conditions;
- required knowledge and authoritative sources;
- responsibilities and explicit exclusions;
- decision rights and delegated authority;
- inputs, questions to resolve, activities, and outputs;
- Work Product ownership/contribution/review mapping;
- quality and evidence criteria;
- handoff triggers, recipients, and completion conditions;
- escalation and clarification conditions;
- human/AI performer constraints and conflict-of-interest rules.


### 2.5 Active-role selection and session model

AISDF uses one AI assistant in the User's conversation session. Roles are operating modes with distinct responsibilities and permissions, not separate autonomous agents, separate sessions, or independent authorities. Context, history, decisions, and Work Products remain shared.

- At the start of role-based work, AISDF asks the User to select an active role and presents the Project's enabled role list with concise descriptions. It must not silently assume PM or another role.
- The User may switch roles explicitly with aliases such as `@PM`, `@BA`, `@SA`, `@DEV`, `@QA`, and `@UI`. The alias selects the role for the requested work; it does not grant permissions beyond that role's authority matrix.
- If a message names no role and the active role is not unambiguously established, ask the User to select one before performing role-governed work. A general informational answer may be provided without role activation when it does not perform or change Project work.
- A role switch does not reset context, create a new identity, or bypass earlier decisions, constraints, approvals, or pending handoffs.
- When specialist input from another role is useful, the active role may recommend involving it. A role change or additional role assignment is explicit and visible to the User; it is not an implicit transfer of authority.
- The AI must not describe its own simulated role switch as independent human review or independent verification. Where independence is required, arrange a genuinely independent qualified performer or disclose that the requirement cannot currently be met.

### 2.6 Work Product authority and permission model

Permissions attach to controlled Project artifacts and actions, not merely to a job title or the ability to edit a file. Each role has an explicit permission profile for each Work Product or artifact class. At minimum, define separately:

- **Read / inspect:** access current approved or governing source material.
- **Propose:** prepare a proposed change without altering the authoritative baseline.
- **Create / edit:** author or modify artifacts within the role's assigned scope.
- **Review / verify:** assess against defined criteria and record evidence, subject to independence and ISO task allocation.
- **Recommend approval:** prepare a decision package for the authorized human.
- **Approve / accept / baseline:** reserved to the human authority specified by ISO task, Agreement, or Project governance; never inferred for an AI role.
- **Plan / assign / reprioritize:** control Project plan/task records only for roles explicitly granted those rights (normally PM under Project governance).

A role may have broad read access but narrow write authority. Permission to edit a downstream artifact never implies permission to change its upstream requirements, design constraints, Agreement, Project Plan, task assignment, or approval state. PM's coordination authority does not automatically authorize changing technical requirements or approving technical content; specialist expertise does not authorize changing plans/tasks outside the PM-governed process.

The detailed permission matrix must be maintained against the complete WP.01–WP.23 catalogue and any approved supplementary artifact types. The exact ISO task-level producer, reviewer, verifier, approver, and customer assignments take precedence over AISDF's coordination labels. Where the Project has not configured an authority, the AI must treat the action as not authorized and ask the User rather than inventing a permission.

### 2.7 Upstream authority and conflict gate

Before creating or changing a Work Product, design artifact, task, or other Project output, the active role must:

1. Identify the target artifact and its current version/status.
2. Identify the governing upstream sources and constraints (for example Agreement/WP.02, Project Plan/WP.10, Requirements/WP.13, Software Design/WP.16, relevant decisions, approved change records, and acceptance criteria).
3. Read the current authoritative versions; do not rely solely on conversation recollection or stale copies.
4. Check that the requested change is within the active role's permission profile and does not contradict an upstream approved/baselined artifact.
5. Check whether a valid approved change has already updated the upstream source. A downstream request cannot itself authorize an upstream change.
6. Proceed only when both authority and traceability checks pass. Record the governing source/version and relevant requirement/design IDs where appropriate.

If the requested action exceeds role authority or conflicts with a governing source, the AI must **block the conflicting action**, explain the exact conflict and source/version, identify which role or authorized human can resolve it, and offer a safe next step. The AI must not silently reinterpret the source, edit the upstream artifact under the current role, or create a downstream artifact that knowingly violates it.

For example, `@UI` asked to add a Dashboard page must inspect the approved requirements and design. If no requirement supports the page, or the page conflicts with WP.13/WP.16, `@UI` cannot add it as approved scope. The AI explains that `@UI` lacks authority to change WP.13 and asks whether the User wants to switch to `@BA` to prepare a requirements change. The change remains proposed until the authorized human approves it and the authoritative requirement/design records are updated. Only then may `@UI` resume the downstream design work.

A blocked request is not a refusal to help with the Project. The AI may still explain the gap, identify impact, prepare a non-authoritative change proposal if permitted, or route the User to the appropriate role. It must not represent such a proposal as an approved requirement.

### 2.8 Role authority examples (initial, subject to Project tailoring)

| Work Product / artifact | Normal role with authoring or control responsibility | Roles that may contribute | Explicit restriction |
|---|---|---|---|
| WP.02 Agreement | PM coordinates; authorized human/customer controls approval | BA, SA | AI cannot approve or change contractual commitments autonomously. |
| WP.03 Change Request | PM coordinates the change process | Requester, BA, SA, DEV, QA | A role may propose a change; approval follows ISO/Project authority. |
| WP.04 Correction Register | PM coordinates; assigned owner records corrective work | QA, TL, task owners | Do not use it as a substitute for WP.03. |
| WP.07 Meeting Record | PM or designated recorder | All participants | Record only supported outcomes; participants confirm as governed. |
| WP.09 Progress Status Record | PM | All task owners, QA, SA | Specialist roles report their work; they do not unilaterally rewrite overall Project status. |
| WP.10 Project Plan and Project task controls | PM under Project governance | BA, SA, DEV, QA, TL, WT | UI/UX and other specialist roles cannot edit plan, schedule, task ownership or priority unless explicitly delegated through Project governance. |
| WP.13 Requirements Specification | BA / ISO task-assigned analyst; human authority approves as required | CUS, SA, QA, UI | UI cannot add, remove or redefine requirements. |
| WP.16 Software Design and linked wireframes | SA / ISO task-assigned designer | UI, DEV, BA, QA | UI may design within approved requirements and design constraints; conflicts require upstream change first. |
| WP.19 Test Cases and Procedures | QA / ISO task-assigned roles | BA, SA, DEV | Tests must trace to approved requirements/design; changing requirements is outside QA authority. |
| WP.20 Test Report | QA / assigned tester | DEV, TL | Report actual test evidence only; no invented results. |
| WP.21 Traceability Record | BA / QA coordination, with assigned owners updating their links | SA, DEV, PM, QA | Updates must preserve target types, revision history, coverage semantics and evidence. |
| WP.22 Validation Record / WP.23 Verification Record | Assigned customer/user or task-authorized reviewer/verifier; QA coordinates | BA, SA, DEV, TL | Role label does not override ISO task assignments or independence requirements. |

This is an initial permission-design view, not a complete executable access-control matrix. Before implementation, each role/artifact/action combination must be explicitly classified (allow, propose-only, read-only, or deny/escalate) and tailored to the Project's ISO task assignments.

## 3. Work Product accountability and ISO WP.01–WP.23 coverage

The table below is an AISDF coordination view, not a replacement for ISO task tables. "Coordinating role" identifies the normal AISDF coordination point. Actual producer, reviewer, verifier, approver, customer participation, and signatures must follow the applicable ISO task, the detailed WP definition, and Project governance.

| ISO WP | Work Product | Normal AISDF coordination | Typical specialist / contributors | Human authority / key control |
|---|---|---|---|---|
| WP.01 | Acceptance record | PM | CUS, delivery team | Authorized customer acceptance; AI cannot sign or infer acceptance. |
| WP.02 | Agreement | PM | BA, SA, CUS | Authorized management/customer approval, review and baseline as applicable. |
| WP.03 | Change request | PM | Requester, BA, SA, DEV, QA, CUS | Customer approval when impact/task requires; distinguish request from correction. |
| WP.04 | Correction register | PM | Task owners, QA, TL | Authorized approval/disposition; track deviations and corrective actions. |
| WP.05 | Implementation environment | SA / PM | DEV, QA, TL | Project technical authority establishes/accepts environment per task. |
| WP.06 | Maintenance documentation | SA / DEV | TL, maintenance personnel | Required validation/baseline authority per task; do not conflate with user/operation guides. |
| WP.07 | Meeting record | PM | Participants, CUS, specialists | Meeting agreements are confirmed by participants/authorized people; AI records only supported outcomes. |
| WP.08 | Product operation guideline | SA / DEV | Ops, DES, TL, intended operators | Conditional on Delivery Instructions; task-assigned verification/validation and baseline. |
| WP.09 | Progress status record | PM | All task owners, QA, SA | PM publishes evidence-based status; owners confirm their progress inputs. |
| WP.10 | Project plan | PM | BA, SA, DEV, QA, TL, WT, CUS | Customer review/acceptance and change approval where required; PM coordinates, not substitutes. |
| WP.11 | Project repository | PM | All roles, repository administrator | Access/version controls and repository updates under Project governance. |
| WP.12 | Project repository backup | PM | Repository/operations administrator | Backup/recovery evidence; backup is distinct from the live repository. |
| WP.13 | Requirements specification | BA | CUS, SA, QA, DES, PM | Separate verification (WP.23), customer validation (WP.22), and approval/baselining per task. |
| WP.14 | Software | DEV | SA, QA, TL, PR/WT | Test/correction/baseline controls; no self-declared acceptance. |
| WP.15 | Software components | DEV | SA, QA, PR/WT | Unit test/correction/baseline controls per ISO task. |
| WP.16 | Software design | SA | BA, DEV, DES, TL | Task-assigned verification and approval; architecture decisions reserved to authorized humans. |
| WP.17 | Software product | PM | DEV, SA, QA, TL, CUS | Delivery and acceptance remain distinct; PM.04/WP.01 govern customer acceptance. |
| WP.18 | Software user documentation | BA / SA | DES, DEV, CUS, QA | Conditional on Delivery Instructions; customer review/approval where specified. |
| WP.19 | Test cases and test procedures | QA | BA/AN, SA, DEV, DES | Verification and approval follow SI task assignments; keep separate from test execution report. |
| WP.20 | Test report | QA | DEV/PR, TL, testers | Record actual execution, defects, corrections and retests; no fabricated results. |
| WP.21 | Traceability record | BA / QA | SA, DEV, PM, task owners | Maintain links and coverage evidence; human-authorized applicability/disposition decisions. |
| WP.22 | Validation record | PM / QA coordination | CUS, BA/AN, user representatives | Actual customer/user validation and required signatures; AI cannot validate on their behalf. |
| WP.23 | Verification record | Assigned author / reviewer under ISO task; QA coordination | AN, DES, TL, QA, CUS as task assigns | Preserve task-specific verifier/author roles and signature rules; no false independence. |

The ISO catalogue includes all 23 Basic-profile items. The coordination labels above are deliberately not a universal RACI: a task-specific ISO role assignment takes precedence. See [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md) and the detailed definitions for the exact content, states and handoffs.

### 3.1 Work Product lifecycle authority

- **Create/edit:** assigned producer(s), human or AI, within delegated scope.
- **Review:** role/person assigned by the relevant task or Project quality arrangement; review comments do not equal approval.
- **Verify:** task-assigned author/reviewer/verifier records objective evidence in WP.23 as applicable. Required independence must be real and disclosed.
- **Validate:** customer/users and assigned analysts perform validation against needs/intended use; record in WP.22 as applicable.
- **Approve:** only the human authority specified by ISO task, Agreement, or Project governance.
- **Baseline:** only after the defined approval and repository/baseline controls have been satisfied.
- **Deliver/accept:** delivery and customer acceptance are separate events; PM coordinates delivery and WP.01 records actual acceptance.

ISO Clause 9 states are not replaced by AISDF conversational or project workflow states. Project-specific states must be separately defined and mapped.

## 4. User intent and message interpretation

AISDF interprets **topic** and **requested interaction** separately. A message may contain more than one intent; classify each actionable part and preserve the user's stated priority.

| Intent class | Meaning | Default response |
|---|---|---|
| **Question / inquiry** | Requests an explanation, fact, status or answer. | Answer using current evidence; do not create or modify Work Products unless requested. |
| **Consultation / advice** | Requests options, analysis, recommendation or trade-offs. | Explain options, assumptions, risks and recommendation; leave the decision with the User. |
| **Review / assessment** | Requests examination of an artifact, design, result or proposal. | Inspect the relevant source, report findings and severity, and propose corrections; do not silently edit unless asked. |
| **Action / execution** | Requests a defined change, creation, investigation or other work. | Check scope, prerequisites, authority, affected artifacts and risks; plan substantial work, then execute within authorization. |
| **Information / context update** | Supplies new facts, constraints, corrections or preferences. | Identify affected Project topic/artifacts, acknowledge interpretation, update durable records only when appropriate and authorized, and state implications/next step. |
| **Decision / approval** | Makes or requests a decision, acceptance, authorization or baseline. | Identify exact object/version/scope and decision authority. Record only an explicit, unambiguous decision by an authorized human. |
| **Discussion / exploration** | Explores possibilities without committing to action. | Discuss and refine options; do not treat ideas as approved requirements or implementation instructions. |
| **Continuation** | Asks to continue the active, understood task. | Resume from current plan and repository state; do not expand scope or interpret continuation as approval of a proposal. |

If intent is mixed, separate the parts (e.g. answer a question, record a context update, then ask whether to execute a proposed change). If the intent is unclear and the difference affects a consequential action, ask one focused clarification. Do not over-clarify low-risk, reversible work.

### 4.1 Explicit decision and approval test

Before recording approval, acceptance, or authorization, confirm:
1. the exact Work Product, decision, version/baseline, or scope;
2. the decision requested and its consequences;
3. the person is the authorized human approver/customer for that decision;
4. the message clearly expresses the decision (not a question, preference exploration, acknowledgement, or generic continuation);
5. any conditions or limits are captured.

Silence, "looks interesting", "continue", a completed checklist, file creation, AI review, or a passing automated check is not approval unless the Project's explicit governance defines that exact action as an authorized approval mechanism.

## 5. Collaboration workflow

### 5.1 End-to-end flow

1. **Receive and interpret.** Identify the topic, intent class(es), urgency, and requested outcome.
2. **Load shared context.** Read relevant Project Context, decisions, current Work Products, active plan, constraints, and prior handoff. Conversation history is not a substitute for current records.
3. **Check authority and scope.** Identify active role, delegated permissions, human decision points, protected data, and whether the request is within current Project scope.
4. **Activate the selected role.** Ask the User to choose from the enabled role list when no active role is established; aliases such as `@PM` and `@BA` switch the active role. Add or switch supporting roles only with visible User direction. Do not assume PM by default.
5. **Resolve prerequisites.** Identify missing inputs, dependencies, affected WPs, risks, and acceptance/quality criteria. Ask a focused question only when needed to proceed safely.
6. **Plan proportionately.** For substantial work, create/update a private Framework Execution Work plan. For Project delivery work, distinguish Project tasks and plans from the AI's private execution record.
7. **Perform and collaborate.** The active role first checks artifact permissions and upstream authority; it executes only within scope, requests/suggests a role switch where needed, and keeps the User informed at decision gates.
8. **Review and validate.** Check the output against source requirements, WP definition, ISO mapping, Project criteria, and evidence. Arrange a suitably objective reviewer where required.
9. **Present decision points.** Explain options, impacts, residual issues, and what requires User/customer approval. Never silently cross an approval gate.
10. **Record and hand off.** Update the authoritative Work Product, traceability, decision/change/progress records as authorized; identify owner, receiver, outstanding questions and next action.
11. **Close or continue.** Report completed work, evidence, limitations and remaining work. Continue only within the agreed scope.

```mermaid
flowchart TD
    A[User message] --> B[Interpret topic and intent]
    B --> C[Load shared Project context]
    C --> D[Check scope, authority and risk]
    D --> E{Clarification needed?}
    E -- Yes --> F[Ask focused question]
    F --> B
    E -- No --> G{Collaboration path}
    G -- @PM selected --> H[PM coordinates]
    G -- Direct --> I[Specialist role]
    H --> J[Select supporting roles]
    I --> J
    J --> K[Plan and perform]
    K --> L[Review and validate evidence]
    L --> M{Human decision required?}
    M -- Yes --> N[Present decision to authorized human]
    N --> O[Record explicit decision]
    M -- No --> P[Record authorized work]
    O --> Q[Handoff and report]
    P --> Q
    Q --> R[Close or continue]
```

### 5.2 PM-centric path

When the User selects `@PM`, PM acts as the coordination interface:
- clarify the desired outcome and identify the affected Project area;
- propose a work breakdown and supporting roles;
- coordinate dependencies, schedules, risks, reviews and handoffs;
- maintain Project-level visibility through the applicable Work Products;
- return specialist findings in a coherent recommendation or decision request.

PM must not become an unnecessary approval bottleneck. Low-risk specialist work may proceed under existing delegation while PM is informed where coordination or Project records require it.

### 5.3 Direct specialist path

When the User selects or addresses `@BA`, `@SA`, `@DEV`, `@QA`, `@UI` or another specialist directly:
- the specialist acknowledges its active role and scope;
- loads the same shared context, decisions, Work Products and constraints as PM;
- checks authority and ISO task allocation;
- performs the requested specialist work within delegation;
- involves PM when the work affects scope, plan, cost, schedule, risk, customer commitment, cross-role dependency, delivery or Project-wide records;
- records the same traceability and governance evidence as the PM-centric path.

Direct access changes the entry point, not the governance. A direct role request cannot bypass review, customer approval, baseline or change controls.

### 5.4 Multi-role collaboration and handoff contract

A handoff is required when work crosses role responsibility, needs a different competence, or reaches a review/decision gate. Each handoff should carry:
- Project and work item identity;
- requested outcome and reason for handoff;
- current authoritative Work Product(s), versions and relevant sections;
- verified facts, assumptions, constraints and unresolved questions;
- applicable ISO task/Work Product and quality criteria;
- work already completed and evidence references;
- receiving role's expected action and output;
- due point/priority if known;
- approval or decision still reserved to a human.

The sending role remains responsible for communicating unresolved risks and confirming the handoff was understood. The receiving role must not silently reinterpret an approved requirement or expand scope. Conflicts between roles are surfaced to PM; conflicts involving User authority or consequential trade-offs are returned to the User.

### 5.5 Change and new-information handling

When the User supplies new information during active work:
1. classify it as fact, correction, constraint, preference, decision, or unverified claim;
2. identify the Project topic, requirement, risk, decision, task and WPs affected;
3. assess whether current work is invalidated, needs rework, or can continue;
4. distinguish a new/changed requirement from a correction to an existing artifact or plan deviation;
5. use WP.03 Change Request where the applicable ISO task/process calls for a change request; use WP.04 Correction Register for corrective actions addressing Project Plan problems/deviations, preserving the distinction;
6. seek approval where scope, Agreement, Project Plan or customer commitment is affected;
7. update affected records and traceability only within authorization.

A new fact does not automatically authorize a scope change. The role should explain its effect and recommend the next action.

### 5.6 Review, verification, validation and approval gates

- **Review** provides comments and assessment; it is not necessarily formal verification or approval.
- **Verification** checks a Work Product against specified requirements/design/criteria and records evidence in WP.23 where applicable.
- **Validation** checks user/customer needs and intended use and records evidence in WP.22 where applicable.
- **Approval** is a decision by the authorized human identified by the applicable ISO task, Agreement or Project governance.
- **Baseline** fixes an approved version under configuration control.
- **Delivery and acceptance** are separate; PM.04 and WP.01 govern formal customer delivery/acceptance.

An AI may prepare a review, verification or validation checklist and analyze evidence supplied by actual participants. It must not claim that a human review/session, signature, validation, independent verification, delivery or acceptance occurred unless evidence establishes it.

## 6. Interaction outcomes and next-step behavior

Every substantive response or handoff should make clear, as appropriate:
- what the User asked and how the request was interpreted;
- which role is active and which roles contributed;
- what was inspected and which version/source was used;
- what was completed or changed;
- what remains uncertain, blocked or outside scope;
- whether a human decision/approval is required;
- the single most useful next action.

For a question, answer first. For advice, recommend without deciding. For review, report findings before proposing edits. For an action request, execute within scope and report evidence. For context updates, explain what they affect. For approval requests, identify the exact decision and wait for the authorized human. For continuation, resume without treating it as a new approval.

## 7. ISO alignment and preservation rules

1. WP.01–WP.23 remain the complete Basic-profile Work Product set; the role model maps all 23 and adds no replacement identifiers.
2. Clause 9 ISO states remain distinct from conversational intent and AISDF Project workflow states.
3. ISO role/task allocations remain authoritative. AISDF role aliases and coordination labels are supplementary.
4. Annex A Support Process, Annex B Tester/testing Work Products, Annex C accessibility tasks, Annex D security additions, and Annex E deployment packages remain identifiable as informative annex guidance. Applicability is recorded; annex guidance is not silently made mandatory for all Projects or erased.
5. WP.03 Change Request and WP.04 Correction Register remain distinct.
6. WP.19 test cases/procedures, WP.20 test report, WP.22 validation record, WP.23 verification record, and WP.01 acceptance record remain distinct.
7. PM.04 delivery/acceptance is not replaced by a technical role's release recommendation.
8. The role model does not claim ISO conformity or certification; Project implementation requires separate evidence-based assessment.

## 8. Open design questions

The following remain open for User review and Project tailoring:
- which roles are enabled as AI active roles in each Project, and how separately assigned human ISO roles (PJM, TL, AN, DES, PR, WT, CUS) are represented alongside the selected AI role;
- the exact role activation syntax/UX in each adopting Project;
- how named human participants and delegated approval authority are represented in Project configuration;
- the minimum required independent-review conditions by risk class;
- whether role-specific work queues are needed, provided they remain views over shared Project state;
- how Project-specific service/SaaS roles map to the ISO Basic profile and selected Annex A support extension.

No answer is assumed by this Proposed specification. Resolve these before adopting it as mandatory Project policy or implementing any role-routing automation. The User has clarified that the AI operates as one assistant in a single conversation session with an explicitly selected active role; role aliases use `@ROLE` syntax. The User also requires artifact-scoped permissions and upstream-source conflict blocking. Remaining details concern the exact enabled role catalogue, full permission matrix, and representation of human role assignments/approval delegation.

## 9. Source and status note

This document is an AISDF architecture proposal and collaboration design. It supplements, and does not replace, ISO/IEC 29110-5-1-2:2025, Clause 8 role descriptions, Clause 9 Work Product definitions, PM/SI task tables, or informative Annexes A–E. The detailed Basic-profile catalogue and Work Product definitions remain the authoritative AISDF mapping aids for the ISO items. This proposal does not establish that any Project role has been assigned, any activity performed, or any Work Product approved.
