# Project Management — Artifact Specification

PM-ART-001 | v0.4.0 | Approved — design baseline (DEC-044/046/049) | Phase 04
Authoring source: docs/modules/project-management/ARTIFACT_SPECIFICATION.md (versioned snapshot; authoring files not required at runtime). See installed README.md and RULES.md.
DEC-034, DEC-040–044. Owner approved the artifact design with the three-letter prefix correction; implementation details and validation remain open. ISO-informed mapping; no conformity claim. All field choices below are proposed Framework representations, not a verbatim ISO schema.

> Packaged design snapshot. Original design statements about implementation availability are historical. Current capabilities and restrictions are in README.md, AI.md and VALIDATION.md. Process defaults remain draft; no actual approval/issued automation.

## 1. Canonical storage and identity

Default Project-owned root documents/markdown/project-management/records/ (not the Framework authoring docs). One UTF-8 Markdown file per stable record, grouped by type; filename ID.md, e.g. tasks/TSK-001.md. Existing Project mapping takes precedence when explicitly approved. JSON envelope as ARC-004 and Core ARTIFACTS.md; domain fields in metadata. Body headings hold narrative only, not authoritative duplicates of structured fields. No manual master task table. Plan is a canonical context/selection record; complete Project Plan is a derived composition of plan + selected records. Roadmap is a derived milestone/task view, not a second plan database. Use optional ID references for foreign artifacts, never require RE installation.

All catalog types prefixed project-management. (e.g. project-management.task). Prefixes are Project-unique, exactly three uppercase ASCII letters (DEC-044); check existing and retired IDs before creation. The PM/RE review/change/baseline prefixes intentionally differ. Required keys listed below must be present; unknown values null only when meaningful, with gap/reason recorded; no invented estimates, signatures, dates or status. Shared field conventions and output contract are in ARC-007. Fields listed as optional may be omitted. For all records, source evidence and significant state transitions must be traceable. Default lifecycle follows PM-PRC-001, not ISO exact states.

## 2. Artifact catalog and field contract

| Prefix / type | Canonical metadata keys (required unless ? optional) | Body purpose | Process |
|---|---|---|---|
| AGR / agreement | status, customer, projectManager, objectives[], scopeIn[], scopeOut[], deliverables[], approvals[], sourceEvidence[] | context, constraints and actual agreement evidence | P01 |
| PLN / plan | status, agreementId, methodology, objectiveIds[], milestoneIds[], taskIds[], riskIds[], roles[], resources[], qualityStrategy, versionControl, deliveryInstructions[], approvals[] | product context, assumptions and feasibility | P01–03 |
| OBJ / objective | statement, measure, target, status, sourceEvidence[] | rationale and success conditions | P01–02 |
| MLS / milestone | planId, objectiveIds[], targetDate, actualDate, status, completionCriteria[], owner | scope and rationale | P02/04 |
| TSK / task | milestoneId, status, priority, owner, plannedStart, plannedFinish, actualStart, actualFinish, estimateHours, actualHours, estimateDurationDays, estimateCost, actualCost, currency, resourceNames[], dependsOn[], completionCriteria[], evidence[], blocker? | description and implementation-independent notes | P02/04 |
| RSK / risk | status, probability, impact, owner, response, reviewDate, sourceEvidence[] | assessment and follow-up | P02/06 |
| ISS / issue | status, openedDate, targetDate, owner, correction, actions[], followUp, evidence[] | problem, resolution and effectiveness | P04/06 |
| DEC / decision | status, decidedBy, decidedAt, alternatives[], rationale, affectedIds[], evidence[] | decision context and consequences | P05/07 |
| MTG / meeting | date, purpose, participants[], previousId?, agreements[], issueIds[], actionIds[], nextMeeting?, approvals[] | summary and evidence | P05 |
| PRG / progress | asOf, baselineId, actualResults[], deviations[], risks[], metrics[], approvals[] | period narrative; snapshot of measured facts | P04/06 |
| PMC / change | status, requester, requestedAt, reason, affected[], impacts, criticality, neededBy, decisionEvidence[], implementationEvidence[] | options, evaluation and disposition | P07 |
| PMV / review | kind, subjectRevisions[], participants[], date, location, durationMinutes, checks[], findings[], approvals[] | validation/verification evidence | P03/06/08 |
| PMB / baseline | status, subjects[], approvalEvidence[], snapshotRef, createdFor | snapshot rationale and exclusions | P03/07 |
| ACC / acceptance | status, baselineId, receivedDate, deliveredItems[], criteriaResults[], openIssues[], approvals[] | delivery, customer disposition and exceptions | P08 |

