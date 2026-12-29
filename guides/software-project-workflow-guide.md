# คู่มือ Workflow การพัฒนา Software Project ด้วย AISDF (BETA)

> **สถานะ: BETA — เปิดให้ทดลองใช้งาน** คู่มือนี้เป็นจุดเริ่มต้นสำหรับนำ AISDF ไปใช้กับ Project จริง โดยอาจยังมีส่วนที่ไม่สมบูรณ์และต้องปรับปรุงจากการใช้งาน ไม่ใช่การประกาศว่าเป็นไปตาม ISO/IEC 29110 ได้รับการรับรอง หรือพร้อมใช้งานระดับ Production
>
> **มาตรฐานอ้างอิง:** ISO/IEC 29110-5-1-2:2025 โดยเฉพาะ Clause 5 (ภาพรวม Profile), Clause 6 (Project Management), Clause 7 (Software Implementation), Clause 8 (Roles), Clause 9 (Work Products) และ Annexes A–E ซึ่งเป็น Informative ในกรณีที่เลือกนำมาใช้ AISDF เพิ่มมุมมองด้าน Customer Discovery และการทำงานร่วมกันระหว่างมนุษย์กับ AI โดยไม่แทนที่หรือเปลี่ยนหมายเลขกิจกรรมและ Work Product ของ ISO

## 1. วิธีอ่านคู่มือนี้

Workflow นี้เป็นแผนภาพการทำงานตั้งแต่เริ่มพูดคุยกับลูกค้าไปจนถึงการส่งมอบผลิตภัณฑ์ ประกอบด้วย:

- **Customer Discovery / การกำหนดกรอบก่อนเริ่ม Project** — แนวทางของ AISDF เพื่อทำความเข้าใจความต้องการเบื้องต้นและเตรียมข้อมูลสำหรับ Agreement ส่วนนี้ไม่ใช่กิจกรรม ISO Basic Profile ที่มีหมายเลขแยกต่างหาก
- **Project Management (PM)** — ISO PM.01–PM.04 ใช้เริ่มต้น วางแผน และควบคุม Project รวมถึงการอนุมัติจากลูกค้า การจัดการ Change การดูแล Repository และการปิด Project
- **Software Implementation (SI)** — ISO SI.01–SI.06 ครอบคลุมการวิเคราะห์ Requirements, Design, Construction, Integration/Testing และการประกอบ Software Product
- **การควบคุมอย่างต่อเนื่อง** — PM.02/PM.03 รวมถึงกิจกรรม Verification, Validation และ Testing จะเกิดขึ้นต่อเนื่องระหว่างการทำงาน SI โดยไม่จำเป็นต้องดำเนินงานแบบ Waterfall เท่านั้น

ใช้ตารางแต่ละขั้นตอนเป็นแนวทางเตรียมข้อมูลให้ AI ไม่จำเป็นต้องมีคำตอบครบทุกข้อในวันเริ่มต้น หากยังไม่ทราบให้ระบุว่า **Unknown / รอค้นหาข้อมูล** และ AI ต้องไม่แต่งข้อมูลขึ้นมาเอง

### 1.1 ตรวจสอบเงื่อนไขก่อนเริ่มตาม ISO Basic Profile

ก่อนถือว่า Project เริ่มดำเนินงานตาม ISO Basic Profile ให้ตรวจสอบ Entry Conditions ใน Clause 5.2 ดังนี้:

- จัดทำ **Agreement** เป็นเอกสาร ได้รับอนุมัติจาก VSE Management และกำหนด Baseline ก่อนเริ่ม Project
- ดำเนินการ **Project Feasibility Study** ก่อนเริ่ม Project
- แต่งตั้งทีม Project รวมถึง Project Manager และดำเนินการฝึกอบรมตามความจำเป็นแล้ว
- บันทึก Development Cycle ที่เลือกใช้ เช่น Waterfall, Iterative, Incremental, Evolutionary หรือ Agile
- มี Goods, Services และ Infrastructure ที่จำเป็นต่อการเริ่ม Project พร้อมใช้งาน

หากข้อใดยังไม่พร้อม ให้บันทึก Gap, ผู้รับผิดชอบ และแนวทางจัดการ ห้ามยกเว้น Entry Condition โดยไม่ระบุ หรือกล่าวอ้างว่า Project ผ่านเงื่อนไขแล้ว ผู้ใช้/ลูกค้าและ Project Management ที่มีอำนาจเป็นผู้ตัดสินใจว่าจะดำเนินการต่ออย่างไร

