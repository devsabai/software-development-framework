# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ บริบท และการทำงานร่วมกันระหว่าง Human และ AI ที่นำกลับมาใช้ได้ในหลาย Software Project

## สถานะ

PM/RE-first pilot — Phase 02 design baseline พร้อมสำหรับออกแบบ Domain Modules; Core 0.2.0 / Manager 0.1.0 local pilot candidates และ synthetic tests ผ่าน 12 กรณี. ยังไม่มี PM/RE Module หรือ public release; Foundation และ parent Architecture เป็น working references ที่ยังมีรายละเอียด Draft.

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
| [Requirement Engineering Foundation](docs/modules/requirement-engineering/FOUNDATION.md) | Draft 0.1.0 |
| [RE Process Specification](docs/modules/requirement-engineering/PROCESS_SPECIFICATION.md) | Draft 0.1.0 |
| [RE Artifact Specification](docs/modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) | Approved design baseline 0.4.0 |
| [Artifact & Template Contract](docs/architecture/TEMPLATE_CONTRACT.md) | Approved design baseline 0.5.0 |
| [Document Publishing Architecture](docs/architecture/DOCUMENT_PUBLISHING.md) | Draft 0.3.0 — default paths approved |
| [Document Publishing MVP](publishing/README.md) | Local candidate 0.8.0 — documents root, version history, shared style/default + Project override, document portal |
| [Upgrade & Migration Policy (ARC-008)](docs/architecture/UPGRADE_MIGRATION_POLICY.md) | Working design 0.1.0 — direction authorized (DEC-050); implementation pending |
| [Pilot Readiness](docs/planning/PILOT_READINESS.md) | PM/RE artifact and template design review |
| [Phase 02/03 Review](docs/planning/PHASE_02_03_REVIEW.md) | Local synthetic tests passed |
| [Bootstrap](bootstrap.md) | Local pilot |
| [Core](core/README.md) / [Manager](manager/README.md) | Independent candidates: Core 0.2.0 / Manager 0.1.0 |
| [Development Roadmap](docs/planning/ROADMAP.md) | Agreed direction |
| [Decision Register](docs/planning/DECISIONS.md) | Confirmed / Proposed แยกตามรายการ |

## แนวทางหลัก

- Reusable, Modular, Independently Versioned, AI-Managed, Human-Controlled.
- Public GitHub Repository เป็นแหล่งเผยแพร่ Framework; Project เป็นเจ้าของข้อมูลของตนเอง
- Think Together, Build Incrementally: PM และ RE เป็น MVP หลัก; ทดลองใช้งานจริงและปรับปรุงก่อนพัฒนา Software Architecture Foundation/Module อื่น (DEC-036).
- Framework Core และ Framework Manager มีขอบเขตขั้นต่ำที่เพียงพอสำหรับติดตั้งและปรับปรุง Component แยก Version
- Domain Modules ทำงานแยกกัน ไม่กำหนด Dependency ระหว่างกัน; เชื่อมโยง Artifact ผ่าน ID Reference ได้โดยไม่ต้องติดตั้งหรือผูก Version ของ Module ต้นทาง (DEC-034).
- PM/RE ใช้ ISO/IEC 29110-5-1-2:2025 เป็น reference foundation (ไม่อ้าง conformity), รองรับบุคคล/ทีมและไม่ผูก methodology. Markdown/Mermaid เป็นข้อมูลต้นฉบับ; HTML/XLSX/DOCX เป็นผลลัพธ์จากข้อมูลเดียวกัน พร้อม Project templates และ AI delegation ภายใต้ Core (DEC-040–043). Publishing local draft MVP v0.8.0 มี Version History (version.html) และ Index ย้อนหลังตาม Publishing version; ใช้ Style กลางจาก publishing/styles/default.json และ Project override .framework/templates/style-override.json (DEC-047); ใช้ `documents/markdown/<module-id>/records/` และ `documents/generated/<module-id>/` (DEC-049) มีสารบัญกลาง documents/index.html และ documents/version.html (demo .publishing-demo/documents/index.html) และลิงก์ไปกลับแบบ relative; สร้าง HTML/XLSX/DOCX จาก 5 recipes ที่มีโครงสร้างเฉพาะเอกสาร พร้อม Roadmap timeline, register search/filter/sort, rich narrative และ basic Mermaid PNG; ตรวจข้อมูลและภาพที่ฝังกลับได้; formal/issued publication และ visual QA ยังไม่รองรับครบ.

ชื่อย่อ AISDF และชื่อ Repository อย่างเป็นทางการยังไม่ได้รับอนุมัติ ชื่อ Active Project ปัจจุบันไม่ถูกเปลี่ยนแปลง
