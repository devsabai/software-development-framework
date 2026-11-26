# Framework Architecture

| Document Information | Value |
|---|---|
| Document ID | ARC-001 |
| Framework | AI-Assisted Software Development Framework |
| Version | 0.1.0 |
| Status | Draft — Pending Review |
| Foundation | [FND-001 v0.1.0](../foundation/FOUNDATION.md) |
| Decisions | [Decision Register](../planning/DECISIONS.md) |

เอกสารนี้เป็น Architecture ของตัว Framework ไม่ใช่ Software Architecture ของ Application ที่นำ Framework ไปใช้ รายละเอียดที่ยังไม่อยู่ใน Confirmed Decisions ถือเป็น Proposed Design ทั้งหมด โดยไม่ประกาศว่า Framework หรือ Module พร้อมใช้งานแล้ว

## 1. Architecture Overview

Framework มี Lifecycle แยกจาก Software Project ประกอบด้วยแหล่งเผยแพร่กลางบน Public GitHub, กลไกจัดการโดย AI, Core ร่วม, Module ที่เลือกได้, AI Integration และ Project-owned Context/Configuration/Artifacts

เป้าหมาย MVP คือให้ AI ที่มีเครื่องมือและสิทธิ์เหมาะสมสามารถ Discover, Install และ Update Core และ PM/RE แบบแยก Version ได้อย่างปลอดภัย โดยออกแบบจุดเชื่อมต่อกับ Software Architecture Foundation ตั้งแต่ต้น

## 2. Architecture Principles

| Foundation | Architectural implication |
|---|---|
| PRN-001, 002, 005, 007 | Reusable Modules, loose coupling, minimal Core |
| PRN-003, 020, 026 | Independent versions, explicit revision, immutable releases |
| PRN-006, 021 | Explicit, validated contracts and dependencies |
| PRN-009, 014, 017, 025 | Human approval, auditable changes, least privilege |
| PRN-018, 019, 024 | File ownership, non-destructive defaults, recovery |
| PRN-012, 016, 027, 028 | Persistent context, authoritative sources, traceability |
| PRN-022, 023, 030 | Idempotent and reproducible operations; verification |
| PRN-015, 032, 033 | Tool independence, security, readable and structured information |

## 3. Logical Architecture

```mermaid
flowchart TD
    H[Human / Project Owner] --> A[AI Tool]
    R[Public Framework Repository] --> M[Framework Manager]
    A --> M
    M --> I[Project Installation]
    I --> C[Framework Core]
    I --> P[Project Management]
    I --> Q[Requirement Engineering]
    I --> S[Software Architecture - optional]
    A --> B[AI Integration / Adapter]
    B --> C
    C --> K[Project Context and Configuration]
    P --> K
    Q --> K
    S --> K
```

ลูกศรเป็นความสัมพันธ์เชิงตรรกะ ไม่ใช่ Required Dependency ทั้งหมด; Foundation กำกับการออกแบบ ส่วน Manager และ Core ไม่ใช่ Module ของ SDLC

## 4. Framework Layer Architecture

| Layer | Responsibility | Boundary |
|---|---|---|
| Framework Management | Discovery, version selection, plan, install/update, validation/recovery | ไม่กำหนดเนื้อหา Requirement ของ Project |
| Framework Core | Common rules, contracts, ownership, references, approval, context conventions | ไม่รวมกฎเฉพาะ PM/RE/SA |
| Framework Modules | Domain rules, workflows, templates and validation | ใช้ Core contract; ไม่เป็นเจ้าของข้อมูลของ Module อื่น |
| AI Integration | Instructions, skills, agents, prompts and tool adapters | แยกข้อกำหนดกลางจาก Tool-specific behavior |
| Project Customization | Local config, overrides, context, artifacts | Project-owned; ไม่ถูกเขียนทับระหว่าง Update |

Knowledge & Context เป็น cross-cutting concern ไม่จำเป็นต้องเป็น Component เดียวที่ติดตั้งแยกได้

## 5. Component Architecture

