# UX artifact contract — candidate 0.1.0

Implemented-pending-pilot. Uses [Core artifact conventions](../../core/ARTIFACTS.md) and unique three-letter prefixes. No runtime validator or conformity claim. Canonical storage documents/markdown/user-experience/records/ (or reviewed existing mapping); one Markdown record per ID, first fenced JSON envelope, narrative supplementary. Type is owning domain and declared local name. Template placeholders are not actual records. Record revision starts 1, UTC timestamps, increment meaningful changes, preserve history. Allocate serial only after checking actual Project inventory and reserved/retired IDs. Prefixes below are declared for this candidate, not globally allocated Project IDs.

## Catalog

| Prefix | Type | Record | Domain-specific metadata keys |
|---|---|---|---|
| UXR | user-experience.research-context | User research context | sourceRefs, actors, observations, hypotheses, constraints, questions |
| UXJ | user-experience.user-journey | User journey | requirementRefs, researchRefs, goal, stages, alternatives, opportunities |
| UXS | user-experience.screen-specification | Screen specification | requirementRefs, designRefs, purpose, actors, entryExit, fields, actions, states, permissions, accessibility |
| UXW | user-experience.wireframe | Wireframe or prototype | screenRefs, fidelity, assets, navigation, limitations |
| UXF | user-experience.screen-flow | Screen flow | requirementRefs, designRefs, entryNodes, nodes, edges, endStates, representations |
| UXV | user-experience.usability-review | Usability/accessibility review | subjects, criteria, participants, checks, findings, outcome, approvals |
| UXH | user-experience.design-handoff | Design handoff and baseline | scope, subjects, designRefs, reviewRefs, assets, implementationNotes, snapshotRef, approvals |

## Common metadata and field shape

All catalog fields plus status, sourceRefs, gaps and approvals (deduplicated if already listed) are present. Text means string or null only while draft with explicit gap; array means JSON array, empty when not applicable or not yet known (record reason if relevant). Domain narrative can explain, not override metadata. Common status: draft, in-review, verified, approved, baselined, superseded, rejected. Status verified requires actual recorded criteria/evidence; approved requires actual authorized decision for exact reviewed revision; baselined requires exact frozen selection and prior review/approval. Approval is not verification, and superseded versions remain traceable. Do not silently promote status. Review rejected/deferred disposition is not acceptance.

Reference arrays for sourceRefs, requirementRefs, designRefs, researchRefs, screenRefs, affectedRefs, reviewRefs, subjects and testDesignRefs use objects with subject (artifact ID or identified external source key), revision (positive record revision or actual external version string), evidence (locator or null only if unverified), relation (purpose), state (resolved/unresolved/unverified/ambiguous), criterionId optional. Exact version is required for resolved review/baseline. Core references remains optional unique local ID array; don't put revision suffixes there. Membership arrays ending Ids are local stable ID strings; freeze exact versions using subject refs. Other arrays may contain descriptive strings for non-identity constraints or objects with named keys as described below; facts requiring review/evidence use structured items. Approvals use actor, role, authority, decision, subjectRevision, at (UTC RFC3339), evidence. Gaps use item, reason, impact, owner, nextAction. Checks use criterion, result, evidence, reason; findings use key, description, impact, evidence, correction, disposition. Flow-specific fields and graph/actor constraints are defined below. No fabricated values. Actual source/asset locator must be authorized and remain under Project custody.

### UXR — User research context

- `sourceRefs` (array): Exact reviewed inputs: subject ID or external source key, revision/version and evidence locator; unresolved entries explicitly marked.
- `actors` (array): Actual or hypothetical personas/actors labeled
- `observations` (array): Actual source, method, consent/access scope, observation and uncertainty
- `hypotheses` (array): Proposed hypotheses, not observed findings
- `constraints` (array): Usability, privacy, accessibility and other constraints
- `questions` (array): Open research questions and planned evidence

### UXJ — User journey

- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `researchRefs` (array): Exact research context revisions or explicit hypothesis source
- `goal` (text): Actor goal and scenario
- `stages` (array): Stage identity, actor/action, goal, pain point and evidence/hypothesis
- `alternatives` (array): Alternative journeys and rationale
- `opportunities` (array): Proposed improvements and requirement implications

### UXS — Screen specification

- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `designRefs` (array): Actual SD or approved external behavior and permission references
- `purpose` (text): Screen intent
- `actors` (array): Actor/role context
- `entryExit` (array): Entry conditions, exits and resulting state
- `fields` (array): Input/display semantics, validation and constraints
- `actions` (array): User action, condition and expected response
- `states` (array): Loading, empty, error, success and other applicable states
- `permissions` (array): Assumptions and actual system authorization references
- `accessibility` (array): Applicable usability/accessibility criteria and constraints

### UXW — Wireframe or prototype

- `screenRefs` (array): Exact reviewed UXS versions
- `fidelity` (text): sketch / low / high / interactive
- `assets` (array): Actual file or representation references, revision, format and rights
- `navigation` (text): Interaction/navigation intent
- `limitations` (array): Untested behavior, design hypotheses and fidelity limits

### UXF — Screen flow

- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `designRefs` (array): Actual system design and interface references
- `entryNodes` (array): Explicit initiating node keys and triggers; see graph rules.
- `nodes` (array): Unique local key, screen ID/revision or state and context
- `edges` (array): From/to keys, trigger/action, condition and branch kind
- `endStates` (array): Terminal state keys and outcomes
- `representations` (array): Actual diagram/text asset references and revisions

### UXV — Usability/accessibility review

- `subjects` (array): Exact reviewed source versions
- `criteria` (array): Actual applicable usability/accessibility criteria; no blanket compliance claim
- `participants` (array): Actual participant/reviewer relationship, consent and access scope
- `checks` (array): Method, result pass/fail/not-run/unverified/not-applicable, evidence and reason
- `findings` (array): Finding, evidence, impact, correction and disposition
- `outcome` (text): proposed / changes-required / verified / rejected; not approval by itself
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

### UXH — Design handoff and baseline

- `scope` (text): Reviewed interaction scope and exclusions
- `subjects` (array): Exact selected UX versions
- `designRefs` (array): Actual SD or approved external design references
- `reviewRefs` (array): Actual review evidence and dispositions
- `assets` (array): Versioned asset locations and rights
- `implementationNotes` (array): Behavior, constraints and open handoff items
- `snapshotRef` (text): Retained exact selection for approved baseline
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

## Flow graph and actor boundaries (DEC-081 pilot refinement)

For a nonempty flow, explicitly declare `entryNodes` objects {key, trigger} with unique existing node keys and nonblank initiating event/context. Multiple entries are allowed for distinct actor scenarios; never infer entry from array order or a renderer. A blank draft may have empty arrays only with a recorded gap; it cannot pass flow validation. Every node has unique nonblank key and explicit actor (role/system/participant identity, not an actual user identity assumption). Each edge has from, to, condition, kind (normal/alternate/error), and handoff: null for same-actor transition; for cross-actor transition an object {fromActor, toActor, trigger, authorization} matching the node actors, describing the actual initiating event/message and proposed or reviewed authorization boundary. Actor switch is not an implicit session/identity transfer; access enforcement remains system-side. UX edges also have trigger/action. Identify missing authorization evidence as a gap; a described control is not proof of enforcement.

All endpoints must exist. Every node is reachable from at least one declared entry; every entry and nonterminal node has a path to a declared terminal. Terminal endStates objects {key, outcome} are unique existing nodes with no outgoing edges within the modeled scenario. Nonterminal nodes have outgoing edges. Retry/recovery cycles are allowed if a terminal is reachable; intentionally ongoing behavior is modeled as a bounded scenario with explicit handoff/exit (or a documented gap, not a passed finite-flow check). Document normal, alternate and applicable error paths, conditions and resulting states. Verify semantic branch coverage, actor boundaries, state and requirement/design references separately from graph structure.

A diagram is a derived view of an exact flow revision, not canonical truth. For Mermaid, generate node aliases starting at MM-001, MM-002, MM-003 in deterministic view order, using ASCII pattern `^MM-[0-9]{3,}$` and positive running numbers (MM-1000 and beyond allowed). Aliases are unique within the diagram and map one-to-one to represented canonical node keys (including reserved words such as end); no canonical key or artifact ID is renamed. Retain the exact mapping for each representation/source revision; aliases need not be stable across different diagrams or revisions; quote and escape label content using the actual renderer syntax, preserve actor labels and edge conditions, and keep a mapping back to source keys. Do not insert untrusted directives, links or executable HTML. Record representation path/version, source ID/revision, rendering tool/version, actual result and evidence when rendered; distinguish source-only, syntax/structure checks and actual rendering. Check rendered nodes/edges/labels against canonical flow, and visually review legibility before external issue. If rendering is unavailable or fails, report not-run/fail and provide a clearly labeled text/table alternative; do not claim rendered output. No renderer, browser or runtime is mandatory for ordinary documentation-first use.

Earlier pilot revisions remain historical evidence; review/migrate only explicitly authorized affected records under normal change control, never rewrite approved or unrelated Project records implicitly.

## Lifecycle and views

UX research may be hypothesis-only if labeled; actual observations and review checks require evidence. UXH freezes exact reviewed screen/flow/prototype versions and asset rights. A confirmation of prototype is not implementation or accessibility certification. Material changes to UX require scoped approval and revision/review; use existing PM/RE change process when those domains are affected.

Derived User Journey, Screen Design Overview, Screen Flow, wireframe/prototype and UX handoff views are not independent canonical records. Include source IDs/revisions/status, scope, gaps and actual disposition. Customer package follows Core customer-confirmation guidance; actual issuing is separate authorization. No mandatory renderer. Review all applicable [validation criteria](VALIDATION.md).

DEC-083 presentation: use [Document conventions](../../core/DOCUMENT_CONVENTIONS.md) and [Document style](../../core/DOCUMENT_STYLE.md). FL display IDs are not new canonical IDs. New/regenerated Mermaid aliases follow MM- convention; retain earlier representations, exact mapping and source revisions. Render and include diagram for deliverables when supported; missing required render is partial/blocked.