AGR may be a locally owned record of externally supplied agreement, not a claim to author/approve the contract; if actual approved agreement absent keep draft/gap. OBJ/MLS/TSK/RSK/ISS are project-controlled work records, not ISO-required independent files. Action items can be TSK records (same task identity); issue actions reference those IDs rather than mirror task status. PRG is an as-of snapshot of observations/measurements, not a second live register. PMV may cover plan validation or verification with kind explicit. External/shared evidence is referenced by actual source locator and exact revision where available. Project-specific roles/priority labels may map to defaults; status semantics and approvals preserved.

## 3. Domain field shapes and constraints

Arrays of IDs contain unique strings; same-domain references validate actual records when required for composition, foreign references remain optional. All record IDs match type prefix; one record per ID. Dates YYYY-MM-DD, UTC timestamps RFC3339; null unknown (not empty string/zero). Hours/cost nonnegative finite numbers, explicit units/currency (no mixed-currency sums). Planned/actual dates and values distinct. estimateDurationDays is elapsed working duration under the declared project calendar, not effort hours; estimateCost/actualCost use currency or null with reason. resourceNames reference uniquely named plan resources. Basic plan totals derive from the selected task values; unknown inputs remain incomplete. Metadata status is the domain status (not publication status). For plan roles/resources use objects {role,actor} / {name,kind,neededFrom,neededTo,training,estimateCost,currency}; dates/actors may be unknown in drafts. Delivery instructions objects {item,version,medium,order,requirements,backupRecovery}; agreement deliverables objects {item,criteria[]}. Objective measure/target text or null (unknown reason). Task priority proposed low/medium/high/critical; status todo/in-progress/blocked/done/cancelled. Milestone status proposed planned/in-progress/achieved/cancelled; achieved requires actual evidence through referenced records and criteria. Task dependency graph must be acyclic; no foreign-module workflow dependencies. milestoneId can be null for unallocated backlog; plan taskIds includes relevant tasks. Milestone objectiveIds reference objectives in same plan; verify planId and list membership. Don't infer progress from estimated hours or percent text; default count completed noncancelled tasks / count noncancelled tasks, label task-count completion; denominator zero = null, not 100%. Metrics objects {name,value,unit,formula,asOf,sourceIds[]}; PRG deviations {subjectId,planned,actual,reason,actionId}; actualResults {subjectId,result,evidence}; risks {riskId,observedStatus,mitigationEvidence}. Risk probability/impact proposed low/medium/high/unknown, no unsupported numeric probability. Issue actions[] and meeting actionIds[] are task IDs; meeting agreements[] text; no fabricated meeting participants.

Change affected[] and review/baseline subject lists use {id,revision,sha256} of actual retained source files. Impact object {scope,schedule,cost,technical,operations,documentation,quality}, text or null with gaps. Review checks[] / acceptance criteriaResults[] = {criterion,result,evidence} (pass/fail/pending/not-applicable; reason for exclusions), findings[] text or linked issue IDs explicitly identified. Approvals[] and evidence shapes per ARC-007; empty in draft, actual sign-off evidence required to claim approved/accepted. Acceptance deliveredItems[] = {item,version,receiptEvidence}; openIssues[] IDs or actual external citations. Baseline snapshots exclude their own manifest and the approval record authenticating that manifest to avoid self-hash; approval evidence binds exact subject set digest. Keep retained historical content; never resolve baseline from latest mutable files. Agreement/plan status, review outcome and baseline approval distinct. Local dates use Project timezone; timezone recorded on policy for schedule display. Detailed full validation and Project policy schema follow implementation; open choices remain reviewable.

## 4. ISO work product mapping (selective field-level design)

Source: ISO/IEC 29110-5-1-2:2025 §6.4.3 and Clause 9, Tables 13–16, 19, 21–23, 34–35, reviewed from Owner's licensed source. Original mapping, not copied task tables. Characteristics in source are guidance, not a fixed mandatory field schema. State labels may differ between task and work-product descriptions; preserve evidence and don't equate a Framework status mechanically with ISO state.

