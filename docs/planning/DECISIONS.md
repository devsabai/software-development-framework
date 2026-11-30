# Framework Decision Register

Status: Confirmed = แนวทางที่ Owner ยอมรับ; Accepted (delegated) = AI เลือก working baseline ภายใต้ขอบเขตที่ Owner มอบหมาย (DEC-036), ไม่ใช่ Owner review รายข้อ; Proposed = ยังไม่อนุมัติ; Deferred = พิจารณาภายหลัง; Rejected = ไม่เลือกใช้

## Decisions ที่ตกลงร่วมกัน

| ID | Decision | Status | Rationale / Scope |
|---|---|---|---|
| DEC-001 | Official Framework Name | Confirmed | AI-Assisted Software Development Framework (2026-11-26) |
| DEC-002 | Initial Development Scope | Confirmed | PM และ RE เป็น MVP หลัก; SA Foundation เป็น P1 |
| DEC-003 | Think Together, Build Incrementally | Confirmed | ออกแบบความสัมพันธ์ร่วมกัน พัฒนาทีละส่วน |
| DEC-004 | Minimum Viable Core | Confirmed | เฉพาะความสามารถร่วมที่จำเป็น |
| DEC-005 | Minimum Viable Manager | Confirmed | รองรับ Install, Update, Version, Validation, Recovery ขั้นพื้นฐาน |
| DEC-006 | Project Management MVP | Confirmed | วางแผนและติดตามงาน |
| DEC-007 | Requirement Engineering MVP | Confirmed | รวบรวม วิเคราะห์ จัดการข้อกำหนด |
| DEC-008 | Software Architecture Foundation First | Confirmed | ออกแบบ Contract ตั้งแต่ต้น; พัฒนาเชิงลึกภายหลัง |
| DEC-009 | Common Information Model | Confirmed | เชื่อมข้อมูลข้าม Module |
| DEC-010 | Cross-Module Data Ownership | Confirmed | แหล่งข้อมูลหลักชัดเจน |
| DEC-011 | Common Standards & Module Contracts | Confirmed | มาตรฐานร่วมเท่าที่จำเป็น |
| DEC-012 | Dogfooding | Confirmed | ใช้ Framework จัดการการพัฒนาตัวเองเมื่อพร้อม |
| DEC-013 | Progressive Module Expansion | Confirmed | เพิ่ม Module ในอนาคต |

## แนวทางที่ยืนยันก่อนหน้า (ID ต่อไปนี้เสนอสำหรับการอ้างอิง)

| ID | Decision | Status | Rationale / Scope |
|---|---|---|---|
| DEC-014 | Reusable Modular Framework | Confirmed | หลาย Project; เลือก Module หรือทั้งหมด |
| DEC-015 | Public GitHub Distribution | Confirmed | Bootstrap Prompt ชี้ไปยัง Repository กลาง |
| DEC-016 | AI-Managed Installation and Update | Confirmed | AI ค้นหา ตรวจสอบ เสนอแผน และดำเนินการเมื่อได้รับอนุมัติ; รองรับ Project ใหม่และเดิม |
| DEC-017 | Human-Controlled Selection | Confirmed | User เลือก Module, Version และอนุมัติการเปลี่ยนแปลง |
| DEC-018 | Independent Component Versioning | Confirmed | Core และ Component ที่เผยแพร่แยกกันมี Version ของตัวเองตั้งแต่ต้น; SemVer |
| DEC-019 | Manifest & Lock File | Confirmed | แยก desired state จาก resolved installed state |
| DEC-020 | Dependency Management | Confirmed | Required, Recommended, Optional สำหรับองค์ประกอบพื้นฐานที่เกี่ยวข้องเท่านั้น; ห้ามใช้เป็น Dependency ระหว่าง Domain Modules ตาม DEC-034 |
| DEC-021 | Installation Profiles | Confirmed | ชุดตัวเลือก ไม่ใช่ Framework อีกชุด |
| DEC-022 | Project Customization & Overrides | Confirmed | เก็บรักษาข้อมูล Project เมื่อ Update |
| DEC-023 | Migration & Rollback | Confirmed | เปลี่ยน Version อย่างปลอดภัยภายในขอบเขตที่รองรับ |
| DEC-024 | Unified Version Strategy | Rejected | ไม่สอดคล้องกับ Independent Version ที่เลือก |
| DEC-025 | Mandatory Minimal Core | Confirmed | ทุกการติดตั้งมี Core |

