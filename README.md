# AI-Assisted Software Development Framework (AISDF)

> **สถานะ: BETA — เปิดให้ทดลองใช้งานแล้ว** AISDF พร้อมสำหรับการทดลองใช้งานแบบมีการควบคุมใน Project ซอฟต์แวร์จริง โดยยังอาจมี Specification ที่ไม่สมบูรณ์ Template ที่เป็น Draft และแนวทางติดตั้ง/Update ที่อยู่ระหว่างพัฒนา ขอให้บันทึก Feedback เพื่อใช้ปรับปรุง Framework ทั้งนี้สถานะ Beta ไม่ได้หมายถึงความพร้อมระดับ Production หรือการรับรอง ISO

AISDF คือ **AI Operating Framework for Software Project Development** ที่กำหนดวิธีทำงานร่วมกันระหว่าง AI แต่ละ Role กับมนุษย์ การดำเนินงานตามกระบวนการของ Project การจัดการ Work Product ร่วมกัน และการทำงานภายใต้ Governance ที่มนุษย์เป็นผู้กำกับ

AISDF พัฒนา Specification ควบคู่กับการนำไปใช้งานจริง โดยจัดเตรียมแนวทางที่เริ่มใช้ได้ตั้งแต่ระยะแรก จากนั้นนำไปทดลองใน Project จริง และใช้ผลการใช้งานเป็นหลักฐานสำหรับปรับปรุง Framework อย่างเป็นระบบ

## รูปแบบการทำงาน

- **มนุษย์เป็นผู้กำหนดทิศทางและตัดสินใจ** กำหนดเป้าหมาย ตัดสินใจในประเด็นสำคัญ และอนุมัติผลลัพธ์ตาม Governance
- **AI ทำงานตามที่ได้รับมอบหมาย** วิเคราะห์ เสนอแนวทาง สร้างและปรับปรุง Work Product ประสานงานระหว่าง Role ตรวจสอบงาน และรายงานหลักฐานภายในขอบเขตอำนาจที่ได้รับ
- **Framework กำหนดวิธีทำงาน** ส่วน Project ที่นำไปใช้จะเป็นผู้ให้ข้อมูล Context ข้อจำกัด การตัดสินใจ และ Work Product ของตนเอง
- **ไฟล์ที่ใช้ร่วมกันเป็นบันทึกการทำงานหลัก** AI ต้องอ่านไฟล์ Project ฉบับปัจจุบันก่อนทำงานต่อ โดยประวัติการสนทนาไม่สามารถใช้แทนข้อมูลอ้างอิงที่อยู่ใน Repository ได้
- **ใช้ Formora เป็นรูปแบบหลักของ Work Product** AISDF จัดเก็บ Work Product ที่ใช้ร่วมกันใน Project เป็น Formora Document (`.fdocument`) และ Spreadsheet (`.fspreadsheet`) โดย Specification ของ Formora Core/Document/Spreadsheet รุ่นปัจจุบันยังเป็น Draft และมีข้อจำกัดที่ต้องระบุให้ชัดเจน ส่วน `.fdoc` และ `.fsheet` เป็นรูปแบบเดิมสำหรับ Import เท่านั้น การรองรับรูปแบบอื่นหรือการแปลงไฟล์เป็นความสามารถด้าน Interoperability ในอนาคต AI ทำงานกับไฟล์ XML โดยตรง ขณะที่ผู้ใช้เปิดดูและแก้ไขไฟล์เดียวกันผ่าน Formora Application ซึ่งไม่มี Lifecycle และไม่ใช่ Runtime Dependency ของ AI
- **แยกงานของ Project ออกจากงานดำเนินการภายในของ AI** Task และ Work Product ของ Project จัดเก็บไว้ในพื้นที่ของ Project (โดยทั่วไปคือ `document/`) ส่วนแผนและบันทึกการทำงานภายในของ AI Framework จัดเก็บใน `.workspace/` ซึ่งเป็นพื้นที่ส่วนตัว
- **ไม่บังคับใช้ Methodology แบบใดแบบหนึ่ง** Project สามารถเลือก Agile, Waterfall, Iterative, Incremental, Evolutionary หรือ Hybrid ให้เหมาะกับบริบทได้
- **ยึด ISO เป็นพื้นฐานและขยายเพิ่มเติมได้** ใช้ ISO/IEC 29110-5-1-2:2025 เป็นฐานสำหรับ Software Basic Profile โดย AISDF ต้องรักษา Traceability ไปยังข้อกำหนดทั้งหมด และสามารถเพิ่มส่วนขยายได้โดยไม่ตัดองค์ประกอบจาก ISO ออกโดยไม่มีการระบุ

