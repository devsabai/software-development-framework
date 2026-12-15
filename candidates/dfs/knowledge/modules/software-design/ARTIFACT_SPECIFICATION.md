# SD artifact contract — candidate 0.1.0

Implemented-pending-pilot. Uses [Core artifact conventions](../../core/ARTIFACTS.md) and unique three-letter prefixes. No runtime validator or conformity claim. Canonical storage documents/markdown/software-design/records/ (or reviewed existing mapping); one Markdown record per ID, first fenced JSON envelope, narrative supplementary. Type is owning domain and declared local name. Template placeholders are not actual records. Record revision starts 1, UTC timestamps, increment meaningful changes, preserve history. Allocate serial only after checking actual Project inventory and reserved/retired IDs. Prefixes below are declared for this candidate, not globally allocated Project IDs.

## Catalog

| Prefix | Type | Record | Domain-specific metadata keys |
|---|---|---|---|
| SDS | software-design.design-specification | Design specification | scope, designLevel, sourceRefs, requirementRefs, context, componentIds, interfaceIds, flowIds, decisionIds, qualityConstraints, testDesignRefs, approvals |
| SDC | software-design.component | Component design | responsibility, designLevel, requirementRefs, inputs, outputs, behavior, states, dependencies, errorRecovery, qualityConstraints, rationale |
| SDI | software-design.interface | Interface specification | requirementRefs, participants, direction, operations, inputs, outputs, accessControls, errors, versionTiming |
| SDF | software-design.system-flow | System flow | requirementRefs, purpose, actors, trigger, preconditions, entryNodes, nodes, edges, endStates, designRefs, representations |
| SDD | software-design.design-decision | Design decision | sourceRefs, requirementRefs, alternatives, tradeoffs, recommendation, disposition, affectedRefs, approvals |
| SDV | software-design.review | Design review | subjects, criteria, reviewers, findings, checks, outcome, approvals |
| SDX | software-design.change | Design change | reason, affectedRefs, alternatives, impacts, disposition, implementationEvidence, approvals |
| SDB | software-design.baseline | Design baseline | scope, subjects, reviewRefs, testDesignRefs, stage, snapshotRef, approvals |

## Common metadata and field shape

All catalog fields plus status, sourceRefs, gaps and approvals (deduplicated if already listed) are present. Text means string or null only while draft with explicit gap; array means JSON array, empty when not applicable or not yet known (record reason if relevant). Domain narrative can explain, not override metadata. Common status: draft, in-review, verified, approved, baselined, superseded, rejected. Status verified requires actual recorded criteria/evidence; approved requires actual authorized decision for exact reviewed revision; baselined requires exact frozen selection and prior review/approval. Approval is not verification, and superseded versions remain traceable. Do not silently promote status. Review rejected/deferred disposition is not acceptance.

Reference arrays for sourceRefs, requirementRefs, designRefs, researchRefs, screenRefs, affectedRefs, reviewRefs, subjects and testDesignRefs use objects with subject (artifact ID or identified external source key), revision (positive record revision or actual external version string), evidence (locator or null only if unverified), relation (purpose), state (resolved/unresolved/unverified/ambiguous), criterionId optional. Exact version is required for resolved review/baseline. Core references remains optional unique local ID array; don't put revision suffixes there. Membership arrays ending Ids are local stable ID strings; freeze exact versions using subject refs. Other arrays may contain descriptive strings for non-identity constraints or objects with named keys as described below; facts requiring review/evidence use structured items. Approvals use actor, role, authority, decision, subjectRevision, at (UTC RFC3339), evidence. Gaps use item, reason, impact, owner, nextAction. Checks use criterion, result, evidence, reason; findings use key, description, impact, evidence, correction, disposition. Flow-specific fields and graph/actor constraints are defined below. No fabricated values. Actual source/asset locator must be authorized and remain under Project custody.

### SDS — Design specification