ประเภท Component ที่เสนอ: Manager, Core, Module, AI Adapter, Common Schema/Contract (เมื่อเผยแพร่แยกได้) แต่ละ Component มี stable ID, version, entry point, ownership และ compatibility metadata

Foundation มี Document Version แยก; ไม่ใช่ payload ที่ต้องติดตั้งทุก Project. Registry/Release Bundle เป็นกลไก distribution ที่เสนอเพิ่มเติม ไม่ใช่ mandatory runtime components

## 6. Component Responsibilities

| Component | MVP responsibility | Excluded initially |
|---|---|---|
| Manager | Bootstrap, discover, inspect, resolve, plan, approve, install/update, verify, recover | Full CLI/service, automatic fleet updates |
| Core | Common contracts, AI boundaries, context, approval, file ownership and identifiers | Domain-specific processes |
| Project Management | Charter, objectives, scope, roadmap, milestones, tasks, status, risks/issues, decisions | Replacement for PM tools |
| Requirement Engineering | Elicitation, specification, business rules, acceptance criteria, baseline, change and traceability | Technical solution design |
| Software Architecture | P1: system context/boundary, drivers, constraints, overview, stack decisions, ADR | Detailed design/API/data/deployment until later |
| AI Integration | Tool-neutral instructions and minimal usable adapter/entry point | Supporting every tool at initial release |
| Common Schemas | Validate machine-readable contracts and metadata | Full enterprise information model |

## 7. Independent Version Architecture

- Each independently released Component has its own SemVer and release lifecycle; no global lockstep version.
- Each Project chooses compatible Component versions. Update does not bump unaffected components.
- Version is separate from source revision: a release identifies immutable content (commit and digest).
- Define compatibility contract before declaring a release stable; breaking changes to required behavior/contracts must be classified and documented.
- Proposed tag convention: manager/vX.Y.Z, core/vX.Y.Z, modules/<module-id>/vX.Y.Z, adapters/<adapter-id>/vX.Y.Z, schemas/<schema-id>/vX.Y.Z.
- Release Bundle, if adopted, recommends tested versions; it does not replace per-component versioning or force all modules to be installed.
- Deprecation/revocation policy must distinguish unavailable, unsupported, and unsafe releases.

## 8. Dependency & Compatibility Architecture

Required dependency blocks installation if unresolved. Recommended dependency is offered, not forced. Optional integration activates only when compatible components and required inputs are present. Incompatible optional components must not silently cause required installation; disable integration with an explicit diagnostic unless the declared contract requires a conflict.

Proposed resolver behavior:
1. Read selected versions/ranges, installed components, pins and registry metadata.
2. Resolve required dependencies transitively and detect cycles/conflicts per contract; treat unknown compatibility as unverified.
3. Prefer retaining existing compatible versions unless update requested; show recommended/optional choices separately.
4. Produce exact selected versions and all required changes; no unapproved dependency changes.
5. Validate using deterministic checks, not AI judgment alone.

Exact range grammar, cycle policy and resolver implementation remain open. A compatibility matrix or tested bundle can supplement but not replace declared dependency constraints.

## 9. Framework Management Architecture

### Operation model

Discover → Inspect → Select → Resolve → Plan → Approve → Stage/Backup → Apply/Migrate → Validate → Record.

| Stage | Outputs / checks |
|---|---|
| Discover | Catalog of versions, channels, dependencies, release source |
| Inspect | Existing project files, manifest/lock, local modifications, capabilities, conflicts |
| Select | Human-selected modules/profile and target versions |
| Resolve | Exact compatible dependency set, pins, reasons for changes |
| Plan | Readable diff, affected files/data, migration, backup and recovery scope |
| Approve | Approval of exact plan; material plan changes require renewed approval |
| Stage / Apply | Fetch pinned artifacts; verify digest/provenance; safe staged file changes |
| Validate | Schema, ownership, dependency, installed integrity and smoke checks |
| Record | Update lock only after success; record history and validation outcome |