## 2. Workflow ตั้งแต่ต้นจนจบ

แผนภาพนี้ใช้แสดงภาพรวมและตำแหน่งของแต่ละขั้นตอน โดยให้ยึด Activity Identifier และชื่อ Work Product ของ ISO ตามที่อธิบายไว้ในรายละเอียดและในมาตรฐานเป็นหลัก

```mermaid
flowchart TB
    C["ความต้องการของลูกค้า / ผู้ใช้"] --> D["0. สำรวจปัญหาและกำหนดกรอบงาน"]
    D --> A["WP.02 Agreement — จัดทำ Draft, Review และอนุมัติ"]
    A --> P["PM.01 การวางแผน Project"]
    P --> P10["WP.10 Project Plan"]
    P --> REPO["WP.11 Project Repository + WP.12 Backup"]
    P10 --> I["SI.01 เริ่มต้น Implementation"]
    I --> R["SI.02 วิเคราะห์ Requirements"]
    R --> WP13["WP.13 Requirements Specification"]
    WP13 --> VREQ["SI.02.05: ลูกค้า Validate Requirements"]
    VREQ --> WP22["WP.22 Validation Record"]
    WP22 --> G1{"Requirements ได้รับอนุมัติและกำหนด Baseline แล้วหรือไม่?"}
    G1 -->|ชี้แจง / เปลี่ยนแปลง| R
    G1 -->|อนุมัติแล้ว| DS["SI.03 Architecture และ Detailed Design"]
    DS --> WP16["WP.16 Software Design"]
    DS --> WP21["WP.21 Traceability Record"]
    WP16 --> G2{"Review / Verify Design"}
    G2 -->|แก้ไขงาน| DS
    G2 -->|พร้อมดำเนินการ| BUILD["SI.04 พัฒนา Software"]
    BUILD --> WP15["WP.15 Software Components"]
    BUILD --> WP14["WP.14 Software"]
    BUILD --> TEST["SI.05 Integration และ Testing"]
    TEST --> WP19["WP.19 Test Cases and Test Procedures"]
    TEST --> WP20["WP.20 Test Report"]
    TEST --> WP23["WP.23 Verification Record"]
    TEST --> G3{"ผ่าน Exit Criteria ของ Verification / Test หรือไม่?"}
    G3 -->|Defect / แก้ไขงาน| BUILD
    G3 -->|พร้อมประกอบผลิตภัณฑ์| ASM["SI.06 ประกอบ Software Product"]
    ASM --> WP17["WP.17 Software Product"]
    ASM --> DOCS["WP.06 / WP.08 / WP.18 ตามความเหมาะสม"]
    WP17 --> HAND["ส่งมอบภายในให้ Project Manager"]
    HAND --> PM04["PM.04 ปิด Project และส่งมอบให้ลูกค้า"]
    PM04 --> WP01["WP.01 Acceptance Record"]
    PM04 --> DONE["ปิด Project"]

    P --> MON["PM.02 ดำเนินงาน + PM.03 ประเมินและควบคุม"]
    MON -. ความคืบหน้า ความเสี่ยง การแก้ไข และการเปลี่ยนแปลง .-> P
    MON -. การเปลี่ยนแปลง Requirement / Plan ที่อนุมัติแล้ว .-> R
    MON -. Review และสถานะ .-> BUILD
    MON -.-> PM04
    A -. กำกับ Scope และการส่งมอบ .-> PM04
    REPO -. จัดเก็บและควบคุม Version .-> WP13
    REPO -.-> WP17
```

### 2.1 วงจรการบริหารและ Feedback อย่างต่อเนื่อง

```mermaid
flowchart LR
    PLAN["Project Plan ที่อนุมัติแล้ว"] --> EXEC["ดำเนินงาน PM / SI ตามแผน"]
    EXEC --> STATUS["PM.02: บันทึกความคืบหน้า"]
    STATUS --> ASSESS["PM.03: เปรียบเทียบผลจริงกับแผน ความเสี่ยง และความเบี่ยงเบน"]
    ASSESS --> DECIDE{"ต้องดำเนินการหรือไม่?"}
    DECIDE -->|ไม่| EXEC
    DECIDE -->|การแก้ไข| CORR["WP.04 Correction Register"]
    DECIDE -->|เปลี่ยน Scope / Requirement / Plan| CR["WP.03 Change Request"]
    CR --> CUSTOMER{"ต้องได้รับอนุมัติจากลูกค้าหรือไม่?"}
    CUSTOMER -->|อนุมัติแล้ว| UPDATE["ปรับปรุง Baseline และ Plan ที่ได้รับผลกระทบ"]
    CUSTOMER -->|ไม่อนุมัติ| CLOSE["บันทึกการไม่อนุมัติ / คง Baseline เดิม"]
    CORR --> EXEC
    UPDATE --> EXEC
    CLOSE --> EXEC
```

