# WP.07 Meeting Record — Controlled Detailed Template Design

**Status:** Proposed — pending User approval
**Prepared:** 2026-12-29
**ISO baseline:** ISO/IEC 29110-5-1-2:2025 (EN), Table 19 (printed p.41; PDF p.49), Table 12 (printed pp.37–38; PDF pp.45–46), PM.01/PM.02/PM.03 task tables (printed pp.16–21; PDF pp.24–29).
**Formora baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Core, Document, Spreadsheet and Collaboration Extension 1.0.0 Draft).

## 1. Purpose and authority

This document proposes the logical detailed design for WP.07 Meeting Record. Its purpose is to record agreements established with the Customer and/or Work Team and retain the meeting context, issues, decisions/agreements and follow-up needed to understand what was agreed and track it appropriately.

WP.07 is a controlled record of a meeting and its outcomes. It is not itself a Change Request, Correction Register, Agreement, Project Plan, or Acceptance Record. Where a meeting produces a change request, corrective action, updated plan or formal acceptance, WP.07 records the discussion and agreement context and references the authoritative related Work Product.

This is a design proposal only. User approval would approve the logical detailed design; it would not approve a Project-specific meeting record, a generated Formora file, a production template, Application workflow, or ISO conformity/certification.

## 2. ISO source baseline

### 2.1 Table 19 — Meeting record

Table 19 identifies:
- WP ID/name: WP.07, Meeting record.
- Source: Project management.
- Description: records the agreements established with Customer and/or Work Team.
- Possible characteristics:
  - Purpose of meeting.
  - Name of attendees.
  - Date and place held.
  - Reference to previous minutes.
  - What was accomplished.
  - Identifies issues raised.
  - Any open issues.
  - Agreements.
  - Next meeting, if any.
  - Signed by Customer and Project Manager.
- Applicable state: exactly `approved`.

The design preserves all listed characteristics. It does not silently remove Customer/Project Manager signature evidence for a meeting merely because the meeting is internal; any tailoring of applicability must be explicitly governed by the consuming Project and remain consistent with the applicable ISO requirement.

### 2.2 PM task relationships

**PM.01.14 — Obtain Customer approval of the Project Plan.**
- Roles PJM and CUS.
- Customer reviews and signs the Project Plan, ensuring its elements match the Agreement.
- Output includes Project Plan [approved] and Meeting Record [published].
- The meeting record is evidence/context for the review; it does not replace the signed Project Plan.

**PM.02.04 — Conduct review meetings with the Work Team.**
- Roles PJM, TL and WT.
- Meetings identify problems, review risk status and record agreements.
- Input includes approved Project Plan and published Progress Status Record.
- Output includes Meeting Record [published] and Correction Register [initiated].
- If a problem is detected, a Correction Register is initiated. WP.07 records the discussion/agreement; WP.04 is the authoritative corrective-action tracker.

**PM.02.05 — Conduct review meetings with the Customer.**
- Roles PJM, CUS, TL and WT.
- Initiate a Change Request if needed; record agreements between Customer and PJM and track them to closure.
- Output includes Meeting Record [published], Change Request [approved] and Project Plan [updated] as applicable.
- A Change Request affecting the Customer should be negotiated to reach Customer/PJM acceptance. WP.07 does not itself approve a Change Request or update the Project Plan.

**PM.03.04 — Obtain Customer approval of changes to requirements or Project Plan.**
- Conditional: not executed if there is no change to requirements or Project Plan.
- Input includes evaluated Progress Status Record, initiated Change Request, initiated Correction Register and approved Agreement.
- Outputs include approved Change Request and Meeting Record [approved].
- This is a specific task context in which the Meeting Record is an approved output; preserve it without assuming every meeting record is automatically approved merely because it was published.

The standard therefore uses both `published` and `approved` for Meeting Record in different task contexts, while Table 19 lists the applicable state as `approved`. Preserve the exact task outputs and do not silently equate the states.

### 2.3 State terminology

Table 12 defines:
- `Published`: a work product is stored in the repository and made available to all Project members.
- `Approved`: an authorized stakeholder has checked that a work product is ready for delivery and should provide a sign-off.

The template should capture publication/repository metadata separately from approval/signature evidence. Neither a saved file nor an uploaded record alone proves approval.

## 3. Proposed logical structure

### 3.1 Meeting identity and control

- Meeting Record ID and title/subject.
- Meeting category/purpose: e.g. Work Team review, Customer review, Project Plan review, requirements/plan change approval, or other Project meeting.
- Project identity and relevant phase/release.
- Meeting date, start/end time and time zone; place/location or meeting medium (physical/remote/hybrid).
- Record author/preparer, preparation date and revision.
- Meeting chair/facilitator and Project Manager.
- Meeting status and record lifecycle metadata, keeping ISO state separate from local workflow labels.
- Confidentiality/distribution classification where required by Project governance.
- Reference to previous minutes and related meeting series, where applicable.

