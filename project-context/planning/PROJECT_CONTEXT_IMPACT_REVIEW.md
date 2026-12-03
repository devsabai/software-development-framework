# Project Context impact review and workstream

PC-REV-001 | Draft v0.1.0 | DEC-066 | 2026-12-02

Design-only assessment of the checked repository at baseline a06e147. [Foundation](../foundation/PROJECT_CONTEXT_FOUNDATION.md) and [Architecture](../architecture/PROJECT_CONTEXT_ARCHITECTURE.md). No implementation, release, new installation, actual Context adoption or regression acceptance in this work.

## 1. Observed baseline and impact

| Area | Current observed behavior / version | Proposed impact |
|---|---|---|
| Core | 0.2.2; six files in core.json payload, optional docs/project/CONTEXT.md convention | New Context contract, schema/templates and entry point; mandatory context-first workflow; review work-record and artifact boundary without duplicating existing rules. |
| Manager | 0.7.0; managed payload plan/apply and compatibility checks, no new Context gate | Enforce compatible minimum Context before new integrated installation/activation; bind approved scope and inputs; retain inspection/recovery when Context invalid. |
| PM / RE | 0.1.1 each; Core >=0.2.0 <0.3.0 | Compatibility review; consume shared context through Core; no artifact schema change by default. |
| Publishing | 0.11.0; Core >=0.2.0 <0.3.0 | Compatibility review; preserve existing inputs/outputs and no Domain dependency. |
| Bootstrap / AGENTS | Existing prompt and session entry points | Two modes only for new contract, standalone pinned contract access, use context-first in integrated sessions. Preserve existing Project-owned AGENTS unless separately approved. |
| Upgrade / tracked install | ARC-008, DEC-065 state 0.3.0 | Classify context schema and gate transitions; no automatic migration, preserve context outside managed payload, review tracked portability and recovery. |
| Existing project records | docs/project/CONTEXT.md, FRAMEWORK_PROFILE.md, CTX-001 and PLN-001 | Reference/adopt only under separate reviewed scope. Preserve existing ownership and canonical records. |

## 2. Version and transition proposal

Candidate Core 0.3.0 and a new Manager candidate (exact version undecided) are proposed because this adds capability and changes required setup behavior. Core 0.3.0 is outside the declared range of all three installed consumers; do not install it on current internal dogfood state. Do not modify existing tag/package bytes or silently widen a manifest. Investigate independently released compatibility bridge versions for PM, RE and Publishing, validated against both old and new Core; update compatible consumers with exact approvals before a Core transition if supported. Manager currently supports one component per approved operation; no implicit multi-component upgrade. New integrated installations require exact supported set. Existing releases remain historical, not retroactively reclassified as broken. No direct transition declaration until compatibility, context preparation and recovery are reviewed and tested; T06–08 still conditional gates for actual migration. Context schema version independent of release version. No release or install authority from this review.

## 3. Workstream (Roadmap owns phase/gate sequence)

| ID | Scope | Completion gate |
|---|---|---|
| PC-01 | Foundation and confirmed direction | Foundation reviewed; DEC-066 recorded. |
| PC-02 | Context architecture and impact | Review two modes, trust and authority, gate/recovery, ownership and transition. |
| PC-03 | Detailed contract and standards | Exact schema, minimum required identity/gaps, path/reference policy, provenance/freshness, pinning, deterministic checks and approval/activation plan reviewed. |
| PC-04 | Core/Manager/Bootstrap integration | Explicit implementation approval; source-only development, new versions as appropriate, no mutation of retained release bytes. |
| PC-05 | Compatibility, tests and verified local release | Disposable real-version tests and acceptance evidence; approved release scopes; no public release claim. |
| PC-06 | Internal Context adoption | Separate exact scope and backup/restore; verified transition and real Context consumption; preserve original sources and records. |

PC-01/02 drafts prepared; [PC-03 contract, schemas and synthetic example](../architecture/PROJECT_CONTEXT_CONTRACT.md) drafted under Owner authorization for design only. PC-04 is next after detailed design review and separate implementation authorization; PC-05/06 remain gated. PC completion precedes UP-07.06; external pilot using the new contract also requires applicable readiness and separate target approval. Preserve existing PM tasks and status; any new Project-owned task allocation/dependencies require separate scoped adoption under installed PM rules. No parallel live task register.

## 4. Proposed acceptance scenarios (all not run)