PM.03 ไม่ได้ใช้แทนการบันทึก Defect ใน Work Product ด้าน Test/Verification โดย **WP.03 Change Request** ใช้ควบคุมคำขอเปลี่ยนแปลง ส่วน **WP.04 Correction Register** ใช้ติดตามการแก้ไขปัญหาหรือความเบี่ยงเบนของ Project สำหรับ Software Defect ให้บันทึกไว้ในหลักฐาน Test/Verification ที่เกี่ยวข้อง และแก้ไขผ่านงาน SI ที่เหมาะสม

## 3. รายละเอียดแต่ละขั้นตอน: ต้องเตรียมอะไรและจะได้รับอะไร

รายการ Input ด้านล่างเป็นแนวคำถามเพื่อช่วยให้ผู้ใช้/ลูกค้าเตรียมข้อมูล ไม่ได้หมายความว่าทุกรายการเป็น ISO Input ที่บังคับสำหรับทุก Task โดย ISO Process/Task Tables เป็นตัวกำหนด Input/Output อย่างเป็นทางการ ส่วน Project Plan และ Agreement ใช้ Tailor งานให้เหมาะกับ Scope จริง

| ขั้นตอน / ตำแหน่งใน Process | ข้อมูลที่ผู้ใช้ควรเตรียม (Inputs) | งานที่ AI ดำเนินการ / Roles | Work Product หลักและการส่งต่องาน |
|---|---|---|---|
| **0. พูดคุยกับลูกค้าและสำรวจความต้องการ** (AISDF Pre-project Framing) | ปัญหาหรือโอกาสทางธุรกิจ; ผู้ได้รับผลกระทบ; ผลลัพธ์ที่ต้องการ; กลุ่มผู้ใช้; กระบวนการ/ระบบปัจจุบัน; Pain Point; ระยะเวลา; งบประมาณ (ถ้าทราบ); ข้อจำกัด; ผู้ตัดสินใจ; เอกสาร/ตัวอย่างที่มี | `@PM` นำการสำรวจ; `@BA` ตั้งคำถาม แยกข้อเท็จจริง/สมมติฐาน/ข้อมูลที่ยังไม่ทราบ และจัดทำ Problem Framing; `@UX`/`@UI` สนับสนุน User Journey เมื่อจำเป็น | Discovery Notes / Project Brief; Scope และ Feasibility Questions เบื้องต้น; ข้อมูลตั้งต้นสำหรับ WP.02 Agreement โดยยังไม่ถือเป็น Baseline |
| **1. Agreement และการเริ่ม Project** (PM Entry / PM.01) | ข้อมูลระบุตัวตนลูกค้าและผู้ให้บริการ; รายละเอียดผลิตภัณฑ์/บริการ; Scope และ Objectives; Requirements เบื้องต้น; Deliverables; เกณฑ์การยอมรับ; ข้อจำกัด สมมติฐาน และสิ่งที่ไม่รวมใน Scope; ความรับผิดชอบ; เงื่อนไขทางธุรกิจ/กฎหมายจากผู้มีอำนาจ | `@PM` จัดโครงสร้าง Agreement และตรวจสอบ Entry Conditions; `@BA` ช่วยชี้แจงความต้องการ; `@SA` ระบุประเด็น Feasibility/Technical ที่ยังไม่ชัดเจน AI ชี้จุดที่ขาด แต่ผู้มีอำนาจเป็นผู้เจรจา อนุมัติ และกำหนด Baseline | **WP.02 Agreement**; ผลการประเมิน Feasibility ตาม Entry Conditions; การตัดสินใจเริ่มหรือเลื่อน Project จากนั้นส่งต่องานไป PM.01 |
| **2. วางแผนและควบคุม Project** (PM.01) | Scope ที่ตกลงแล้ว; วันที่เป้าหมาย; งบประมาณ/ทรัพยากร; ทีมและผู้ตัดสินใจ; Life Cycle ที่ต้องการ (Agile/Iterative/Incremental/Waterfall/Hybrid); Environment/Tools; ความเสี่ยง; เป้าหมายคุณภาพ; Repository/Access/Backup; Delivery Instructions; ความจำเป็นของ WP.08/WP.18 | `@PM` จัดทำแผน ประมาณการ Task ทรัพยากร Schedule ความเสี่ยง กลยุทธ์ Quality/Configuration และ Delivery Instructions; Specialist ให้ข้อมูลประมาณการและข้อจำกัด ผู้ใช้/ลูกค้า Review และยอมรับ Project Plan ตามที่กำหนด | **WP.10 Project Plan**; **WP.11 Project Repository**; **WP.12 Project Repository Backup**; จัดเตรียม **WP.05 Implementation Environment** ในช่วง SI Setup จากนั้นเข้าสู่ SI.01 |
| **3. เริ่มต้น Implementation** (SI.01) | Project Plan ที่อนุมัติแล้ว; ทีมและ Role ที่ได้รับมอบหมาย; Access และ Infrastructure; Development/Test Environment; Tools และข้อจำกัด | `@PM`/`@TL` ประสานงาน; `@DEV` และ `@QA` ตรวจสอบความพร้อม Access, Tools และความต้องการ Environment | Project Plan Revision/Commitment; **WP.05 Implementation Environment [established]** จากนั้นส่งต่องานไป Requirements Analysis |
| **4. วิเคราะห์ Requirements** (SI.02) | Stakeholders และกลุ่มผู้ใช้; Business Rules; User Stories/Use Cases; Functional Needs; ข้อมูลและรายงาน; Interfaces/Integrations; Quality Attributes เช่น Performance, Security, Privacy, Availability, Accessibility และ Usability; ข้อกำหนดกฎหมาย/สัญญา; Acceptance Criteria; ตัวอย่างและ Edge Cases; Priority; สิ่งที่อยู่นอก Scope | `@BA` เก็บ วิเคราะห์ แยกย่อย กำหนดรหัสเฉพาะ และทำ Traceability; `@SA` ตรวจสอบ Feasibility/Constraints; `@UX`/`@UI` สนับสนุน User Needs; `@QA` ตรวจสอบ Testability และ Acceptance Criteria ลูกค้าเป็นผู้ Validate/Approve Requirements Specification ส่วน AI บันทึกหลักฐานได้แต่อนุมัติแทนลูกค้าไม่ได้ | **WP.13 Requirements Specification [verified, validated, baselined]**; **WP.21 Traceability Record [updated]**; **WP.22 Validation Record [initiated, approved]** สำหรับ SI.02.05 Requirements Validation; **WP.23 Verification Record** สำหรับหลักฐาน Verification Requirements ที่อนุมัติแล้วส่งต่อไป Design และ Test Design |
| **5. Architecture และ Detailed Design** (SI.03) | Requirements ที่เป็น Baseline; Platform/Runtime เป้าหมาย; Integration/Interface Contract; Data Model และความต้องการ Migration; Security/Privacy Constraints; Scalability/Performance; Availability/Recovery; ข้อจำกัด Deployment/Operation; Technology Standards; Architecture และ Dependencies ที่มีอยู่ | `@SA` ออกแบบ Architecture, Components, Interfaces และ Detailed Design; `@DEV` ประเมินความเป็นไปได้ในการพัฒนา; `@QA` วิเคราะห์ผลต่อการทดสอบ; `@UX`/`@UI` ออกแบบ Interaction ตามความเหมาะสม ผู้ใช้หรือผู้มีอำนาจด้าน Design ตัดสินใจในประเด็น Architecture สำคัญ | **WP.16 Software Design [verified, approved]**; **WP.21 Traceability Record [updated]**; **WP.19 Test Cases and Test Procedures [initiated/updated]** เมื่อ Design Baseline พร้อมจึงเข้าสู่ Construction |
| **6. พัฒนา Software (Construction)** (SI.04) | Design ที่อนุมัติแล้ว; Implementation Environment; Coding Standards; Repository/Branch Strategy; Dependency และ License Constraints; Test Strategy; กฎ Sample/Test Data; Security Requirements; ข้อจำกัด Deployment Target | `@DEV`/`@PR` พัฒนา Components และ Unit Tests; `@SA` สนับสนุนการตัดสินใจ Design; `@QA` Review Testability และหลักฐาน AI รายงานไฟล์ที่เปลี่ยน Tests ที่รัน ผลที่ล้มเหลว และ Gap ที่พบ | **WP.15 Software Components [unit tested/corrected/baselined as applicable]**; **WP.14 Software [tested/corrected/baselined as applicable]**; **WP.21 Traceability Record [updated]** จากนั้นส่งต่องานไป Integration และ Testing |
| **7. Integration, Testing และ Verification** (SI.05) | Integrated Build; Design ที่ผ่าน Verification; Test Cases/Procedures และ Expected Results; Test Environment/Data; Integration Dependencies; Test Scope และ Exit Criteria; Browser/Device/Platform ที่รองรับ; ความต้องการทดสอบ Security/Accessibility/Performance; ข้อจำกัดที่ทราบ | `@QA` วางแผน ประสานงาน และดำเนินการทดสอบที่ได้รับมอบหมาย; `@DEV` ทำ Integration และแก้ Defect; `@REVIEWER`/Independent Verifier Review เมื่อจำเป็น; `@BA` สนับสนุน Requirement Coverage การมีส่วนร่วมของลูกค้า/ผู้ใช้ให้เป็นไปตาม Test/Validation Scope ที่อนุมัติ | **WP.19 Test Cases and Test Procedures [verified, baselined]**; **WP.20 Test Report [initiated, defects corrected, baselined]**; **WP.23 Verification Record [initiated, approved]**; **WP.21 Traceability Record [updated/verified]** Defect จะย้อนกลับไป Construction หากเลือก Annex B ให้ใช้ Acceptance-validation Task และ WP.T01–WP.T07 ตามการ Tailor โดยไม่เรียกส่วนขยายนี้ว่า Basic WP.22 |
| **8. ประกอบ Software Product** (SI.06) | Delivery Instructions ที่อนุมัติแล้ว; Release/Version Identifier; Final Build/Artifacts; เอกสารที่ต้องส่งมอบ; Environment/Configuration; Known Issues และ Deviation ที่ยอมรับแล้ว; ข้อจำกัด Packaging/Handover | `@DEV` ประกอบ Release Artifacts; `@QA` ตรวจสอบหลักฐาน; `@SA`/`@OPS` สนับสนุนข้อมูล Operation/Deployment; `@PM` รับมอบงานภายใน | **WP.17 Software Product [delivered/accepted as applicable]**; **WP.06 Maintenance Documentation [validated, baselined]**; **WP.08 Product Operation Guideline [verified, baselined]** และ **WP.18 Software User Documentation [verified, baselined]** เมื่อจำเป็น SI.06 ส่งมอบผลิตภัณฑ์ให้ PM ภายใน Project |
| **9. ส่งมอบให้ลูกค้าและปิด Project** (PM.04) | Deliverables ฉบับสุดท้าย; Delivery Instructions ที่ตกลงกัน; Acceptance Criteria; ผู้รับมอบ/ช่องทางส่งมอบ; ประเด็นค้างและแนวทางที่ตกลงกัน; ผลการตัดสินใจของลูกค้าและผู้มีอำนาจลงนาม | `@PM` ประสานงานการส่งมอบและการยอมรับอย่างเป็นทางการ AI เตรียมหลักฐานและบันทึกข้อมูลได้ แต่ไม่สามารถยอมรับหรือลงนามแทนลูกค้าหรือ PM ลูกค้าหรือผู้แทนที่มีอำนาจเป็นผู้ตัดสินใจยอมรับ | **WP.01 Acceptance Record [initiated, signed]**; ปรับปรุง Repository และบันทึกหลักฐานการปิด Project รวมถึงภาระผูกพันที่ยังเหลือ การส่งมอบ/ยอมรับอย่างเป็นทางการเป็นหน้าที่ของ PM.04 ไม่ใช่ SI.06 |

