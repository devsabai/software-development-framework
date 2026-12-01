# Requirement Engineering — Process Specification

RE-PRC-001 | v0.1.0 | Draft — Pending Review | Phase 05
Authoring source: docs/modules/requirement-engineering/PROCESS_SPECIFICATION.md (versioned snapshot; authoring files not required at runtime). See installed README.md and RULES.md.
Decisions: DEC-034, DEC-040–043. ISO/IEC 29110-5-1-2:2025 SI.02 is the main reference, not a standalone ISO RE process. RE-Pxx are Framework identifiers.

> Packaged design snapshot. Original design statements about implementation availability are historical. Current capabilities and restrictions are in README.md, AI.md and VALIDATION.md. Process defaults remain draft; no actual approval/issued automation.

## 1. Purpose and boundary

Translate actual stakeholder needs into clear, traceable, verified, validated and controlled requirements. Work is iterative and event-driven, independent of PM/SA/test Modules. RE owns product requirements and their evidence, not project schedule/budget/commitments, design, code or test execution. PM task or plan input may be supplied by Human or external source; absent PM installation does not block RE draft work. Missing real agreement, authorization or source evidence must be recorded as a gap, not fabricated. No full SI outcome or Basic profile conformity claim.

## 2. Roles and authority

| Role | Responsibility | Approval |
|---|---|---|
| Customer (CUS) / authorized representative | Confirms needs, agreed scope and intended product behavior | Customer validation and material requirement change |
| Analyst (AN), mapped to BA when appropriate | Elicits, analyzes and maintains specification | Requirements technical review/approval within mandate |
| Technical leader (TL) | Advises feasibility, technical consistency and verification | Technical review as applicable |
| Contributors/users | Provide context, scenarios and feedback | No implied customer approval |
| AI assistant | Drafts, clarifies, analyzes, proposes checks, edits authorized records and publishes views | No independent verification authority or customer sign-off |

Based on relevant §7.3 / Table 6 roles; BA and AI mapping are Framework extensions. Solo role combinations must be documented; do not claim independent review absent actual independence. Project sets delegation: routine drafts, clarification tracking, format changes and agreed edits may be delegated; approved requirement changes, baselines, external disclosure and destructive operations require applicable Human authority. Explicitly record actor/role, scope, decision, revision set, timestamp and actual evidence. AI suggestions are not stakeholder statements.

## 3. Process catalog

| ID | Process | Trigger / inputs | Result | ISO anchor / origin |
|---|---|---|---|---|
| RE-P01 | Establish product context | New/existing product, agreement, stakeholder evidence | Context, boundaries, role mapping, open questions | §5.2, SI.02.01–02; Framework intake |
| RE-P02 | Elicit needs | Human discussion, source documents, users | Need statements, sources, assumptions, clarifications | SI.02.02 |
| RE-P03 | Analyze and specify | Needs, constraints, existing records | FR/NFR, business rules, acceptance criteria, priorities, SRS candidate | SI.02.02, WP.13; Framework representations |
| RE-P04 | Trace requirements | Agreement/needs, specification | Requirements-side trace record | SI.02.03, WP.21 partial |
| RE-P05 | Verify specification | Candidate requirements, trace, product context | Review findings, corrections, technical review evidence | SI.02.04 |
| RE-P06 | Validate with customer | Verified candidate, intended needs | Customer decision and validation record | SI.02.05, WP.22 |
| RE-P07 | Baseline and communicate | Approved revision set, trace, evidence | Controlled requirements baseline and communicated version | SI.02.08 (RE subset), SI.O2 |
| RE-P08 | Control requirement change | Requested change, baseline and current evidence | Impact analysis, decision, candidate/revised approved baseline | SI.O6/O7 partial; SI.02.04–05 conditional change; Framework workflow |
| RE-P09 | Maintain and publish | Authorized record/template change | Current SRS/register/trace outputs, validation and history | ARC-006; §7.4.3 repository intent |