## Additional confirmed decision

| ID | Decision | Status | Rationale / Scope |
|---|---|---|---|
| DEC-034 | Domain Module Functional Independence & Reference-Only Association | Confirmed | Domain Module มี Version และการทำงานเป็นอิสระ; ไม่พึ่งพาหรือเรียกใช้ Domain Module อื่นโดยตรง; อาจอ้างอิง Artifact ของ Module อื่นผ่าน ID โดยไม่สร้างข้อบังคับให้ติดตั้งหรือใช้ Version ใดของ Module นั้น. Core ร่วมตาม DEC-025 ยังคงมีอยู่. จำกัดขอบเขต DEC-009, DEC-011 และ DEC-020 ให้สอดคล้องกับหลักการนี้. |

| DEC-035 | Approve Phase 02.1 Independent Module Architecture | Confirmed | 2026-11-26: Framework Owner accepted [ARC-002 v0.1.0](../architecture/MODULE_ARCHITECTURE.md), MA-001–MA-016 and MA-R01–MA-R08 design directions without requested revisions. Exact contract/schema/paths, lifecycle transitions, migration mechanics and other deferred choices remain open; no implementation acceptance implied. Proceed to Phase 02.2. |

| DEC-036 | Delegated pre-domain decisions and PM/RE-first pilot | Confirmed | 2026-11-26: Owner authorizes AI to decide prerequisite framework matters and proceed until PM/RE scope definition; ask only consequential questions. Real PM/RE use and feedback precede SA/other modules. Delegation is not blanket authorization to publish or modify other projects. |
| DEC-037 | ARC-003 working contract baseline | Accepted (delegated) | Adopt MC-001–012 and MC-R01–10 for pilot design under DEC-036; full schema/semantic verification and production release choices remain open. Narrow local helper may explicitly reject unsupported features. No claim of direct Owner review of each item. |
| DEC-038 | Minimal common model and standards | Accepted (delegated) | ARC-004, ARC-005 and STD-MVP: Markdown + JSON metadata, stable Project-scoped IDs, optional references, no common domain workflow; keep standards compact and Core operational authority. Review after real use. |
| DEC-039 | Local pilot Core/Manager slice and readiness gate | Accepted (delegated) | Versioned instructions, explicit local source + approved plan digest, standard-library Python helper for install/direct update/status, no public release yet. Core/Manager candidates 0.1.0; production trust, full schema, crash recovery, migrations and advanced features deferred. Owner checkpoint before PM/RE domain specs. |

| DEC-040 | Hybrid standards-based PM/RE design | Confirmed | Owner selected ISO/IEC 29110-5-1-2:2025 Basic profile guidelines as reference foundation for PM and RE, supplemented by Framework-specific AI practices and permitted Project customization. Map PM to relevant PM guidance and RE to relevant Software Implementation (SI) guidance; do not create inter-module dependencies. This is ISO-informed design, not a claim of Basic profile conformity/certification; conformity requirements are in ISO/IEC 29110-4-1. Keep source references and distinguish standard-derived guidance from Framework extensions; do not redistribute licensed standard text or files. Domain workflows, specific mappings and customization rules remain to be defined. |

| DEC-041 | PM/RE audience, method, repository and AI authority | Confirmed | Owner confirms solo and team support; methodology independent; Markdown in repository; Project-defined AI delegation subject to Core safety/approval boundaries. Domain workflows and exact role/approval matrix remain to be specified. |
| DEC-042 | Canonical Markdown and multi-format deliverables | Confirmed | Owner requires Markdown with Mermaid capability for AI/developers, HTML for BA/non-developers including native HTML/CSS/JS graphs where useful, and XLSX/DOCX for delivery. On edits, affected formats must reflect consistent information. Draft implementation design ARC-006 uses canonical source and derived generation, not independently edited truth; current vs issued snapshot handling and specific output mappings remain proposed. |
| DEC-043 | Project-customizable document templates | Confirmed | Owner requires user-adjustable header/footer, colors, tables, headings, font and other presentation settings which AI can reuse; project-specific ISO-informed extensions permitted. Exact template contract, renderer and configuration semantics remain proposed in ARC-006. |