### 3.1 ความแตกต่างระหว่าง Requirements Validation, Product Testing และ Customer Acceptance

กิจกรรมเหล่านี้เกี่ยวข้องกัน แต่ไม่สามารถใช้แทนกันได้:

- **Requirements Validation (Basic SI.02.05):** ลูกค้าตรวจสอบและอนุมัติ Software Requirements Specification โดยบันทึกผลการดำเนินงานไว้ใน **WP.22 Validation Record** กิจกรรมนี้เกิดขึ้นในช่วง Requirements Analysis ก่อนนำ Requirements ที่ได้รับอนุมัติไปใช้เป็น Baseline สำหรับ Design และ Build
- **Verification และ Integration/System Testing (SI.03/SI.05):** ตรวจสอบ Work Product และ Software เทียบกับ Requirements/Design ตามเกณฑ์ที่กำหนด หลักฐานประกอบด้วย **WP.23 Verification Record**, **WP.19 Test Cases and Test Procedures** และ **WP.20 Test Report** การ Verification ต้องมีความเป็นกลางเพียงพอ AI ที่ Review งานของตนเองไม่สามารถอ้างว่าเป็น Independent Verification ได้
- **Product Acceptance Testing (Informative Annex B เมื่อเลือกใช้):** Annex B เพิ่ม Task และ Work Product ด้าน Testing รวมถึง Acceptance-validation Task ภายใต้ SI.06.05.TT1 ซึ่งเป็นส่วนขยายที่เลือกใช้ได้ ไม่ใช่เหตุผลในการย้าย Basic WP.22 ไปไว้ท้ายกระบวนการ Testing
- **Formal Customer Acceptance ของ Work Product ที่ส่งมอบ (PM.04):** ลูกค้าเป็นผู้ตัดสินใจยอมรับการส่งมอบ และบันทึกผลไว้ใน **WP.01 Acceptance Record** ตาม Agreement และ Delivery Instructions