Conditional user documentation SI.02.06–07 and corresponding portion of .08 are outside pilot; where contract requires it, record gap/external evidence. Remaining SI design, construction, integration/testing and assembly are outside RE. SI.02.01 planning/task assignment context is not a new RE task manager.

## 4. Process execution details

### RE-P01 — Context and adoption
Read existing product context, agreements and authorized sources. Identify stakeholders, scope boundaries, constraints, existing requirements and missing evidence. Confirm who can validate product needs. Adopt existing IDs or explicitly map legacy records; do not duplicate or invent provenance. If no formal agreement, draft context/needs for Human review and record entry-condition gap. Owner: analyst/customer input.

### RE-P02 — Elicitation
Capture actual need statements, source/actor, business goal and context; distinguish evidence, assumptions, AI suggestions and unresolved questions. Ask focused questions on ambiguity, conflicting objectives, omitted actors, error cases or constraints. Do not infer stakeholder approval from silence. Candidate need may stay draft until clarified. Source: SI.02.02.

### RE-P03 — Analysis and specification
Translate confirmed needs into uniquely identified requirements with clear statement, type, rationale, source and acceptance conditions where meaningful. Cover functional behavior and relevant quality attributes/constraints; unknown thresholds stay open, not invented. Analyze feasibility with actual technical inputs, conflicts, scope and dependencies. Business rules, priority and acceptance criteria are Framework representations; select method-neutral structure, user story/use case optional. Preserve independent record identity; SRS derives from records and authoritative contextual sections. Owner: AN, TL/customer consulted. Source: SI.02.02 and WP.13.

### RE-P04 — Trace
Link source needs/agreement evidence to requirements using stable IDs or external citations where appropriate. Record missing source or coverage gap. Optional foreign ID associations never require PM/SA/test installation; verify target only when explicitly authorized and relevant. Requirements-side trace does not establish complete lifecycle traceability or test coverage. Source: SI.02.03 and partial WP.21.

### RE-P05 — Technical verification
Review specification against source and product context for correctness, clarity, completeness relative to known scope, consistency, contradictions and testability. Check trace and identify unresolved inputs; record pass/fail/pending with evidence, reviewer role and revision. Correct authorized drafts and re-review changed revisions. AI can assist with analysis/checklists but does not impersonate analyst/TL sign-off or claim organizational independence. Significant change to commitments goes to RE-P08; propose impact to management authority without modifying PM. Source: SI.02.04.

### RE-P06 — Customer validation
Present exact candidate revision set, scenarios/acceptance criteria and unresolved findings. Customer/authorized representative confirms intended needs or requests correction; capture actual decision and evidence. Technical verification alone does not establish validation. Significant issues/change proposals route back to analysis/change control; no approved claim until actual authority. Source: SI.02.05.

### RE-P07 — Baseline and communicate
Select approved requirement revisions and relevant trace/verification/validation evidence; freeze snapshot through controlled repository history with immutable revision references and retained files. Check required review and approval evidence; record communication/delivery to relevant stakeholders. Baseline does not mean implementation complete. Missing required conditional user documentation remains a documented gap; no false full SI. Source: SI.02.08, SI.O2.

### RE-P08 — Requirement change and impact
Record proposal, reason, initiator, affected requirement IDs/revisions, alternatives and source evidence. Assess semantic, technical, acceptance, cost/schedule impacts based on available facts; request input where needed. For material changes obtain actual authorized approval; customer-affecting changes require customer decision. Apply approved candidate revision only, preserve old baseline, re-verify/re-validate relevant changes before new baseline. Rejected/deferred requests preserved. PM may be informed by ID/proposal; no auto-update of schedule/tasks or mandatory cross-module service. Source: SI.02.04–05 conditional change initiation and relevant SI.O6/O7; workflow details Framework extension.

### RE-P09 — Repository and publishing
Use canonical Markdown metadata and domain content; preserve source/review history. Determine affected SRS, requirement register and trace views. Regenerate configured HTML/XLSX/DOCX from same frozen snapshot and project template; verify semantics and revision before claiming current publication. If renderer unavailable or validation fails, retain source and prior issued exports; mark affected outputs pending/stale. No independent editing of generated formats, automatic import, or external disclosure. No background synchronization guarantee. Source: repository intent §7.4.3 and ARC-006 extension.