## เริ่มต้นใช้งาน

1. อ่าน [จุดเริ่มต้นการใช้งาน AISDF](AISDF.md)
2. อ่าน [คู่มือ Workflow การพัฒนา Software Project (BETA)](guides/software-project-workflow-guide.md) ก่อนเริ่ม Project เพื่อดูภาพรวมตั้งแต่ต้นจนจบ ตำแหน่งของกิจกรรม ISO ข้อมูลที่ผู้ใช้ต้องเตรียม บทบาท AI, Work Product และการส่งต่องาน
3. ทำความเข้าใจ [ภาพรวม Architecture](architecture/overview.md)
4. ศึกษา [Foundation และ Scope](architecture/foundation-and-scope.md), [Component Architecture](architecture/component-architecture.md), [แนวทางนำ AISDF ไปใช้และโครงสร้าง Workspace](architecture/project-adoption-and-structure.md) และ [ISO Base และ Traceability](architecture/iso-base-and-traceability.md)
5. อ่าน [ขอบเขตการทำงานร่วมกับ Formora](AISDF.md), [Decision Register](decisions/DECISIONS.md) และ [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md)
6. ใช้ Prompt ด้านล่างเพื่อให้ AI ติดตั้งหรือ Update AISDF ใน Project

## ติดตั้ง AISDF ใน Project

คัดลอก Prompt ต่อไปนี้ไปใช้กับ AI ที่ทำงานอยู่ใน Project เป้าหมาย รองรับทั้ง Repository ใหม่และ Repository ที่มีอยู่แล้ว โดย AI ต้องตรวจสอบ Project และ Repository ของ AISDF ก่อนแก้ไขไฟล์ใด ๆ

> หมายเหตุ: คง Prompt ภาษาอังกฤษไว้เพื่อให้สามารถนำไปใช้กับ AI ได้โดยตรง

```text
Install AISDF BETA into the current Project from the official Repository:
https://github.com/devsabai/software-development-framework

Please work in a safe, inspect-first manner:

1. Read the official Repository README, AISDF.md, the BETA Software Project Workflow Guide, Project Adoption and Workspace Structure, ISO Base and Traceability, and the current Master Roadmap. Identify the exact Repository commit/revision you are using; do not rely on the word "latest".
2. Inspect the target Project's branch, working tree, directory structure, existing documentation, source code, configuration, and current AISDF files. Classify it as:
   - a new Project;
   - an existing Project without AISDF; or
   - an already AISDF-enabled Project.
3. Prepare an installation plan before changing anything. State the target paths, exact Framework revision, method, assumptions, protected paths, conflicts, risks and validation criteria. Wait for my approval of the plan.
4. Preserve all existing Project files, human edits, local configuration, source code, private data, and uncommitted changes. Do not clone or extract the Framework over the Project root.
5. The intended separation is:
   - `.aisdf/framework/`: revision-identified Framework snapshot;
   - `.aisdf/config/`: Project-owned role/method/tailoring configuration;
   - `.aisdf/metadata/`: installation manifest and update history;
   - `.context/`: Project facts, architecture, constraints, decisions and discovery;
   - `document/`: Project Work Products;
   - `.workspace/`: private AI execution plans and notes.
   Inspect existing conventions first; do not create unnecessary empty folders or duplicate sources of truth.
6. If Git and network access are available, retrieve the exact reviewed Repository commit into a temporary staging area inside `.aisdf/` (not the Project root), export its tracked files as a snapshot, inspect the inventory, and then install into `.aisdf/framework/`. Exclude Git internals, temporary staging data, secrets, local caches and private execution notes. If this cannot be done safely with available tools, stop and ask me; do not fabricate an installed snapshot.
7. The manifest schema is still BETA and not a finalized contract. Create a clearly labelled human-readable `.aisdf/metadata/manifest.md` recording at least the source URL, exact commit SHA, branch/tag if applicable, installation date, installation method, snapshot scope, validation result, and a SHA-256 inventory of installed Framework files. Record local overrides/customizations separately. Create/update `update-history.md` only after successful validation.
8. For an existing Project, perform discovery first. Record only supported facts in `.context/`, distinguishing verified facts, User-provided facts, inferences, assumptions and unknowns. Do not generate a large set of new Work Products unless I request them.
9. For a new Project, guide me through the checklist in the Workflow Guide. Ask one useful question at a time. Do not invent customer, scope, budget, dates, technology or acceptance decisions.
10. Treat all generated Work Products as Draft until the authorized human approves them. Preserve ISO WP.01–WP.23 and applicable task/role assignments. Do not claim ISO conformity or certification.
11. Validate installed files, links, revision identity, checksum inventory and path ownership. Report created/changed files, exact revision, checks performed/not run, assumptions, conflicts, and recommended next step.

Do not overwrite, rename or delete existing content. Do not commit, push, or publish Project changes unless I explicitly authorize that action.
```