### 3.2 งานที่ดำเนินควบคู่ตลอด Project

| กิจกรรมต่อเนื่อง | ข้อมูลที่ผู้ใช้/ทีมต้องจัดเตรียม | Work Product / หลักฐาน |
|---|---|---|
| ติดตาม Progress, Schedule, Cost, Resources และ Risk (PM.02 / PM.03) | สถานะปัจจุบัน; Task ที่เสร็จ/ติด Block; Effort/Cost จริง; ความเสี่ยงใหม่; การตัดสินใจและ Forecast | **WP.09 Progress Status Record [published]**; ปรับปรุง **WP.10 Project Plan**; **WP.04 Correction Register** สำหรับ Corrective Action; **WP.03 Change Request** สำหรับคำขอเปลี่ยนแปลง; **WP.07 Meeting Record** สำหรับข้อตกลงจากการ Review |
| Configuration, Repository และ Backup (PM) | ตำแหน่ง/สิทธิ์เข้าถึง Repository; Branch/Release Policy; ข้อมูลที่ต้องปกป้อง; ความคาดหวังด้าน Backup/Recovery | **WP.11 Project Repository**; **WP.12 Project Repository Backup**; Revision/Baseline ที่อยู่ภายใต้การควบคุม |
| Verification / Validation / Quality Assurance | เกณฑ์ Review; หลักฐาน; ผู้ Review ที่มีอำนาจ; ความพร้อมของลูกค้า/ผู้ใช้; Acceptance Criteria | **WP.23 Verification Record**, **WP.22 Validation Record** และ Review/Test Record ที่เกี่ยวข้อง โดยส่งประเด็นไปยังกระบวนการ Correction หรือ Change Control |

