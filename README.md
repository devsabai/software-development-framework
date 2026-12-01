# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ บริบท และการทำงานร่วมกันระหว่าง Human และ AI ที่นำกลับมาใช้ได้ในหลาย Software Project

## สถานะ

PM/RE-first pilot — Core 0.2.1 / Manager 0.5.1, PM/RE 0.1.1 local draft packages และ Publishing 0.11.0 shared infrastructure local candidate. UP-06.2 สร้าง Local Release Candidate ZIP ครบ 5 Component พร้อม Registry และทดสอบติดตั้งจาก Package จริงใน disposable Project แล้ว; UP-07/07.1 รออนุมัติขอบเขตและ Project เป้าหมาย; ยังไม่มี public release หรือ real Project adoption; Foundation และ parent Architecture เป็น working references ที่ยังมีรายละเอียด Draft.

## เอกสารหลัก

| เอกสาร | สถานะ |
|---|---|
| [Framework Foundation](docs/foundation/FOUNDATION.md) | Draft 0.2.0 |
| [Framework Architecture](docs/architecture/ARCHITECTURE.md) | Draft 0.2.0 |
| [Independent Module Architecture](docs/architecture/MODULE_ARCHITECTURE.md) | Approved design baseline 0.1.0 |
| [Module Contract Specification](docs/architecture/MODULE_CONTRACT.md) | Accepted pilot baseline 0.1.0 (delegated) |
| [Common Information Model](docs/architecture/INFORMATION_MODEL.md) | Pilot baseline |
| [Common Standards](docs/standards/README.md) | Pilot baseline |
| [Cross-Module References](docs/architecture/MODULE_REFERENCES.md) | Pilot baseline |
| [ISO Reference Mapping](docs/modules/ISO_MAPPING.md) | Draft 0.1.0 — PM/RE selective mapping |
| [Project Management Foundation](docs/modules/project-management/FOUNDATION.md) | Draft 0.1.0 |
| [PM Process Specification](docs/modules/project-management/PROCESS_SPECIFICATION.md) | Draft 0.1.0 |
| [PM Artifact Specification](docs/modules/project-management/ARTIFACT_SPECIFICATION.md) | Approved design baseline 0.4.0 |
| [PM Module Package](modules/project-management/README.md) | Local draft pilot 0.1.1 — disposable install/update verified |
| [Requirement Engineering Foundation](docs/modules/requirement-engineering/FOUNDATION.md) | Draft 0.1.0 |
| [RE Process Specification](docs/modules/requirement-engineering/PROCESS_SPECIFICATION.md) | Draft 0.1.0 |
| [RE Artifact Specification](docs/modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) | Approved design baseline 0.4.0 |
| [RE Module Package](modules/requirement-engineering/README.md) | Local draft pilot 0.1.1 — disposable install/update verified |
| [Artifact & Template Contract](docs/architecture/TEMPLATE_CONTRACT.md) | Approved design baseline 0.5.0 |
| [Document Publishing Architecture](docs/architecture/DOCUMENT_PUBLISHING.md) | Draft 0.3.0 — default paths approved |
| [Document Publishing MVP](publishing/README.md) | Local candidate 0.11.0 — last known good generation; declared upgrade from 0.9.0/0.10.0 |
| [Upgrade & Migration Policy (ARC-008)](docs/architecture/UPGRADE_MIGRATION_POLICY.md) | Working design 0.1.0 — local bounded implementation, acceptance pending |
| [Extended Upgrade & Recovery Review](docs/planning/EXTENDED_UPGRADE_REVIEW.md) | DEC-054 — Manager 0.4.0/Core 0.2.1; 61 combined regression tests |
| [UP-06.1 Upgrade Remediation Review](docs/planning/UPGRADE_REMEDIATION_REVIEW.md) | DEC-056 — 14 pass / 3 unverified / 0 fail; scoped migration-release gates remain |
| [Shared Publishing Package Review](docs/planning/SHARED_PUBLISHING_PACKAGE_REVIEW.md) | UP-03 local install and rendering evidence (DEC-052) |
| [Pilot Readiness](docs/planning/PILOT_READINESS.md) | PM/RE artifact and template design review |
| [Phase 02/03 Review](docs/planning/PHASE_02_03_REVIEW.md) | Local synthetic tests passed |
| [Bootstrap](bootstrap.md) | Local pilot |
| [Component Release & Distribution Foundation](releases/README.md) | UP-06.2/06.3 / DEC-060/061 — five verified local candidate ZIPs under releases/storage; UTF-8/LF source; no public release |
| [Repository & Release Storage Standardization](docs/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) | UP-06.3 — source text policy, in-repository storage and retained release identities |
| [Local Release Review](docs/planning/LOCAL_RELEASE_REVIEW.md) | 4/4 release tests and 1/1 released-package installation walkthrough |
| [External Project Pilot — Installation Guide](docs/planning/EXTERNAL_PROJECT_PILOT.md) | UP-07.1 / DEC-058 — local fresh-install pilot guide; target approval pending |
| [External Pilot — AI Starter Prompts](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md) | ตัวอย่าง Prompt ติดตั้งภาษาไทย (ครบชุด / PM-only / RE + Publishing) และ session prompts ภาษาอังกฤษ |
| [Core](core/README.md) / [Manager](manager/README.md) | Independent candidates: Core 0.2.1 / Manager 0.5.1 |
| [Development Roadmap](docs/planning/ROADMAP.md) | Agreed direction |
| [Decision Register](docs/planning/DECISIONS.md) | Confirmed / Proposed แยกตามรายการ |

