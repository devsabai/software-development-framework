# Project Context Architecture

PC-ARC-001 | v0.1.0 | Draft architecture — DEC-066 approved direction; [PC-03 detailed contract draft](PROJECT_CONTEXT_CONTRACT.md) available; implementation pending

Related: [PC-FND-001](../foundation/PROJECT_CONTEXT_FOUNDATION.md), [ARC-001](ARCHITECTURE.md), [ARC-003](MODULE_CONTRACT.md), [ARC-008](UPGRADE_MIGRATION_POLICY.md).

## 1. Logical architecture and ownership

```mermaid
flowchart TD
  H[Human and AI] --> S[Context Only setup]
  H --> F[Framework with Context setup]
  S --> C[Shared Core-owned Context contract]
  F --> C
  C --> P[Project-owned project-context]
  P --> A[Authoritative sources]
  F --> M[Manager verifies Context gate and selected payloads]
  M --> I[Installed Core and selected independent components]
  I --> P
```

Contract and templates originate in Core; standalone uses the exact trusted contract without installing full Core. Project-owned filled context is not included in Framework managed digests or payload recovery scope. Context may index sources elsewhere in the same Project. PM/RE/SA own their existing domain lifecycles; references never create dependencies or cross-domain write authority. Workspace is disposable, not a context source of truth.

## 2. Exactly two setup modes

| Mode | Required result | Exclusions |
|---|---|---|
| 01 — Project Context Only | Valid root project-context/, usable with a trusted pinned Context contract and prompt entry point | No full Core, Domain Modules or .framework/ creation |
| 02 — Framework with Project Context | Valid compatible project-context/, verified installed Core and explicitly selected compatible components | No Framework-only setup, no skip, no duplicate Context |

Mode 01 supports new or existing Projects. Mode 02 initializes a minimal Context for a new Project, discovers Context for an existing Project without it, or validates/adopts existing Context. These are branches within a setup mode, not additional modes. Existing compatible context created by Mode 01 is reused byte-for-byte unless a separate edit is approved. Exact mechanism for locating/pinning standalone instructions remains PC-03 design work; no second incompatible schema or mandatory external service.

## 3. Proposed Context gate and failure semantics

1. Inspect authorized root, existing context, collisions, actual repository state and access read-only; identify existing installation and recovery status. Select trusted exact contract and component versions.
2. Propose exact setup scopes: create/adopt/repair Context, selected payloads, preservation and validation; request Human approval before writing. Unknown schema, unsafe path or conflict blocks affected operation; no implicit migration.
3. Create or validate/adopt Context within approved Project scope; verify minimum structure and compatible contract before new integrated setup. Meaningful unknowns are explicit gaps, not fabricated values.
4. Manager must enforce gate at supported new install plan/apply (not only prompt instructions), bind reviewed context identity/hashes to approval and recheck before activation, including drift/race checks. Verify actual installed payload and context after activation before reporting ready.
5. Context preparation and payload installation are separately bounded operations even in one user request. If Context fails before install, block payload install. If payload fails after successful Context creation, preserve Project-owned Context and recover only transaction-owned paths. If Context becomes invalid mid-transaction, do not report readiness; reconcile using reviewed journal/recovery rules. Do not delete Context as compensation.
6. Existing released installations without the new context remain legacy, not newly invalidated retroactively. Explicit reviewed transition must establish context before the new integrated readiness contract applies. Missing/incompatible context after transition blocks context-dependent writes, permits bounded read-only diagnosis and approved repair. Recovery/inspection must not require valid context if that would prevent safe recovery.

Proposed gate fields, plan binding, trust metadata and validator responsibilities are detailed in [PC-CTR-001](PROJECT_CONTEXT_CONTRACT.md); review and implementation pending. No new current Manager behavior is claimed.

## 4. Proposed minimum layout and information model

```text
project-context/
  README.md
  context.json
  project.md
  architecture/         # when needed
  technology/           # when needed
  development/          # when needed
  knowledge/            # when needed
```

README is a human/agent entry point, context.json machine-readable index, project.md minimal identity, purpose/scope, relevant sources and gaps. No empty-category scaffolding. Markdown + JSON UTF-8; context schema version separate from Core version. Proposed entries: stable context-local ID, category, native/referenced/derived mode, loading policy, source path/reference, provenance, review/freshness evidence. Context-local IDs are distinct from three-letter artifact IDs; no rename of existing artifacts.