| DEC-044 | Three-letter artifact prefixes and artifact/template baseline | Confirmed | 2026-11-27: Owner requires exactly three uppercase ASCII letters for Project artifact ID prefixes and accepts the other proposed PM/RE artifact and template design directions. Grammar: `^[A-Z]{3}-[0-9]{3,}$`; AGR replaces AG (agreement), BRL replaces BR (business rule). Apply to new artifacts and local ID references; do not rename existing Project-owned records silently. Design/document/process IDs, module IDs and local criterion keys are separate namespaces. PM-ART-001, RE-ART-001 and ARC-007 v0.2.0 approved design baselines; ARC-004/005 and STD-MVP updated, Core candidate v0.2.0, Manager unchanged v0.1.0. No implementation acceptance or ISO conformity implied; migration/adoption and runtime verification remain open. |

| DEC-046 | Default Project document directories | Confirmed | 2026-11-30: Owner approved docs/markdown/{module-id}/records/ and docs/generated/{module-id}/{deliverable-folder}/{root-id}/{generation-folder}/, with docs/generated/index.html as portal. Source and derived files remain separate, shared generation history preserved; canonical source tracked by default, generated Git policy chosen by Project. Existing Project mappings require explicit approval; no automatic migration or rename. Supersedes earlier default path proposals in DEC-045/ARC-004/006/007 and PM/RE artifact specifications. Publishing v0.5.0 implements module-grouped generated paths; explicit input/output roots remain supported. |

| DEC-047 | Shared presentation and two-level style | Confirmed | 2026-11-30: Owner requested HTML pages consistent with Index, Office style consistency and two style locations. Framework-owned default publishing/styles/default.json; consuming Project-owned .framework/templates/style-override.json, explicit partial override in pilot. Shared effective tokens across HTML portal/documents and Office tables/sheets; distinct layouts remain. Unknown override keys rejected, layer/effective hashes recorded, style change regenerates derived documents only. No automatic packaging or full visual acceptance. |

| DEC-048 | Document Publishing version history | Confirmed | 2026-11-30: Owner requested version.html and navigable per-version indexes. Publishing 0.7.0 reconstructs historical indexes from retained generation manifests, verifies output hashes, selects latest intact generation per recipe/root/version with expandable earlier generations, preserves original files/pointers, includes explicitly selected legacy flat demo history. Historical indexes are derived navigation, not approved baselines or proof of original promotion. Current index links version history; original v0.4.0 portal backup retained. |

| DEC-049 | Project documents root and clean demo | Confirmed | 2026-11-30: Owner requests documents/markdown, documents/generated, documents/index.html and documents/version.html, superseding DEC-046 path names and DEC-048 catalogue location. Framework authoring docs/ remains separate. Publisher 0.8.0 uses --output as document root, writes only generated/, versions/ and managed portal files, permits canonical inputs under markdown/ without modification. Historical indexes at documents/versions/vX.Y.Z/index.html. Legacy layouts blocked, no automatic migration. Owner removed ignored .publishing-demo before clean test; only retained/generated versions listed, no fabricated history. |

| DEC-050 | Framework-wide Upgrade & Migration Policy | Confirmed direction | 2026-11-30: Owner authorized the proposed common upgrade policy before real Project adoption. ARC-008 v0.1.0 working design extends DEC-017–023 and MC-005/010: independent exact pins, explicit supported transitions, Project ownership, compatibility preflight, approved plan, verified backup/staging, validation/activation, durable journal and scoped rollback/recovery. Publishing shared infrastructure follows same policy without Domain dependency; preserve canonical records, overrides and historical outputs, no automatic migration or latest. Detailed descriptor/schema, journal, migration/rollback implementation and acceptance scenarios pending; no production readiness or real Project authorization. |

