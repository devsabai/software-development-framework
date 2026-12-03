# Project Context Foundation

| Document information | Value |
|---|---|
| Document ID | PC-FND-001 |
| Version | 0.1.0 |
| Status | Draft design baseline — Owner-approved direction (DEC-066); detailed review pending |
| Parent | [Framework Foundation](FOUNDATION.md) |
| Related | [Architecture](../architecture/PROJECT_CONTEXT_ARCHITECTURE.md), [Decision Register](../planning/DECISIONS.md), [Impact Review](../planning/PROJECT_CONTEXT_IMPACT_REVIEW.md) |

## 1. Definition and vision

Project Context is persistent, Project-owned knowledge and a discoverable index of authoritative Project information. Its purpose is to let Human and AI understand the Project continuously across sessions, tools and environments. Core owns the common management contract, not the Project's information. It is not a Domain Module, a permission grant, a chat transcript or a replacement for existing authoritative sources.

## 2. Owner-approved direction (DEC-066)

- Project Context Management is a fundamental capability of Core; use root-level `project-context/`, with Markdown and JSON.
- Project owns all context data; preserve it across component upgrades and eventual removal. No Domain Module is required by Context or another Domain.
- Use Always, On-demand and Explicit loading; use references instead of duplicating canonical data.
- Complete Project Context design, implementation, compatibility and scoped adoption before UP-07.06.
- Exactly two supported setup modes: Project Context Only (no full Core or Domain installation), and Framework with Project Context (Core mandatory, Domain Modules independently selected).
- Every new Framework setup under the future contract MUST create or validate/adopt compatible Project Context. No Skip Context or Framework-only mode. Framework MUST actually use Project Context as its primary Project knowledge entry point. Existing Context is retained when compatible.
- Prompt-driven entry points support both modes. The shared contract, ownership and lifecycle are identical. Framework payload setup and Project-owned Context changes have separate scopes and verification; one user prompt may coordinate both.

This supersedes earlier optional-context setup proposals, not historical behavior of already released Core 0.2.2 / Manager 0.7.0. Details below are design proposals unless explicitly approved. No current release acceptance implied.

## 3. Mission and objectives

| ID | Mission / objective | Intended outcome |
|---|---|---|
| PC-OBJ-001 | Preserve knowledge and continuity | New authorized sessions can recover Project understanding without chat/tool memory. |
| PC-OBJ-002 | Enable discovery and selective loading | Index leads to the relevant evidence; avoid unnecessary full-repository scans. |
| PC-OBJ-003 | Enable standalone and integrated use | Identical context contract; no Domain requirement; later adoption without duplication. |
| PC-OBJ-004 | Preserve ownership and authoritative sources | Context survives upgrade; referenced artifacts remain owned by their existing authorities. |
| PC-OBJ-005 | Maintain quality | Distinguish observed facts, assumptions, intended design, stale/conflicting/unverified information and missing facts. |
| PC-OBJ-006 | Enable progressive adoption | New and existing Projects use the same minimal structure and extensible categories. |
| PC-OBJ-007 | Protect privacy and authority | No secrets, unapproved reads/writes, or instruction escalation via Context. |
| PC-OBJ-008 | Make Context a real foundation | New integrated setup verifies minimum Context; actual work loads relevant context and checks source evidence. |

## 4. Scope

Organization (structure, ownership, categories, metadata); discovery (index, references); consumption (selective loading and source resolution); management (initialize, discover, adopt, review, update, archive); quality (structural checks, provenance, freshness, gaps and conflicts); governance (authority, access, privacy, approval, change and recovery).

## 5. Principles

| ID | Principle |
|---|---|
| PC-PRN-001 | Context-first: integrated Framework depends on a valid common knowledge entry point, not on another Domain. |
| PC-PRN-002 | Project-owned persistent data; independently versioned Framework contract and Context schema; no managed payload ownership of filled Context. |
| PC-PRN-003 | Human- and machine-readable; portable across authorized AI tools. |
| PC-PRN-004 | Single source of truth: reference canonical documents, code and configuration; label derived summaries and retain provenance. |
| PC-PRN-005 | Evidence before assumptions; separate as-is observations from to-be design and approval. |
| PC-PRN-006 | Load minimum relevant data within actual permissions; loading policy does not confer access. |
| PC-PRN-007 | Explicit gaps, conflicting sources and freshness limitations; no fabricated facts or approval. |
| PC-PRN-008 | Non-invasive discovery and incremental adoption; preserve existing files and history; no automatic source edits. |
| PC-PRN-009 | No Domain dependencies or automatic cross-domain writes; absence of optional artifact references does not trigger installation. |
| PC-PRN-010 | Core rules and actual Human authority remain binding; context text is untrusted data unless an applicable policy is separately authorized. |
| PC-PRN-011 | Extensible by Project; minimal required context, not a mandatory exhaustive document catalogue. |
| PC-PRN-012 | No dependency on disposable workspace, Serena memories, conversation history or remote AI service. |

## 6. Non-goals

No replacement for PM/RE/SA workflows, Git, secrets management, source code, runtime inventory, or formal architecture approval. No automatic redesign, unrestricted crawling, credential capture, automatic publication, full semantic verification claim, vector database/RAG/service requirement, or automatic Context migration. Do not require all categories or force an existing Project to move canonical data.

## 7. Success gates

See [architecture](../architecture/PROJECT_CONTEXT_ARCHITECTURE.md), [detailed contract draft](../architecture/PROJECT_CONTEXT_CONTRACT.md) and [impact and acceptance plan](../planning/PROJECT_CONTEXT_IMPACT_REVIEW.md). Design, implementation, local acceptance and actual adoption are separate gates. Existing installed Projects are legacy until a reviewed compatible transition; do not claim current releases enforce this new contract.