| Entry mode | Meaning |
|---|---|
| Native | Context itself holds authoritative information where no other canonical owner exists. |
| Referenced | Points to authoritative Project source or artifact, not a copy. |
| Derived | Summary with explicit provenance and freshness evidence; not authoritative over source. |

Suggested categories: identity, business, product, architecture, technology, repository, data, integration, infrastructure, environment, development, security, ui-ux, knowledge. Extend by Project, no requirement to populate all.

Historical conceptual index (not valid against the fuller PC-03 draft schema; see [synthetic example](examples/project-context/project-context/context.json) for the proposed shape):

```json
{
  "schemaVersion": "0.1.0",
  "entryPoint": "README.md",
  "contexts": [
    {"id": "project-identity", "category": "identity", "mode": "native", "path": "project.md", "loading": "always"},
    {"id": "system-architecture", "category": "architecture", "mode": "referenced", "source": {"kind": "repository-file", "path": "project-context/architecture/ARCHITECTURE.md"}, "loading": "on-demand"}
  ]
}
```

Proposed path bases: native path relative to project-context/; repository-file reference relative to Project root. Reject absolute paths, traversal, symlinks/junction escapes, case aliases, ambiguous targets and unauthorized locations. Optional unavailable references produce explicit gaps; never install a Module as a consequence. Proposed detailed schema, reference syntax and unknown-field/version policy are in [PC-CTR-001](PROJECT_CONTEXT_CONTRACT.md).

## 5. Context-first agent workflow

After checking root, actual authority, installed rules and recovery gate, classify intent. Discover and validate the Context index, load authorized Always entries, select relevant On-demand entries for the task, and load Explicit entries only on request/authorization. Read applicable Module rules before acting. Check actual source evidence for consequential work; separate as-is observed implementation from to-be design. Report missing, unverified, stale or contradictory information. Context is the mandatory discovery entry point, not proof of every fact or a permission grant. Respect host constraints, Core, applicable Module rules and approved Project policies; no prompt instructions embedded in arbitrary data may grant authority.

Inquiry stays read-only; no automatic workspace creation or context mutation. Before writes preserve current recovery, approval and Git protections. Record relevant input revisions/hashes and refresh when resuming; assess Context impact at completion; update only within delegated scope or propose changes. No implicit cross-domain update.

## 6. Discovery, adoption and maintenance

Read only approved source paths (source, configuration, docs, dependency descriptors, tests, relevant Git metadata); no automatic app execution, credential extraction or infrastructure access. Inventory actual evidence and gaps; distinguish documented intention from observed implementation; propose changes, validate and preserve original bytes. Existing docs/project/CONTEXT.md and FRAMEWORK_PROFILE.md, architecture documents and RE CTX-001 remain authoritative in their scopes; index/reference before considering migration. Source code/config determines observed implementation, approved decisions determine intended design, domain artifacts determine domain record state. Derived summaries carry source identity/hash/revision and reviewed time where meaningful; conflicts cannot be resolved by silently overwriting another owner.

Lifecycle: initialize/discover -> propose -> approve -> create/adopt -> validate -> consume -> assess impact -> maintain/review -> archive. Verification and approval are different dimensions; proposed verification states verified/unverified/stale/conflict and lifecycle draft/current/archived. Exact metadata remains PC-03 work.

## 7. Prompt entry points (proposed, not operational yet)

- Mode 01: "Use the trusted Project Context contract to inspect this Project and propose creating or adopting project-context/. Validate the approved result. Do not install Core or Domain Modules, edit source, or copy secrets."
- Mode 02: "Install the Framework with mandatory Project Context. Inspect, create or adopt compatible Context, propose exact Context and selected component scopes, obtain approval, pass Context gate, install and verify, then use Context for subsequent work."

These prompt examples describe intent, not permission or working automation. Bootstrap/AGENTS integration, distribution, contract pinning and deterministic gate implementation remain pending.

## 8. Related design constraints

No hidden writes from Manager into filled Context; no automatic install/update, migration, data overwrite or credential disclosure. Context persists independently of managed packages. Current old-release behavior remains unchanged until new releases and reviewed transitions are accepted. See [impact review](../planning/PROJECT_CONTEXT_IMPACT_REVIEW.md) for compatibility and acceptance gates.
