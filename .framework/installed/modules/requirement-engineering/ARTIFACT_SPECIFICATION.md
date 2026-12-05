# Requirement Engineering — Artifact Specification

RE-ART-001 | v0.4.0 | Approved — design baseline (DEC-044/046/049) | Phase 05
Authoring source: docs/modules/requirement-engineering/ARTIFACT_SPECIFICATION.md (versioned snapshot; authoring files not required at runtime). See installed README.md and RULES.md.
DEC-034, DEC-040–044. Owner approved the artifact design with the three-letter prefix correction; implementation details and validation remain open. Selective ISO-informed mapping; not a standalone ISO RE process or conformity claim.

> Packaged design snapshot. Original design statements about implementation availability are historical. Current capabilities and restrictions are in README.md, AI.md and VALIDATION.md. Process defaults remain draft; no actual approval/issued automation.

## 1. Canonical storage and identity

Default Project-owned root documents/markdown/requirement-engineering/records/, grouped by type with ID.md filenames; adapt existing mapping by approval. One UTF-8 Markdown record per stable ID. JSON metadata envelope follows ARC-004/Core ARTIFACTS; domain fields under metadata. Body narrative only, never duplicate machine-readable facts. Requirements Specification (SRS) is a composition of product context + needs/requirement records; source catalog/selection record defines membership, not a manually edited duplicate requirement table. Optional foreign ID references, no dependency on PM/SA/test Modules. Inputs can come from authorized Human/external evidence.

All type strings prefixed requirement-engineering. Prefixes use exactly three uppercase ASCII letters (DEC-044); check Project-wide IDs and retired IDs before allocation. Unknown values explicit null with gap, no invented agreement or approval. Required keys present; ? means optional. Lifecycle per RE-PRC-001. Exact typed schema implementation deferred.

## 2. Artifact catalog

| Prefix / type | Canonical metadata keys (required unless ?) | Body purpose | Process |
|---|---|---|---|
| CTX / product-context | purpose, scopeIn[], scopeOut[], stakeholders[], constraints[], assumptions[], sourceEvidence[] | product background and missing inputs | P01 |
| NED / need | status, statement, stakeholder, sourceEvidence[], rationale, questions[] | actual stakeholder context | P02 |
| SRS / specification | status, contextId, needIds[], requirementIds[], approvals[] | scope of specification, exclusions, known gaps | P03/07 |
| REQ / requirement | status, disposition, category, statement, rationale, priority, needIds[], sourceEvidence[], acceptanceCriteria[], constraints[], assumptions[], businessRuleIds[], questions[], approvals[] | supplementary scenarios and Mermaid model if useful | P03 |
| BRL / business-rule | status, statement, sourceEvidence[], rationale | domain policy and exceptions | P03 |
| RER / review | kind, subjectRevisions[], participants[], date, location, durationMinutes, checks[], findings[], approvals[] | verification or customer validation evidence | P05/06 |
| REC / change | status, requester, requestedAt, reason, affected[], impacts, criticality, neededBy, decisionEvidence[], implementationEvidence[] | alternatives and disposition | P08 |
| REB / baseline | status, subjects[], approvalEvidence[], snapshotRef, createdFor | selected approved revisions and exclusions | P07/08 |

Traceability is initially a derived view of source needIds, sourceEvidence and optional references; explicit missing/ambiguous relationships are review findings, not an authoritative duplicate trace table. If additional relation types or trace-specific evidence needed later, define owned relation records with explicit semantics; no required foreign record. User stories/use cases optional narrative views, not required separate records. Clarification log uses questions[] on actual need/requirement, not a second authoritative list. Acceptance criteria within requirement by default, stable local criterion key so review evidence can cite REQ ID + revision + criterion key; not implementation test pass.

## 3. Domain field shapes and constraints

CTX stakeholders[] {actor,role}; constraints[]/assumptions[] text with source or unknown rationale; evidence per ARC-007. Need status draft/clarified/confirmed/rejected; stakeholder actual actor or null if draft, source evidence required for confirmed. Questions[] {key,question,status,resolution,evidence}, status open/resolved/deferred, resolution null until known, no silent closure. Requirement status draft/in-review/verified/validated/approved, disposition active/deprecated/retired. Category functional / quality / constraint; quality attributes as optional metadata.qualityAttribute (e.g. performance, compatibility, usability, reliability, maintainability, portability, security) and further project categories, without claiming exhaustive ISO taxonomy. Legal/regulatory and customer-imposed design limits recorded as constraints with source; unknown applicability recorded. Requirement priority low/medium/high/critical (proposed, separate from PM task priority). Each statement clear, uniquely identified, verifiable or assessable; acceptanceCriteria[] {key,condition,method,expected}, method e.g. review/test/inspection/analysis; threshold/unit explicit when relevant, unknown criteria remain pending. No invented measurements. businessRuleIds/needIds are RE-local IDs; validate composition/trace completeness for approved scope. Optional foreign ID in common references never blocks routine RE work. Source requirement lacking actual evidence may remain draft, cannot falsely mark confirmed/approved. BRL status draft/in-review/approved/retired (proposed), approval evidence required for approved in metadata.approvals. SRS status follows requirement working lifecycle; SRS approval and baseline do not automatically approve individual requirement revisions without explicit scope. Review kind verification/validation, checks[] {criterion,result,evidence}, result pass/fail/pending/not-applicable with exclusion rationale; subjectRevisions bind to exact ID/revision/hash. Actual AN/TL review and CUS validation as applicable, not AI self-approval. Changes affected[] and baseline subjects[] same revision pointers as PM; impacts {scope,schedule,cost,technical,operations,documentation,quality}, text/null; proposal references only, no PM write. Approval records bind exact subject set digest; use retained immutable sources, exclude self/approval record from subject hash set. Evidence per ARC-007. Baseline only approved selected revisions + review evidence, retain prior baseline and no in-place update. Review outcome, working state, baseline membership and export health separate. Project policy may map labels/extend fields with constraints. Full semantic rules and migration/adoption pending.