## 4. Checklist ข้อมูลที่ผู้ใช้ควรเตรียมเมื่อเริ่ม Project

สามารถคัดลอก Checklist นี้ไปใช้ในการสนทนาครั้งแรกได้ กรอกเฉพาะข้อมูลที่ทราบ ส่วนข้อที่ยังไม่มีข้อมูลให้เว้นว่างหรือระบุว่า “ยังไม่ได้ตัดสินใจ”

- **ชื่อ Project / ชื่อชั่วคราว:**
- **เราต้องการแก้ปัญหาอะไร?**
- **ลูกค้า Stakeholder และกลุ่มผู้ใช้เป้าหมายคือใคร?**
- **ผลลัพธ์แบบใดจึงถือว่า Project ประสบความสำเร็จ?**
- **คาดว่าจะได้ผลิตภัณฑ์ประเภทใด (Web, Mobile, API, Desktop, Data Platform ฯลฯ)?**
- **ความสามารถหรือ Requirements เบื้องต้นที่ทราบแล้วมีอะไรบ้าง?**
- **มีเรื่องใดที่ระบุชัดเจนว่าอยู่นอก Scope (ถ้าทราบ)?**
- **ระบบ Repository เอกสาร Mockup หรือตัวอย่างที่มีอยู่:**
- **ข้อจำกัดด้าน Technology, Platform หรือ Integration ที่ทราบ:**
- **ประเด็นด้าน Security, Privacy, Accessibility, Performance หรือข้อกำหนดกำกับดูแล:**
- **กำหนดเวลา งบประมาณ หรือข้อจำกัดด้านทรัพยากร (ถ้าทราบ):**
- **ใครเป็นผู้ให้ข้อมูล Requirements และใครมีอำนาจอนุมัติ Scope/Requirements/Acceptance?**
- **แนวทางพัฒนาที่ต้องการ (หรือให้ AISDF ช่วยเสนอแนวทาง):**
- **ประเด็นที่ยังไม่แน่ใจ มีความเสี่ยง หรือเป็นเรื่องสำคัญที่ห้ามสมมติขึ้นเอง:**

