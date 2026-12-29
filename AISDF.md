# AISDF — Framework Entry Point

## วัตถุประสงค์

AISDF คือ AI Operating Framework สำหรับการพัฒนา Software Project กำหนดวิธีทำงานร่วมกันระหว่างมนุษย์และ AI ในด้าน Project Management, Software Engineering, การจัดการ Work Product, Verification และ Governance

AISDF พัฒนา Specification ควบคู่กับความสามารถในการใช้งานจริง โดยมุ่งให้มีแนวทางเริ่มต้นและ Work Product ฉบับ Draft ที่นำไปใช้ได้ตั้งแต่ระยะแรก จากนั้นจึงปรับปรุงด้วย Feedback และหลักฐานจากการใช้งานใน Project จริง

AISDF จัดส่งในรูปแบบ Repository ที่ประกอบด้วย Specification แบบมีโครงสร้าง คำจำกัดความของ Role แนวทางกระบวนการ Workflow กฎ Governance และคำจำกัดความ Work Product ไม่ได้ออกแบบโดยยึด Installer, CLI หรือ Project Runtime ที่ต้องทำงานอัตโนมัติเป็นศูนย์กลาง

## สถานะการใช้งานปัจจุบัน

**BETA — เปิดให้ทดลองใช้งานแบบมีการควบคุมแล้ว** สามารถนำ AISDF ไปใช้เป็น Framework สำหรับการทำงานร่วมกันระหว่างมนุษย์กับ AI ใน Project จริงได้ ขณะที่ Role/Task Specification, Workflow Contract, Metadata, กลไก Installation/Update, Template Validation และ Release Evidence ยังคงอยู่ระหว่างพัฒนา Work Product Prototype ที่เป็น Draft ยังไม่ใช่ Production Template ที่ได้รับอนุมัติ การติดตั้งหรือใช้งานไม่ได้ยืนยันการสอดคล้องหรือการรับรอง ISO เริ่มต้นจาก [คู่มือ Workflow สำหรับ Software Project (BETA)](guides/software-project-workflow-guide.md) และ Prompt ติดตั้ง/Update ใน [README](README.md)

## Foundation และ ISO ที่ใช้เป็นพื้นฐาน

ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile* เป็นมาตรฐานพื้นฐานสำหรับขอบเขต Project Management และ Software Implementation ของ AISDF โดยต้องรักษา Traceability ไปยังโครงสร้างทั้งหมดของมาตรฐาน ทั้ง Clauses, Roles, Work Products, Tools และ Annexes A–E สามารถเพิ่มความสามารถอื่นได้ แต่ห้ามตัดองค์ประกอบที่มาจาก ISO ออกโดยไม่ระบุ

การ Tailoring ของ Project ต้องบันทึก Applicability และเหตุผลประกอบ ไม่ใช่การลบองค์ประกอบนั้นออกจาก Framework Baseline ต้องแสดงขอบเขต Profile ของมาตรฐานและแยกข้อกำหนดในเนื้อหาหลักออกจากแนวทางใน Annex ที่เป็น Informative ให้ชัดเจน Architecture นี้เพียงอย่างเดียวไม่ใช่หลักฐานว่า AISDF สอดคล้องหรือได้รับการรับรอง

เอกสารที่เกี่ยวข้อง:
- [Foundation และ Scope](architecture/foundation-and-scope.md)
- [ISO Base และ Traceability](architecture/iso-base-and-traceability.md)

## หลักการทำงาน

