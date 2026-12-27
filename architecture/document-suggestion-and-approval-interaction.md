# Document Suggestion and Human Review Interaction

**Status:** Proposed interaction contract incorporating the User-confirmed workflow direction; implementation and Formora Application support are not yet verified.
**Scope:** Human review of AI-authored changes to an existing authoritative AISDF Work Product or governed document.
**Related:** [Role Model and Collaboration Workflow](role-model-and-collaboration-workflow.md), [Architecture Overview](overview.md), [Work Product Catalogue and ISO Mapping](work-product-catalogue-and-iso-mapping.md), [Formora Spec Adoption](formora-spec-adoption.md).

## 1. Purpose and governing principles

This specification defines how AISDF roles prepare changes to existing authoritative Work Products and how a human reviews and applies those changes through the Formora Application.

1. The authoritative document content remains unchanged while suggestions are pending.
2. An AI role may prepare and submit a suggestion within its role authority; it must not accept or reject its own suggestion.
3. The human-facing review surface is the Formora Application. The human inspects the suggestion in document context and makes the decision there.
4. The human's **Accept** action is both the approval decision and the request to apply that suggestion. Under Formora Collaboration Extension 1.0.0, Accept validates the target snapshot and atomically applies the canonical-content change together with the Accepted status.
5. **Reject** records the human's rejection without changing canonical document content.
6. AISDF must not invent a separate AI-operated Apply step after Accept, or represent the native Accept operation as two independently executed events.
7. No approval or rejection may be inferred from silence, chat acknowledgement, AI activity, a generic save, or a descriptive author field.
8. The design supplements, and does not replace, ISO/IEC 29110-5-1-2:2025 WP.01–WP.23 or Project governance.

## 2. Formora capability boundary and adopted revision

