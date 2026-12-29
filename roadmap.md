# แผนดำเนินงานหลักของ AISDF (Master Roadmap)

- **สถานะเอกสาร:** แผนดำเนินงานที่เสนอ (Planning Baseline ไม่ใช่การ Release หรือการยืนยันความสอดคล้องกับ ISO)
- **ปรับปรุงสถานะล่าสุด:** 2026-12-29
- **Branch ของ Repository:** `main`
- **Repository Baseline ที่ตรวจสอบ:** `49ecfd41278ee7f00421f7a021294752e80af852`
- **Logical Template Design Baseline:** `architecture/work-product-template-design-specification.md`, Revision ที่อนุมัติแล้ว `d89dca29775a7a3ecac1e157537169b91ed7d53e`
- **Formora Working Baseline ที่นำมาใช้:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Specification ยังเป็น Draft; AISDF ใช้ Repository นี้แบบ Read-only)

> Roadmap นี้ใช้สำหรับวางแผนและติดตามสถานะ ไม่ได้เป็นการอนุมัติ Work Product Design, Prototype, การยกระดับ Baseline, การเปลี่ยนแปลง Formora หรือการนำไป Implement การอนุมัติจากผู้ใช้ยังคงเป็น Decision Gate หลัก และไม่มีการกล่าวอ้างว่าได้รับการรับรองหรือสอดคล้องกับ ISO

## 1. วัตถุประสงค์และขอบเขต

Roadmap นี้ใช้ประสานงานการพัฒนา AISDF ในฐานะ AI-assisted Software Development Framework และการจัดเตรียมการรองรับ Work Product ตาม ISO/IEC 29110-5-1-2:2025 โดยแยกงานออกเป็น 4 กลุ่ม ซึ่งไม่ควรนำมาปะปนกัน ได้แก่

1. Framework Architecture, Roles, Tasks, Workflows, การนำไปใช้ การติดตั้ง และพฤติกรรมการ Update
2. คำจำกัดความ ISO Work Product, Detailed Design, Template และ Prototype (WP.01–WP.23)
3. Technical Validation ของ Formora Document/Spreadsheet Artifact และการรักษาข้อมูล
4. การทดลองใช้งาน End-to-end และการประเมินโดยอ้างอิงหลักฐาน

ต้องคงชุด ISO Work Product WP.01–WP.23 ไว้ทั้งหมด ส่วนเพิ่มเติมของ AISDF สามารถเสริมได้แต่ห้ามตัดเนื้อหาจาก ISO ออกโดยไม่ระบุ การใช้ ISO Profile เป็นพื้นฐานไม่ได้เป็นหลักฐานว่า AISDF หรือ Project สอดคล้องกับมาตรฐาน ต้องประเมิน Applicability และหลักฐานการนำไปใช้แยกต่างหาก

## 2. คำศัพท์สถานะและ Decision Gate

| สถานะ | ความหมาย |
|---|---|
| Complete | มี Deliverable ตามที่กำหนด และดำเนินการตรวจสอบ/จัดเตรียมหลักฐานครบแล้ว |
| Approved | ผู้ใช้อนุมัติ Design หรือ Artifact รายการนั้นอย่างชัดเจน ภายในขอบเขตที่ระบุ |
| Draft | มี Artifact แล้ว แต่ยังไม่ได้รับการอนุมัติแยกต่างหาก |
| In progress | เริ่มดำเนินงานแล้ว แต่ยังไม่ผ่าน Exit Criteria |
| Pending | ยังไม่เริ่ม หรือรอเงื่อนไข/การตัดสินใจที่จำเป็น |
| Blocked | ยังไม่สามารถดำเนินการต่อได้อย่างปลอดภัยจนกว่าจะจัดการ Dependency หรือ Capability ที่ระบุ |
| Not evidenced | Repository หรือ History ยังไม่มีหลักฐานเพียงพอ ห้ามอนุมานว่าเสร็จแล้ว |

การอนุมัติแยกเป็นรายขั้นตอน: การอนุมัติ Direction ไม่ได้หมายถึงอนุมัติ Detailed Design; การอนุมัติ Detailed Design ไม่ได้อนุมัติ Template/Prototype Approach หรือ Artifact ที่สร้างขึ้น; การอนุมัติ Approach ไม่ได้อนุมัติ Prototype ที่ได้จาก Approach นั้น และ Technical Validation ไม่ถือเป็นการอนุมัติจากผู้ใช้โดยอัตโนมัติ สถานะ `verified`, `validated`, `baselined`, `published`, `delivered` และ `accepted` เป็นสถานะของ Work Product/Process ซึ่งบันทึกได้เมื่อผ่านเกณฑ์และมีหลักฐานจริงเท่านั้น