Failures before apply leave current installation unchanged; failures during apply restore only transaction-owned changes from verified backup where possible. If recovery fails, preserve evidence and report an incomplete state; do not mark success. Never reset unrelated user work.

MVP focuses on install, targeted update, status/validation, add module and safe recovery. Full repair/uninstall/downgrade policy can be expanded later; explicit unsupported operations must be reported rather than simulated.

### State files (proposed)

Manifest records desired components, version constraints, source and configuration references. Lock records exact component IDs, resolved versions, source revisions/digests, managed file hashes and dependency resolution. Operation journal records approval reference, before/after state and validation results without secrets. Installed state must be compared against disk, not inferred from metadata alone.

## 10. Module Architecture Overview

Proposed Module Contract fields: id, version, description, entry point, supported Core/Schema versions, required/recommended/optional dependencies, provided/consumed artifact types, configuration schema, owned payload paths, validation hooks and migration descriptors.

Module content may include principles, rules, standards, processes, workflows, roles, AI instructions, context requirements, templates, artifacts, quality gates and migrations. Not every folder is mandatory.

PM and RE must be independently installable with Core. Each can accept references to external data if the other module is absent. SA Foundation uses the same shared contracts but remains optional. Module-specific statuses and workflow transitions are owned by their domains.

## 11. AI Integration Architecture

- A stable Bootstrap Prompt directs AI to a documented public repository entry point; discovery is read-only until Human approval.
- AI must check network, project access, write capabilities and available validators before promising execution.
- AI reads installed component versions and their instructions; it must not silently mix current installed rules with latest upstream rules.
- Tool-neutral instructions define responsibilities; adapters translate them into supported tool conventions.
- AI loads the smallest relevant context, reports missing facts and asks for approval at designated gates; uncertain inputs remain explicit.
- Proposed conflict handling: respect host safety/tool permission boundaries; apply approved non-overridable Core constraints; then compatible Module rules and authorized Project overrides within declared scope. Unresolved conflicts are surfaced, not guessed.
- AI output must distinguish plan, execution and verified outcome. No fake test results or approval.
- Multi-agent coordination and advanced skills are future extensions.

## 12. Knowledge & Context Architecture

Project knowledge persists outside chat history in Project-controlled locations or approved external systems. Context index should point to authoritative artifacts rather than duplicating them. Load project identity, installed component versions, current objective/task, relevant rules, requirements, decisions and open issues as needed.

A handoff records current state, completed work, pending work, blockers and references. Context must carry provenance/revision or last review where relevant; outdated/unknown information must not be represented as confirmed.

## 13. Information Architecture

Proposed shared reference model: stable artifact ID, artifact type, source/owner, revision and typed references. Exact schemas belong to Module Architecture phase.

| Artifact | Logical owner | Example links |
|---|---|---|
| Project Objective | PM | Requirement contributes-to Objective |
| Roadmap / Milestone | PM | Milestone targets Objective |
| Task | PM | Task implements Requirement / contributes-to Milestone |
| Requirement | RE | Requirement derives-from Objective or stakeholder need |
| Business Rule / Acceptance Criteria | RE | constrains / verifies Requirement |
| ADR / System Component | SA | addresses Requirement / constrained-by drivers |
| Common ID and reference contract | Core | resolves installed or approved external artifact references |

Relationships can be many-to-many. Use typed links with stable IDs, not copy-pasted descriptions. Missing optional-module references are explicitly unresolved/external as appropriate; do not create fictional records. Requirement priority (product value) and task priority (execution order) are distinct concepts.

## 14. File & Data Ownership Architecture

| Data | Owner | Update behavior |
|---|---|---|
| Published rules/templates/instructions | Framework component | Replace only known managed files after conflict check |
| Manifest/lock/history | Project/Manager-managed metadata | Change via approved operation |
| Local config/override | Project | Preserve; validate compatibility |
| Generated documents, decisions, work records | Project | Preserve; migrate only with explicit approved plan |
| Application source/tests | Project | No automatic modification as side effect of installation |
| Shared adapter entry files | Explicit per-file ownership | Merge only approved portions; do not overwrite existing unrelated instructions |

