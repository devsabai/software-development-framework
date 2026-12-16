# Framework Development Roadmap

**Current workstream: DFS only (DEC-077/078/079/080/081/082/083/084).** DEC-084 schedule and Gantt approved for candidate publication; independent acceptance pending. DEC-083 integrated role-driven execution, delivery and presentation conventions approved for candidate publication; independent acceptance pending. DEC-082 candidate approved for publication: Adopt/Update only, disclosed maturity and explicit selection of implemented candidates in actual Projects, no promotion. DEC-081 candidate approved for publication: BA/SA, full SD/UX, combined package, flow contract, mm_001 and optional tooling; independent pilot and readiness approval pending. DEC-080 plan-first continuity and evidence-based advice approved for Preview publication; independent continuity pilot pending. Role-based Preview approved for publication and real-project pilots: 12 role definitions, 10 planned Module scopes, work-product routing and optional tooling drafts. Independent role pilot and later Module/tool implementation remain pending; PM/RE are the only available-pilot domains. Owner directs real-project Documentation-First pilot and feedback. Managed V8 is archived; do not read or resume legacy phases, release work or prior managed approvals. See [Archive policy](../../ARCHIVE.md), [DFS plan](DOCUMENTATION_FIRST_PLAN.md) and [current preview](../../candidates/dfs/README.md). The historical roadmap below is retained for record custody; only the current DFS workstream is active. Native Windows/independent AI-Human results and Stable acceptance remain pending.

Agreed direction: Think Together, Build Incrementally. ลำดับด้านล่างเป็นแนวทาง ไม่ใช่ Waterfall; สามารถทบทวน Core และ Contract จากผลการทดลองได้

| Phase | Work | Deliverable | Status |
|---|---|---|---|
| 00 | Foundation | Reviewed Foundation Baseline | Draft review |
| 01 | Framework Architecture | Architecture Baseline | Draft review |
| 02 | Module Architecture & Common Standards | Module Contract, information model, ownership, ID, metadata, traceability | Pilot design baseline ready (delegated) |
| 03 | Minimum Viable Core & Manager | Bootstrap, Core/Manager local candidates, install/direct update/status | Local pilot slice implemented; synthetic tests passed; broader features deferred |
| 04 | Project Management MVP | [PM Foundation](../modules/project-management/FOUNDATION.md), [Process Specification](../modules/project-management/PROCESS_SPECIFICATION.md), artifacts and workflow | Foundation/process drafts; artifact design approved (DEC-044) |
| 05 | Requirement Engineering MVP | [RE Foundation](../modules/requirement-engineering/FOUNDATION.md), [Process Specification](../modules/requirement-engineering/PROCESS_SPECIFICATION.md), artifacts and workflow | Foundation/process drafts; artifact design approved (DEC-044) |
| 07 | PM/RE Pilot Projects & Dogfooding | ทดลอง PM/RE กับ Framework เองและ Project จริงหลัง Module พร้อม | Planned — before SA |
| 08 | Improvement & Stable Releases | Feedback, compatibility, release gates and update testing | Planned — iterate after early pilot |
| 06 | Software Architecture Foundation | System context/boundary, constraints, drivers, overview, ADR | Deferred until PM/RE real-use feedback |
| 09 | Full Software Architecture | Detailed component, API, data, integration, deployment design | Future |
| 10 | Expansion | Development, QA, Security, DevOps และ Module อื่น | Future |

Phase numbers are retained as stable roadmap IDs; actual execution order now puts the PM/RE pilot and feedback before SA (DEC-036). See [Pilot Readiness](PILOT_READINESS.md) and [Phase 02/03 Review](PHASE_02_03_REVIEW.md). Public release is a separate gate, not required for domain design.

## Phase 02 design breakdown