## 3. Baseline ปัจจุบันและ Milestone ที่ดำเนินการแล้ว

### 3.1 Governance และ Design

- Direction ของ WP.01–WP.23 ได้รับการอนุมัติแยกเป็นรายรายการแล้ว
- การ Reconciliation สำหรับ WP.01–WP.23 ได้รับการอนุมัติแล้ว
- Logical Template Design Specification โดยรวมได้รับการอนุมัติที่ Revision ซึ่งระบุไว้ด้านบน ขอบเขตครอบคลุม Logical Design และกฎการแสดงข้อมูลเท่านั้น ไม่ได้เป็นการอนุมัติ Artifact ที่สร้างขึ้น พฤติกรรมของ Application การ Migration หรือการรับรอง ISO
- นำ Formora มาใช้เป็น Native File-format Specification สำหรับการทำงานตาม Revision ที่ระบุไว้ โดย Specification ของ Core/Document/Spreadsheet และ Collaboration Extension ยังเป็น Draft ห้ามสมมติว่ามีความสามารถใด หากยังไม่มีหลักฐานจาก Specification หรือ Application ที่นำมาใช้
- ให้ถือ Formora Repository เป็น Read-only สำหรับการ Adopt/Review ของ AISDF เว้นแต่จะได้รับอนุญาตแยกต่างหาก

### 3.2 สถานะการอนุมัติ Detailed Design

- Detailed Design ของ WP.01–WP.18: ได้รับการอนุมัติแยกเป็นรายรายการตาม Approval Register
- WP.19 Test Cases and Test Procedures: กู้คืน Design ที่ได้รับอนุมัติด้วยวิธี **Controlled Reconstruction** หลังไม่พบไฟล์ต้นฉบับใน Tracked Repository/History โดยไม่กล่าวอ้างว่าเอกสารที่กู้คืนมีเนื้อหาเหมือนต้นฉบับทุก Byte
- WP.20 Software Test Report: Detailed Design Proposal ฉบับใหม่ได้รับการอนุมัติอย่างชัดเจนเมื่อ 2026-12-29
- WP.21 Traceability Record: หลักฐานการอนุมัติปัจจุบันครอบคลุม Direction และ Template/Prototype Approach แต่ยังไม่พบ Detailed Design Artifact ที่ได้รับอนุมัติ ห้ามกล่าวอ้างว่ามีการดำเนินงานสอดคล้องกับ WP.21 Detailed Design ที่อนุมัติแล้ว
- WP.22 Validation Record: Direction และ Approach ได้รับอนุมัติแล้ว แต่ยังไม่พบ Detailed Design Artifact ที่ได้รับอนุมัติ
- WP.23 Verification Record: Direction ได้รับอนุมัติแล้ว แต่ยังไม่พบ Detailed Design Artifact ที่ได้รับอนุมัติ

### 3.3 Draft Prototype ที่มีอยู่

| Work Product | Artifact | สถานะปัจจุบัน |
|---|---|---|
| WP.13 Requirements Specification | `templates/prototypes/WP.13-Requirements-Specification.fdocument` | Draft; ยังไม่ได้ยกระดับเป็น Approved |
| WP.19 Test Cases and Test Procedures | `templates/prototypes/WP.19-Test-Cases-and-Test-Procedures.fdocument` | Draft; ผู้ใช้เลือกให้คงไว้ตามเดิม |
| WP.20 Software Test Report | `templates/prototypes/WP.20-Software-Test-Report.fdocument` | Draft; ผู้ใช้เลือกให้คงไว้ตามเดิม |
| WP.21 Traceability Record | `templates/prototypes/WP.21-Traceability-Record.fspreadsheet` | Draft; ผู้ใช้เลือกให้คงไว้ตามเดิม |
| WP.22 Validation Record | `templates/prototypes/WP.22-Validation-Record.fdocument` | Draft; ผู้ใช้ยืนยันให้คงไว้โดยไม่แก้ไข และ **ห้ามเปลี่ยนเป็น Approved หากไม่ได้รับอนุมัติแยกต่างหากอย่างชัดเจน** |

ยังไม่มี WP.23 Prototype ใน Directory ปัจจุบัน การมี Artifact ทั้ง 5 รายการไม่ได้หมายความว่าเป็น Template ที่พร้อมใช้ใน Production หรือสอดคล้องกับ ISO