AISDF adopts Formora revision `f1cf1549b281afa12e5cfe76b04652fd2724f187` as its current Draft working contract under [DEC-021](../decisions/DECISIONS.md#dec-021-adopt-formora-collaboration-extension-1-0-0-as-working-contract). Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, Repository, and Collaboration Extension 1.0.0 remain Draft. The Collaboration Extension defines the in-file suggestion model for `.fdocument` and `.fspreadsheet`; it does not prove deployed Application UI or authentication/authorization support. See [Formora Spec Adoption](formora-spec-adoption.md).

The User has confirmed the intended AISDF workflow direction: the Formora Application is the human-facing review surface, and the human's Accept action both decides and atomically applies the suggestion. AI roles may prepare suggestions but must not Accept/Reject for the human.

The reviewed Collaboration Extension defines:
- participant modes View, Edit, Suggest, Review, and Cleanup;
- suggestions with a UUID v4, descriptive author, timestamp, typed stable target, SHA-256 target snapshot digest, rationale, and exactly one Insert/Delete/Replace/Format operation;
- Suggest creating a Pending suggestion without changing canonical content;
- Accept re-resolving the target, checking the snapshot, validating the operation, and atomically applying canonical content plus Accepted status;
- Reject changing suggestion state only; Archive as a logical marker; guarded Cleanup behavior;
- conflict without mutation when targets are stale or ambiguous, and preservation or refusal for unsupported payload.

The following limitations remain material:
- Native suggestion states are `pending`, `accepted`, and `rejected`; Archive is a logical marker, not an additional decision state.
- Each suggestion contains exactly one operation. There is no native multi-suggestion transaction, group atomicity, or partial-approval transaction.
- The author descriptor is descriptive metadata, not proof of authenticated identity or approval authority. Deployment/Application authentication and authorization remain necessary.
- The extension is Draft. The inspected specification does not prove that a particular Formora Application build exposes the Suggest/Review/Accept/Reject UI or integrates identity and authorization.
- The target model is constrained: Document text ranges apply to supported plain-text Paragraph/Heading content with deterministic offsets; Spreadsheet targets use stable Sheet/Record/Field IDs, not visual coordinates. Unsupported or ambiguous targets must not be guessed.

AISDF must therefore distinguish (a) the file-format behavior specified by the reviewed Draft, (b) the revision currently adopted by AISDF, and (c) the capabilities actually implemented and verified in a deployed Formora Application.

## 3. Roles and authority

### 3.1 AI proposer

The responsible AI role may:
- inspect the authoritative source and applicable upstream/governing Work Products;
- prepare a suggestion with rationale, references, impact, and exact target;
- submit the suggestion only when the active adopted Formora contract and actual file-handling capability support it;
- explain conflicts, stale targets, unsupported structures, and downstream impacts.

The AI role must not:
- Accept or Reject a suggestion on behalf of a human;
- claim that its own proposal has been approved;
- bypass the Formora review surface by silently editing the authoritative content;
- split a dependent change into separately accepted suggestions merely to work around the absence of group transactions.

### 3.2 Human reviewer

The human reviewer uses the Formora Application to inspect the suggestion and decide. The Application/deployment must authenticate the reviewer and establish that the reviewer is authorized for the affected document and decision under Project governance.

A person having file-edit access is not automatically authorized to approve every change. If the Application cannot establish the reviewer identity or authority, the decision must be blocked or routed to the designated human governance owner.

### 3.3 Formora Application

The intended Application responsibilities are:
- display pending suggestions in the context of the authoritative document;
- show the proposed operation, rationale, authoring role, source/target context, and any conflict;
- allow an authorized human to Accept or Reject the exact suggestion;
- on Accept, perform the Collaboration Extension's snapshot/target checks and atomic canonical-content update plus Accepted status;
- on Reject, change the suggestion decision state without changing canonical content;
- communicate success, conflict, or failure without presenting an unsuccessful operation as applied.

These are required capabilities for the intended workflow, not a claim that the current Formora Application already implements them. They require end-to-end verification against an actual Application build.

## 4. Suggestion lifecycle and atomic decision

The native Collaboration Extension lifecycle is the source of truth for suggestion decisions. AISDF must not introduce a conflicting second approval lifecycle.

| Native state / outcome | Meaning | Canonical content |
|---|---|---|
| `pending` | Suggestion awaits human review in the Formora Application. | Unchanged |
| `accepted` | Human used Accept; target validation succeeded and the suggestion was atomically applied. | Updated by that accepted operation |
| `rejected` | Human used Reject. | Unchanged |
| stale / ambiguous target conflict | Accept cannot safely resolve or validate the target. | Unchanged; no successful acceptance |
| archived | Resolved suggestion retained as history through the Archive marker. | Unchanged by archiving |

The stale/conflict description above is an operation outcome, not an additional native suggestion status. Archive is not approval.

### 4.1 Accept

Accept is one human-confirmed Application operation. Before changing canonical content, the Formora Collaboration behavior re-resolves the target, verifies the snapshot digest, and validates the requested operation. The content update and Accepted state are atomic: the system must not leave canonical content changed while the suggestion remains pending, or mark it accepted when the content update failed.

The human must be able to understand the exact suggestion being accepted. Accept applies only that suggestion's one operation; it does not imply acceptance of other pending suggestions or of the whole document.

### 4.2 Reject

Reject is a human decision recorded through the Formora Application. It changes the suggestion state only and must not change canonical content. A rejected suggestion is not an active instruction to AI roles. A new proposal, if needed, is a new suggestion with its own identity and current target basis.

### 4.3 No group or partial approval

The Collaboration Extension does not define a transaction across multiple suggestions. AISDF must not present a set of separate Accept operations as one all-or-nothing approval.

A change may be decomposed into separate suggestions only if each operation is independently safe and meaningful when accepted alone, and its dependencies are explicit. If changes depend on one another or require all-or-nothing consistency, they must not be submitted as separately actionable suggestions. Defer the proposal or use a single supported operation if the format permits; do not invent group semantics.

## 5. Suggestion content and target anchoring

Each suggestion should carry the fields required by the adopted Collaboration Extension and enough AISDF context for human review, including:
- stable suggestion identity;
- Project/document identity and Work Product ID where applicable;
- proposing AI role alias in the author descriptor, with the understanding that this is not authentication evidence;
- creation timestamp and rationale;
- exact typed target and target snapshot digest;
- exactly one supported operation (Insert, Delete, Replace, or Format);
- requirement/source references, impact, assumptions, and relevant downstream traceability considerations where these can be represented without inventing Formora fields.

The Collaboration Extension's schema is authoritative for the in-file payload. AISDF must not add undeclared XML elements or attributes to carry extra metadata. Context not supported by the extension may be shown in the conversation or maintained in an explicitly governed AISDF record, without pretending it is native Formora suggestion data.

Targets must use only the stable identity and content forms defined by the adopted extension. If a target is unsupported, absent, ambiguous, or stale, do not guess from page number, visual position, or approximate text similarity. Refuse submission or allow the Application's conflict handling to block application.

## 6. Human review experience

The Formora Application review surface should show:
1. document identity, Work Product ID where applicable, and current document revision;
2. suggestion identity, state, and proposing AI role descriptor;
3. the exact target in its source context;
4. the proposed operation and a readable before/after comparison;
5. rationale and relevant references/impact supplied through supported mechanisms;
6. any stale, ambiguous, unsupported, or conflicting target condition;
7. separate Accept and Reject actions scoped to the individual suggestion;
8. the resulting state and whether canonical content was changed.

Pending suggestion content must be visually distinct from canonical content. A suggestion must never appear as if it has already changed the authoritative document. The Application must not imply that accepting one suggestion accepts other pending suggestions.

## 7. Concurrency, conflicts, and preservation

The target snapshot digest is a key safeguard. If the target no longer matches the snapshot, Accept must conflict without mutation. The human/AI workflow must then:
- retain the current canonical document unchanged by the failed attempt;
- explain the conflict and identify the stale target;
- prepare a new suggestion against the current content if the change is still required;
- require a fresh human review and Accept for that new suggestion.

No prior decision transfers to a replacement suggestion. Concurrent human edits must be preserved. Unsupported payload must be preserved or the edit refused as required by the adopted Formora contract. If the actual Application cannot demonstrate safe preservation and atomic failure behavior, do not claim the interaction is safe for authoritative documents.

## 8. Evidence and relationship to AISDF governance

The Formora suggestion state and resulting document revision provide evidence of the file-level suggestion outcome, subject to actual Application implementation and available audit information. The Application/deployment must additionally provide trustworthy evidence of the authenticated human actor and authority; the suggestion's author descriptor alone is insufficient.

AISDF should retain or reference, where available and proportionate:
- suggestion ID and operation;
- source document identity and source revision/snapshot;
- human decision actor and authority basis, from a trusted Application/deployment source;
- decision time and outcome;
- resulting document revision or fingerprint after successful Accept;
- conflict/failure result and validation evidence;
- affected Work Products and traceability links.

Do not invent an audit XML structure in Formora. Do not store credentials or unnecessary personal data. If the Application does not expose trustworthy decision/audit evidence, record that limitation and do not claim stronger auditability than the available evidence supports.

A suggestion Accept/Reject is not a substitute for ISO verification, validation, baseline, customer approval, delivery, or acceptance. Depending on the change, maintain applicable existing Work Products, including:
- WP.02 Project Plan for approved project-impact changes;
- WP.03 Change Request when the applicable ISO task/process requires it;
- WP.04 Correction Register for corrective actions addressing Project Plan problems/deviations;
- WP.11 Project Repository and WP.12 Repository Backup under their distinct purposes;
- WP.21 Traceability Record for affected requirement/design/test/evidence relationships;
- WP.22 Validation Record and WP.23 Verification Record when their respective activities are performed;
- WP.01 Acceptance Record only for actual customer acceptance, not document-suggestion approval.

The exact WP/task use is determined by the applicable ISO definition, Project tailoring, and actual work performed. This interaction does not create, remove, rename, or replace any ISO Work Product.

## 9. Unsupported Application or format fallback

If the adopted Formora format does not support suggestions, or the deployed Formora Application cannot provide a genuine human review and Accept/Reject interaction:
1. do not edit the existing authoritative document directly;
2. explain which required capability is missing or unverified;
3. keep the authoritative source unchanged;
4. ask the User whether to defer the change or explicitly authorize a separate proposal artifact;
5. if authorized, create a clearly labelled proposal artifact referencing the exact source document/revision and containing the complete proposal and diff;
6. make clear that the separate artifact is not an approval and does not apply changes to the source;
7. do not treat a chat acknowledgement as Formora Accept unless Project governance explicitly defines that exact channel as an approval mechanism.

A separate proposal artifact is a temporary fallback, not fulfillment of the intended in-Application workflow. It does not authorize an AI role to apply the proposal.

## 10. Acceptance criteria for future implementation

The interaction is not considered implemented until an actual Formora Application build and end-to-end tests demonstrate:
- [ ] AI can create a supported pending suggestion without changing canonical content.
- [ ] The Application displays the suggestion in context with its exact target and operation.
- [ ] The Application authenticates the human reviewer and enforces the reviewer's decision authority.
- [ ] Human Accept validates the target snapshot and atomically applies the operation plus Accepted state.
- [ ] Human Reject changes suggestion state only and leaves canonical content unchanged.
- [ ] Stale/ambiguous/unsupported targets fail without mutation.
- [ ] Concurrent edits and unknown/unsupported payload are preserved or the operation is safely refused.
- [ ] Accept/Reject is scoped to one suggestion; no unsupported group/partial-approval behavior is implied.
- [ ] Resulting document revision, human decision evidence, conflicts, and failures are observable to the extent required by Project governance.
- [ ] No test relies on an AI role accepting/rejecting its own proposal or on an unobserved human action.

Until these criteria are demonstrated, the capability remains **not implemented / not verified**.

## 11. Source and status note

This is a Proposed AISDF interaction contract reflecting the User-confirmed workflow direction and the reviewed Formora Collaboration Extension 1.0.0 Draft. The AISDF adopted Formora pin remains unchanged pending a separate explicit baseline decision. This document does not claim that the Formora Application UI, authentication/authorization integration, runtime behavior, or end-to-end preservation has been implemented or verified. It does not claim ISO conformity or Project approval.