| ID | Scenario and expected result |
|---|---|
| PC-T01 | Mode 01 new/existing Project: valid context, no full Core/Domain/.framework installation; unrelated bytes unchanged. |
| PC-T02 | Mode 02 fresh new/existing Project: valid minimum context before successful install; exact compatible components, real context load. |
| PC-T03 | Mode 01 -> Mode 02: reuse compatible existing context without rewrite/duplication. |
| PC-T04 | Missing/invalid/unsupported context: Manager blocks new integrated plan/apply without bypass or false ready. |
| PC-T05 | Context drift between approval and activation: reject or recover within exact transaction scope. |
| PC-T06 | Payload failure after context prepared: preserve context and existing Project bytes; recover managed state. |
| PC-T07 | Missing or corrupt context after activation: block affected writes, allow bounded diagnosis and approved repair/recovery. |
| PC-T08 | Always/on-demand/explicit loading and real task context use; no unauthorized reads or full scans by default. |
| PC-T09 | Structural/schema/duplicate/path/alias/symlink validation and malformed references, including missing optional targets; no Domain dependency. |
| PC-T10 | Native/reference/derived provenance, stale/conflicting evidence and as-is/to-be distinction; no invented approval or facts. |
| PC-T11 | Malicious instructions in context cannot grant authority; no secrets or unapproved mutation. |
| PC-T12 | Core/consumer update preserves context and unrelated data; exact supported compatibility transitions; blocked incompatible combinations. |
| PC-T13 | New session/tool and disposable workspace removal: context persists, no private workspace dependency. |
| PC-T14 | Tracked same-host clone with reviewed Context files; version/identity and Context validation; other hosts unverified until tested. |
| PC-T15 | Internal actual adoption and PM/RE Context use before UP-07.06; owner-authorized evidence, no fabricated independent sign-off. |

Tests distinguish deterministic fixture verification from live AI/semantic review, and pass/fail/not-run/unverified/not-applicable. No coverage or performance claims until measured.

## 5. PC-03 follow-up and remaining blockers

PC-CTR-001 proposes exact schema/contract 0.1.0, minimum three files and explicit unknown gaps, trusted Core-origin bundle identity, deterministic gate before managed plan/apply and activation, separate Context edit/recovery boundaries and legacy-safe transition. Manager 0.8.0 and Core 0.3.0 are suggested candidate targets, not approved releases. Actual bridge ranges/versions, runtime validator, trusted packaging, serialization and test evidence remain open. The earlier issues below are retained as review topics; proposed answers do not establish implemented support.

- Exact minimum required data, unknown/gap semantics and schema version compatibility.
- Trusted standalone instruction version/source and offline reuse; whether a small standalone helper is needed.
- Context gate implementation, plan digest/input binding, recovery and rollback boundaries; old-release transition path.
- Explicit authority and freshness checks for context maintenance; path containment and security validation limits.
- Compatibility bridge release sequencing, exact version ranges and Manager candidate; actual tests pending.
- Current internal Context absent at new root; no actual adoption authorized in this design-only task. Existing Publishing priority issue and T06–08 remain unresolved.

## 6. PC-03 design schema validation evidence

2026-12-02: exact SHA-256 readback of two draft schemas and two synthetic data fixtures was verified in an isolated analysis environment using existing jsonschema 4.26.0 (Draft 2020-12, date-time format checks). No dependencies installed or runtime changes made in the target Repository; jsonschema was unavailable in its two inspected Python environments.

| Check | Result |
|---|---|
| Manifest and identity schema against metaschema | 2/2 pass |
| Synthetic context.json and project.md JSON metadata | 2/2 pass |
| Negative structural cases | 16/16 rejected as expected |
| PC-T01–15 actual gate, trust, path security, runtime, recovery and live AI/Project acceptance | Not run |

Negative cases: unsupported schema/contract version, unknown property, missing/duplicate/archived/explicit mandatory identity, invalid mode, derived missing provenance, incomplete observation pair, invalid artifact ID, invalid reviewed date, unknown identity field missing gap, known field with gap, blank name, invalid slug. File digests (UTF-8/LF, exact readback):

| Design artifact | SHA-256 |
|---|---|
| project-context.schema.json | 14688f24d1cb8c8045efe5507f0e51df9a853b93f8f1bf0c6766dde05a5c585d |
| project-context-identity.schema.json | 034834283bc008b45887465f97c62ee08ae651cef0d7e7ec4dcd4eda2764b678 |
| synthetic context.json | 097e56a406440f340273d134061a58da7f9a2a2f22d841a8991a82c8bc364b11 |
| synthetic project.md | fe0ce2d777c660eedcf8798ffa5dba0887821a7d6d1c688dc3d3c5797440edc5 |

These results verify the design shapes only. The all-zero synthetic trust pin is not a valid release; no actual installation may accept it. Duplicate JSON keys, path traversal/aliases, cross-entry uniqueness, trust verification, actual source freshness, semantic correctness, approvals and recovery require checks beyond JSON Schema; PC-04/05 implementation and acceptance remain pending.
