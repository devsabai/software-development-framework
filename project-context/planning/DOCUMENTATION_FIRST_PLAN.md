# DFS — Documentation-First Simplification (DEC-077)

Status: Owner-approved direction and source development. Candidate only; not a released Framework or permission to adopt into a real consumer. V8 (Manager 0.16.0) and all historical releases remain immutable and supported within their recorded scope. Actual AISDF installation remains V7. Freeze new Manager infrastructure expansion unless a separate need is demonstrated.

## Objective

AI performs the operational work, Human determines direction and decisions. The Framework supplies portable knowledge, processes, document templates, validation and continuity. Routine adoption/use/update must not require Manager, Python, Git, a specific OS, activation runtime, package store or recovery engine. Optional tools, including Publishing and any executable validators, are invoked only for explicitly selected tasks and are not prerequisites. Preserve evidence, approval boundaries and artifact quality; no automatic publication, commit, push or migration.

## Ownership and initial design

- Framework-owned knowledge: a dedicated .aisdf/ folder in consumers; select Core and optional independent PM/RE. A simple VERSION.md identifies the consumer knowledge. The source map is authoring-only provenance outside the consumer knowledge directory (DFS-08 feedback). This new path deliberately avoids collisions with existing .framework/ managed payload. No in-place rewrite of any release.
- Project-owned: root AGENTS.md (existing instructions take precedence within authorized policy), project-context/, documents/, source and project selection (project-context/aisdf-selection.md). Preserve existing data. Select individual modules with Human authority, not a runtime allowlist.
- Local work: optional .workspace/ with existing AWR contract; protect private local work from shared Git, no mandatory workspace creation or configuration for small tasks. If ignore protection is unavailable use an authorized private workspace or visible plan; no automatic Git changes.
- Fresh Context: a separate draft documentation-first index profile, with no fabricated Manager origin/registry hashes. Existing compatible 0.1.0 Context remains Project-owned and can be read using its original meanings; preserve provenance without claiming cryptographic validation. Migration between profiles is separately approved, never implicit.
- Existing managed installations: inventory/read-only first. Unresolved recovery, conflicting instructions, modified managed files or overlapping roots are exceptions. Explicitly approve a transition/entry-point change; preserve old release, store, activation config and records. Do not run old and new operational instruction sets simultaneously or remove managed payload. Cleanup/migration only under a separately scoped decision.

## Work items and gates

| ID | Deliverable |
|---|---|
| DFS-01 | Inventory actual Core, PM, RE, Manager and Publishing; identify knowledge/runtime coupling. |
| DFS-02 | Define documentation-first ownership, entry point, approval, context and module selection. |
| DFS-03 | Source-only portable knowledge candidate preserving artifact specifications/templates; adapt operational gates. |
| DFS-04 | Adoption/update and existing-install transition instructions; simple consumer version, separate authoring provenance, no execution dependency. |
| DFS-05 | Verify candidate links, source mappings, unchanged contracts, no runtime dependency; disposable local scenarios (no-Git, selected modules, existing files, update, continuity). |
| DFS-06 | Native Windows/Linux and independent AI session pilot acceptance, including real PM/RE workflow evidence. |
| DFS-07 | Review/publish separately authorized documentation release and consumer entry points; no Manager version bump implied. |
| DFS-08 | UP-07 real external use/feedback; evolve Core and Domains rather than installer. |

Candidate identity DFS-DRAFT-01 is not a new released Component version and does not redefine existing Core/PM/RE version identities. Draft only. Tests distinguish static checks, simulated file-copy scenarios and real AI/Human operation. No automatic claim of Windows, process acceptance or ISO conformity. No commit/push/tag/release or external Project changes authorized by this direction approval alone.

## Source checkpoint — DFS-DRAFT-01

DFS-01–05 completed within local authoring and disposable test scope. See [candidate and review](../../candidates/dfs/README.md) for inventory, adoption/update and evidence. Source is not published; DFS-06 native Windows and independent AI/Human domain/session acceptance, DFS-07 release, and DFS-08 real external feedback remain open. No actual Project adoption or legacy cleanup authorized.

## Local domain pilot — partial DFS-06

[Local authoring pilot review](../../candidates/dfs/PILOT_LOCAL_REVIEW.md): two non-Git Linux fixtures, PM-only five records, RE-only four records, PLN-001 and REQ-001 draft revision 2, same-session stale-input reconciliation blocked further requirement writes. No real stakeholder decision, independent AI session, native Windows execution or release claim. DFS-06 stays open; use the prepared independent [pilot protocol](../../candidates/dfs/PILOT.md).

## Owner-approved Preview publication

Owner explicitly approved commit/push of DFS-DRAFT-01 and DFS-01–06 evidence (DFS-06 partial), with [Windows Quick Start](../../candidates/dfs/WINDOWS_QUICK_START.md) for disposable pilot use without Manager. Publish on main as Documentation-First Preview; no Stable Release, release tag, distribution replacement, actual consumer adoption or legacy migration. The earlier local-only authorization is superseded only for this bounded publication. DFS-06 independent native Windows/AI-Human evidence remains pending; DFS-07 preview publication is a partial milestone, not final release acceptance; DFS-08 real-use feedback pending.

## Real-project pilot authorization

Owner explicitly authorized Git publication for use in actual Projects. DFS-DRAFT-01 is a published real-use Preview, not Stable/Production. Target-specific authority and data preservation remain required; no source-agent access or writes to external Projects. The disposable-only restriction on preview consumption is superseded, not the independent Windows/AI-Human acceptance gate. This revision changes guidance/status only; prior pilot evidence at 149aa3e970959b7a6f6c9b3c680e1437f8b746e5 remains historical. Record full reviewed commit for actual feedback. DFS-06 remains open, DFS-07 preview published, DFS-08 real-use feedback intake may begin.

