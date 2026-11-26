# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ บริบท และการทำงานร่วมกันระหว่าง Human และ AI ที่นำกลับมาใช้ได้ในหลาย Software Project

## สถานะ

PM/RE-first pilot — Phase 02 design baseline พร้อมสำหรับออกแบบ Domain Modules; Core/Manager local pilot candidates 0.1.0 และ synthetic tests ผ่าน 12 กรณี. ยังไม่มี PM/RE Module หรือ public release; Foundation และ parent Architecture เป็น working references ที่ยังมีรายละเอียด Draft.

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
| [Pilot Readiness](docs/planning/PILOT_READINESS.md) | Owner checkpoint: PM/RE |
| [Phase 02/03 Review](docs/planning/PHASE_02_03_REVIEW.md) | Local synthetic tests passed |
| [Bootstrap](bootstrap.md) | Local pilot |
| [Core](core/README.md) / [Manager](manager/README.md) | Independent 0.1.0 candidates |
| [Development Roadmap](docs/planning/ROADMAP.md) | Agreed direction |
| [Decision Register](docs/planning/DECISIONS.md) | Confirmed / Proposed แยกตามรายการ |

## แนวทางหลัก

- Reusable, Modular, Independently Versioned, AI-Managed, Human-Controlled.
- Public GitHub Repository เป็นแหล่งเผยแพร่ Framework; Project เป็นเจ้าของข้อมูลของตนเอง
- Think Together, Build Incrementally: PM และ RE เป็น MVP หลัก; ทดลองใช้งานจริงและปรับปรุงก่อนพัฒนา Software Architecture Foundation/Module อื่น (DEC-036).
- Framework Core และ Framework Manager มีขอบเขตขั้นต่ำที่เพียงพอสำหรับติดตั้งและปรับปรุง Component แยก Version
- Domain Modules ทำงานแยกกัน ไม่กำหนด Dependency ระหว่างกัน; เชื่อมโยง Artifact ผ่าน ID Reference ได้โดยไม่ต้องติดตั้งหรือผูก Version ของ Module ต้นทาง (DEC-034).

ชื่อย่อ AISDF และชื่อ Repository อย่างเป็นทางการยังไม่ได้รับอนุมัติ ชื่อ Active Project ปัจจุบันไม่ถูกเปลี่ยนแปลง
