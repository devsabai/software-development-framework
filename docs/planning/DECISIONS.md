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

## Open design decisions

Publishing implementation proposal (DEC-045): independent Document Publishing local candidate 0.1.0, explicit draft-only source/recipe/profile/output CLI, pinned openpyxl/python-docx in isolated venv, generation directories plus atomic current pointer, per-root batch/status. Implemented and synthetic-tested as a pilot under DEC-044, not separately Owner-approved or production release. Full schema/approval, Mermaid rendering, visual QA, rich layout and installed-package integration remain open. Owner feedback on unreadable UUID directory names: new pilot generations use GEN-NNN_YYYY-MM-DD_HHMMSSZ with internal UUID and explicit generationFolder; legacy folders/pointers remain supported and unchanged. This is a local candidate usability improvement, not a published migration. Rendering follow-up: Publishing 0.2.0 candidate adds markdown-it-py, Pillow and optional locked local Mermaid/Puppeteer Core with installed Chrome; restrict pilot Mermaid syntax, preserve source and pending state for unsupported inputs, embed same PNG in all three formats and read back hashes. Rich narrative derived separately from canonical Details. Proposed implementation choices under DEC-045, no public release or full approval.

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
