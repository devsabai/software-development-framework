# Document Suggestion and Approval Interaction

**Status:** Proposed — interaction contract for future AISDF/Formora-facing implementation; not an implemented Formora capability.
**Scope:** Human review and approval of AI-authored changes to an existing authoritative Work Product or governed document.
**Related:** [Role Model and Collaboration Workflow](role-model-and-collaboration-workflow.md), [Architecture Overview](overview.md), [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md).

## 1. Purpose and governing principles

This specification makes the existing-document suggestion-only rule operational. It defines the behavior required of an AISDF document experience; it does not prescribe a Formora XML extension or assert that the current Formora Application implements the experience.

1. The existing authoritative document remains unchanged while proposals are pending.
2. Every proposal is attributable to the AI role that prepared it and identifies the exact document revision and target being proposed for change.
3. The human reviewer sees the proposal in the context of the source content, including rationale, references, and a readable before/after comparison.
4. Only an authorized human may approve or reject. Approval is an explicit action bound to a specific proposal and source revision.
5. Approval does not itself prove that the approved change was successfully applied. Application is a separate controlled operation with its own result.
6. No proposal, approval, rejection, or application event may be inferred from silence, chat acknowledgement, AI activity, or a generic document save.
7. The design supplements, and does not replace, ISO/IEC 29110-5-1-2:2025 WP.01–WP.23 or the applicable Project governance.

## 2. Capability boundary and current Formora position

The currently adopted AISDF baseline remains Core 1.0.0, Document 1.0.0 and Spreadsheet 1.0.0 at `740012e4ce9cc094c37d93477612d0d7f515443a`. A newer upstream revision, `f1cf1549b281afa12e5cfe76b04652fd2724f187`, adds Formora Collaboration Extension 1.0.0 (Draft). That extension now defines an in-file suggestion model and Suggest/Review operations for `.fdocument` and `.fspreadsheet`; see [Formora Spec Adoption](formora-spec-adoption.md) for the re-review. The new revision is not yet the AISDF adopted pin.

The Collaboration Extension materially advances the file-format contract but does not fully satisfy this AISDF interaction proposal:
- It defines `pending`, `accepted`, and `rejected` suggestion states, with Archive as a logical marker; it does not define a multi-item partial-approval transaction.
- Each suggestion contains exactly one operation. Multiple independent changes may be separate suggestions, but group atomicity is not defined.
- Accept validates the target snapshot and applies canonical content plus Accepted status atomically. Approval and application are therefore coupled, unlike the separately auditable approval-then-apply stages required by this AISDF proposal.
- The `author` value is descriptive, not authentication or authorization evidence. Identity and reviewer authorization remain deployment responsibilities.
- The extension is Draft and does not establish that a specific Formora Application build implements the required review UI or authorization integration. The Formora repository still does not define a general Application API/runtime contract.
- Stable target constraints are strict: Document text ranges are limited to plain-text Paragraph/Heading nodes and deterministic offsets; Spreadsheet cells require stable Sheet/Record/Field IDs. Unsupported targets must be rejected, not guessed.

Accordingly, the extension must not be described as full implementation of AISDF's approval governance. AISDF must decide whether to adapt its workflow to the native atomic Accept operation or retain a separate governed approval record/layer. Until the User approves the new Formora pin and that workflow decision is resolved, existing authoritative documents remain protected from direct AI edits. A separate proposal artifact remains an explicit fallback, not an approval of the source.

This capability assessment distinguishes the latest published Draft file-format contract from the currently adopted AISDF pin and from any actual Formora Application build. It does not claim UI, authentication, authorization, or runtime support that has not been demonstrated.

## 3. Proposal lifecycle

A proposal is a reviewable change request attached to one exact document revision. The following logical states are AISDF interaction states, not Formora XML values and not ISO Clause 9 Work Product states.

| State | Meaning | Permitted next outcomes |
|---|---|---|
| `draft` | AI is preparing the proposal; not visible as a decision request. | `pending`, `withdrawn` |
| `pending` | Complete proposal is presented for human review. | `partially-approved`, `approved`, `rejected`, `withdrawn`, `stale` |
| `partially-approved` | One or more independently identified proposal items were approved; others remain undecided or rejected. | `partially-approved`, `approved`, `rejected`, `stale`, `withdrawn` |
| `approved` | Authorized human approved the exact proposal scope against the exact source revision. | `applied`, `apply-failed`, `stale` |
| `rejected` | Authorized human rejected the proposal or identified proposal items. | terminal; a new proposal may be created |
| `withdrawn` | Author withdrew the proposal before application. | terminal; a new proposal may be created |
| `stale` | Source revision or target context changed, invalidating the proposal's original basis. | `pending` only after explicit rebase and renewed review; otherwise `withdrawn` |
| `applied` | Approved changes were successfully applied and the resulting document revision recorded. | terminal for this proposal |
| `apply-failed` | Approval exists, but the approved change was not successfully applied. | retry after resolving cause, or `stale`/`withdrawn` with an explicit record |