## 4. Roadmap ของ Work Product (WP.01–WP.23)

Direction ทั้ง 23 รายการได้รับอนุมัติแล้ว ตารางต่อไปนี้ใช้ติดตาม Deliverable ขั้นถัดไป โดยจะไม่อนุมานการอนุมัติจากการมีไฟล์อยู่ใน Repository

| WP | Work Product | Detailed Design | Prototype / Template | งานถัดไป |
|---|---|---|---|---|
| 01 | Acceptance Record | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 02 | Agreement | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 03 | Change Request | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 04 | Correction Register | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 05 | Implementation Environment | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 06 | Maintenance Documentation | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 07 | Meeting Record | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 08 | Product Operation Guideline | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 09 | Progress Status Record | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 10 | Project Plan | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 11 | Project Repository | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 12 | Project Repository Backup | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 13 | Requirements Specification | Approved | มี Draft แล้ว | Revalidate เมื่อเหมาะสม และคง Draft จนกว่าจะได้รับอนุมัติแยกต่างหาก |
| 14 | Software | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 15 | Software Components | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 16 | Software Design | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 17 | Software Product | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 18 | Software User Documentation | Approved | ยังไม่สร้าง | จัดทำ Approach แล้วสร้าง Draft Prototype |
| 19 | Test Cases and Test Procedures | Approved (Controlled Reconstruction) | มี Draft แล้ว | คง Draft และดำเนินการ Technical Check ที่ค้างก่อนเสนอปรับสถานะ |
| 20 | Software Test Report | Approved | มี Draft แล้ว | คง Draft และตรวจสอบ Application Preservation ก่อนเสนอปรับสถานะ |
| 21 | Traceability Record | **Not evidenced** | มี Draft แล้ว | แก้ไขช่องว่างหลักฐาน Detailed Design ห้ามกล่าวอ้างว่า Design สอดคล้องกัน และคง Draft |
| 22 | Validation Record | **Not evidenced** | มี Draft แล้ว | จัดทำ/อนุมัติ Detailed Design แยกต่างหาก และคง Draft ปัจจุบันโดยไม่แก้ไข เว้นแต่ผู้ใช้ร้องขอ |
| 23 | Verification Record | **Not evidenced** | ยังไม่สร้าง | จัดทำ Detailed Design Proposal และขออนุมัติ จากนั้นจึงขออนุมัติ Approach และ Prototype |

### 4.1 ลำดับการจัดทำ Work Product แต่ละรายการ

สำหรับ WP แต่ละรายการ ให้ดำเนินการตามลำดับที่ควบคุมดังนี้:

1. Reconcile ISO Clause/Table/Process Inputs และสถานะที่เกี่ยวข้อง
2. ตรวจสอบหลักฐาน Direction และ Detailed Design หากต้องกู้คืนงานเดิมที่ขาดหาย ต้องได้รับอนุญาตจากผู้ใช้อย่างชัดเจนและระบุสถานะการกู้คืนให้ถูกต้อง
3. นำเสนอ Template/Prototype Approach และขออนุมัติจากผู้ใช้แยกต่างหาก
4. สร้าง Draft Artifact ภายใน Scope ที่ได้รับอนุมัติ
5. ดำเนินการ Static, Schema, Semantic และ Cross-WP Check ที่เกี่ยวข้อง พร้อมบันทึกรายการที่ไม่ได้ตรวจสอบและเหตุผล
6. ทดสอบพฤติกรรม Formora Application และการรักษาข้อมูลด้วย Independent Reader/Writer เมื่อมีเครื่องมือและได้รับอนุญาต
7. นำเสนอหลักฐานและข้อจำกัดให้ผู้ใช้ Review
8. เปลี่ยนสถานะเมื่อได้รับการตัดสินใจจากผู้ใช้อย่างชัดเจนเท่านั้น พร้อมบันทึก Revision และ Approval Evidence

## 5. Roadmap การทำ Technical Validation

รายการต่อไปนี้คือการตรวจสอบที่ยังค้างจาก Prototype Review ล่าสุด ก่อนดำเนินการให้ตรวจสอบความพร้อมของ Tool/Application อีกครั้ง ห้ามติดตั้ง Package หรือเปลี่ยนแปลง Environment ภายนอกโดยไม่ได้รับอนุญาต