### 3.2 Attendees and participation

- Attendee full name and role/organization or stakeholder category.
- Attendance status (attended, partial, absent/apology, invited) where useful.
- Meeting capacity/authority relevant to decisions, recorded as declared or verified by the Project's governance process.
- Guests/observers and other participants, distinguished from decision-making attendees.
- Customer representative and Project Manager identification for the signature evidence required by Table 19.
- Signature/approval evidence references and dates.

Do not treat a typed name, attendee list, or Formora `author` descriptor as proof of identity, authority, consent or signature. Authentication and authorization must be provided by an appropriate Project/Application process.

### 3.3 Agenda, purpose and expected outcomes

- Meeting purpose and objectives.
- Agenda items, sequence and presenter/owner where useful.
- Inputs reviewed (e.g. Project Plan, Progress Status Record, risks, Change Requests, Correction Register, Agreement), with exact identifiers/revisions/states.
- Expected decisions or outputs.

### 3.4 Meeting proceedings and accomplishments

- Concise summary of topics discussed, organized by agenda item.
- What was accomplished or reviewed.
- Relevant facts, options and considerations necessary to understand the agreement.
- References to presentations, evidence or supporting materials stored elsewhere.
- Record unresolved differences or dissent where material; do not rewrite discussion as unanimous agreement if it was not.

The record should be concise and useful as an auditable meeting record rather than a verbatim transcript unless a Project explicitly requires a transcript.

### 3.5 Issues raised and open issues

For each issue:
- Stable issue ID within the record.
- Description and context.
- Raised by / related agenda item.
- Impact, urgency or risk context where relevant.
- Disposition: resolved in meeting, referred, deferred, or remains open (local tracking labels, not new ISO states).
- Responsible owner and target follow-up date, if agreed.
- Link to authoritative WP.03 Change Request, WP.04 Correction Register, risk record or other record when created.
- Closure evidence/reference when resolved outside the meeting.

Do not use an issue list as a substitute for WP.04 corrective action tracking or WP.03 change control. If a problem is detected in the PM.02.04 context, initiate the Correction Register as required; if a requirements/plan change is needed, use the Change Request process.

### 3.6 Agreements and decisions

For each agreement/decision:
- Stable agreement/decision ID within the record.
- Clear statement of what was agreed, including scope and constraints.
- Decision rationale/context when needed to understand it.
- Parties/stakeholders to whom the agreement applies.
- Decision authority and basis, captured as evidence/reference rather than inferred from attendance.
- Conditions, dependencies, effective date or expiry/review point where applicable.
- Whether a separate Change Request, Agreement amendment, Project Plan update, or other formal Work Product is required.
- Exact references to related authoritative records and their current states.
- Explicitly distinguish an agreement recorded at a meeting from a formal approval/signature of another Work Product.

Where Customer/PJM agreements must be tracked to closure under PM.02.05, include an action/follow-up reference and status sufficient to locate the authoritative closure evidence.

### 3.7 Actions and follow-up

Although Table 19 does not enumerate an action register as a separate characteristic, follow-up supports the recorded open issues and agreements and the PM.02.04/PM.02.05 task intent.

For each follow-up action:
- Action ID, description and expected outcome.
- Responsible person/role.
- Target date and priority if governed by the Project.
- Related issue/agreement/agenda item.
- Authoritative tracking location (WP.03, WP.04, Project Plan, risk record, or other controlled record).
- Follow-up result, closure date and evidence reference.

Avoid duplicating detailed action status in WP.07 when WP.04 or WP.03 is the authoritative tracker. WP.07 should retain enough context to show what was agreed and where follow-up is managed.

### 3.8 Next meeting

- Whether another meeting is planned.
- Proposed date/time/place or medium, if known.
- Proposed purpose/agenda or expected inputs.
- Responsible organizer, if agreed.

If no next meeting is planned or the date is undecided, record that explicitly rather than leaving an ambiguous blank.

### 3.9 Review, approval and signatures

- Prepared by / record owner and revision.
- Review/confirmation comments and their disposition.
- Customer signature evidence and Project Manager signature evidence, as required by Table 19.
- Signer name, role/capacity, signature method/reference, date/time and verification/evidence location.
- Approval outcome and date, linked to the exact record revision.
- Any correction/revision after signature, with new revision and preserved prior approval evidence.

The applicable WP.07 state from Table 19 is `approved`. Publication in the Project Repository is a separate storage/availability fact. Where PM tasks specify Meeting Record [published], preserve that task output; where PM.03.04 specifies Meeting Record [approved], preserve the approval outcome. Do not mark a record `approved` solely because signatures are expected or because a file has been committed.