## 5. Lifecycle and baseline proposal

| Entity | Proposed states | Transition constraints |
|---|---|---|
| Need | draft → clarified → confirmed; rejected | Actual source/authority for confirmation |
| Requirement working revision | draft → in-review → verified → validated → approved | Verification and validation evidence distinct; approved requires authorized decision; revisions invalidate applicable prior review when content changes |
| Baseline | candidate → approved → superseded | Approved snapshot immutable; only approved revision set and required evidence |
| Change | proposed → assessed → approved/rejected/deferred → applied → verified | Only authorized scope; new baseline after required re-review |
| Requirement disposition | active / deprecated / retired | Explicit decision and rationale; retain prior history/ID |

These are Framework states, not ISO exact states. Project can map terminology but must distinguish draft, verified, validated, approved and baselined evidence. Publication health is separate. An approved revision may be included in multiple baselines; status alone cannot represent membership. Working revision may coexist with approved baseline without modifying it. No requirement approval means code/testing completed.

## 6. Iterative workflow

```mermaid
flowchart TD
  A[Human need or change] --> B[Inspect sources and authority]
  B --> C[Clarify and analyze]
  C --> D[Draft or revise candidate]
  D --> E[Trace and verify]
  E -->|Findings| C
  E -->|Reviewed| F[Customer validation and approval]
  F -->|Correction or pending| C
  F -->|Approved| G[Baseline approved revisions]
  G --> H[Publish selected outputs and verify]
  H --> I[Report outcome or stale outputs]
  I --> A
```

Draft-only tasks can end after authorized edits and publishing draft views; approval/baseline are not required for all routine work. For change to baseline, begin RE-P08 before applying commitment. Human approval always scoped to actual revision.

## 7. Artifact/output candidates and validation

| Source group | Proposed derived views |
|---|---|
| Product context + needs + requirement records | Requirements Specification HTML/DOCX, structured register XLSX, Mermaid models when useful |
| Needs/requirement references and evidence | Trace matrix HTML/XLSX/DOCX as configured |
| Verification/validation evidence | Review report HTML/XLSX/DOCX |
| Change proposals and baseline records | Change history and baseline report as configured |

Exact fields, IDs, mappings and format selection follow Artifact Specification. Requirements specification WP.13, trace WP.21 (partial), validation WP.22 and verification evidence are design inputs; not a claim all standard work products or attributes fulfilled. Check unique IDs, sources, revision, statement quality, trace consistency, required role decisions, baseline integrity, output parity and stale status.

## 8. Pilot acceptance scenarios (unexecuted)

| ID | Scenario | Expected |
|---|---|---|
| RE-V01 | RE-only project | Capture and review requirements from direct evidence, no PM dependency |
| RE-V02 | Ambiguous need / unknown NFR threshold | Clarification recorded; no invented target |
| RE-V03 | Conflicting requirements | Record review findings and resolve before approval |
| RE-V04 | AI draft without customer decision | Draft/verified as supported, never claim validated/approved |
| RE-V05 | Authorized baseline | Exact revisions and actual evidence preserved |
| RE-V06 | Change approved requirement | Impact/decision and new revision, previous baseline immutable |
| RE-V07 | Unavailable foreign ID | Local requirement work continues; no automatic foreign operations |
| RE-V08 | Changed requirement with multiple outputs | Consistent current outputs or explicit pending/stale status |
| RE-V09 | Existing records or new AI session | Adopt/resume without duplicate truth or lost history |
| RE-V10 | Project-specific role/template/method | Required semantic evidence retained |

## 9. Review and open items

Draft process groups and lifecycle are proposed, not approved Project policy. Need artifact fields and exact ISO work product/task coverage, authority rules, template/output mappings, validator and AI entry point. Conditional documentation and full SI traceability remain explicit gaps. No actual RE Module implementation or testing. No licensed task tables reproduced.

Revision: 0.1.0 initial draft.