| WP | Static/Content Checks | XSD / Schematron | Formora Application และการตรวจสอบ Preservation แบบอิสระ |
|---|---|---|---|
| WP.13 | Prior checks passed | Prior XSD/Schematron checks passed | Not yet evidenced; open/edit/save/reopen and independent Reader/Writer round-trip remain |
| WP.19 | Content/design review passed with noted usability/anchor observation | Not run in its review | Not run |
| WP.20 | XML/content assertions and `git diff --check` passed | XSD and Schematron passed | Not run |
| WP.21 | XML/content assertions and README guidance passed | Not run during latest revalidation due missing validator runtime/tools | Not run; WP.21 Detailed Design comparison also open |
| WP.22 | XML/content assertions and `git diff --check` passed | Not run due unavailable validation tooling in that execution environment | Not run; WP.22 Detailed Design comparison also open |

การผ่าน Schema Validation ไม่ได้หมายความว่าผ่าน Application Round-trip Test และการ Save/Reopen ผ่านหน้าจอ Application เพียงอย่างเดียวก็ไม่ได้พิสูจน์ว่า XML ถูกเก็บรักษาโดยไม่มีข้อมูลสูญหาย ให้ทดสอบกับสำเนาที่ทิ้งได้เท่านั้น เก็บต้นฉบับไว้และบันทึกหลักฐานที่ทำซ้ำได้ หากไม่มี Tool ที่จำเป็น ให้รายงานเป็น **Not Run/Blocked** ไม่ใช่ Pass

## 6. Roadmap การพัฒนา Framework ให้สมบูรณ์

**สถานะการใช้งานปัจจุบัน: BETA — เปิดให้ทดลองใช้งานแบบมีการควบคุมแล้ว (2026-12-30)** Repository มี Workflow Guide สำหรับ BETA และ Prompt ติดตั้ง/Update ที่กำหนดให้ตรวจสอบก่อนเปลี่ยนแปลง การนำไปใช้ยังเป็นกระบวนการ Snapshot ที่มี AI ช่วยแนะนำ โดยรูปแบบ Manifest และกลไก Installation/Update/Rollback อัตโนมัติยังไม่ได้กำหนดเป็นมาตรฐานหรือพัฒนาเป็น Installer ที่สมบูรณ์ การทดลองใช้งานต้องคำนึงถึงข้อจำกัดและ Approval Gate ใน README และ Workflow Guide

README ของ Repository ระบุว่ายังมีส่วนของ Framework ที่ต้องพัฒนาและตรวจสอบเพิ่มเติมดังต่อไปนี้ ซึ่งเป็นงานคนละส่วนกับ Template Artifact ทั้ง 23 รายการ

| Workstream | ขอบเขต / ผลลัพธ์ที่คาดหวัง | สถานะ |
|---|---|---|
| Foundation and Architecture | ดูแลหลักการ ขอบเขต ความรับผิดชอบของ Component และรูปแบบการนำไปใช้ | มีเอกสาร Foundation แล้ว อยู่ระหว่างตรวจสอบความสอดคล้องต่อเนื่อง |
| Role Catalogue | กำหนด Context, Authority, Responsibilities, Inputs/Outputs, Handoffs และการเรียกใช้ Support Role | รอจัดทำ Specification เพิ่มเติม |
| Task Specifications | กำหนด Task ของแต่ละ Role, Trigger, Preconditions, ขั้นตอน, Outputs และ Completion Criteria | รอจัดทำ Specification เพิ่มเติม |
| Workflow and Lifecycle | กำหนดการจัดการ User Intent, Task Routing, Approval, State Transition, Exception และ Escalation | รอจัดทำ Specification เพิ่มเติม |
| Work Product Definitions and Metadata | จัดทำ WP Contract, Identity, Revision, Status, Traceability และ Evidence Metadata ให้ครบ | อยู่ระหว่างดำเนินการ เชื่อมโยงกับ WP.01–WP.23 |
| Project Adoption and Context | รองรับการสำรวจ Project ใหม่/เดิม การเก็บ Context, Tailoring และขอบเขตความเป็นเจ้าของข้อมูล | มี Architecture แล้ว รอ Operational Validation |
| Installation and Update Mechanics | ติดตั้ง/Update ตามคำสั่งผู้ใช้อย่างปลอดภัย และรักษา Project Config, Context, Work Product, Source และการแก้ไขของมนุษย์ | รอ Implement และ Validation |
| ISO Traceability and Conformity Evidence | เชื่อมโยง Clauses/Annexes ที่เกี่ยวข้องกับ Roles, Tasks, WPs, Tools และ Objective Evidence | ต้องจัดทำ Mapping/Evidence Criteria ให้ครบ ยังไม่มีการกล่าวอ้าง Conformity |
| Integration and Release | รวม Framework Components, Version Manifest, Compatibility Check, Upgrade/Rollback และ Release Evidence | รอดำเนินการ |