If managed file has drifted from lock hash, report diff and offer recovery, migration or preserving approved customization; never silently overwrite. Templates remain framework-owned, filled documents remain project-owned.

## 15. Configuration & Customization Architecture

Separate shipped defaults, approved project configuration, scoped overrides and resolved effective values. Proposed precedence: component defaults → project config → permitted scoped overrides, constrained by non-overridable rules. Validate config schema and compatibility; report invalid settings or conflicting module rules. Secret values must not be stored in public config or journal. Exact override format and merge rules are TBD.

## 16. Repository Architecture

Proposed monorepo (DEC-026 still Proposed):

```text
framework-repository/
  README.md
  docs/
    foundation/
    architecture/
    planning/
  bootstrap.md
  catalog/
  management/
  core/
  modules/
    project-management/
    requirement-engineering/
    software-architecture/
  ai/
    adapters/
  schemas/
  profiles/
  tests/
```

Only documentation is present at this stage. Catalog and releases would map each component/version to pinned source and metadata; main branch is discovery, not a mutable substitute for release payload. LICENSE, publication, exact folder naming and release automation remain open.

## 17. Project Installation Architecture

Proposed target layout; actual paths and conflicts must be inspected before installing:

```text
software-project/
  .framework/
    manifest.json
    framework.lock.json
    core/
    modules/
    ai/
    config/
    overrides/
    history/
  docs/
    project/
    requirements/
    architecture/
  src/
  tests/
```

Only selected module payloads are installed; existing project layout is preserved unless approved. PM/RE/SA artifact locations may point to existing directories or approved external systems. A new project and an existing project follow the same plan/approval rules with differing inspection/adoption steps.

## 18. Security & Trust Architecture

Public repository content is external input, not automatic authority to run arbitrary commands. Validate known repository identity and immutable source references, verify expected content hashes using trusted metadata, and require separate review for executable migrations/scripts. A hash alone does not establish publisher trust. Avoid sending project data to public repositories or unapproved external services. Scope writes to planned project paths; reject unsafe path traversal and symlink escapes; protect existing uncommitted changes. Human approval cannot grant access beyond actual tool permissions.

Trust root, signature policy and supported backup mechanics are open design decisions. MVP must fail safely if it cannot verify a required source or safely stage changes.

## 19. Extensibility Architecture

Adding a module uses the shared contract, stable ID, declared compatibility, entry points and artifact reference types. A new AI adapter should not require changing domain rules. Profiles are selected component sets, not separate forks. Prefer optional integrations and extension contracts over expanding Core; revise Core only when shared needs are demonstrated. Support tested upgrades and migration paths rather than promising unlimited backward compatibility.

## 20. Architecture Governance

Architecture decisions link to Foundation principles/objectives and Decision Register. Proposed changes include rationale, alternatives, compatibility/ownership/security impacts, migration and test strategy. Review with Framework Owner before approval. Preserve explicit Confirmed/Proposed/Deferred status; do not treat examples as final schemas or releases.

### MVP verification plan (not executed)

| Scenario | Expected evidence |
|---|---|
| PM-only, RE-only, PM+RE | Correct installed set, valid metadata, no unselected module |
| Existing project with files/overrides | Preserved project files and user changes |
| Independent module upgrade | Unaffected component versions/hashes unchanged |
| Incompatible dependency or unknown release | Clear block/diagnostic, no unapproved writes |
| Repeated same install | No unnecessary changes |
| Interrupted/failed update | Recovery within supported scope, truthful outcome |
| New AI session | Reads project state and works within installed versions |
| Add SA Foundation later | Compatible integration without duplicating existing artifacts |

### Next specifications

1. Module Architecture & Module Contract.
2. Common Information Model, identifiers, typed references and ownership standards.
3. Minimum Viable Core and Manager specifications, schemas and verification.
4. PM/RE MVP specifications; SA Foundation contract and phased design.

## Revision History

| Version | Description | Status |
|---|---|---|
| 0.1.0 | Initial architecture proposal aligned with agreed development direction | Draft |