| ISO work product | Framework representation / evidence | Gaps and conditions |
|---|---|---|
| WP.01 Acceptance record, Table 13 | ACC: receipt/date/items/version, criteria result, open issues, actual CUS/PJM evidence | Signature/acceptance method as applicable; mass-market condition §6.4.2.5 |
| WP.02 Agreement, Table 14 | AGR: purpose, scope, objectives, deliverables, source and actual approval | Externally supplied agreement is entry input; no fabricated contract |
| WP.03 Change request, Table 15 | PMC: reason, requester, affected versions, operational/documentation impact, urgency, required date and decision | Evaluation includes cost/schedule/technical impact from PM.O3 |
| WP.04 Correction register, Table 16 | ISS + linked TSK: initial issue, response, accountable person, dates, follow-up and effectiveness | Derived correction register; no duplicated action state |
| WP.07 Meeting record, Table 19 | MTG + DEC/ISS/TSK: purpose, attendees, date/location (body), prior minutes, outcomes, agreements, next meeting and evidence | Sign-off evidence when applicable; no invented attendees |
| WP.09 Progress status record, Table 21 | PRG + baseline and source task/plan snapshots: work/results, resource/effort/cost/time, risk, deviations, PJM evidence | Explicit unknown actuals; metrics need source and date |
| WP.10 Project plan, Table 22 | PLN + AGR/OBJ/MLS/TSK/RSK: context, goals, lifecycle, schedule/dependencies, effort/cost/resources/training, QA tasks, risk, version control, delivery and approval | Composition not independent editable plan table; actual CUS/PJM sign-off |
| WP.11 Project repository, Table 23 | Actual Project Git repository + controlled records, discovery/history and retention | Actual access/backup/retrieval need verification, not a fabricated artifact |
| WP.22 Validation record, Table 34; §6.4.3 | PMV kind validation: participants, session, checklist, results, findings, sign-off evidence | Table 34 lists SI source; PM repository list includes validation. Preserve contextual mapping |
| WP.23 Verification record, Table 35; PM.01.13 note | PMV kind verification: reviewed revision, checks and evidence | PM.01.13 table uses validation output and note mentions verification; retain both roles/evidence where applicable, do not silently reconcile |

ISO §6.4.3 seven listed PM record categories covered in design intent; implementation, exact task-to-field coverage, full conformity and conditional checks not verified. WP.02/11 and verification added for context. No licensed standard text/files included.

## 5. Deliverable compositions

| Deliverable key | Sources | Output formats (default proposed) | Update trigger |
|---|---|---|---|
| pm-project-plan | selected PLN + AGR/OBJ/MLS/TSK/RSK | MD source composition, HTML, XLSX, DOCX | any selected source or template changes |
| pm-roadmap | selected plan/milestones/tasks | MD source records, HTML timeline/table, XLSX schedule, DOCX roadmap | membership/date/status change |
| pm-task-register | selected task records | MD source records, HTML, XLSX, DOCX table | task change/new inclusion |
| pm-progress-report | PRG + referenced baseline/observations | MD source, HTML, XLSX, DOCX | PRG correction/new report; historical as-of snapshot unchanged |
| pm-risk-issue-register | RSK/ISS + linked task action evidence | MD source, HTML, XLSX, DOCX | selected record changes |
| pm-meeting-decisions | MTG/DEC + action refs | MD source, HTML, XLSX, DOCX | selected record changes |
| pm-change-review | PMC/PMV/PMB and actual evidence | MD source, HTML, XLSX, DOCX | selected record changes |
| pm-acceptance | ACC + frozen delivered references | MD source, HTML, XLSX, DOCX | approved new acceptance revision; issued copies unchanged |

For aggregates MD means canonical constituent files; optional generated Markdown view is explicitly derived, never a second authoritative file. Current plan views use working records and state label; approved plan uses frozen baseline selection. No automatic rewrite of issued or historical records. Include all material mapped fields in each format, with workbook narrative sheet where necessary, and derived table/graph fallback. Explicit per-format exclusions require approved mapping and disclosure. Project can add outputs or tailor templates; no other domain dependency.

## 6. MVP template and validation

First slice: PLN + MLS + TSK records and project-plan/roadmap/task-register compositions. Example files in authoring design fixtures; not installed or actual records. Content template required keys and sections above; no duplicate status/date in body. Follow ARC-007 profile; generated HTML dashboard, XLSX workbook and DOCX plan tested later from same canonical snapshot. Need tests for missing fields, duplicate IDs, invalid membership, dependency cycles, invalid state/approval, changed source, missing renderer, output parity, issued history and customization. No implementation or full schema validation yet. Other catalog records intentionally designed before creating all individual templates; build incrementally.
