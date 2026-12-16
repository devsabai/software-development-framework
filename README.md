# AI-Assisted Software Development Framework (AISDF)

AISDF เป็น Framework แบบ **AI-First · Human-Driven · Documentation-First** สำหรับให้ AI วิเคราะห์ วางแผน ลงมือทำ ตรวจสอบ และบันทึกงานตามกระบวนการและ Template โดย Human เป็นผู้ขอคำปรึกษา กำหนดทิศทาง และตัดสินใจเรื่องสำคัญ

**Current profile: DEC-084 — Project Schedule & Gantt Visualization (Implementation Candidate).** Owner approved publication. Module status and canonical contracts unchanged; no runtime added.

[Adopt AISDF](#adopt-aisdf) · [Update AISDF](#update-aisdf) · [Components](#components) · [Project Structure](#project-structure) · [Feedback](#feedback)

## Quick Start

เลือก [Adopt AISDF](#adopt-aisdf) สำหรับ Project ที่ยังไม่ได้ใช้ Documentation-First หรือ [Update AISDF](#update-aisdf) สำหรับ Project ที่ใช้งานอยู่แล้ว. ทั้งสอง Prompt ใช้ Knowledge revision เดียวกัน ไม่ต้องติดตั้ง Runtime.

### Adopt AISDF

สำหรับ Project ใหม่หรือ Project ที่ยังไม่ได้ใช้ Documentation-First ให้คัดลอก Prompt นี้ไปยัง AI Session ที่เข้าถึง Project เป้าหมายได้เลย

```text
ต้องการนำ AISDF Documentation-First (DFS-DRAFT-01) มาใช้กับ Project ปัจจุบัน

Repository: https://github.com/devsabai/software-development-framework
Knowledge revision: resolve and record the full reviewed DEC-084 implementation commit before copying
เมื่อเริ่มงานจริงให้อ่าน core/PROJECT_EXECUTION.md และ core/DELIVERY.md; default งานเอกสารคือ canonical + Markdown ฉบับอ่านได้ + DOCX เมื่อเครื่องมือรองรับ ไม่สร้างเอกสารหรือ export อัตโนมัติระหว่าง setup
Knowledge directory: candidates/dfs/knowledge/

อ่าน VERSION.md และ ADOPTION.md จาก Knowledge directory ของ revision ที่ระบุ
ใช้ Documentation-First เท่านั้น ไม่ค้นหา อ่าน หรือใช้งาน Archive หรือ Managed V8 เดิม
ตรวจ Project และคำสั่ง AI/Project Context เดิมแบบ read-only
ถามบทบาท Human ของผม โดยยกตัวอย่าง PO, PM, BA, SA, ARCH, UX/UI, DEV, QA, OPS, SEC, DATA, MAINT
ถามบทบาท AI ที่ต้องการ (Primary และ Supporting ได้หลายบทบาท) และ Advisor/Executor
แนะนำ Core (required), Role guidance และ Module ที่เหมาะกับงาน
แจ้งสถานะ Role และ Module ที่เกี่ยวข้อง รวม draft, available-pilot, implemented-pending-pilot, planned-not-implemented และข้อจำกัดจริง
ให้เลือก PM/RE/SD/UX ที่ Implement แล้วได้สำหรับงานจริง เมื่อรับทราบข้อจำกัดและอนุมัติ; Module ที่ยัง planned-not-implemented ไม่คัดลอกและไม่สร้าง Formal Work Product
สรุปขอบเขตและขออนุมัติการนำ Framework มาใช้ในครั้งเดียว
เมื่อได้รับอนุมัติ คัดลอก VERSION.md, ADOPTION.md, core/, roles/ และเฉพาะ Module ที่เลือกและอนุมัติ (available-pilot หรือ implemented-pending-pilot) เข้า .aisdf/
เชื่อม AGENTS.md และ Project Context โดยรักษาข้อมูลและคำสั่งเดิม
บันทึก Knowledge revision, Module/Role status, ขอบเขตและข้อจำกัดที่รับทราบใน aisdf-selection.md ตามที่อนุมัติ
ไม่ใช้ Manager, Bootstrap, Python, Git หรือ WSL เป็นเงื่อนไขการ Adoption
ห้ามเปลี่ยน Application, Git state, Git/ACL config หรือข้อมูลเดิมโดยไม่ได้รับอนุมัติ
ถ้ามีระบบ Managed เดิม ให้รักษาไว้โดยไม่อ่านหรือรัน Runtime เดิม
หากมีความขัดแย้งหรือ Pending Recovery ให้หยุดเฉพาะงานที่ได้รับผลกระทบและแจ้ง Human
หลัง Adoption ตรวจไฟล์ที่คัดลอก แล้วเริ่มทำงานตาม Core, Role และ Module ที่เลือก
ผมสามารถขอเปลี่ยนหรือควบหลายบทบาทระหว่าง Session ได้ ไม่ต้องติดตั้งใหม่

AI เป็นผู้ดำเนินงานหลัก วิเคราะห์ เสนอทางเลือก ลงมือทำ ตรวจสอบ และรายงาน
Human เป็นผู้ขอคำปรึกษา กำหนดทิศทาง และตัดสินใจเรื่องสำคัญ
เสนอคำแนะนำตามข้อเท็จจริง หลักฐาน ความเสี่ยง และทางเลือก ไม่ต้องเห็นด้วยกับผมทุกอย่าง; ผมตัดสินใจเรื่องสำคัญ
ทุกงานที่ลงมือทำให้วางแผนก่อน บันทึกสถานะก่อนและหลังแต่ละขั้นใน Work Record ที่ได้รับอนุญาต
เมื่อ Session เปลี่ยน ให้ตรวจแผนเดิม ไฟล์จริง หลักฐาน และขั้นที่ค้างก่อนทำต่อ ไม่ทำซ้ำโดยเดา
ถ้าบันทึกถาวรไม่ได้ ให้แจ้งข้อจำกัดและใช้แผนที่มองเห็นได้ตาม Core; ไม่สร้าง Workspace สำหรับคำถามทั่วไป
ดำเนินงาน Routine ภายในขอบเขตที่อนุมัติได้โดยไม่ต้องถามซ้ำ
ทำงานจริงตามขอบเขตที่อนุมัติ ไม่ต้องแยก Pilot Prompt หรือสร้าง Project จำลอง; รายงานปัญหา ผลกระทบ วิธีทำต่อ และ Feedback ที่ตัดข้อมูลลับให้ Human ตรวจ ไม่ส่งออกอัตโนมัติ
```

ถ้า AI เข้าถึง GitHub ไม่ได้ ให้ใช้ Knowledge จาก ZIP ของ DEC-084 implementation commit ที่ตรวจทานแล้ว (pin in the next README-only commit) แล้วระบุ Path ของ `candidates/dfs/knowledge/` ให้ AI. คัดลอกเฉพาะชุดเอกสาร ไม่ใช่ Repository ทั้งหมด. ดู [Windows Quick Start](candidates/dfs/WINDOWS_QUICK_START.md) และ [Adoption/Update Guide](candidates/dfs/knowledge/ADOPTION.md).

## Components

### Role-based collaboration

อ่าน [Role catalog](candidates/dfs/knowledge/roles/README.md) และ [Role policy](candidates/dfs/knowledge/core/ROLE_POLICY.md). Human เลือกบทบาทได้หลายบทบาท; AI มี Primary และ Supporting Roles เปลี่ยนได้ระหว่าง Session. Role ไม่เท่ากับสิทธิ์หรือ Module. [Module catalog](candidates/dfs/knowledge/core/MODULE_CATALOG.md) แยก PM/RE (available-pilot) จาก SD/UX (implemented-pending-pilot; เลือกใช้จริงได้เมื่อแจ้งข้อจำกัดและอนุมัติ) และ 8 Module ที่ planned-not-implemented. AI ต้องแจ้งเมื่อยังไม่รองรับ workflow ที่ร้องขอ. ตัวอย่างคำสั่งระหว่าง Session: "ตอนนี้ผมเป็น PM ให้คุณเป็นที่ปรึกษา PM และช่วยจัดทำแผน"; "เปลี่ยน AI เป็น SA และช่วยวิเคราะห์ระบบ"; "ให้ BA เป็น Supporting Role ด้วย". การเปลี่ยนบทบาทไม่เพิ่มสิทธิ์ ไม่ต้องติดตั้งใหม่ และไม่ทำให้ Module ที่ยังไม่ Implement พร้อมใช้งาน.

[Work products](candidates/dfs/knowledge/core/WORK_PRODUCTS.md) กำหนดให้ Module เป็นเจ้าของข้อมูลและเอกสาร; Plan, Task, Progress, Review, SRS และ Deliverables สร้างจากข้อมูลจริงโดยไม่ทำสำเนาข้อมูลหลัก. [Optional tools](candidates/dfs/knowledge/core/TOOLING.md) เป็นเครื่องมือช่วยแสดงผล ตรวจสอบ และจัดทำเอกสาร ไม่ใช่ dependency.

| Component | หน้าที่ |
|---|---|
| [Core](candidates/dfs/knowledge/core/README.md) | กฎการทำงาน Human/AI, Project Context, Artifact Contracts และ Session Continuity (required) |
| [Project Management](candidates/dfs/knowledge/modules/project-management/README.md) | วางแผน จัดการงาน และติดตามผล (optional, 14 Templates) |
| [Requirement Engineering](candidates/dfs/knowledge/modules/requirement-engineering/README.md) | วิเคราะห์ความต้องการและจัดทำ Requirement (optional, 8 Templates) |
| [Software Design](candidates/dfs/knowledge/modules/software-design/README.md) | Full SD — 8 Templates; implemented-pending-pilot |
| [User Experience](candidates/dfs/knowledge/modules/user-experience/README.md) | Full UX — 7 Templates; implemented-pending-pilot |
| [Customer Confirmation Package](candidates/dfs/knowledge/core/CUSTOMER_CONFIRMATION.md) | รวมเอกสารจากแหล่งข้อมูลจริง ไม่ใช่ Canonical Record ใหม่ |
| [Version](candidates/dfs/knowledge/VERSION.md) | ระบุชุดความรู้ที่เลือกและขอบเขตการใช้งาน |

PM, RE, SD และ UX ใช้งานเป็นอิสระต่อกันตามสถานะและขอบเขตที่อนุมัติ ไม่มี Runtime Activation. เลือกเฉพาะ Module ที่ต้องการ. Publishing หรือเครื่องมืออื่นเป็น Optional Tooling เมื่อจำเป็น ไม่ใช่ Dependency ของ Framework; ยังไม่เปิดเส้นทาง Managed เดิม.

### Optional Tooling — เตรียมเฉพาะเมื่อต้องใช้งาน

ไม่ต้องติดตั้ง Node.js, npm, Mermaid CLI หรือ Browser เพื่อ Adopt/Update AISDF หรือสร้าง Mermaid Source. หากต้องการ SVG/PNG/PDF จริง ให้ AI ตรวจ Capability บนเครื่องที่ใช้งานจริงก่อน ขออนุมัติการติดตั้งแยกเฉพาะเมื่อจำเป็น และแจ้งข้อจำกัดเมื่อ Render ไม่ได้. อ่าน [Optional Tooling Guide](candidates/dfs/knowledge/core/tooling/README.md), [Capability Detection](candidates/dfs/knowledge/core/tooling/CAPABILITY_DETECTION.md), [Mermaid Setup — Windows/Linux/macOS](candidates/dfs/knowledge/core/tooling/diagram-rendering/MERMAID.md), [Offline Setup](candidates/dfs/knowledge/core/tooling/diagram-rendering/OFFLINE.md) และ [Troubleshooting](candidates/dfs/knowledge/core/tooling/diagram-rendering/TROUBLESHOOTING.md). คู่มือไม่ใช่ Integration หรือข้อกำหนดติดตั้ง; SD/UX ยัง implemented-pending-pilot.

## Working workflow

ทุกงานที่ลงมือทำเริ่มด้วยแผนตาม [Agent Workflow](candidates/dfs/knowledge/core/AGENT_WORKFLOW.md): Plan → Checkpoint → Execute → Verify → Update plan → Continue / Handoff. ใช้ [Agent Work Record](candidates/dfs/knowledge/core/AGENT_WORK_RECORD.md) ในพื้นที่ส่วนตัวที่ได้รับอนุญาตเมื่อทำได้; งานเล็กใช้แผนขั้นเดียวได้ ไม่สร้างเอกสารสำหรับคำถามทั่วไป. หาก Session หลุด ให้ตรวจสถานะจริงก่อนทำต่อ; หากบันทึกถาวรไม่ได้ต้องแจ้งข้อจำกัด ไม่รับประกันการกู้คืน. AI แนะนำตามหลักฐานและเสนอความเห็นต่างอย่างมีเหตุผล ส่วน Human ตัดสินใจเรื่องสำคัญภายในขอบเขตที่อนุญาต.

## Project Structure

```text
<project>/
  AGENTS.md
  .aisdf/
    VERSION.md
    ADOPTION.md
    core/
    roles/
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

### Update AISDF

สำหรับ Project ที่ใช้งาน Documentation-First อยู่แล้ว ให้คัดลอก Prompt นี้ไปยัง AI Session ของ Project นั้น ไม่ต้อง Adopt ใหม่; รักษา Selection เดิมหรือเสนอปรับตามงานเมื่อผู้ใช้ต้องการ

```text
ต้องการอัปเดต AISDF Documentation-First ที่ใช้งานอยู่ใน Project ปัจจุบัน

Repository: https://github.com/devsabai/software-development-framework
Knowledge revision: resolve and record the full reviewed DEC-084 implementation commit before copying
เมื่อเริ่มงานจริงให้อ่าน core/PROJECT_EXECUTION.md และ core/DELIVERY.md; default งานเอกสารคือ canonical + Markdown ฉบับอ่านได้ + DOCX เมื่อเครื่องมือรองรับ ไม่สร้างเอกสารหรือ export อัตโนมัติระหว่าง setup
Knowledge directory: candidates/dfs/knowledge/

อ่าน VERSION.md และ ADOPTION.md จาก Knowledge directory ของ revision ที่ระบุ
ตรวจ .aisdf/ และ project-context/aisdf-selection.md ปัจจุบันแบบ read-only
รักษา Core, Role defaults และ Module เดิมเป็นค่าเริ่มต้น; เสนอเพิ่มหรือลด Module ที่ Implement แล้วตามงานจริงใน Update ครั้งเดียว ไม่เพิ่มหรือลบอัตโนมัติ
ถ้ายังไม่มี Role guidance ให้เสนอเพิ่ม core guidance และ roles/ ตามขอบเขต Update; ถามบทบาทเมื่อจำเป็น
แจ้งสถานะ Role/Module และข้อจำกัดที่เกี่ยวข้องหรือเปลี่ยนไป; ให้เลือก SD/UX (implemented-pending-pilot) และ PM/RE (available-pilot) ได้เมื่อรับทราบและอนุมัติ; ไม่คัดลอก planned-not-implemented
เปรียบเทียบ Version, revision ที่บันทึกไว้ และไฟล์จริงกับ Knowledge ที่ระบุ
หากไม่พบ revision เดิม ให้รายงานว่าไม่ทราบและเปรียบเทียบไฟล์จริง ไม่เดาข้อมูล
ถ้าไม่มีการเปลี่ยนแปลง ให้รายงานว่าเป็นปัจจุบันโดยไม่แก้ไฟล์
เสนอรายการเพิ่ม แก้ไข ยกเลิก ข้อขัดแย้ง และผลกระทบ แล้วขออนุมัติขอบเขตครั้งเดียว
เมื่อได้รับอนุมัติ ให้ตรวจว่าไฟล์ที่ทบทวนยังไม่เปลี่ยน
เก็บสำเนาเฉพาะไฟล์ที่เปลี่ยนหรือใช้ Version History ที่ได้รับอนุญาต
อัปเดตเฉพาะ Framework-owned files ที่ได้รับอนุมัติ ไม่เขียนทับทั้งโฟลเดอร์
รักษา Application, AGENTS.md, Project Context, Canonical Records และ .workspace/
บันทึก Knowledge revision ใหม่, การเลือก Module/Role และข้อจำกัดที่รับทราบใน aisdf-selection.md เฉพาะส่วนที่ได้รับอนุมัติ
หากต้องเปลี่ยน schema, migration หรือแก้ความขัดแย้ง ให้เสนอแยก ไม่ดำเนินการอัตโนมัติ
ไม่ใช้ Manager, Bootstrap, Python, Git หรือ WSL เป็นเงื่อนไขการ Update
ห้ามอ่านหรือใช้ Archive และห้าม stage, commit, push หรือเปลี่ยน Git/ACL โดยอัตโนมัติ
ตรวจไฟล์หลัง Update, local links, Module selection และการรักษาข้อมูลเดิม
อ่าน Core, Role และ Module ฉบับใหม่ แล้วทบทวนงานที่ค้างก่อนทำงานต่อ
วางแผนก่อนเริ่ม Update บันทึกสถานะก่อนและหลังแต่ละขั้น และตรวจสอบงานที่ค้างก่อนทำต่อเมื่อ Session เปลี่ยน
รายงาน revision ก่อน/หลัง ไฟล์ที่เปลี่ยน ผลตรวจสอบ สถานะ Role/Module และข้อจำกัด; เมื่อพบปัญหาจากงานจริงให้จัดทำ Feedback ที่ตัดข้อมูลลับให้ Human ตรวจ ไม่ส่งออกอัตโนมัติ
```

ถ้า AI เข้าถึง GitHub ไม่ได้ ให้ใช้ Knowledge directory เดียวกับส่วน [Adopt AISDF](#adopt-aisdf). คัดลอก Prompt จาก README ฉบับล่าสุดทุกครั้งเพื่อใช้ revision ที่ระบุในขณะนั้น. อ่าน [Adoption/Update Guide](candidates/dfs/knowledge/ADOPTION.md) สำหรับรายละเอียด. ไม่มี Upgrade chain, Full Project Backup หรือ Manager Runtime เป็นเงื่อนไข. หาก Project ยังไม่ได้ใช้ Documentation-First ให้ใช้ Adopt แทน; ห้ามเปลี่ยนจากระบบเดิมโดยอัตโนมัติ.

## Feedback

เริ่มใช้งานจริงในขอบเขตที่ Project อนุญาตผ่าน Adopt หรือ Update เท่านั้น. ไม่ต้องมี Pilot Prompt แยกหรือบังคับ Project จำลอง. เมื่อพบปัญหา AI แจ้งข้อจำกัด เสนอทางแก้ และร่าง Feedback ให้ Human ตรวจ: revision, Role/Module/status, ขั้นตอน, สิ่งที่คาดหวัง/เกิดขึ้นจริง, หลักฐาน, ผลกระทบ, workaround และข้อเสนอ. Human ส่ง Feedback ที่ได้รับอนุญาตและตัดข้อมูลลับแล้ว: ขั้นตอนที่ยุ่งยาก, AI ตัดสินใจแทน Human, Template ที่ไม่เหมาะสม, การทำงานข้าม Session หรือการรักษาข้อมูลเดิม. ระบุ knowledge revision และสภาพแวดล้อมจริง. ดู [Candidate & evidence](candidates/dfs/README.md), [Pilot protocol](candidates/dfs/PILOT.md), และ [DFS Plan](project-context/planning/DOCUMENTATION_FIRST_PLAN.md).

## Repository policy

Documentation-First เป็นเส้นทางเดียวสำหรับการพัฒนาและใช้งานใหม่ (DEC-078). Managed V8 ถูกเก็บเป็น Archive เพื่อรักษาประวัติเท่านั้น. AI ห้ามเปิดอ่าน ใช้งาน หรือเสนอเป็นทางเลือก. ดู [Archive policy](ARCHIVE.md) สำหรับข้อห้าม ไม่ใช่คู่มือระบบเดิม. การเปลี่ยนไปใช้แนวทางใหม่ไม่ลบข้อมูล Project หรือ Managed installation เดิมที่ยังมีอยู่. ไม่มีการประกาศ Stable Release จนกว่าจะมีผลการใช้งานจริงและการตัดสินใจของ Owner.

## Project execution and work product delivery

DEC-083: เมื่อมอบหมายงานจัดทำเอกสาร ให้ AI วิเคราะห์โจทย์ วางแผน ประสาน Role ที่เลือก จัดทำ Canonical Records ที่จำเป็นและเอกสาร Markdown ฉบับอ่านได้เต็มเนื้อหา พร้อม DOCX เมื่อเครื่องมือรองรับตามค่าเริ่มต้น (ผู้ใช้กำหนดรูปแบบอื่นได้). ไม่ต้องสั่ง Template ทีละไฟล์ ไม่สร้างข้อมูลอนุมัติขึ้นเอง. แจ้งประเด็นตัดสินใจพร้อมข้อเสนอ อัปเดตเฉพาะผลกระทบ และเก็บฉบับที่เคยส่งไว้. หากทำ DOCX ไม่ได้แจ้ง partial/blocked และเสนอทางเลือก ไม่ติดตั้งอัตโนมัติ. อ่าน [Project execution](candidates/dfs/knowledge/core/PROJECT_EXECUTION.md) และ [Delivery](candidates/dfs/knowledge/core/DELIVERY.md). ใช้ Adopt/Update เท่านั้น; ไม่สร้างเอกสาร Project อัตโนมัติระหว่าง setup.

เอกสารที่สร้างใหม่ใช้ [Document conventions](candidates/dfs/knowledge/core/DOCUMENT_CONVENTIONS.md) และ [Document style](candidates/dfs/knowledge/core/DOCUMENT_STYLE.md): Sarabun, (Rev.1), FL-001, MM-001, Flow Source, Render Diagram จริงเมื่อรองรับ; กำหนด Style เฉพาะ Project ได้ตามอนุมัติ ไม่ติดตั้ง Font อัตโนมัติหรือแก้ Canonical ID เดิม.

DEC-084: เมื่อมอบหมายงาน Project Plan และมี Timeline ให้จัดทำภาพรวม Gantt Chart ที่ Render แล้ว ตารางกิจกรรม หมุดหมาย และประเด็นตัดสินใจจากข้อมูลชุดเดียวกัน ตรวจวันผิดปกติและงานซ้อน ไม่สร้างวันที่หรือสถานะจริงเอง. อ่าน [Schedule](candidates/dfs/knowledge/modules/project-management/SCHEDULE.md) และ [Gantt](candidates/dfs/knowledge/core/tooling/diagram-rendering/GANTT.md).