| DEC-051 | PM/RE draft package working baseline (UP-02) | Implementation under authorized direction | 2026-11-30: Owner requested commit then next step. Publishing/upgrade policy committed 9d318f1; independent local PM and RE 0.1.0 packages created under modules/, Core >=0.2.0 <0.3.0 only, draft process instructions, approved artifact snapshots and 22 non-record content skeletons. Empty update paths/migrations for initial packages. No new approval semantics, automatic Publishing installation, public release or real Project write. Disposable package tests passed; domain workflow acceptance pending. |

| DEC-052 | Publishing shared infrastructure packaging (UP-03) | Implementation under authorized direction | 2026-11-30: Publishing 0.9.0 first local installable shared package, 22 explicit payload files, installed path .framework/infrastructure/document-publishing/, no Domain dependency, Core >=0.2.0 <0.3.0. Manager 0.2.0 accepts narrow descriptor contract 0.1.0; legacy state format 0.1.0 retained without Publishing, 0.2.0 when installed. Runtime provision explicit outside managed payload, -B invocation, pinned requirements/optional Node lock, external trusted diagram directory must match renderer/package/lock and package version metadata. No automatic dependency setup, shared upgrade, migration or project writes from install. Actual disposable package/installed rendering tests; real adoption and ARC-008 acceptance pending. |

| DEC-053 | Recoverable direct update pilot (UP-04/05) | Implementation under authorized direction | Manager 0.3.0 and Publishing 0.10.0 (directFrom 0.9.0). Explicit approved single-hop direct updates with compatibility checks; narrowly allowlisted Publishing JSON style-key rename, journaled update backup/rollback and explicit recovery plan after prepared checkpoint. Actual prior 0.9.0 payload snapshot upgraded and historical bytes preserved; synthetic migration/process-exit tests. No general data/layout migration, Core upgrade, initial install recovery, power-loss guarantee or full acceptance. Persistent test runner confirms combined 51 tests passed. |

| DEC-054 | Extended install/update recovery and scoped migrations | Implementation under authorized direction | Owner requested remaining capability gaps before acceptance. Manager 0.4.0; Core 0.2.1 declares directFrom 0.2.0. Check every installed Core consumer; effective style and known artifact contract compatibility; unified journal for fresh install/update, pre-marker no-live-write staging, approved abort/rollback/finalize and missing-marker reconciliation. Built-in PM/RE draft alias transforms and owned record-root move docs/markdown to documents/markdown, historical generated trees untouched. Synthetic migration fixtures only; actual Core upgrade verified; 61 combined tests pass. No arbitrary schema/layout migration, physical power-loss guarantee, remote trust or full acceptance. |

| DEC-055 | UP-06 acceptance evidence and remaining gates | Observed results | 2026-11-30: 17 ARC-008 cases evaluated against e7015eb; 10 pass, 6 unverified, 1 fail (40 executions, 39 pass). Actual Core 0.2.0->0.2.1, Publishing 0.9.0->0.10.0 and Git-retained 0.2.0 archive verified. UP06-B01 incomplete required diagram incorrectly promoted to current; runtime preflight, restore rehearsal and actual migration/Module transition evidence remain incomplete. UP-07 blocked; no real Project write or runtime change. See UPGRADE_ACCEPTANCE_REVIEW.md. |

| DEC-056 | UP-06.1 remediation and re-acceptance | Implementation under authorized direction | Manager 0.5.0, Publishing 0.11.0, PM/RE 0.1.1 (recovery-safe instructions), Core unchanged. UP06-B01 fixed by no incomplete current promotion; actual Python runtime metadata gate on update and publication, Node 24 diagram gate, affected-state restore rehearsal before prepared, stronger alias semantics and actual archive move evidence. 17 scenarios re-evaluated: 14 pass, 3 unverified, 0 fail; 43/43 checks. T06–08 synthetic migration transitions still require real reviewed transition evidence. No fictitious releases, real Project writes, public release, commit or push. See UPGRADE_REMEDIATION_REVIEW.md. |