## แนวทางหลัก

- Reusable, Modular, Independently Versioned, AI-Managed, Human-Controlled.
- AI-agnostic / Tool-agnostic: การติดตั้งและใช้งานไม่ผูกกับ AI Provider, Model, Client, IDE, MCP หรือ Plugin ใด ใช้เครื่องมือที่เข้าถึง Project และรัน Manager CLI ได้จริง หรือให้ Human รันคำสั่งเองหากเครื่องมือไม่พร้อม (DEC-059).
- Public GitHub Repository เป็นแหล่งเผยแพร่ Framework; Project เป็นเจ้าของข้อมูลของตนเอง
- Think Together, Build Incrementally: PM และ RE เป็น MVP หลัก; ทดลองใช้งานจริงและปรับปรุงก่อนพัฒนา Software Architecture Foundation/Module อื่น (DEC-036).
- Framework Core และ Framework Manager มีขอบเขตขั้นต่ำที่เพียงพอสำหรับติดตั้งและปรับปรุง Component แยก Version
- Domain Modules ทำงานแยกกัน ไม่กำหนด Dependency ระหว่างกัน; เชื่อมโยง Artifact ผ่าน ID Reference ได้โดยไม่ต้องติดตั้งหรือผูก Version ของ Module ต้นทาง (DEC-034).
- PM/RE ใช้ ISO/IEC 29110-5-1-2:2025 เป็น reference foundation (ไม่อ้าง conformity), รองรับบุคคล/ทีมและไม่ผูก methodology. Markdown/Mermaid เป็นข้อมูลต้นฉบับ; HTML/XLSX/DOCX เป็นผลลัพธ์จากข้อมูลเดียวกัน พร้อม Project templates และ AI delegation ภายใต้ Core (DEC-040–043). Publishing local draft MVP v0.11.0 มี Version History (version.html) และ Index ย้อนหลังตาม Publishing version; ใช้ Style กลางจาก publishing/styles/default.json และ Project override .framework/templates/style-override.json (DEC-047); ใช้ `documents/markdown/<module-id>/records/` และ `documents/generated/<module-id>/` (DEC-049) มีสารบัญกลาง documents/index.html และ documents/version.html (demo .publishing-demo/documents/index.html) และลิงก์ไปกลับแบบ relative; สร้าง HTML/XLSX/DOCX จาก 5 recipes ที่มีโครงสร้างเฉพาะเอกสาร พร้อม Roadmap timeline, register search/filter/sort, rich narrative และ basic Mermaid PNG; ตรวจข้อมูลและภาพที่ฝังกลับได้; formal/issued publication และ visual QA ยังไม่รองรับครบ.

ชื่อย่อ AISDF และชื่อ Repository อย่างเป็นทางการยังไม่ได้รับอนุมัติ ชื่อ Active Project ปัจจุบันไม่ถูกเปลี่ยนแปลง