## 7. Phase การดำเนินงานที่แนะนำและ Dependencies

### Phase A — ปิดช่องว่างหลักฐานด้าน Design

1. ตรวจสอบ Repository/History และ Approval Record ของ WP.21 Detailed Design หากไม่พบ ให้เสนอขั้นตอนถัดไปที่ควบคุมได้ แทนการกล่าวอ้างว่าได้รับอนุมัติแล้ว
2. จัดทำ WP.22 Detailed Design Proposal โดยอ้างอิง Direction ที่อนุมัติแล้ว ISO และ TDS โดยคง Draft Prototype ปัจจุบันไว้ตามเดิม เว้นแต่จะได้รับคำสั่งแยกต่างหาก
3. จัดทำ WP.23 Detailed Design Proposal โดยอ้างอิง Direction ที่อนุมัติแล้วและ ISO
4. ขอการตัดสินใจจากผู้ใช้แยกสำหรับ Proposal แต่ละรายการ

**Exit Gate:** สถานะ Design และหลักฐานของ WP.21–WP.23 ชัดเจน ไม่มี Artifact ใดถูกถือว่าอนุมัติจากการอนุมาน

### Phase B — จัดทำ WP Prototype ให้ครบชุด

1. ดำเนินการ WP.23 หลังจาก Detailed Design และ Approach ได้รับอนุมัติแล้ว
2. จัดทำ Draft Prototype ที่เหลือของ WP.01–WP.12 และ WP.14–WP.18 ตาม Approach ที่ได้รับอนุมัติแยกเป็นรายรายการ
3. คง Artifact ของ WP.13/WP.19/WP.20/WP.21/WP.22 เป็น Draft จนกว่าผู้ใช้จะอนุมัติการยกระดับสถานะแยกต่างหาก

**Exit Gate:** มี Draft Artifact สำหรับ WP.01–WP.23 ที่เกี่ยวข้อง พร้อมบันทึกหลักฐาน Review และข้อจำกัดที่ทราบแล้ว

### Phase C — Technical Validation และ Preservation

1. แก้ไขข้อจำกัดด้าน Validator Runtime/Tool โดยไม่เปลี่ยนแปลง Environment โดยไม่ได้รับอนุญาต
2. ดำเนินการ XSD, Schematron และ Semantic Validation โดยอ้างอิง Formora Revision ที่กำหนดไว้
3. ทดลองเปิด/แก้ไข/บันทึก/เปิดซ้ำผ่าน Application โดยใช้สำเนาที่สามารถทิ้งได้
4. ทดสอบ Reader/Writer Round-trip และ Preservation แบบอิสระ บันทึกหลักฐานก่อน/หลัง รวมถึงการรักษา Unknown Content, ID และลำดับข้อมูล
5. แก้ไข Defect เฉพาะภายใน Scope ที่อนุมัติ และทดสอบส่วนที่ได้รับผลกระทบซ้ำ

**Exit Gate:** แต่ละ Artifact มี Validation Record ที่อ้างอิงหลักฐาน และระบุรายการ Not Run/Blocked อย่างชัดเจน ผู้ใช้เป็นผู้ตัดสินใจยกระดับสถานะเป็นรายรายการหรือภายใต้ Batch Scope ที่อนุมัติแยกต่างหาก

### Phase D — จัดตั้ง Template Baseline

1. Reconcile WP Artifact ทั้งหมดกับ ISO, Detailed Design ที่อนุมัติแล้ว, TDS และ Formora Baseline
2. ตรวจสอบขอบเขตระหว่าง WP, References, Lifecycle States, Traceability และ Revision Context
3. บันทึก Artifact Inventory, Hash/Revision ที่แน่นอน, Validation Evidence, Exceptions และ Approval Records
4. นำเสนอ Baseline Package เพื่อขออนุมัติจากผู้ใช้

**Exit Gate:** ผู้ใช้ออกการอนุมัติ Baseline Scope ที่กำหนดไว้อย่างชัดเจน การอนุมัติ Baseline ไม่ได้หมายถึงการรับรอง ISO

### Phase E — พัฒนาและตรวจสอบ AISDF Framework ให้สมบูรณ์