## ตรวจสอบและ Update AISDF Framework ที่ติดตั้งแล้ว

ใช้ Prompt นี้ใน Project ที่ติดตั้ง AISDF แล้ว เมื่อต้องการตรวจสอบ Framework Revision ใหม่ โดยแยกขั้นตอน Review ออกจากการ Apply Update อย่างชัดเจน

> หมายเหตุ: คง Prompt ภาษาอังกฤษไว้เพื่อให้สามารถนำไปใช้กับ AI ได้โดยตรง

```text
Review the installed AISDF Framework and prepare a controlled BETA update from:
https://github.com/devsabai/software-development-framework

Please:

1. Read `.aisdf/metadata/manifest.md` and `update-history.md`, if present. Identify the exact installed commit and the recorded SHA-256 inventory.
2. Inspect `.aisdf/framework/` and detect local edits, added files, missing files, and customizations by comparing actual files with the recorded inventory and installed revision. Do not assume the snapshot is pristine.
3. If the manifest is missing, incomplete, or does not identify an exact installed revision, do not guess. Report the uncertainty and prepare a recovery/re-baselining proposal for my decision before any replacement.
4. Inspect the official Repository and identify the candidate target commit SHA. Read its README, AISDF.md, Workflow Guide, adoption guidance, release notes (if any), and roadmap.
5. Compare the installed and target revisions. Summarize additions, changes, removals, deprecations, compatibility impacts, migration requirements and any changes to ISO mappings or Work Product definitions.
6. Classify every affected file as unchanged, safe Framework update, locally modified conflict, Project-owned customization, or obsolete. Never discard a local change merely because the upstream file changed.
7. Prepare an update plan listing exact files/paths to add, update, retain or remove; protected paths; conflicts; migration proposals; validation and rollback approach. Do not apply it until I explicitly approve the plan.
8. After approval, stage the target snapshot under a temporary path inside `.aisdf/`. Update only approved Framework-managed files under `.aisdf/framework/`. Preserve `.aisdf/config/`, `.context/`, `document/`, source code, Project documentation, human edits and all other Project-owned data.
9. Do not automatically migrate Project-owned Work Products or configuration. Propose each required migration separately and wait for explicit approval.
10. Validate the resulting snapshot, links, checksums, revision identity and affected references. Update the manifest and append update history only after successful validation. Keep the previous snapshot recoverable until validation passes.
11. Report the previous and new commit SHAs, files changed, local customizations preserved, conflicts, checks run/not run, rollback location/approach and remaining actions.

A newer commit is not by itself approval to update. Do not use a broad copy/overwrite operation, force reset, clean, or delete local changes. Do not commit or push Project changes unless I explicitly authorize it.
```

## ข้อแนะนำสำหรับการใช้งาน BETA