### 3.10 Repository and traceability metadata

- Project Repository path/URI and exact record revision.
- Related Project Plan baseline/revision.
- References to Progress Status Record, Agreement, Change Requests, Correction Register, risk records and previous Meeting Records.
- Distribution/availability information as appropriate.
- Revision history and supersession links; never silently overwrite a signed/approved record.
- Retention and access-control references according to Project governance.

## 4. Cross-WP boundaries

| Related Work Product | WP.07 relationship and boundary |
|---|---|
| WP.01 Acceptance Record | Formal Customer acceptance of delivered Work Products; a meeting record may provide discussion context but does not replace acceptance evidence. |
| WP.02 Agreement | Authoritative contractual/project agreement; meeting discussions may result in a negotiated change but do not amend the Agreement by themselves. |
| WP.03 Change Request | Authoritative request, impact evaluation and approval/rejection of changes; WP.07 records meeting context and agreement references. |
| WP.04 Correction Register | Authoritative corrective-action tracking for deviations/problems; PM.02.04 meeting records identify problems and may trigger WP.04. |
| WP.09 Progress Status Record | Status information used as meeting input; WP.07 captures review and resulting agreements, not duplicate progress metrics. |
| WP.10 Project Plan | Meeting review context and possible approved updates; WP.07 does not itself revise or baseline the Project Plan. |
| WP.11 Project Repository | Stores the controlled meeting record and its history. |
| WP.12 Project Repository Backup | Backup/recovery of the repository is separate from meeting record content. |
| WP.22 Validation Record | Formal validation evidence; a meeting record may refer to validation discussions but is not a substitute. |
| WP.23 Verification Record | Formal verification evidence; a meeting record may refer to review discussion but is not a substitute. |

## 5. Formora mapping and limitations

### 5.1 Candidate representation

- **Primary candidate: `.fdocument`.** WP.07 is a human-readable record with sections, attendee lists, agenda/proceedings, issue/agreement/action tables, references and signature evidence.
- A companion `.fspreadsheet` is not proposed by default. Consider it only if a Project has a high-volume meeting/action register that is explicitly governed as a separate record; do not split a single meeting record across files without a clear authority and stable references.
- Supporting materials remain in their authoritative files/repositories and are referenced; do not embed unsupported payloads or treat a link as proof of approval.
- Final file type remains a changeable Design Decision under `decisions/work-product-file-type-policy.md`, subject to representative validation.

### 5.2 Formora constraints

- Adopted Formora Core, Document, Spreadsheet and Collaboration Extension 1.0.0 are Draft at pinned revision `0faf93b2399b5705e21fbabd488e5371fdce557f`.
- Use only defined Document structures for headings, paragraphs, lists, tables and references; do not invent native meeting, signature, identity, approval, action-tracking or workflow constructs.
- A Document author descriptor is descriptive metadata, not proof of signer identity or authority.
- No native electronic signature, identity proofing, authorization, approval audit trail or Application workflow has been established by the adopted specifications. Where Table 19 signature evidence is required, use a separately governed signing/evidence mechanism and reference its verifiable output.
- Collaboration Extension Suggest/Accept/Reject states are not WP.07 ISO states and do not establish customer/Project Manager signatures or formal approval.
- Preserve record revision and signature evidence. A change after approval must not silently replace the signed revision; issue a controlled revision and retain superseded evidence.
- No Formora Application capability is assumed without independent Application-level evidence.

## 6. Open design decisions and readiness gates

1. Define meeting categories and applicability for Customer, Work Team, combined and other stakeholder meetings without removing any Table 19 characteristics.
2. Determine how Customer and Project Manager signatures are obtained and verified for different meeting contexts, while preserving the Table 19 signature requirement and documenting any governed applicability interpretation.
3. Define who is authorized to approve WP.07 and how that approval is evidenced; do not infer approver authority from attendee status.
4. Define how `published` task outputs and Table 19 `approved` state are represented without conflation.
5. Define minimum useful granularity for agenda items, agreements, issues and actions; keep authoritative Change Request and Correction Register details in WP.03/WP.04.
6. Define retention, distribution and access controls for records containing customer, personnel or commercially sensitive information.
7. Validate that a record can be reviewed, signed/approved, stored and retrieved with its exact approved revision and supporting evidence.
8. Conduct representative Formora Document round-trip/preservation trials before generating production templates.
9. Do not claim a meeting agreement is a formal change, a record is approved, or a signature is valid without the corresponding authority and evidence.

## 7. Approval boundary

User approval of this proposal, if granted, will approve the logical detailed design direction for WP.07 only. It will not approve a Project-specific meeting record, signature method, generated `.fdocument`/`.fspreadsheet`, production template/prototype, Formora Application behavior, or ISO conformity/certification.

No production template or prototype is created by this proposal.