1. จัดทำ Role Catalogue และ Task Specification ให้ครบถ้วน
2. จัดทำ Workflow, Authority, Approval และ Exception Contract ให้ครบถ้วน
3. จัดทำ Work Product Metadata และ ISO Traceability/Evidence Mapping ให้ครบถ้วน
4. Implement และทดสอบการติดตั้ง/Update Project ตามคำสั่งผู้ใช้ รวมถึงการปกป้องข้อมูลและ Rollback
5. Integrate Components และทดลอง End-to-end กับทั้ง Project ใหม่และ Project ที่มีอยู่แล้ว
6. จัดทำ Release Notes, Compatibility Constraints และผลประเมินที่อ้างอิงหลักฐาน จากนั้นขอการตัดสินใจ Release จากผู้ใช้

**Exit Gate:** Framework Release Package และหลักฐานการทำงานได้รับการ Review และอนุมัติอย่างชัดเจนจากผู้ใช้

## 8. งานถัดไปที่แนะนำให้ดำเนินการ

ลำดับที่แนะนำ ทั้งนี้ขึ้นอยู่กับการตัดสินใจของผู้ใช้:

1. **WP.21 Detailed Design Evidence Reconciliation** — ตรวจสอบว่าสามารถกู้คืน Design ที่เคยอนุมัติจากหลักฐานที่เชื่อถือได้หรือไม่ หากไม่ได้ให้สอบถามผู้ใช้ก่อนจัดทำ Proposal ใหม่
2. **WP.22 Detailed Design Proposal** — ดำเนินการแยกจาก Approach ที่อนุมัติแล้วและ Draft Prototype ที่ยังคงเดิม
3. **WP.23 Detailed Design Proposal** — จากนั้นดำเนินการผ่าน Approval Gate ของรายการนี้แยกต่างหาก
4. **WP.23 Approach และ Draft Prototype** หลังจาก Design ได้รับอนุมัติแล้ว
5. **Technical Validation Planning** — ตรวจสอบ Tool/Application ที่มีอยู่ และเสนอรูปแบบการทดลองที่ปลอดภัยก่อนเปลี่ยนแปลง Environment

ลำดับดังกล่าวไม่ถือเป็นการอนุญาตล่วงหน้าให้สร้างหรือแก้ไข Artifact ทุกประเภท แต่ละ Detailed Design Proposal, Approach, Prototype และการยกระดับสถานะยังต้องได้รับการตัดสินใจจากผู้ใช้ตามขั้นตอน

## 9. Governance และการดูแลรักษา

- ปรับปรุง Roadmap เมื่อมีการเปลี่ยนแปลงที่สำคัญ เช่น Approval, Artifact, Validation Result, Blocker, Baseline หรือ Release Decision
- บันทึก Commit/Revision ID และตำแหน่งหลักฐานที่แน่นอน หลีกเลี่ยงคำกว้าง ๆ เช่น “latest” เมื่อสามารถระบุ Revision ที่ชัดเจนได้
- เก็บ Execution Plan และ Working Note ส่วนตัวไว้ภายใต้ `.workspace/work/` ห้ามเผยแพร่เป็น Project Work Product
- Commit และ Push การเปลี่ยนแปลง Roadmap/Status ที่เกี่ยวข้องกันเป็นชุด พร้อมตรวจสอบ Remote Ref และ Working Tree ให้สะอาด
- รักษา Authority ของผู้ใช้: AI สามารถเสนอ จัดเตรียม และตรวจสอบภายใน Scope ได้ แต่ไม่สามารถอนุมัติงาน ลงนาม ยอมรับงาน หรืออ้างว่าเป็น Independent Verification ด้วยตนเอง
- คง ISO Work Product และ Process Requirements ที่เกี่ยวข้องทั้งหมด ส่วนที่เพิ่มต้องระบุให้ชัดเจนว่าเป็น AISDF Extension

## 10. ประวัติการเปลี่ยนแปลง (Change Log)

| วันที่ | รายละเอียดการเปลี่ยนแปลง |
|---|---|
| 2026-12-29 | จัดทำ Master Roadmap ฉบับแรก โดยตรวจสอบกับ Repository Baseline `49ecfd4`, Approval Record, Prototype Inventory และหลักฐาน Review ที่มีอยู่ |
| 2026-12-30 | เปิดให้ทดลองใช้ BETA แบบมีการควบคุม เพิ่ม Software Project Workflow Guide ตั้งแต่ต้นจนจบ และปรับ README Install/Update Prompt ให้ตรงกับข้อจำกัดปัจจุบัน |