A transition must record the actor, timestamp, affected proposal item(s), and outcome. Invalid transitions are rejected. Approval and application must never be collapsed into one unobservable event.

## 4. Proposal content and target anchoring

Each proposal must contain, at minimum:

- stable proposal identifier and proposal version;
- Project/document identity, Work Product identifier where applicable, and exact source revision or content fingerprint;
- preparing AI role alias, creation timestamp, and proposal status;
- one or more independently reviewable change items;
- target location for each item, preferring stable document object IDs when available;
- a human-readable target description and enough surrounding source context to disambiguate the location;
- proposed operation (insert, replace, remove, or restructure) and explicit before/after content or equivalent diff;
- rationale, impact, assumptions, and relevant requirement/source references;
- dependencies or ordering constraints between proposal items;
- any downstream Work Products or traceability links that may require review after application.

If stable object identity is unavailable, the proposal may use a content anchor consisting of a quoted target plus surrounding context and structural location. If the anchor matches zero or multiple locations, the proposal is not safely applicable and must be marked unresolved; the AI must ask for clarification or prepare a revised proposal. It must not guess based on page number, visual position, or text similarity alone.

The proposal representation in this document is a logical contract only. It does not authorize storing these fields in an invented Formora XML structure. A future implementation must select a supported storage mechanism and define its own versioned interoperability contract before writing such data into `.fdocument`.

## 5. Reviewer experience

The review surface must make the following visible without requiring the reviewer to reconstruct the change from chat:

1. document name, Work Product ID, current revision, and proposal status;
2. proposing AI role and proposal version;
3. a list of independently identifiable proposal items;
4. each target in its original context, with before/after or an equivalent clear diff;
5. rationale, source/requirement references, impact, assumptions, and dependencies;
6. any stale, unresolved, conflicting, or blocked item;
7. available decisions and the exact scope each decision affects;
8. prior proposal decisions and application results.

The reviewer must be able to navigate from each proposal item to the corresponding source location. Accepted content and pending proposal content must be visually distinct. A proposal must never appear as though it has already changed the authoritative text.

## 6. Human decision semantics

### 6.1 Approve

Approval is permitted only when the reviewer is an authorized human for the affected document/decision under Project governance. The approval event binds to the proposal ID/version, source revision, and exact approved item set. The interface must show the scope before the human confirms. A general “approve document” action must not silently approve unrelated pending proposals.

### 6.2 Partial approval

Partial approval is supported only when proposal items are independently identifiable and can be applied without violating dependencies or document consistency. The human selects the exact items to approve, reject, or leave pending. The system must reject an invalid combination where a selected item depends on an unapproved item. If safe separation is impossible, the proposal must be treated as one indivisible decision unit.

### 6.3 Reject or withdraw

Rejection records the human decision and optional rationale; it does not modify authoritative content. Withdrawal is initiated by the proposal author or authorized workflow owner before application and must not erase the audit record. Rejected or withdrawn proposals remain discoverable as history but are not active instructions.

### 6.4 Approval authority

The interface must resolve the authorized human from Project governance and the relevant ISO task/Agreement. AI role identity is never an approver identity. A user who can edit a file is not automatically authorized to approve every change to it. If authority cannot be established, approval is blocked and routed to the Project Manager or designated human governance owner for resolution.

## 7. Stale-version and concurrency controls

Before presenting a proposal, and again immediately before applying approved items, compare the current source revision/content fingerprint with the proposal's recorded basis.

- If the source is unchanged, continue.
- If the source changed outside the proposal's target and the implementation can prove the target and dependencies remain semantically unaffected, it may still require a recorded revalidation; default behavior is to mark stale pending review.
- If the target, surrounding context, dependencies, or referenced requirements changed, mark the proposal `stale` and block application.
- Rebase creates a new proposal version against the latest source. It must show the revised diff and return to `pending`; prior approval does not carry over.
- Concurrent human edits must be preserved. Never overwrite them to force an approved proposal through.
- If application fails or preservation cannot be guaranteed, retain the original source, record `apply-failed`, and report the reason. Do not report the change as completed.