1. ต้องระบุอำนาจการตัดสินใจของมนุษย์ให้ชัดเจน AI ห้ามอนุมานว่าได้รับอนุมัติจากการพูดคุย ความเงียบ หรือข้อความที่บันทึกไว้
2. งานของ AI ต้องอยู่ภายใต้ Role ที่ได้รับมอบหมาย Authority ที่ได้รับมอบหมาย Project Context และ Workflow ที่เกี่ยวข้อง
3. ต้องทำความเข้าใจเจตนาของผู้ใช้ก่อนเลือกรูปแบบการตอบ การให้คำปรึกษา การ Review การพูดคุย หรือการลงมือดำเนินการ
4. Project Context และ Work Product ที่อยู่ภายใต้ Governance ต้องใช้ร่วมกันได้จากทุกช่องทางการเรียก Role
5. การเปลี่ยนแปลง Work Product ต้องตรวจสอบย้อนกลับได้ และต้องรักษาการแก้ไขของมนุษย์และข้อมูลที่เป็นของ Project
6. การ Update Framework ต้องไม่เขียนทับ Project Configuration, Project Context, Work Product, Source Code หรือข้อมูลอื่นที่เป็นของ Project
7. Requirements และ External Contract ที่ยังไม่ทราบต้องระบุให้ชัดเจน ห้ามสร้างข้อมูลขึ้นมาเอง
8. การติดตั้งและ Update ต้องเริ่มจากคำสั่งของผู้ใช้อย่างชัดเจน
9. Canonical Repository เป็นแหล่งต้นฉบับของ Framework ส่วน Project ที่นำไปใช้ต้องเก็บ Local Snapshot พร้อมระบุ Revision ที่แน่นอน

## รูปแบบการทำงานของ Role

AISDF ใช้รูปแบบการทำงานแบบผสม ประกอบด้วย:

- **ประสานงานผ่าน PM เป็นหลัก:** ผู้ใช้สามารถทำงานผ่าน Project Manager เพื่อวางแผน มอบหมายงาน ประสานงาน และกำกับดูแล Project
- **เรียกใช้ Role โดยตรง:** ผู้ใช้สามารถติดต่อ Specialist Role เช่น BA, SA, UX/UI, DEV หรือ QA ได้โดยตรง
- **ใช้ Governance ร่วมกัน:** ทั้งสองรูปแบบต้องใช้ Project Context, Work Product, Decision, Workflow และ Governance ชุดเดียวกัน การเรียก Role โดยตรงไม่ได้เป็นการข้ามขั้นตอนควบคุมหรือ Traceability

คำจำกัดความของแต่ละ Role ควรระบุ Identity, Responsibilities, Authority, Knowledge, Inputs, Questions, Activities, Outputs, Quality Criteria และ Handoffs ให้ชัดเจน AI หนึ่งตัวสามารถทำงานได้หลาย Role แต่ต้องแยก Context และ Authority ของแต่ละ Role ออกจากกัน และต้องใช้ Independent Review เมื่อมีข้อกำหนด

## การทำความเข้าใจเจตนาของผู้ใช้

Framework ต้องแยกหัวข้อของข้อความออกจากสิ่งที่ผู้ใช้ต้องการให้ดำเนินการ ประเภทเจตนาที่เกี่ยวข้อง ได้แก่ การสอบถาม การสั่งให้ดำเนินการ การขอคำปรึกษา การขอ Review การให้ข้อมูลหรือ Context การตัดสินใจ/อนุมัติ และการพูดคุยสำรวจแนวทาง โดยหนึ่งข้อความอาจมีหลายเจตนาร่วมกัน

คำถามควรได้รับคำตอบ ไม่ใช่สร้าง Work Product โดยอัตโนมัติ การให้คำปรึกษาต้องนำเสนอทางเลือกโดยไม่ตัดสินใจแทนผู้ใช้ คำสั่งให้ดำเนินการต้องตรวจสอบเงื่อนไขก่อนเริ่มและ Authority ก่อนเสมอ หากมีความกำกวมที่ส่งผลกระทบสูงต้องสอบถามให้ชัดเจน การอนุมัติต้องระบุรายการที่อนุมัติอย่างเจาะจงและตรวจสอบอำนาจของผู้อนุมัติ

## รูปแบบการพัฒนา Project

AISDF ใช้ ISO Basic Profile เป็นพื้นฐาน และรองรับการ Tailoring หรือเพิ่มส่วนขยายตามความเหมาะสม Project สามารถใช้ Agile, Waterfall, Iterative, Incremental, Evolutionary หรือ Hybrid ตามบริบทของตนเอง โดยการ Tailoring ต้องตรวจสอบย้อนกลับได้และต้องไม่ตัดองค์ประกอบพื้นฐานออกโดยไม่ระบุ

## Workspace และการนำ AISDF ไปใช้ใน Project