## 4. ISO work product mapping (selective)

Source: ISO/IEC 29110-5-1-2:2025 Clause 9 Tables 14–15, 25, 33–35 and SI.02 Table 6. Original proposed representations, not copies of source field tables.

| ISO anchor / WP | Proposed representation | Limits |
|---|---|---|
| WP.02 Agreement, Table 14; SI.02.02–03 | CTX/NED sourceEvidence linking approved agreement, scope and customer needs | Input can be external; no PM dependency, record absent evidence |
| WP.13 Requirements specification, Table 25; SI.02.02 | CTX + SRS + REQ + NED/BRL: purpose/context, functional behavior, relevant quality attributes, constraints and unique verifiable requirements | Framework classification, priority, local criterion keys are additions; review applicability of other attributes |
| WP.21 Traceability record, Table 33; SI.02.03 | derived need/agreement-to-requirement links, optional known foreign IDs | Partial scope only; full forward/backward design/component/test/result trace deferred |
| WP.23 Verification record, Table 35; SI.02.04 | RER kind verification: session, participants, findings, check results and reviewer evidence against exact revisions | Technical verification not implementation test or customer validation |
| WP.22 Validation record, Table 34; SI.02.05 | RER kind validation: session/check results, actual customer and relevant role decision/evidence | No fabricated approval; distinguish from verification |
| WP.03 Change request, Table 15; SI.02.04–05 | REC: source/reason, affected revisions, urgency and impact/decision, including management impact proposal | No PM write; approval authority recorded |
| SI.02.08, §7.4.3 | REB retained approved requirements revision set and trace evidence | RE subset; conditional preliminary user documentation (SI.02.06–07) and full SI baseline outside pilot |

Source WP.13 states verified/validated/baselined; WP.21 states verified/baselined/updated; WP.22/23 initiated/approved. Framework working states are not one-to-one ISO states. Requirements-side trace aligns SI.02.03, but full WP.21 not claimed. Review of exact conditional tasks, full WP characteristic applicability and conformity remains open.

## 5. Deliverables and affected outputs

| Deliverable key | Sources | Outputs (default proposed) | Update trigger |
|---|---|---|---|
| re-specification | SRS + CTX + selected NED/REQ/BRL | MD canonical records, HTML stakeholder SRS, XLSX requirements+context sheets, DOCX SRS | selected record/membership/template changes |
| re-requirement-register | selected REQ + related needs/rules | MD canonical, HTML table, XLSX, DOCX register | record/membership changes |
| re-traceability | selected SRS/REQ/NED source links and known references | MD canonical, HTML matrix, XLSX, DOCX | source link or scope change |
| re-review | RER + retained reviewed revisions | MD source, HTML, XLSX, DOCX | new review/correction; old issued evidence immutable |
| re-change-baseline | REC/REB + frozen subject versions | MD source, HTML, XLSX, DOCX | new change/baseline or authorized correction |

For current working SRS use working source state label; baseline view uses frozen exact sources, not latest requirement text. XLSX narrative and structured sheets preserve material mapped content; no silent loss of acceptance criteria or constraints. Mermaid models support source narrative, rendered where available with explicit fallback; no duplicate truth. No cross-domain outputs required; optional references may remain unverified. Exact mapping and styles follow ARC-007. Project-approved tailoring may add formats/content, but cannot hide required evidence or invent approval.

## 6. MVP template and validation

First slice: CTX + NED + SRS + REQ fixtures, SRS and requirement-register derived from one snapshot. Create content templates based on keys above, narrative sections for context and open questions; no machine-readable duplicate body facts. Check unique IDs, actual source, membership, required fields, valid criteria keys, trace, review revision binding, approvals, unknown threshold behavior and output parity. Cases include RE-only project, missing foreign ID, change to approved requirement, stale output and template customization. No implementation or actual exported files generated here. Additional artifact templates follow pilot feedback.