- `scope` (text): Intended system boundary and exclusions
- `designLevel` (text): overview / architecture / detailed
- `sourceRefs` (array): Exact reviewed inputs: subject ID or external source key, revision/version and evidence locator; unresolved entries explicitly marked.
- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `context` (text): Actors, environment, external systems and constraints
- `componentIds` (array): Selected SDC IDs
- `interfaceIds` (array): Selected SDI IDs
- `flowIds` (array): Selected SDF IDs
- `decisionIds` (array): Selected SDD IDs
- `qualityConstraints` (array): Applicable quality characteristics with targets or explicit gaps
- `testDesignRefs` (array): Actual test cases/procedures and review versions if available; absent is a gap
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

### SDC — Component design

- `responsibility` (text): Single component purpose and boundary
- `designLevel` (text): overview / architecture / detailed
- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `inputs` (array): Named data/events and conditions
- `outputs` (array): Named results/events and conditions
- `behavior` (text): Detailed behavior or overview with level stated
- `states` (array): Relevant states and transition rules
- `dependencies` (array): Component/interface references with version evidence
- `errorRecovery` (array): Failure paths, responses and recovery
- `qualityConstraints` (array): Applicable quality and implementation constraints
- `rationale` (text): Alternatives or linked decision evidence

### SDI — Interface specification

- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `participants` (array): Source/target systems/components/actors
- `direction` (text): Inbound / outbound / bidirectional / internal or explicit direction description
- `operations` (array): Operation/event identity, preconditions and outcomes
- `inputs` (array): Input semantics, constraints and validation
- `outputs` (array): Output semantics, constraints and effects
- `accessControls` (array): Authentication and authorization requirements/assumptions; no secrets
- `errors` (array): Error behavior, retry/idempotency and recovery as applicable
- `versionTiming` (array): Protocol/version/timing and compatibility constraints

### SDF — System flow

- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `purpose` (text): Scenario and intent
- `actors` (array): Actors or component identities
- `trigger` (text): Event that starts the flow
- `preconditions` (array): Required state or conditions
- `entryNodes` (array): Explicit initiating node keys and triggers; see graph rules.
- `nodes` (array): Unique local node key, actor, action and relevant design/requirement reference
- `edges` (array): From/to node keys; condition and path kind: normal, alternate or error
- `endStates` (array): Terminal node keys and resulting state
- `designRefs` (array): Exact component/interface/design revisions
- `representations` (array): Reviewed text/diagram asset references and versions

### SDD — Design decision

- `sourceRefs` (array): Exact reviewed inputs: subject ID or external source key, revision/version and evidence locator; unresolved entries explicitly marked.
- `requirementRefs` (array): Source requirement ID or external source key, exact revision, criterion ID if applicable, relation and resolution state.
- `alternatives` (array): Feasible alternatives and criteria
- `tradeoffs` (array): Evidence, risks and uncertainties
- `recommendation` (text): Proposed choice and reasoning
- `disposition` (text): proposed / approved / rejected / deferred
- `affectedRefs` (array): Exact affected subject revisions
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

### SDV — Design review

- `subjects` (array): Exact reviewed subject versions
- `criteria` (array): Correctness, feasibility, consistency, traceability and intended detail; applicable criteria
- `reviewers` (array): Actual actor, assigned role and relationship to author
- `findings` (array): Finding ID/local key, issue, severity, evidence, correction and disposition
- `checks` (array): Criterion, result pass/fail/not-run/unverified/not-applicable, evidence and reason
- `outcome` (text): proposed / changes-required / verified / rejected; not approval by itself
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

### SDX — Design change

- `reason` (text): Change request and initiator
- `affectedRefs` (array): Exact prior affected versions
- `alternatives` (array): Options, including defer
- `impacts` (array): Requirements, interfaces, tests, cost/schedule, risk and quality
- `disposition` (text): proposed / approved / rejected / deferred
- `implementationEvidence` (array): Actual modified/reviewed versions and revalidation
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

### SDB — Design baseline