| DEC-057 | Conditional migration release gates and follow-up roadmap | Confirmed direction | 2026-11-30: Owner authorizes UP-08 Migration Acceptance, UP-09 Final Regression & Acceptance, UP-10 Release Readiness after scoped UP-07 dogfooding; revisit applicable T06/T07/T08 immediately before any affected transition. No artificial breaking changes or automatic pass from unrelated regression. Manager 0.5.1 supported CLI blocks all declared migration transitions while exact release evidence is unverified; internal fixture engine retained for disposable tests only. Future trusted exact-transition evidence and enforcement must be implemented/reviewed before opening a gate. Existing fresh installs/direct updates and recovery remain available subject to approved scope. No real Project changes, production readiness or automatic pilot approval. |

| DEC-058 | Controlled external Project pilot preparation (UP-07.1) | Confirmed direction | 2026-12-01: Owner authorizes adding UP-07.1, local installation guide and AI starter prompts alongside Framework dogfooding. First external pilot limited to fresh install on an approved new non-production Project or disposable copy, independently selected PM/RE draft workflows and optional draft publishing; actual target, backup, delegation and write/publication approvals required. Migration gates remain blocked, no production/remote release, no actual Project installation. Trusted b1dad73 baseline with exact package digests; disposable CLI walkthrough verified four components, restore rehearsals and one PM recipe. No Component version or runtime change. |

## Open design decisions

Publishing implementation proposal (DEC-045): independent Document Publishing local candidate 0.1.0, explicit draft-only source/recipe/profile/output CLI, pinned openpyxl/python-docx in isolated venv, generation directories plus atomic current pointer, per-root batch/status. Implemented and synthetic-tested as a pilot under DEC-044, not separately Owner-approved or production release. Full schema/approval, Mermaid rendering, visual QA, rich layout and installed-package integration remain open. Owner feedback on unreadable UUID directory names: new pilot generations use GEN-NNN_YYYY-MM-DD_HHMMSSZ with internal UUID and explicit generationFolder; legacy folders/pointers remain supported and unchanged. This is a local candidate usability improvement, not a published migration. Rendering follow-up: Publishing 0.2.0 candidate adds markdown-it-py, Pillow and optional locked local Mermaid/Puppeteer Core with installed Chrome; restrict pilot Mermaid syntax, preserve source and pending state for unsupported inputs, embed same PNG in all three formats and read back hashes. Rich narrative derived separately from canonical Details. Proposed implementation choices under DEC-045, no public release or full approval. Owner confirmed the document-specific composition proposal and authorized implementation on 2026-11-27: Publishing 0.3.0 and recipe mapping 0.2.0 distinguish primary sections of plan, roadmap, task register, SRS and requirement register; common source audit appendix retained, shared renderers and style profile unchanged in principle. HTML timeline and trusted hash-authorized search/filter/sort; office schedule tables, no graphical Gantt. Bounded rename retry and source recheck. Approved direction, not full acceptance or public release. Owner requested a central document index and backlinks on 2026-11-30; local Publishing 0.4.0 candidate uses Project-owned export root index.html, existing immutable generation layout, relative links to HTML/XLSX/DOCX, HTML/DOCX/XLSX backlinks, current pointer/hash validation, explicit freshness snapshot, and automatic refresh after publishing. Preserve human-edited index and report conflicts; no live monitoring or Office GUI acceptance. Earlier recommended real export root exports/ and demo .publishing-demo/ are superseded by DEC-046; retained as historical locations only. No change to source ownership.

| ID | Decision | Status |
|---|---|---|
| DEC-026 | Monorepo + component-specific tags/releases | Proposed |
| DEC-027 | Tested Release Bundles | Proposed |
| DEC-028 | Component Registry / Compatibility Matrix implementation | Proposed |
| DEC-029 | Short name AISDF / repository slug | Proposed |
| DEC-030 | Framework Manager CLI | Deferred |
| DEC-031 | Foundation governance and separate document version | Proposed |
| DEC-032 | Exact paths, schema fields, version-range grammar, migration mechanics | Proposed |
| DEC-033 | AI adapters, instruction precedence, trust and validation details | Proposed |

รายละเอียดใหม่ใน Architecture draft ไม่ถือว่าได้รับอนุมัติโดยอัตโนมัติ การเปลี่ยน Decision ให้บันทึกเหตุผล ผลกระทบ และการอนุมัติ; ไม่เปลี่ยน ID ที่มีการอ้างอิงแล้วโดยไม่จำเป็น