| Phase | Deliverable | Status |
|---|---|---|
| 02.1 | [Independent Module Architecture (ARC-002)](../architecture/MODULE_ARCHITECTURE.md) | Approved design baseline 0.1.0 (DEC-035) |
| 02.2 | [Module Contract (ARC-003)](../architecture/MODULE_CONTRACT.md) | Accepted pilot baseline (delegated) |
| 02.3 | [Common Information Model](../architecture/INFORMATION_MODEL.md) | Pilot baseline |
| 02.4 | [Common Standards](../standards/README.md) | Pilot baseline |
| 02.5 | [Cross-Module Reference Standard](../architecture/MODULE_REFERENCES.md) | Pilot baseline |
| 02.6 | [Phase Review & Validation](PHASE_02_03_REVIEW.md) | Design review done; runtime tests separate |

## Phase 04/05 — domain design and publishing

- Confirmed Owner inputs: DEC-040–043 (Hybrid ISO-informed, solo/team, methodology independent, Markdown/Mermaid, derived HTML/XLSX/DOCX, project-defined delegation and templates).
- [ISO reference mapping](../modules/ISO_MAPPING.md), PM and RE Foundation and Process Specification drafts available for review. Each process specification has nine Framework process groups, roles, proposed lifecycle/approval defaults and ten unexecuted pilot scenarios. Approved artifact design baselines [PM-ART-001](../modules/project-management/ARTIFACT_SPECIFICATION.md), [RE-ART-001](../modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) and [ARC-007 Template Contract](../architecture/TEMPLATE_CONTRACT.md) now available with synthetic Markdown records and style/composition JSON examples. [Document Publishing MVP](../../publishing/README.md) v0.9.0 adds independently installable shared payload (DEC-052); v0.8.0 implements documents/ root with sibling markdown/generated and top-level index/version (DEC-049); v0.7.0 adds version history with per-version historical indexes and retained generation links; v0.6.0 adds shared HTML/Office style and Framework default + explicit Project override (DEC-047); uses Owner-approved module-grouped documents/markdown and documents/generated defaults (DEC-049 supersedes DEC-046) and adds an offline project export index.html with forward/back relative links, explicit source freshness checks and current-pointer integrity; implements draft-only source validation, five document-specific recipes (mapping v0.2.0), style, HTML roadmap timeline and register search/filter/sort, rich narrative and basic local Mermaid PNG with read-back HTML/XLSX/DOCX, per-root batch/status. Next: UP-03–06 before real Project adoption; UP-02 local PM/RE draft packages and AI entry points created and install-tested; complete needed domain validators, visual QA and approval/issued support before formal delivery. Selective ISO work product mapping completed for draft; exhaustive task/conditional coverage remains open.
- [Document Publishing Architecture ARC-006](../architecture/DOCUMENT_PUBLISHING.md) is a cross-cutting design draft, not a Domain Module. A draft-only publishing slice now generates all five initial recipes and verifies table data, narrative and embedded basic Mermaid PNG; 23 publishing + 12 Manager tests passed. All five synthetic recipes data-verified-draft. No other Domain dependency. Unsupported diagram syntax/runtime failure remains explicitly pending; no full ARC-007 acceptance. Prioritize one PM plan/task view and one RE deliverable, then expand required work products. Real-use gate includes configured output consistency and project templates; no full publishing platform required.
- Core candidate v0.2.0 implements the approved three-letter ID convention in instructions; Manager v0.2.0 adds explicit shared Publishing install and state format 0.2.0, keeping legacy Domain-only state support. Further publishing changes require independent versioning. PM/RE local 0.1.0 packages now available in modules/; no public release or real Project adoption.

## Upgrade readiness workstream — DEC-050

[ARC-008 Upgrade & Migration Policy](../architecture/UPGRADE_MIGRATION_POLICY.md) v0.1.0 is the common working design for Core, Manager tooling, Domain Modules and shared infrastructure including Publishing. Direction authorized; bounded local implementation and re-acceptance recorded. Keep stable phase IDs; follow the conditional release gates below before any affected real Project transition.