Project ที่นำ AISDF ไปใช้ต้องแยกพื้นที่ดังนี้:
- `.aisdf/framework/`: Framework Snapshot ที่ระบุ Revision อย่างชัดเจน
- `.aisdf/config/`: Configuration และ Tailoring ของ Framework ที่เป็นของ Project
- `.aisdf/metadata/`: Revision ที่ติดตั้งและประวัติการ Update
- `.context/`: ข้อมูลข้อเท็จจริง Architecture ข้อจำกัด การตัดสินใจ และ Discovery ของ Project ที่ต้องเก็บรักษา
- `document/`: Work Product ของ Project ที่มนุษย์และ AI ใช้ร่วมกัน โดยใช้ Formora Document (`.fdocument`) และ Spreadsheet (`.fspreadsheet`) เป็น Native Format หลัก
- `.workspace/`: แผนและบันทึกความคืบหน้าของงานภายใน AI/Framework เป็นพื้นที่ส่วนตัว ไม่ใช่ Project Work Product และใช้แทน `document/` ไม่ได้

Project ใหม่จะได้รับ Context เริ่มต้นและ Draft Work Product ที่เหมาะสม ส่วน Project ที่มีอยู่แล้วต้องตรวจสอบและบันทึกข้อมูลใน Context ก่อน โดยจะสร้าง Work Product ใหม่จำนวนมากเมื่อผู้ใช้ร้องขอเท่านั้น การ Update Framework จะเกิดขึ้นเมื่อผู้ใช้สั่งอย่างชัดเจน และต้องปกป้องข้อมูลที่เป็นของ Project

ดู [แนวทางนำ AISDF ไปใช้และโครงสร้าง Workspace](architecture/project-adoption-and-structure.md) และ [คู่มือ Workflow การพัฒนา Software Project (BETA)](guides/software-project-workflow-guide.md)

## Work Product และการทำงานร่วมกัน

ผู้ใช้และ AI ทำงานร่วมกันบน Project Work Product ชุดเดียวกัน โดยการเปลี่ยนแปลงต้องตรวจสอบย้อนกลับได้ Governance ต้องแยก Authority สำหรับการแก้ไข การ Review การอนุมัติ และการกำหนด Baseline ออกจากกัน AI ต้องอ่านสถานะล่าสุดของ Repository ก่อนทำงานต่อและรักษาการแก้ไขของมนุษย์ไว้ การสร้างไฟล์หรือการทำเครื่องหมายว่างานเสร็จแล้วไม่ได้หมายความว่าได้รับอนุมัติหรือกำหนด Baseline แล้ว

## ขอบเขตการทำงานร่วมกับ Formora

Formora เป็นอีก Project หนึ่งที่กำหนด Native File Format แบบ XML และจัดเตรียม Application Editor สำหรับผู้ใช้ Formora Application ทำหน้าที่เป็น Editor เท่านั้น ขอบเขตการใช้งานคือ View และ Edit ไม่ได้เป็นผู้จัดการ Document Lifecycle หรือ Project Lifecycle

AISDF และ AI เข้าถึงไฟล์ Formora โดยตรงในฐานะไฟล์ AI อ่าน สร้าง Validate และแก้ไขเนื้อหา XML ตาม Formora Specification ที่เกี่ยวข้อง โดยไม่ทำงานผ่าน Formora Application ตัว Application ไม่ใช่ Runtime Dependency ของ AI และการจัดการไฟล์ไม่จำเป็นต้องใช้ Formora API, SDK, MCP Server หรือ Application Runtime ผู้ใช้เปิดและแก้ไขไฟล์ชุดเดียวกันผ่าน Formora Application ดังนั้นไฟล์เหล่านี้จึงเป็น Single Source of Truth ของเนื้อหา Artifact