## 8. Applying an approved proposal and recording evidence

Application is a controlled operation performed only after approval has been observed and validated. It must:

1. re-check approver authority, proposal version, approved item set, source revision, and dependencies;
2. apply only approved items, preserving unrelated content, stable IDs, references, ordering, namespaces, comments, processing instructions, and CDATA as required by the adopted format contract;
3. use a preservation-capable update path; if semantic preservation cannot be guaranteed, refuse the write;
4. validate the resulting document to the extent supported and record exactly which checks ran and did not run;
5. create a resulting revision/fingerprint and link it to the approved proposal;
6. record application actor/process, timestamp, outcome, and validation evidence;
7. identify downstream traceability, review, verification, validation, baseline, or delivery records that may need authorized updates.

The audit record must preserve at least: proposal ID/version, source revision, approved/rejected item IDs, decision actor and authority basis, decision timestamp, resulting revision if applied, application outcome, validation results, and links to relevant evidence. Do not store credentials or unnecessary personal data in the audit record.

Approval is not a substitute for ISO verification, validation, baseline, customer approval, delivery, or acceptance. Depending on the change, the applicable ISO Work Products and tasks remain required.

## 9. Unsupported application or format fallback

If the current document format/application cannot provide genuine in-document proposals and attributable approval events:

1. do not edit the existing authoritative document;
2. explain the precise missing capability and its consequence;
3. ask the User whether to wait or explicitly authorize a separate proposal artifact;
4. if authorized, create a clearly labelled proposal artifact that references the exact source document/revision and contains the complete proposal and diff;
5. keep the source document unchanged and state prominently that the separate artifact is not an approval of the source;
6. after the human decides, record that decision through an actually observable, authorized channel; do not infer it from a chat acknowledgement unless Project governance explicitly defines that exact channel as the approval mechanism;
7. only then apply the approved change under the controls in §8.

A separate proposal artifact is a temporary workflow fallback, not fulfillment of the desired in-document interaction. The User may instead choose to defer the change until native support exists.

## 10. Relationship to ISO Work Products and governance

This interaction contract is supplementary. It does not create, remove, rename, or replace any ISO Work Product. Depending on the change, maintain traceability and records using the applicable existing Work Products, including but not limited to:

- WP.02 Project Plan for approved project-impact changes;
- WP.03 Change Request when the applicable ISO task/process requires a change request;
- WP.04 Correction Register for corrective actions addressing Project Plan problems/deviations;
- WP.11 Project Repository and WP.12 Repository Backup under their distinct purposes;
- WP.21 Traceability Record for affected requirement/design/test/evidence relationships;
- WP.22 Validation Record and WP.23 Verification Record when their respective activities are performed;
- WP.01 Acceptance Record only for actual customer acceptance, not document-proposal approval.

The exact WP/task use is determined by the applicable ISO definition, Project tailoring, and actual work performed. A document proposal decision is not automatically a WP.03 change request, WP.22 validation, WP.23 verification, or WP.01 acceptance.

## 11. Acceptance criteria for a future implementation

An implementation is not considered to support this interaction until tests demonstrate all of the following:

- [ ] AI can create a proposal without changing the authoritative source revision.
- [ ] Proposal identity, authoring role, source revision, target anchors, rationale, references, and exact diff are visible.
- [ ] Reviewer can inspect each item in source context and distinguish proposed from accepted content.
- [ ] Only an authorized human can approve/reject, and the decision is bound to exact proposal/version/items/source revision.
- [ ] Partial approval works only for independent items and blocks invalid dependency combinations.
- [ ] Rejection and withdrawal leave the source unchanged and preserve history.
- [ ] Stale source/anchor detection blocks unsafe approval or application; rebasing requires renewed human review.
- [ ] Applying an approved proposal changes only approved items and preserves unrelated/unknown content as required.
- [ ] Failed or lossy application leaves the source intact and reports failure.
- [ ] Audit evidence links the proposal, human decision, resulting revision, and validation outcome.
- [ ] Downstream ISO Work Product and traceability impacts are identified without conflating proposal approval with ISO acceptance/verification/validation.
- [ ] No test relies on an AI role approving its own proposal or on an unobserved human action.

Until these criteria are demonstrated by an actual application implementation and end-to-end tests, the capability remains **not implemented / not verified**.

## 12. Source and status note

This is a Proposed AISDF interaction design. It uses the reviewed Formora Draft specifications as the current file-format working contract but introduces no Formora schema extension. It does not claim Formora Application support, AISDF runtime implementation, ISO conformity, or Project approval.
