# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ บริบท และการทำงานร่วมกันระหว่าง Human และ AI ที่นำกลับมาใช้ได้ในหลาย Software Project

## สถานะ

Design phase — ยังไม่มีตัวติดตั้งหรือ Module ที่พร้อมใช้งานจริง เอกสาร Foundation และ Architecture อยู่ระหว่าง Review

## เอกสารหลัก

| เอกสาร | สถานะ |
|---|---|
| [Framework Foundation](docs/foundation/FOUNDATION.md) | Draft 0.2.0 |
| [Framework Architecture](docs/architecture/ARCHITECTURE.md) | Draft 0.2.0 |
| [Independent Module Architecture](docs/architecture/MODULE_ARCHITECTURE.md) | Approved design baseline 0.1.0 |
| [Module Contract Specification](docs/architecture/MODULE_CONTRACT.md) | Draft 0.1.0 |
| [Development Roadmap](docs/planning/ROADMAP.md) | Agreed direction |
| [Decision Register](docs/planning/DECISIONS.md) | Confirmed / Proposed แยกตามรายการ |

## แนวทางหลัก

- Reusable, Modular, Independently Versioned, AI-Managed, Human-Controlled.
- Public GitHub Repository เป็นแหล่งเผยแพร่ Framework; Project เป็นเจ้าของข้อมูลของตนเอง
- Think Together, Build Incrementally: Project Management และ Requirement Engineering เป็น MVP หลัก; Software Architecture Foundation ตามมา โดยออกแบบ Contract ร่วมกันตั้งแต่ต้น
- Framework Core และ Framework Manager มีขอบเขตขั้นต่ำที่เพียงพอสำหรับติดตั้งและปรับปรุง Component แยก Version
- Domain Modules ทำงานแยกกัน ไม่กำหนด Dependency ระหว่างกัน; เชื่อมโยง Artifact ผ่าน ID Reference ได้โดยไม่ต้องติดตั้งหรือผูก Version ของ Module ต้นทาง (DEC-034).

ชื่อย่อ AISDF และชื่อ Repository อย่างเป็นทางการยังไม่ได้รับอนุมัติ ชื่อ Active Project ปัจจุบันไม่ถูกเปลี่ยนแปลง