AISDF ใช้ Formora เป็น Native Work Product Format หลัก โดยกำหนดไฟล์หลัก 2 ประเภท ได้แก่ Document (`.fdocument`) สำหรับเอกสาร และ Spreadsheet (`.fspreadsheet`) สำหรับข้อมูลแบบตารางหรือมีโครงสร้าง Project Brief, Requirements, Architecture, Technical Specification, Meeting Record, Decision และ Report จัดเป็น Document Work Product ส่วน Project Task, Backlog, Timeline, Schedule, Traceability Matrix, Test Case/Result และ Resource Allocation จัดเป็น Spreadsheet Work Product เมื่อ Formora Spreadsheet Specification รองรับ Spreadsheet หนึ่งไฟล์ประกอบด้วย Sheet ได้ตั้งแต่หนึ่งรายการขึ้นไป โดย Sheet ไม่ใช่ File Type แยกต่างหาก ส่วน Gantt และ Kanban เป็น View/Representation ของ AISDF ที่แสดงข้อมูลแบบมีโครงสร้าง ไม่ใช่ Formora File Type เพิ่มเติม

AISDF นำ Formora Core 1.0.0, Document 1.0.0 และ Spreadsheet 1.0.0 Draft Specification มาใช้เป็น Working Contract โดย Revision ของ Repository ที่ตรวจสอบคือ `cbf2047ca7e3254ea2a8cdc83f2e31aa8763e0dc` (`main`) ใน [Formora Specification Repository](https://github.com/devsabai/formora-spec) รูปแบบ 1.0.0 แบบเดิมที่มี Sheet เดียวถูกยกเลิกและจัดเป็น Legacy เท่านั้น Formora ยังเป็น Draft และอาจมีการเปลี่ยนแปลงต่อไป ซึ่งไม่เป็นอุปสรรคต่อการใช้ AISDF แต่ AISDF ต้องบันทึก Specification Revision และ Capability ที่รองรับอย่างชัดเจน ใช้เฉพาะ Structure และ Semantics ที่มีการกำหนดไว้จริง พร้อมเปิดเผยข้อจำกัดของ Validation และส่วนที่ยังไม่รองรับ หาก Draft Specification ยังไม่สมบูรณ์ ห้ามสร้าง XML Structure, Attribute, Formula หรือ Extension ขึ้นมาเอง ดู [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md) สำหรับ Capability, Validation Evidence และ Migration Rule ปัจจุบัน รูปแบบไฟล์อื่นเป็นทางเลือกสำหรับ Interoperability/Import/Export หรือกรณีที่ข้อกำหนดภายนอกบังคับ ไม่ใช่รูปแบบหลักของ AISDF

Formora ไม่มี Lifecycle ของตนเอง สถานะ Project Task, Review, Approval หรือ Baseline Governance เป็นความรับผิดชอบของ AISDF หรือ Project ที่นำไปใช้ ห้ามแสดงสิ่งเหล่านี้เสมือนเป็น Formora-native Lifecycle เว้นแต่ Formora Specification ในอนาคตจะกำหนดความสามารถดังกล่าวไว้อย่างชัดเจน

Formora Core/Document/Spreadsheet Specification ที่นำมาใช้ยังเป็น Draft 1.0.0 และยังไม่พร้อมสำหรับ Normative Release ส่วน Sheet Specification รุ่นเดิมถูกยกเลิกและเป็น Legacy เท่านั้น จนกว่าจะมี Stable Release และ Writer ที่พิสูจน์ความสามารถในการรักษาข้อมูล AISDF ต้องจัดการ Compatibility โดยคำนึงถึงสถานะ Draft ตรวจสอบได้เฉพาะระดับที่ Schema/Rule รองรับ รักษา Unknown Content และ Identifier ตรวจจับการแก้ไขที่ล้าสมัยหรือเกิดพร้อมกัน และปฏิเสธการเขียนทับที่ทำให้ข้อมูลสูญหาย ดู [DEC-018](decisions/DECISIONS.md#dec-018-adopt-current-formora-draft-and-transition-to-spreadsheet), [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md) และ [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md)
## ขอบเขตของ AISDF

AISDF กำหนด Framework สำหรับการทำงานและข้อกำหนดของ Work Product โดยไม่สร้าง XML Format ที่แข่งขันกับ Formora ไม่ทำซ้ำ Schema ของ Formora และไม่สมมติรูปแบบการทำงานของ Editor ใดเป็นพิเศษ Specification รายละเอียดเพิ่มเติมต้องเกิดจากการตัดสินใจที่ชัดเจนและมีหลักฐานจาก Project รองรับ