ตัวอย่างข้อความสำหรับเริ่มต้นสนทนา:

> ผมต้องการเริ่ม Software Project ใหม่โดยใช้ AISDF Beta ให้คุณทำหน้าที่ `@PM` และพาผมสำรวจความต้องการทีละคำถาม อย่าสมมติข้อมูลที่ยังไม่มี ช่วยระบุลูกค้า/Stakeholder ปัญหา ผลลัพธ์ที่ต้องการ Scope ข้อจำกัด และประเด็นที่ยังไม่ทราบ แนะนำว่าควรเรียก `@BA`, `@SA`, `@UX`, `@UI`, `@DEV` และ `@QA` เข้ามาช่วยเมื่อใด จัดทำ Draft Work Product เฉพาะเมื่อเหมาะสม แสดงข้อมูลและการตัดสินใจที่ต้องการจากผม และรอการอนุมัติใน Governance Gate ทุกครั้ง

## 5. Roles และขอบเขตการตัดสินใจ

- **User / ลูกค้าที่มีอำนาจ:** กำหนดทิศทาง ให้ข้อมูล Context ที่ขาด ตัดสินใจเลือกทางเลือก และอนุมัติ/ยอมรับงานภายใน Authority ของตน
- **`@PM`:** Role ประสานงานหลักเมื่อถูกเลือก ทำหน้าที่ดูแลแผน ความคืบหน้า ความเสี่ยง การเปลี่ยนแปลง การประชุม Repository และการส่งมอบ ห้ามสมมติว่า PM ทำงานอยู่หากผู้ใช้ไม่ได้เลือกหรือ Entry Prompt ของ Project ไม่ได้กำหนดไว้
- **`@BA`:** สำรวจและวิเคราะห์ Requirements ตรวจสอบคุณภาพ กำหนด Acceptance Criteria และทำ Traceability
- **`@SA`:** ดูแล Architecture, Technical Constraints, Interfaces และ Detailed Design
- **`@DEV`:** พัฒนา Software สนับสนุน Integration แก้ Defect และจัดเตรียมหลักฐานจาก Code
- **`@QA`:** ดูแล Verification, Test Design/Execution สนับสนุน Validation ตรวจสอบ Coverage และหลักฐาน Defect
- **Supporting Roles:** เรียกใช้ `@UX`, `@UI`, `@AN`, `@DES`, `@PR`, `@TL`, `@TESTER`, `@SEC`, `@A11Y`, `@OPS` และ `@REVIEWER` เมื่อเหมาะสมกับ Task และ Context ของ Project

ชื่อ Role เหล่านี้เป็น Label สำหรับการทำงานร่วมกันของ AISDF ต้องคงการกำหนด Role ตาม ISO Task (เช่น CUS, AN, DES, PR, PJM, TL, WT) และ Authority ที่สงวนไว้สำหรับมนุษย์ การที่ AI ตัวเดียวสลับ Role ไปมาไม่ถือเป็น Independent Verification

## 6. แนวทางทำงานแบบ Iterative

1. เริ่มจากผลลัพธ์ที่มีประโยชน์และมีขนาดเล็กที่สุด ไม่จำเป็นต้องจัดทำ Requirements หรือ Work Product ทุกอย่างให้ละเอียดครบถ้วนก่อนส่งมอบ Increment แรก
2. ควบคุมการเปลี่ยนแปลง Agreement, Project Plan และ Requirements/Design Baseline ที่ได้รับอนุมัติแล้ว
3. ในแต่ละ Increment ให้ระบุ Requirements ที่เลือกใช้ การตัดสินใจด้าน Design ขอบเขต Implementation การทดสอบ หลักฐาน และการส่งต่องานที่คาดหวัง
4. ปรับปรุง Progress และ Risk ส่ง Corrective Action ไปที่ WP.04 และส่งคำขอเปลี่ยน Scope/Requirement/Plan ไปที่ WP.03
5. เมื่อมี Change ที่อนุมัติแล้ว ให้ทบทวน Requirements, Design, Code, Tests และ Traceability ที่ได้รับผลกระทบ
6. แสดงชุด ISO Work Product และสถานะให้ตรวจสอบได้ แม้จะจัดเก็บรายการที่เกี่ยวข้องหลายรายการไว้ในไฟล์หรือ Tool เดียวกัน
7. ห้ามเปลี่ยนสถานะ Artifact เป็น Approved, Baselined, Verified, Validated, Delivered หรือ Accepted หากไม่มีหลักฐานและการตัดสินใจจากผู้มีอำนาจตามที่กำหนด