- `scope` (text): Frozen design selection and exclusions
- `subjects` (array): Exact retained subject versions
- `reviewRefs` (array): Actual reviewed versions and unresolved findings disposition
- `testDesignRefs` (array): Actual integration test cases/procedures and reviews or explicit missing evidence
- `stage` (text): confirmation / construction
- `snapshotRef` (text): Retained immutable source snapshot or explicit manifest and custody
- `approvals` (array): Actual decision evidence only: actor, role, authority, decision, subject revision, time and evidence.

## Flow graph and actor boundaries (DEC-081 pilot refinement)

For a nonempty flow, explicitly declare `entryNodes` objects {key, trigger} with unique existing node keys and nonblank initiating event/context. Multiple entries are allowed for distinct actor scenarios; never infer entry from array order or a renderer. A blank draft may have empty arrays only with a recorded gap; it cannot pass flow validation. Every node has unique nonblank key and explicit actor (role/system/participant identity, not an actual user identity assumption). Each edge has from, to, condition, kind (normal/alternate/error), and handoff: null for same-actor transition; for cross-actor transition an object {fromActor, toActor, trigger, authorization} matching the node actors, describing the actual initiating event/message and proposed or reviewed authorization boundary. Actor switch is not an implicit session/identity transfer; access enforcement remains system-side. UX edges also have trigger/action. Identify missing authorization evidence as a gap; a described control is not proof of enforcement.

All endpoints must exist. Every node is reachable from at least one declared entry; every entry and nonterminal node has a path to a declared terminal. Terminal endStates objects {key, outcome} are unique existing nodes with no outgoing edges within the modeled scenario. Nonterminal nodes have outgoing edges. Retry/recovery cycles are allowed if a terminal is reachable; intentionally ongoing behavior is modeled as a bounded scenario with explicit handoff/exit (or a documented gap, not a passed finite-flow check). Document normal, alternate and applicable error paths, conditions and resulting states. Verify semantic branch coverage, actor boundaries, state and requirement/design references separately from graph structure.

A diagram is a derived view of an exact flow revision, not canonical truth. For Mermaid, generate node aliases starting at MM-001, MM-002, MM-003 in deterministic view order, using ASCII pattern `^MM-[0-9]{3,}$` and positive running numbers (MM-1000 and beyond allowed). Aliases are unique within the diagram and map one-to-one to represented canonical node keys (including reserved words such as end); no canonical key or artifact ID is renamed. Retain the exact mapping for each representation/source revision; aliases need not be stable across different diagrams or revisions; quote and escape label content using the actual renderer syntax, preserve actor labels and edge conditions, and keep a mapping back to source keys. Do not insert untrusted directives, links or executable HTML. Record representation path/version, source ID/revision, rendering tool/version, actual result and evidence when rendered; distinguish source-only, syntax/structure checks and actual rendering. Check rendered nodes/edges/labels against canonical flow, and visually review legibility before external issue. If rendering is unavailable or fails, report not-run/fail and provide a clearly labeled text/table alternative; do not claim rendered output. No renderer, browser or runtime is mandatory for ordinary documentation-first use.

Earlier pilot revisions remain historical evidence; review/migrate only explicitly authorized affected records under normal change control, never rewrite approved or unrelated Project records implicitly.

## Lifecycle and views

Design specification selects components/interfaces/flows/decisions. A confirmation-stage snapshot may be partial; construction baseline requires detailed reviewed design, actual test cases/procedures and review or explicitly reported incomplete gate (never label complete). SDX records affected exact versions and disposition before material updates; SDV records actual verification separately; SDB retains exact selected subjects.

Derived Functional Design Overview, architecture/detail, system flow, interface register and design traceability views are not independent canonical records. Include source IDs/revisions/status, scope, gaps and actual disposition. Customer package follows Core customer-confirmation guidance; actual issuing is separate authorization. No mandatory renderer. Review all applicable [validation criteria](VALIDATION.md).

DEC-083 presentation: use [Document conventions](../../core/DOCUMENT_CONVENTIONS.md) and [Document style](../../core/DOCUMENT_STYLE.md). FL display IDs are not new canonical IDs. New/regenerated Mermaid aliases follow MM- convention; retain earlier representations, exact mapping and source revisions. Render and include diagram for deliverables when supported; missing required render is partial/blocked.