## DEC-078 — archive boundary (current)

Owner directs Documentation-First exclusively. Managed V8/CPA is archived, not an alternative installation/update route. AI must not read, search, fetch or execute archived managed sources, historical runtime or distribution. The exact pre-archive source snapshot is retained remotely; V8-specific source/delivery/CI is removed from active main. Existing Project-owned data and installed legacy payload remain preserved and inactive. Current source guides, Context discovery and focused DFS tests use current documentation only. See [Archive policy](../../ARCHIVE.md). DFS-06/07 acceptance remains open; DFS-08 real-use feedback is active.

## DFS-08 — consumer provenance simplification

Actual user reported SOURCE_MAP.json after adopting Documentation-First and asked what it does. Owner approved excluding it from consumer knowledge. Move it to candidates/dfs/SOURCE_MAP.json for authoring evidence only; consumer .aisdf/ contains VERSION.md, ADOPTION.md, core/ and selected modules/. Existing copies are inert metadata and may be removed only with target-specific approval; never follow historical paths. No actual external Project was accessed. This observation is real-use feedback, not full Windows/independent AI-Human acceptance.

## DEC-079 — role foundation and work-product routing

Owner approved Role-based collaboration with all role definitions and roadmap capability drafts. Role-based Preview: 12 roles, mandatory Core role policy/catalog/work-product/tooling guidance, 10 planned domain scope placeholders, five planned tooling integration drafts. PM/RE existing contracts and 22 templates preserved. Ask Human role and AI primary/support/mode before recommending selected available modules; switch roles without reinstall or permission increase. Project owns records, derived views and approved issued copies; Module defines semantics, tools optional. Future domain/tool implementation requires separate contract/process/template/validation/pilot work. No claims of implemented formal workflows beyond PM/RE pilots. Owner explicitly approved publication on main and bounded real-project pilot use. Real-use independent role pilot and native Windows acceptance remain pending; Stable acceptance is not approved.

## DEC-080 — plan-first continuity and evidence-based advice

Owner requested a plan before execution and step-by-step progress checkpoints for session continuity, plus fact-based advice without automatic agreement. Strengthen existing Core workflow, AWR use, workspace, role policy and adoption/update/entry points; preserve AWR v1 schema and PM/RE artifact contracts. Every execution needs a proportional plan and actual verified step updates before/after actions; read-only inquiry/discussion exempt. Use protected durable private storage when authorized; visible fallback discloses recovery limits. Reconcile actual side effects, changed files, inputs and approvals before continuing. Human decides material choices based on transparent recommendations, risks and evidence. Owner explicitly approved publication on main; independent session interruption/resume pilot pending. No Stable acceptance.

## DEC-081 — BA/SA and full SD/UX candidate

Owner approved BA/SA only, full SD (8 templates), full UX (7 templates) and combined Customer Confirmation Package. Candidate contracts follow Core identity, revision, trace, stage and evidence gates; no duplicate ownership or runtime. SD/UX not consumer-selectable before actual independent pilot and Owner approval. VV remains planned; actual test cases/procedures/review required for SI.03 completion. Preserve 22 prior review drafts locally and other roles/PM/RE contracts. Owner approved publication of DEC-081 candidate including flow refinement, mm_001 and optional tooling; no availability promotion.

DEC-081 optional tooling follow-up (Owner approved local guidance): add Core capability detection, platform-specific optional Mermaid preparation, offline package/browser/font guidance, troubleshooting and fallback. No required runtime, automatic install, new integration or module availability change. Separate CLI/platform smoke verification is needed before claiming target host readiness.


## DEC-082 — real-use feedback through Adopt/Update

Owner rejects a separate SD/UX pilot prompt and mandatory isolated trial. Keep only Adopt and Update; disclose maturity/limits of roles/modules and allow implemented-pending-pilot candidates in actual authorized Project work after acknowledgment and explicit selection. Preserve statuses and readiness/ISO gates; planned domains remain unavailable. Report defects and sanitized feedback for Human review and later Framework Update. Owner approved candidate publication on main; no automatic transfer, consumer changes or promotion.

## DEC-083 — role-driven project execution and delivery

Owner approved A–F implementation from 11 review drafts and AC01–10. Core workflow, role collaboration, PM planning and RE/SD/UX guidance, document delivery, decision/change/monitoring, tests. Preserve existing 37 domain templates, inherited PM/RE contracts and AWR v1. Default canonical + full readable Markdown + DOCX when supported by verified host capability; no mandatory runtime. Keep Module status, two setup prompts and actual approval/issue gates; Owner separately approved publication of the exact candidate scope on main.

DEC-083 presentation follow-up: implement DOCUMENT_CONVENTIONS and DOCUMENT_STYLE, update SD/UX rendering contract and tests; actual font and diagram verification where possible, regenerate private Clinic One (Case Study) example, disclose limitations. No runtime or canonical schema change.

## DEC-084 — Project Schedule & Gantt Visualization

Owner approved local guidance and verification: use existing PLN/TSK/MLS or approved external source; validate dates, dependencies, capacity and effort; same-source five-part schedule and actual Gantt rendering, no schema/runtime/status changes. Keep private case evidence out of publication. Owner reviewed the implementation report and separately approved publication of the exact 24 paths on main.