| Work item | Scope | Status |
|---|---|---|
| UP-01 | Common upgrade policy, ownership, pinning, supported transitions, backup/recovery and acceptance scenarios | Design recorded (ARC-008) |
| UP-02 | PM/RE AI entry points and self-contained independent packages | [Local draft packages 0.1.0 created; disposable install tests passed](DOMAIN_PACKAGE_REVIEW.md); workflow acceptance pending |
| UP-03 | Separately versioned Publishing package, explicit selection, compatibility/runtime descriptor and lock integration | [Local payload installation and installed rendering tested](SHARED_PUBLISHING_PACKAGE_REVIEW.md) (DEC-052); runtime provision explicit |
| UP-04 | Manager direct update and compatibility/preflight extensions, approved plan and exact payload scope | Local direct update including Core consumer compatibility and effective-style preflight tested (DEC-053/054); full semantic/runtime validation pending |
| UP-05 | Reviewed config/artifact/layout migrations, verified backups, durable journal, scoped rollback/recovery | [Bounded local implementation](EXTENDED_UPGRADE_REVIEW.md): config/PM/RE artifact/root migration transforms, install/update and early recovery, missing marker detection tested (DEC-054); real future transition descriptors, full semantic and hardware power-loss acceptance pending |
| UP-06 | Disposable actual-version upgrade, failure/crash/recovery and isolation tests UPG-T01–17 | [Acceptance evaluated](UPGRADE_ACCEPTANCE_REVIEW.md) (DEC-055): 10 pass / 6 unverified / 1 fail; initial result, superseded by UP-06.1 re-acceptance |
| UP-06.1 | Remediation and re-acceptance | [DEC-056 review](UPGRADE_REMEDIATION_REVIEW.md): 14 pass / 3 unverified / 0 fail; UP06-B01 closed, actual migration transitions T06–08 remain unverified |
| UP-06.2 | [Component Release & Distribution Foundation](../../releases/README.md) — component tags, immutable-by-convention local snapshots, verified ZIPs, exact registry and released-package installation | [DEC-060 / local release review](LOCAL_RELEASE_REVIEW.md): UP-06.2.01–07 implemented and tested in local scope; public release/retention deferred UP-10 |
| UP-06.3 | Repository & Release Storage Standardization — UTF-8/LF source, tracked attributes/editor settings, reserved ignored releases/storage and exact historical release preservation | [DEC-061 / review](REPOSITORY_STANDARDIZATION_REVIEW.md) — local implementation and targeted tests; future releases use all-LF text payloads |
| UP-06.4 | Project Agent Entry Point & Component Management | DEC-062: completed local Manager 0.6.0 release candidate, exact retained packages and extracted Manager tests; [review](PROJECT_AGENT_ENTRY_POINT_REVIEW.md) |
| UP-06.5 | Agent Work Management & Session Continuity | DEC-063: completed local Core 0.2.2 candidate; seven-version verified snapshot and released-package tests; [review](AGENT_WORK_MANAGEMENT_REVIEW.md) |
| UP-07 | [External dogfooding & feedback-driven continuation](UP07_EXTERNAL_DOGFOODING_PLAN.md) — DEC-075 | **Active; source-side preparation, actual external-use evidence pending** for UP-07.06–.10. Historical [DEC-064 internal dogfooding](INTERNAL_DOGFOODING_REVIEW.md), UP-07.01–.05 and UP-07.4 evidence retained. [PLN-001](../../documents/markdown/project-management/records/plans/PLN-001.md) preserves original internal task states, not the live external scope. [Usage/evidence guide](UP07_EXTERNAL_USAGE_GUIDE.md); [feedback register](FRAMEWORK_FEEDBACK_REGISTER.md). |
| UP-07.4 | [Tracked Installation & Git Portability](TRACKED_INSTALLATION_DESIGN.md) — inserted after UP-07.04, before UP-07.05 | DEC-065: UP-07.4.01–.05 source implementation and [scoped fixture acceptance](TRACKED_INSTALLATION_ACCEPTANCE_REVIEW.md) complete (Manager 0.7.0 candidate, 107/107 tests); .06 [verified local release](TRACKED_INSTALLATION_RELEASE_REVIEW.md) complete (Manager 0.7.0, 8 registry entries, 15/15 extracted tests); .07 [actual portable metadata transition](TRACKED_INSTALLATION_TRANSITION_REVIEW.md) applied/verified (0.3.0, 68 payload files unchanged); [exact Git policy applied/verified](TRACKED_INSTALLATION_GIT_POLICY_REVIEW.md); [exact staging scope](TRACKED_INSTALLATION_STAGING_SCOPE.json) approved; [local shared baseline committed and history verified](TRACKED_INSTALLATION_COMMIT_REVIEW.md); [actual clone verification](TRACKED_INSTALLATION_CLONE_REVIEW.md) passed (260/260 tracked bytes, 70/70 shared hashes, offline/trusted status and history); **complete — same-host scope**; [UP-07.05 exact adoption scope](INTERNAL_DOGFOODING_ADOPTION_SCOPE.json) separately approved and completed in draft scope |
| UP-07.1 | [Controlled External Project Pilot](EXTERNAL_PROJECT_PILOT.md) — local fresh install on approved new non-production Project or disposable copy; PM/RE draft workflow and optional publishing; applicable tracked clone/verify tests after UP-07.4 | DEC-058: preparation authorized; [PC-05 remote distribution review](PC05_REMOTE_DISTRIBUTION_REVIEW.md) records owner-published controlled pre-release, original tags, verified anonymous download, fresh clone and both disposable setup modes passed. Actual target/scope approval and real external pilot pending. May run alongside UP-07 |
| UP-08 | Migration Acceptance — T06/T07/T08 on actual reviewed transitions | Mandatory conditional release gates; run before any affected transition, even during UP-07; otherwise review after dogfooding; [Git-first backup proposal](GIT_FIRST_BACKUP_PROPOSAL.md) for design review only, existing gates unchanged |
| UP-09 | Final Regression & Acceptance | Re-run combined suite, applicable ARC-008, GIT-T01–16 portability and domain workflow scenarios; review remaining gaps |
| UP-10 | Release Readiness | Owner approves supported release scope, trust/distribution, documentation, recovery/retention and external adoption gates |