## 7. ส่วนขยายเพิ่มเติมและแนวทางเลือกใช้

Annexes A–E ของมาตรฐานเป็น Informative Guidance สามารถเลือกนำมาใช้ได้ และต้องไม่สับสนกับรายการ WP.01–WP.23 ของ Basic Profile ซึ่งเป็นชุด Work Product หลัก

- **Annex A — Support Process:** พิจารณาใช้เมื่อผู้ให้บริการมีหน้าที่ Support ผลิตภัณฑ์หรือบริการอย่างต่อเนื่อง เช่น Incident, Production Change และ Service Level
- **Annex B — Additional Testing:** พิจารณาใช้เมื่อต้องการรายละเอียดเพิ่มเติมด้าน Test Planning, Test Status, Test Cases/Procedures, Execution Records, Test Incidents หรือ Test Environment
- **Annex C — Accessibility:** พิจารณาใช้เมื่อมีข้อกำหนดด้าน Accessibility กลุ่มผู้ใช้เฉพาะ Assistive Technology หรือข้อผูกพันที่เกี่ยวข้อง
- **Annex D — Security:** พิจารณาใช้เมื่อต้องจัดการ Security Risk, Control, Assurance หรือข้อกำหนดทางกฎหมาย/สัญญาที่ต้องมี Task และ Work Product เพิ่มเติม
- **Annex E — Deployment Packages:** ใช้เป็นแนวทางเมื่อต้องจัดชุดแนวปฏิบัติที่เลือกใช้สำหรับ VSE

AISDF สามารถเพิ่ม Control เฉพาะ Project ได้ โดยต้องบันทึกที่มา Applicability เหตุผล และความสัมพันธ์กับ ISO Base ห้ามตัดองค์ประกอบ ISO ออกโดยไม่ระบุ

## 8. ข้อจำกัดและการใช้งาน BETA อย่างปลอดภัย

- AISDF อยู่ในสถานะ **BETA** โดย Role/Task Specification, Workflow Contract, Work Product Definition, Metadata, กลไก Installation/Update และ Release Evidence ยังอยู่ระหว่างพัฒนา
- Repository มี Work Product Prototype ที่เป็น Draft การมีไฟล์อยู่ไม่ได้หมายความว่าเป็น Production Template ที่ได้รับอนุมัติแล้ว ให้ตรวจสอบ [Master Roadmap](../roadmap.md) และ Prototype Review Record ก่อนใช้งาน
- นำ Formora Core/Document/Spreadsheet Specification มาใช้เป็น Working Contract ที่ยังเป็น Draft ให้ Validate เฉพาะความสามารถที่รองรับจริง เปิดเผยรายการตรวจสอบที่ยังไม่ได้ดำเนินการ และรักษา Unknown Content ไว้
- การติดตั้ง AISDF การสร้างเอกสาร หรือการผ่าน Schema Check ไม่ใช่หลักฐานยืนยันการสอดคล้องหรือการรับรอง ISO
- การติดตั้ง/Update ต้องเริ่มจากผู้ใช้ ให้ตรวจสอบ วางแผน ปกป้องข้อมูลของ Project เปรียบเทียบ Revision ทำ Validation และรายงานผล ห้ามเขียนทับ Project Configuration, Context, Work Product, Source Code หรือการแก้ไขของมนุษย์โดยไม่ตรวจสอบ
- AI ไม่สามารถจำลองการอนุมัติจากมนุษย์ การยอมรับงานของลูกค้า การลงนาม การตัดสินใจ Baseline หรือ Independent Verification ได้

## 9. เอกสารอ้างอิงที่เกี่ยวข้อง

- [จุดเริ่มต้นการใช้งาน AISDF](../AISDF.md)
- [README และ Prompt สำหรับติดตั้ง/Update](../README.md)
- [Master Roadmap](../roadmap.md)
- [ISO Base และ Traceability](../architecture/iso-base-and-traceability.md)
- [Role Model และ Collaboration Workflow](../architecture/role-model-and-collaboration-workflow.md)
- [Software Lifecycle และ Delivery Architecture](../architecture/software-lifecycle-and-delivery.md)
- [Work Product Catalogue และ ISO Mapping](../architecture/work-product-catalogue-and-iso-mapping.md)
- [แนวทางนำ Project ไปใช้และโครงสร้าง Workspace](../architecture/project-adoption-and-structure.md)
