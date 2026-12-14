# AI-Assisted Software Development Framework (AISDF)

AISDF เป็น Framework แบบ **AI-First · Human-Driven · Documentation-First** สำหรับให้ AI วิเคราะห์ วางแผน ลงมือทำ ตรวจสอบ และบันทึกงานตามกระบวนการและ Template โดย Human เป็นผู้ขอคำปรึกษา กำหนดทิศทาง และตัดสินใจเรื่องสำคัญ

**Current profile: Documentation-First Preview — DFS-DRAFT-01 (Real-project Pilot)**. ใช้ได้กับ Project จริงตามสิทธิ์ที่ได้รับอนุมัติ ไม่ต้องติดตั้ง Manager, Bootstrap, Python, Git หรือ WSL สำหรับ Framework. ยังไม่ใช่ Stable/Production Release; native Windows และ independent AI/Human acceptance ยังรอผลการใช้งานจริง.

[Quick Start](#quick-start) · [Components](#components) · [Project Structure](#project-structure) · [Update](#update) · [Feedback](#feedback)

## Quick Start

คัดลอก Prompt นี้ไปยัง AI Session ที่เข้าถึง Project เป้าหมายได้เลย

```text
ต้องการนำ AISDF Documentation-First (DFS-DRAFT-01) มาใช้กับ Project ปัจจุบัน

Repository: https://github.com/devsabai/software-development-framework
Knowledge revision: 7fdb5ea8246fa8ea1bb3fab0d6d0ed304a59ea4c
Knowledge directory: candidates/dfs/knowledge/

อ่าน VERSION.md และ ADOPTION.md จาก Knowledge directory ของ revision ที่ระบุ
ใช้ Documentation-First เท่านั้น ไม่ค้นหา อ่าน หรือใช้งาน Archive หรือ Managed V8 เดิม
ตรวจ Project และคำสั่ง AI/Project Context เดิมแบบ read-only
เสนอ Core (required) และ PM/RE (optional) ให้ผมเลือกตามความต้องการ
สรุปขอบเขตและขออนุมัติการนำ Framework มาใช้ในครั้งเดียว
เมื่อได้รับอนุมัติ คัดลอกเฉพาะชุดเอกสารที่เลือกเข้า .aisdf/
เชื่อม AGENTS.md และ Project Context โดยรักษาข้อมูลและคำสั่งเดิม
ไม่ใช้ Manager, Bootstrap, Python, Git หรือ WSL เป็นเงื่อนไขการ Adoption
ห้ามเปลี่ยน Application, Git state, Git/ACL config หรือข้อมูลเดิมโดยไม่ได้รับอนุมัติ
ถ้ามีระบบ Managed เดิม ให้รักษาไว้โดยไม่อ่านหรือรัน Runtime เดิม
หากมีความขัดแย้งหรือ Pending Recovery ให้หยุดเฉพาะงานที่ได้รับผลกระทบและแจ้ง Human
หลัง Adoption ตรวจไฟล์ที่คัดลอก แล้วเริ่มทำงานตาม Core และ Module ที่เลือก

AI เป็นผู้ดำเนินงานหลัก วิเคราะห์ เสนอทางเลือก ลงมือทำ ตรวจสอบ และรายงาน
Human เป็นผู้ขอคำปรึกษา กำหนดทิศทาง และตัดสินใจเรื่องสำคัญ
ดำเนินงาน Routine ภายในขอบเขตที่อนุมัติได้โดยไม่ต้องถามซ้ำ
รายงานข้อจำกัดและ Feedback โดยไม่ส่งข้อมูลออกอัตโนมัติ
```

ถ้า AI เข้าถึง GitHub ไม่ได้ ให้[ดาวน์โหลด ZIP ของ Knowledge revision ที่ระบุ](https://github.com/devsabai/software-development-framework/archive/7fdb5ea8246fa8ea1bb3fab0d6d0ed304a59ea4c.zip) แตกไฟล์นอก Project แล้วระบุ Path ของ `candidates/dfs/knowledge/` ให้ AI. คัดลอกเฉพาะชุดเอกสาร ไม่ใช่ Repository ทั้งหมด; SOURCE_MAP.json เป็นข้อมูลสำหรับผู้พัฒนา Framework เท่านั้น ไม่ต้องคัดลอกเข้า Project. ดู [Windows Quick Start](candidates/dfs/WINDOWS_QUICK_START.md) และ [Adoption/Update Guide](candidates/dfs/knowledge/ADOPTION.md).

## Components

| Component | หน้าที่ |
|---|---|
| [Core](candidates/dfs/knowledge/core/README.md) | กฎการทำงาน Human/AI, Project Context, Artifact Contracts และ Session Continuity (required) |
| [Project Management](candidates/dfs/knowledge/modules/project-management/README.md) | วางแผน จัดการงาน และติดตามผล (optional, 14 Templates) |
| [Requirement Engineering](candidates/dfs/knowledge/modules/requirement-engineering/README.md) | วิเคราะห์ความต้องการและจัดทำ Requirement (optional, 8 Templates) |
| [Version](candidates/dfs/knowledge/VERSION.md) | ระบุชุดความรู้ที่เลือกและขอบเขตการใช้งาน |

PM และ RE ใช้งานเป็นอิสระต่อกัน ไม่มี Runtime Activation. เลือกเฉพาะ Module ที่ต้องการ. Publishing หรือเครื่องมืออื่นเป็น Optional Tooling เมื่อจำเป็น ไม่ใช่ Dependency ของ Framework; ยังไม่เปิดเส้นทาง Managed เดิม.

## Project Structure

```text
<project>/
  AGENTS.md
  .aisdf/
    VERSION.md
    ADOPTION.md
    core/
    modules/                  # selected only
  project-context/           # Project-owned
    README.md
    context.json
    project.md
    aisdf-selection.md
  documents/                 # Project-owned canonical records, as needed
  .workspace/                # optional private work continuity
  ...                        # original application files
```

AI อ่าน Core และ Context ก่อนทำงาน ใช้เฉพาะ Process/Template ที่เกี่ยวข้อง ไม่สร้างเอกสารหรือ Workspace สำหรับคำถามทั่วไปโดยอัตโนมัติ. ห้ามอนุมาน Human approval จากข้อมูลที่บันทึกไว้. Project-owned files ไม่ถูกเขียนทับเมื่อ Update Framework.

## Update

อ่าน [Adoption/Update Guide](candidates/dfs/knowledge/ADOPTION.md). เปรียบเทียบ version และไฟล์ชุดความรู้ที่ใช้งานอยู่กับ revision ที่เลือก ขออนุมัติรายการเปลี่ยนแปลงและรักษาไฟล์ Project เดิม. เปลี่ยนเฉพาะ Framework-owned files ที่ผ่านการทบทวน. ไม่มี Upgrade chain, Full Project Backup หรือ Manager Runtime เป็นเงื่อนไข. หากมีการเปลี่ยน schema หรือข้อมูลขัดแย้ง ให้แยกเป็นการตัดสินใจเฉพาะ.

## Feedback

เริ่มใช้งานในขอบเขตที่ Project อนุญาต. ส่ง Feedback ที่ได้รับอนุญาตและตัดข้อมูลลับแล้ว: ขั้นตอนที่ยุ่งยาก, AI ตัดสินใจแทน Human, Template ที่ไม่เหมาะสม, การทำงานข้าม Session หรือการรักษาข้อมูลเดิม. ระบุ knowledge revision และสภาพแวดล้อมจริง. ดู [Candidate & evidence](candidates/dfs/README.md), [Pilot protocol](candidates/dfs/PILOT.md), และ [DFS Plan](project-context/planning/DOCUMENTATION_FIRST_PLAN.md).

## Repository policy

Documentation-First เป็นเส้นทางเดียวสำหรับการพัฒนาและใช้งานใหม่ (DEC-078). Managed V8 ถูกเก็บเป็น Archive เพื่อรักษาประวัติเท่านั้น. AI ห้ามเปิดอ่าน ใช้งาน หรือเสนอเป็นทางเลือก. ดู [Archive policy](ARCHIVE.md) สำหรับข้อห้าม ไม่ใช่คู่มือระบบเดิม. การเปลี่ยนไปใช้แนวทางใหม่ไม่ลบข้อมูล Project หรือ Managed installation เดิมที่ยังมีอยู่. ไม่มีการประกาศ Stable Release จนกว่าจะมีผลการใช้งานจริงและการตัดสินใจของ Owner.