DEC-057: [Conditional Migration Release Gates](../architecture/UPGRADE_MIGRATION_POLICY.md#11-conditional-migration-release-gates-dec-057) retain T06–08 as unverified until the exact transition passes. Manager 0.6.0 operator CLI continues to block declared migration paths. UP-08 is revisited after UP-07/07.1 or immediately on a relevant change; no deadline or forced breaking change. Do not require all future migrations for an explicitly limited fresh-install disposable test. Do not advertise supported real upgrades or run migration on a real Project until relevant transition and recovery gates pass. No Domain-to-Domain dependency or automatic update. Public release trust and formal issued workflow remain separate gates.

## Project Context workstream — DEC-066

Owner-approved Context-first direction: exactly two setup modes (Project Context Only, Framework with mandatory Project Context). [Foundation](../foundation/PROJECT_CONTEXT_FOUNDATION.md), [Architecture](../architecture/PROJECT_CONTEXT_ARCHITECTURE.md), [Impact review and acceptance plan](PROJECT_CONTEXT_IMPACT_REVIEW.md). These are design drafts, not current runtime features.

| Work item | Scope | Status |
|---|---|---|
| PC-01 | Project Context Foundation | Draft prepared; approved direction recorded |
| PC-02 | Architecture and Core/Manager impact | Draft prepared; review pending |
| PC-03 | [Detailed Context Contract & Standards](../architecture/PROJECT_CONTEXT_CONTRACT.md) | Draft contract, schemas and synthetic fixture prepared; design review pending |
| PC-04 | [Core/Manager/Bootstrap integration plan](PROJECT_CONTEXT_IMPLEMENTATION_PLAN.md) | D1–D6 approved; [technical freeze](PROJECT_CONTEXT_TECHNICAL_SPEC.md); [implementation checkpoints](PROJECT_CONTEXT_IMPLEMENTATION_PROGRESS.md); [PC-REV-004 final source acceptance](PROJECT_CONTEXT_FINAL_ACCEPTANCE.md): source execution and review complete; combined regression 245 pass / 1 skip / 0 failure / 0 not run (246 methods); PC-T14 same-host clone passed; Owner accepted PC-REV-004 and scoped PC-T09/13 and cross-platform residuals on 2026-12-02; PC-04 formally closed (source acceptance only); no release/adoption approval |
| PC-05 | [Release Readiness Plan (PC-PLN-002)](PROJECT_CONTEXT_RELEASE_READINESS_PLAN.md) | Completed: Owner accepted exact [PC-REV-013](PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md), scoped PC-R01-09 and retained limitations; 13-version verified local candidate, independent backups and catalogue committed; frozen b41bc2c unchanged |
| PC-06 | Internal Context adoption | Completed under Owner delegated execution; [PC-REV-014 actual adoption](PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md): independent backup/restore, trusted Context, four exact component upgrades, 79 shared files, ready state, PC-T15 actual scoped PM/RE Context use passed; canonical records preserved; optional publishing priority gap remains |

Execution sequence: UP-07.05 and PC-01–06 completed within accepted local scope. Owner approved the [external-use continuation](UP07_EXTERNAL_DOGFOODING_PLAN.md) (DEC-075); do not resume original internal tasks automatically. Current native planning authority governs external-use gates; original UP/TSK IDs, canonical PM/RE task states and historical evidence preserved. Published consumer V8 Manager 0.16.0; actual AISDF installation V7 Manager 0.15.0, Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0; PM/RE personal activation disabled. Target-specific real use, actual evidence, migration T06–08, full domain/customer acceptance and Stable/Production release remain independently gated. Prior null-priority Publishing gap remains historical evidence.

## Git-native Manager 0.10.0 (DEC-068)

Clinic One 0.9 failed at Context marker publication before payload writes. Owner directed Git-native distribution, no hard/symbolic links and Git-based managed integrity. See [architecture](../architecture/GIT_NATIVE_DISTRIBUTION.md) and [readiness review](PROJECT_LOCAL_MANAGER_010_READINESS.md). Regression, exact source/distribution acceptance, publication and remote Git acceptance completed within Windows controlled scope; see [0.10.0 release review](PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md). Actual Clinic One pilot remains separate. Preserve Clinic One's pending evidence; staging abort requires a fresh recovery plan and target-specific approval.

## One-selection setup (DEC-069)

Owner directed simpler consuming setup: classify install/reuse/update automatically, present one Mode 01/02 and optional component selection with explicit bounded authorization, then execute checked exact plans sequentially. See [Setup Workflow](../architecture/SETUP_WORKFLOW.md) and [Bootstrap](../../bootstrap.md). Repository-level AI interaction policy uses the immutable 0.10.0 operator; source documentation updated, live independent AI interaction acceptance pending. Actual target recovery/repair/unsupported transitions and scope exceptions remain separate. No Component version or prior release identity change.

## Manager 0.11.0 cross-platform and historical Git trust (DEC-070)

Owner-authorized Manager 0.11.0 controlled local Linux release and actual AISDF Linux adoption completed. See [exact Linux release review](MANAGER_011_LINUX_RELEASE_REVIEW.md) and [development plan](MANAGER_011_PLAN.md). Native Linux no-replace, V2 historical trust, all four exact release no-ops in the disposable clone, real target trusted status ready, Context pass, 79 shared paths verified and native probe passed. The Linux Manager readiness prerequisite for UP-07.06 is satisfied; the PM task still requires its own authorization. Preserve existing PM records/task IDs and all installed component pins. Windows regression, browser Publishing (host sandbox) and public release/bootstrap promotion remain separate gates. No push, public release or migration.

## Project-local Manager 0.9.0 readiness

Owner-directed Project-local storage and DEC-067 Knowledge Consolidation are source development. See [0.9.0 readiness review](PROJECT_LOCAL_MANAGER_090_READINESS.md) for historical focused tests and the original gates. Full regression, exact source freeze, extracted release acceptance and separately approved distribution have been completed within the Windows controlled pilot scope; see [0.9.0 release review](PROJECT_LOCAL_MANAGER_090_RELEASE_REVIEW.md). Actual Clinic One installation remains Owner-led in its own session with target-specific approvals. Preserve original PC-05/06 evidence; canonical PM task states remain unchanged.

## Shared installation and personal activation — DEC-071

Owner approved the direction; [MFM design and workstream](../architecture/SHARED_INSTALLATION_ACTIVATION.md) defines MFM-01–08. MFM-01 design recorded; Owner authorized MFM-02–06 source/disposable scope on 2026-12-05. [Source candidate review](MFM_SOURCE_PROGRESS.md): integrated prepared new-layout transaction, trusted Context/personal activation, same-host disposable Git clone, guarded CLI, output/history/portal and Git index review; focused Linux 50/50 distinct cases passed. [Candidate version plan](MFM_CANDIDATE_VERSION_PLAN.md) records proposed independent versions. MFM-02–06 remain open pending versioned package and trusted distribution integration, empty-Project Bootstrap and actual agent entry points, comprehensive transaction/recovery and cross-platform/full acceptance. Owner subsequently requested continuation to the Install gate. [Pre-install review](MFM_PREINSTALL_REVIEW.md) records versioned source composition, V3 fixture, both fresh setup modes, legacy layout rehearsal and rollback, actual baseline verification, 30 MFM passes and 193 completed historical regression passes. MFM-07 preparation advanced: [latest pre-install evidence](MFM_PREINSTALL_REVIEW.md) records the exact-commit builder, independent launcher, 101-file composition, authenticated transition candidate with separate backup/rollback and actual target review; 31 MFM and 239 historical successful-suite passes, all five previous timeout suites resolved. [Controlled local 0.12.0 V3 release review](MFM_CONTROLLED_RELEASE_012_REVIEW.md): exact source commit 6cb4965, local distribution e11ce04, five annotated local component tags, 337 files and 21 identities verified. Exact-release disposable acceptance 5/5 and source-focused regression 26/26 passed. MFM-07 controlled local release and bounded Linux disposable acceptance recorded; actual independent backup, remaining acceptance and exact transition authorization remain blocked; MFM-08 not authorized. Preserve current UP-07.06–.10 task IDs/status and existing installation until exact transition gates pass; assess parallel PM/RE real-use during impact review. Complete this architecture work before expansion into SA/UXD. No installed change, public release or actual migration.

## Python-first diagram rendering and Node-only runtime links — DEC-072

[Approved architecture](../architecture/DIAGRAM_RENDERER_ARCHITECTURE.md) and [source progress](DRE_SOURCE_PROGRESS.md): DRE-01 contract and DRE-03 optional backend selection, DRE-04 initial composition/freshness/provenance, DRE-05 focused Linux 9/9 tests and actual read-only Node inventory passed. DRE-02 and DRE-07 Python drawing capabilities are deferred to actual use by Owner; missing diagram rendering remains incomplete/not-promoted. The narrow ignored/untracked npm .bin symbolic link exception is a source candidate only; no blanket link permission. [DRE-06 pre-install candidate review](DRE_PREINSTALL_REVIEW.md): Manager 0.12.1 and Publishing 0.12.0 composed, V4 verifies 23 identities, retains all historical V3 bytes, and actual-snapshot disposable migration/rollback with all 12 Node links passed without relocation. 16 focused cases passed. [Controlled local V4 release review](DRE_CONTROLLED_RELEASE_0121_REVIEW.md): source 67b0b62, distribution 388c186, 387 files/23 identities, two new local tags and 17/17 focused tests including 3/3 exact release cases. Actual backup and plan are separately verified external operational evidence; actual Install remains Owner-gated before MFM-08. No runtime relocation or install of the existing 0.12.0 release to bypass the blocker.

## Git State Management & Safe Installation — GSM (DEC-074)

[Git preservation contract](../architecture/GIT_STATE_PRESERVATION.md): GSM-01–08 implementation, verification and documentation complete in controlled Linux scope (29 focused methods), including disposable Serena Tunnel configuration reproduction. GSM-09 [controlled local V7 release](GSM_CONTROLLED_RELEASE_0150_REVIEW.md) recorded; [actual AISDF V7 adoption](GSM_ACTUAL_ADOPTION_REVIEW.md) verified (224e529), personal setup preserved. GSM-09–10 atomic main/distribution/tag publication and independent remote V7 readback (476 files/26 identities) verified. Fresh/clone recovery inspect-only; recognized dirty upgrade rollback verified.

## Manager Upgrade & Self-Update — MUP (DEC-073)

[Manager-only upgrade contract](../architecture/MANAGER_UPGRADE_CONTRACT.md) defines Owner-approved V4/V5 → V6 (Manager 0.14.0) scope. MUP-01 analysis and MUP-02 contract recorded; MUP-03–05 bounded implementation, verified fixture backup/recovery and Linux focused acceptance complete (19 methods). MUP-06–07 [controlled local V6 release](MUP_CONTROLLED_RELEASE_0140_REVIEW.md) recorded; MUP-08–09 [actual AISDF upgrade and preservation of personal setup](MUP_ACTUAL_ADOPTION_REVIEW.md) verified and shared commit f512c18 recorded. MUP-10 handoff complete: atomic main/distribution/tag push and independent remote V6 distribution readback (444 files, 25 identities) verified. No generic update/migration or Stable/Production claim.

## Installation readiness and documentation alignment — INS

[INS review](INSTALLATION_READINESS_REVIEW.md): INS-01–06 source implementation, focused regression and docs completed; INS-07 [controlled local V5 release](INS_CONTROLLED_RELEASE_0130_REVIEW.md), Manager 0.13.0, exact public CLI Linux acceptance 4/4 plus source regressions 8/8. V5 distribution 11cc07a and tag were later verified on remote; actual AISDF V4 until separately verified adoption. Historical review records the original local-only gate. Real external Project acceptance, general update/recovery, Windows and cross-host evidence remain gated; no blanket production acceptance.

## UP-07 — active external-use continuation (DEC-075)

[External Dogfooding Plan](UP07_EXTERNAL_DOGFOODING_PLAN.md) approved for continuation. UP-07.06 PM, UP-07.07 RE, UP-07.08 continuity and UP-07.09 publishing await actual authorized external evidence; UP-07.10 feedback intake active, FB-001 external retest pending. [External Usage & Evidence Guide](UP07_EXTERNAL_USAGE_GUIDE.md) and [Framework Feedback Register](FRAMEWORK_FEEDBACK_REGISTER.md) govern intake/verification. No automatic activation, historical canonical edits or external Project access. Technical acceptance and actual external retest remain distinct.

## CPA — Cross-platform & Project Adoption (DEC-076)

[CPA plan](CPA_CROSS_PLATFORM_ADOPTION_PLAN.md) Owner-approved; CPA-01–10 controlled V8 technical release acceptance completed under DEC-076, see [exact review](CPA_CONTROLLED_RELEASE_0160_REVIEW.md). Native Windows/Linux and recognized upgrade recovery verified; FB-002–004 technical fix verified, actual external retest pending. AISDF installed V7 remains unchanged. No Stable/Production acceptance.

## DFS — Documentation-First Simplification (DEC-077)

[DFS plan](DOCUMENTATION_FIRST_PLAN.md) Owner-approved direction. DFS-01–05 completed in source/disposable local verification scope: [DFS-DRAFT-01](../../candidates/dfs/README.md), 53 Markdown/JSON knowledge files, 22 unchanged Domain templates, 7 focused local tests. DFS-06 [local domain pilot partial evidence](../../candidates/dfs/PILOT_LOCAL_REVIEW.md) recorded; native Windows and independent AI/Human pilot acceptance pending; DFS-07 Owner-authorized Documentation-First Preview publication and [Windows Quick Start](../../candidates/dfs/WINDOWS_QUICK_START.md); Stable release remains gated by independent pilot evidence and separate decision. DFS-08 Owner-approved real-project pilot intake open; actual evidence pending. Prioritize knowledge over mandatory installer expansion. Controlled V8 remains published legacy-compatible route; actual AISDF V7 unchanged.

## Priorities

P0: Foundation, Framework Architecture, Module Contract/Common Standards, Core, Manager, AI Integration, Knowledge/Context, PM, RE.
P1: Software Architecture Foundation.
P2: Full Software Architecture.
Future: Domain อื่น ๆ.

PM และ RE ออกแบบและพัฒนาควบคู่กัน; SA contract ถูกพิจารณาตั้งแต่ Phase 02 เพื่อรองรับมาตรฐานอ้างอิงร่วม แต่ทุก Domain Module ทำงานแยกกัน ไม่มี Inter-Module Dependency (DEC-034).

## Proposed MVP acceptance criteria (ยังไม่ทดสอบ)

- [ ] AI ที่มีเครื่องมือและสิทธิ์สามารถอ่าน Public Repository และเข้าใจ Bootstrap
- [ ] User เลือก Component และ Version ได้
- [ ] ติดตั้ง PM อย่างเดียว, RE อย่างเดียว หรือทั้งสองร่วมกันได้
- [ ] สร้าง Project Context และ Artifact ตามมาตรฐานได้
- [ ] อ้างอิง Objective, Requirement และ Task ผ่าน ID โดยไม่สร้างข้อมูลซ้ำหรือบังคับติดตั้ง Module เจ้าของข้อมูล
- [ ] Domain Module ทำงานตามขอบเขตของตนได้แม้ไม่มี Module อื่น หรือ Reference ยังตรวจสอบปลายทางไม่ได้; ไม่เรียกใช้หรือปรับข้อมูล Module อื่นอัตโนมัติ
- [ ] AI Session ใหม่ทำงานต่อจากข้อมูลที่จัดเก็บได้
- [ ] เพิ่ม SA ภายหลังได้
- [ ] Update Module แยก Version และรักษา Project data/local overrides
- [ ] ตรวจจับ incompatible dependencies และกู้คืนเมื่อ Update ล้มเหลวภายในขอบเขตที่รองรับ
- [ ] ติดตั้งใน Project ใหม่และ Project เดิมได้
- [ ] ใช้ Framework บริหารการพัฒนา Framework เองได้
- [ ] PM/RE canonical Markdown และ Mermaid สามารถสร้าง HTML/XLSX/DOCX ที่กำหนดให้ตรงกันตาม source snapshot
- [ ] Project ปรับแต่ง template โดยไม่เปลี่ยนข้อมูลต้นฉบับ; ตรวจจับ stale/failed output และรักษา issued snapshots

ทุก Component มี Release Lifecycle อิสระ; PC-05 มี verified candidates ทั้งห้า Component และ public controlled pre-release transport แล้ว แต่ยังไม่ใช่ Stable/Production Release. MVP criteria ด้านบนยังไม่ถือว่าผ่านจาก synthetic helper tests. ยังไม่ได้กำหนดวันที่ส่งมอบ