- เริ่มต้นด้วย `@PM` เมื่อต้องการให้ช่วยประสานงานและบริหาร Project หรือเรียก Specialist Role โดยตรงเมื่อทราบว่าต้องการให้ทำงานด้านใด ทั้งนี้ให้ยึด Role Configuration ของ Project ที่กำลังใช้งาน
- ใช้ [Workflow Guide](guides/software-project-workflow-guide.md) เพื่อเตรียมข้อมูลลูกค้า Requirements, Design, Development และ Testing หากยังไม่มีข้อมูลบางส่วน สามารถร่วมกันค้นหาเพิ่มเติมได้ ไม่ควรแต่งข้อมูลขึ้นมาเพื่อกรอกให้ครบ
- ให้ถือ Work Product Prototype ที่มีอยู่เป็น Draft ตรวจสอบผล Review/Approval ของแต่ละรายการและ [Master Roadmap](roadmap.md) ก่อนนำไปใช้เป็น Template อ้างอิง
- การติดตั้งในปัจจุบันเป็นกระบวนการนำ Repository Snapshot ไปใช้โดยมี AI ช่วยดำเนินการ ไม่ได้หมายความว่ามี Installer หรือ Runtime อัตโนมัติที่สมบูรณ์แล้ว รูปแบบ Metadata ยังเป็น BETA และอาจเปลี่ยนแปลงได้
- เมื่อให้ Feedback ควรบันทึกพฤติกรรมที่พบ พฤติกรรมที่คาดหวัง Framework Commit ที่ใช้งาน ไฟล์หรือ Work Product ที่เกี่ยวข้อง และตัวอย่างที่ทำซ้ำได้ โดยแยก Bug Report ออกจากข้อเสนอเปลี่ยนแปลง Design

## Architecture และการตัดสินใจ

- [Architecture Overview](architecture/overview.md)
- [Foundation and Scope](architecture/foundation-and-scope.md)
- [Component Architecture](architecture/component-architecture.md)
- [Role Model and Collaboration Workflow](architecture/role-model-and-collaboration-workflow.md)
- [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md)
- [ISO Base and Traceability](architecture/iso-base-and-traceability.md)
- [Architectural Decision Register](decisions/DECISIONS.md)

## สถานะและข้อจำกัด

**AISDF อยู่ในสถานะ BETA และเปิดให้ทดลองใช้งานแบบมีการควบคุม** มีเอกสาร Foundation, แนวทาง Architecture, รายการ WP หลัก และ Template Prototype ที่เป็น Draft บางส่วนแล้ว อย่างไรก็ตาม Role Catalogue, Task Specification, Workflow Contract, Metadata Contract, ระบบติดตั้ง/Update อัตโนมัติ, ISO Traceability/Evidence Mapping ที่สมบูรณ์, Technical Validation และ Release Evidence ยังอยู่ระหว่างดำเนินการ ดูสถานะและ Decision Gate ล่าสุดได้ที่ [Master Roadmap](roadmap.md)

สามารถใช้ Framework เป็นแนวทางการทำงานร่วมกับ AI ได้แล้ว แต่ยังไม่ใช่ผลิตภัณฑ์ที่ทำงานอัตโนมัติครบถ้วนหรือผ่านการ Release อย่างเป็นทางการ Specification ของ Formora Core/Document/Spreadsheet ยังเป็น Draft และการตรวจสอบ Prototype รวมถึงการทดสอบการรักษาข้อมูลผ่าน Application ยังไม่ครบถ้วน ห้ามถือว่า Draft Prototype เป็น Production Template ที่ได้รับอนุมัติแล้ว

การติดตั้งหรือใช้งาน AISDF ไม่ได้เป็นหลักฐานยืนยันว่า AISDF หรือ Project สอดคล้องหรือได้รับการรับรองตาม ISO ต้องประเมิน Applicability, Tailoring และหลักฐานการนำไปใช้ของแต่ละ Project แยกจากกัน

## Master Roadmap

ดู [`roadmap.md`](roadmap.md) สำหรับแผนดำเนินงาน AISDF และ WP.01–WP.23 สถานะ Approval/Prototype ช่องว่างด้าน Validation Dependencies และ Decision Gate โดย Roadmap เป็น Planning Baseline ไม่ใช่การอนุมัติหรือการรับรอง ISO

---

*BETA feedback and controlled iteration are part of the intended adoption model.*
