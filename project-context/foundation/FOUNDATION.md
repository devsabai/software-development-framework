# Framework Foundation

| Document Information | Value |
|---|---|
| Document ID | FND-001 |
| Framework Name | AI-Assisted Software Development Framework |
| Version | 0.2.0 |
| Status | Draft — Pending Review |

เอกสารฉบับนี้จัดเก็บสาระของร่าง Foundation ที่ใช้ปรึกษาร่วมกัน โดยรักษา ID เดิมและปรับชื่อ Framework เป็นชื่อทางการ ยังไม่ใช่ Approved Baseline

**Confirmed direction addendum — DEC-066:** [Project Context Foundation](PROJECT_CONTEXT_FOUNDATION.md) specifies two future setup modes: Project Context Only, or Framework with mandatory Project Context. Core owns the shared contract; Project owns root project-context/ and its knowledge. Framework uses Context as its primary knowledge entry point, without duplication of canonical sources or Domain dependencies. This addendum records the confirmed direction without changing the historical draft baseline version or claiming implementation.

## 0. Introduction

### 0.1 Background
การพัฒนา Software หลาย Project มีความแตกต่างด้านมาตรฐาน กระบวนการ ข้อมูล บริบท และวิธีทำงานระหว่าง Human และ AI การไม่มี Framework กลางก่อให้เกิดความซ้ำซ้อน ความไม่สม่ำเสมอ และภาระการดูแลรักษา AI ยังมีข้อจำกัดด้านความต่อเนื่องของบริบทและความสม่ำเสมอของผลลัพธ์ จึงต้องมีรากฐานที่ใช้ซ้ำ ปรับแต่ง และปรับปรุงได้อย่างเป็นระบบ

### 0.2 Framework Definition
Framework คือระบบของหลักการ กฎ มาตรฐาน กระบวนการ ขั้นตอน บริบท ความรู้ เครื่องมือ และกลไกการทำงานร่วมกันสำหรับ Software Development Lifecycle มีลักษณะ Reusable, Modular, Independently Versioned, Configurable, Extensible, AI-Managed, Human-Controlled และ Self-Describing โดยมี Lifecycle แยกจาก Software Project ที่นำไปใช้

### 0.3 Document Purpose
กำหนดทิศทาง เป้าหมาย ขอบเขต หลักการ และปรัชญาการออกแบบเพื่อใช้กำกับ Framework Architecture, Management System, Core, Modules, AI Integration และองค์ประกอบอื่น

## 1. Vision

### VIS-001 — Framework Vision
สร้าง Framework สำหรับการพัฒนา Software ที่สามารถนำกลับมาใช้ซ้ำ ปรับแต่ง ขยายความสามารถ และพัฒนาอย่างต่อเนื่องได้ โดยเป็นรากฐานการทำงานร่วมกันระหว่าง Human และ AI เพื่อให้การพัฒนา Software ในทุก Project มีความเป็นระบบ สม่ำเสมอ มีคุณภาพ ปลอดภัย และสามารถตรวจสอบย้อนกลับได้

Framework จะช่วยให้ความรู้ มาตรฐาน กระบวนการ และประสบการณ์จากการพัฒนา Software สามารถนำกลับมาใช้ประโยชน์ร่วมกันได้ โดยไม่จำกัดอยู่กับ Project, Technology Stack, Development Methodology หรือ AI Tool ใดเพียงอย่างเดียว

## 2. Mission

| ID | Mission | Description |
|---|---|---|
| MSN-001 | Standardize Software Development | กำหนดมาตรฐาน กฎ ข้อตกลงและแนวทางการทำงานที่สม่ำเสมอและตรวจสอบได้ |
| MSN-002 | Structure Development Processes | จัดระเบียบขั้นตอน บทบาท ความรับผิดชอบ และผลลัพธ์ตลอด SDLC |
| MSN-003 | Enable Human and AI Collaboration | กำหนดบทบาท ขอบเขต อำนาจตัดสินใจ การสื่อสาร และการตรวจสอบผลลัพธ์ |
| MSN-004 | Promote Reusability | นำมาตรฐาน กระบวนการ ความรู้ เครื่องมือและองค์ประกอบกลับมาใช้ร่วมกัน |
| MSN-005 | Support Project Customization | รองรับความต้องการ ข้อจำกัด และบริบทแต่ละ Project ผ่าน Configuration และ Extension |
| MSN-006 | Manage Framework Lifecycle | ค้นหา ติดตั้ง ตั้งค่า ปรับปรุง ตรวจสอบ ซ่อมแซม ย้อนกลับ และถอนการติดตั้ง |
| MSN-007 | Preserve Knowledge and Context | รักษาความรู้ บริบท ประวัติการทำงานและการตัดสินใจให้ใช้งานต่อได้ |
| MSN-008 | Ensure Quality and Validation | สร้างมาตรฐานและกลไกตรวจสอบคุณภาพ ความปลอดภัย และความสอดคล้อง |
| MSN-009 | Enable Continuous Evolution | ปรับปรุงจากประสบการณ์ ปัญหา Feedback และการเปลี่ยนแปลงของ Technology/AI |
| MSN-010 | Enable Framework Distribution | เผยแพร่ผ่าน Public GitHub Repository ให้ Human และ AI ค้นหาและเลือก Version ได้ |

## 3. Objectives

| ID | Objective | Requirement | Success Criteria |
|---|---|---|---|
| OBJ-001 | Reusability | ใช้ซ้ำหลาย Project | ติดตั้งใน Project ต่าง Technology Stack ได้ |
| OBJ-002 | Modularity | แยก Domain Module ให้เลือกติดตั้งและทำงานได้เอง ไม่มี Dependency ระหว่างกัน (DEC-034) | ติดตั้งและใช้งาน PM, RE หรือ SA แยกกันได้เมื่อ Module พร้อมเผยแพร่และ Core/องค์ประกอบพื้นฐานเข้ากันได้ |
| OBJ-003 | Independent Versioning | Component ที่เผยแพร่แยกได้มี Version และ Lifecycle ของตนเองตั้งแต่ต้น | Update Component โดยไม่เปลี่ยน Version ของ Component ที่ไม่เกี่ยวข้อง |
| OBJ-004 | Installability | รองรับ Project ใหม่และเดิม | ตรวจสอบและติดตั้งโดยไม่ทำลายข้อมูลเดิม |
| OBJ-005 | Upgradability | ปรับปรุง Component โดยไม่ติดตั้งทั้งหมดใหม่ | Update Core, Module, Adapter แยกกันเมื่อเข้ากันได้ |
| OBJ-006 | AI Manageability | AI เรียนรู้และจัดการ Framework จาก Repository | AI ที่มีสิทธิ์และเครื่องมือค้นหา Version เสนอแผน และติดตั้งตามที่อนุมัติได้ |
| OBJ-007 | Human Control | Human ควบคุมการเลือกและการเปลี่ยนแปลงสำคัญ | AI ไม่เกินขอบเขตที่อนุมัติ |
| OBJ-008 | Customizability | ปรับแต่งผ่าน Configuration และ Overrides ที่อนุญาต | รักษาการตั้งค่าและข้อมูลเฉพาะ Project เมื่อ Update |
| OBJ-009 | Technology Independence | ไม่ผูกกับ Stack ใดโดยไม่จำเป็น | Core และ Module ที่เป็นกลางใช้กับหลาย Stack ได้ |
| OBJ-010 | AI Independence | ไม่ผูกกับ Provider, Model หรือ Tool เดียว | รองรับ AI Tool ใหม่โดยไม่ต้องออกแบบ Core ใหม่ทั้งหมด |
| OBJ-011 | Context Continuity | รักษาบริบท ความรู้ สถานะและประวัติ | Session ใหม่อ่านข้อมูลที่จำเป็นและทำงานต่อได้ |
| OBJ-012 | Consistency | ลดความแตกต่างที่ไม่จำเป็น | Project ที่ใช้ Module/Configuration เดียวกันทำตามข้อตกลงสอดคล้องกัน |
| OBJ-013 | Traceability | ตรวจสอบสถานะ ที่มา ประวัติ และการตัดสินใจ | ระบุ Component, Version และการเปลี่ยนแปลงได้ |
| OBJ-014 | Extensibility | เพิ่ม Module, Workflow และ Integration ได้ | เพิ่ม Module โดยไม่เปลี่ยนระบบทั้งหมด |
| OBJ-015 | Data Preservation | รักษา Source Code, Configuration, Knowledge, Artifact | Install/Update/Uninstall ไม่เขียนทับหรือลบข้อมูลโดยไม่อนุมัติ |
| OBJ-016 | Self-Describing | Human/AI เรียนรู้จากตัว Framework เอง | ค้นหา Entry Point, Catalog, Version, Dependency และวิธีจัดการได้ |
| OBJ-017 | Recoverability | รับมือความล้มเหลวในการจัดการ Component | คืนสถานะภายในขอบเขตที่รองรับ หรือแจ้งข้อจำกัดและวิธีกู้คืน |
| OBJ-018 | Interoperability | ใช้มาตรฐาน Reference ร่วมกันโดยไม่สร้าง Dependency ระหว่าง Domain Modules; ตรวจสอบ Contract ขององค์ประกอบพื้นฐาน | Domain Module ใช้งานได้เอง; อ้างอิง ID ข้าม Module ได้โดยไม่บังคับติดตั้ง Module เจ้าของข้อมูล |
| OBJ-019 | Maintainability | ดูแลและปรับปรุงโดยไม่ซับซ้อนเกินจำเป็น | ระบุและจำกัดผลกระทบข้าม Component |
| OBJ-020 | Reproducibility | สร้างสถานะเดิมจากข้อมูลที่บันทึก | ติดตั้ง Version เดิมจาก Manifest/Lock เมื่อ Release ยังเข้าถึงได้ |

## 4. Scope

ขอบเขตระยะยาวไม่ใช่รายการที่ต้อง Implement ทั้งหมดใน MVP และไม่บังคับว่าทุก Domain ต้องเป็น Module แยกกัน

### SCP-001 — Framework Management
Discovery, Project Inspection, Installation, Configuration, Component Selection, Independent Version Management, Dependency/Compatibility Management, Update, Migration, Validation, Status Inspection, Repair, Rollback, Uninstallation, Distribution, Release Management, Extension Management, Framework Testing, Framework Governance.

### SCP-002 — Software Development
Project Management (planning, roadmap, milestone, task, progress); Requirement Engineering (elicitation, analysis, specification, acceptance criteria); Software Architecture (system design, patterns, ADR); UI/UX Design; Development; Quality Assurance; Security; Database Engineering; Integration Engineering; DevOps; Operations; Documentation; Release Management.

### SCP-003 — Human and AI Collaboration
Roles and Responsibilities, AI Instructions, AI Agents, AI Skills, Prompt Management, Context Loading, Task Delegation, Task Execution, Human Approval, Tool Integration, AI Adapters, AI Guardrails, Permission Management, Output Validation, Session Continuity, Multi-Agent Collaboration, Handoff Management, Conflict Resolution.

### SCP-004 — Knowledge and Context Management
Project Context, Business Context, Technical Context, Architecture Knowledge, Knowledge Base, Decision Records, Project State, Work History, Artifact Management, Traceability, Documentation Standards, Context Lifecycle, Context Validation, Knowledge Ownership, Knowledge Access.

## 5. Core Principles

หลักการต่อไปนี้เป็นข้อกำหนดระดับ Foundation ที่เสนอให้ใช้กำกับการออกแบบเมื่อได้รับอนุมัติ

### 5.1 Architecture Principles

| ID | Principle | Rule |
|---|---|---|
| PRN-001 | Reusability First | ไม่ผูกองค์ประกอบกลางเข้ากับรายละเอียดเฉพาะ Project โดยไม่จำเป็น |
| PRN-002 | Modular by Design | แบ่ง Component ตามความรับผิดชอบและเลือกติดตั้งได้ |
| PRN-003 | Independent Versioning | Component ที่เผยแพร่แยกกันได้มี Version/Lifecycle ของตัวเอง; ไม่บังคับเปลี่ยนตัวอื่นหากไม่มีเหตุผลด้าน Dependency หรือ Compatibility |
| PRN-004 | Separation of Concerns | แยกหน้าที่ Component และ Framework Lifecycle ออกจาก Project Lifecycle |
| PRN-005 | Loose Coupling | Domain Modules ต้องทำงานอย่างอิสระและไม่มี Dependency ต่อ Domain Module อื่น; อ้างอิง Artifact ผ่าน ID ได้โดยไม่ผูก Version หรือบังคับให้ปลายทางติดตั้ง (DEC-034) |
| PRN-006 | Explicit Contracts | ระบุ Contract, Dependency ขององค์ประกอบพื้นฐาน, Input/Output และมาตรฐาน ID Reference ที่ตรวจสอบได้; ไม่สร้าง Interface ที่บังคับการทำงานข้าม Domain Module |
| PRN-007 | Minimal Core | Core มีเฉพาะกลไก/กฎร่วมที่จำเป็น; ความสามารถเฉพาะด้านอยู่ใน Module |
| PRN-008 | Extensibility by Design | เพิ่ม Component, Integration และความสามารถโดยไม่เปลี่ยนทั้งหมด |

### 5.2 Human and AI Principles

| ID | Principle | Rule |
|---|---|---|
| PRN-009 | Human Authority | Human ตัดสินใจขั้นสุดท้ายเรื่องเป้าหมาย ขอบเขต นโยบาย และการเปลี่ยนแปลงสำคัญ |
| PRN-010 | AI as Collaborator | AI วิเคราะห์ เสนอ และดำเนินงานภายในขอบเขต ไม่ใช่เจ้าของ Project |
| PRN-011 | Explicit Instructions | คำสั่ง/ข้อจำกัดค้นหาและอ้างอิงได้; มีลำดับความสำคัญและการจัดการ Conflict โดยไม่ข้ามสิทธิ์หรือความปลอดภัย |
| PRN-012 | Context-Aware Execution | โหลดบริบทที่จำเป็นและตรวจสอบความเป็นปัจจุบันก่อนทำงาน |
| PRN-013 | Evidence over Assumption | แยกข้อเท็จจริงจากสมมติฐานและแจ้งความไม่แน่นอนที่สำคัญ |
| PRN-014 | Transparent Execution | สื่อสารแผน ขอบเขต ผลลัพธ์ ข้อจำกัด และปัญหาให้ตรวจสอบได้ |
| PRN-015 | AI Independence | แยกข้อกำหนดกลางออกจากข้อกำหนดเฉพาะ Tool/Provider |
| PRN-016 | Persistent Knowledge | จัดเก็บความรู้สำคัญภายนอก Session; ไม่อาศัย AI Memory เพียงอย่างเดียว |
| PRN-017 | Least Privilege | Human, AI, Automation ใช้สิทธิ์เท่าที่จำเป็นและได้รับอนุมัติ |

### 5.3 Framework Management Principles

| ID | Principle | Rule |
|---|---|---|
| PRN-018 | Non-Destructive by Default | ไม่ทำลายข้อมูลเดิมโดยไม่อนุมัติ; ประเมินความเสี่ยงก่อน |
| PRN-019 | Explicit Ownership | แยก Framework-managed จาก Project-owned files/data |
| PRN-020 | Version Everything | ระบุ Version/Revision และที่มาของ Component, Contract, Schema และข้อกำหนดที่มีผลต่อพฤติกรรม |
| PRN-021 | Compatibility First | ตรวจสอบ Dependency, Compatibility, Configuration และผลกระทบก่อนเปลี่ยนแปลง; แจ้งหากตรวจสอบไม่ได้ |
| PRN-022 | Idempotency | รันซ้ำด้วยเงื่อนไขเดิมไม่เกิดการเปลี่ยนแปลงหรือข้อมูลซ้ำโดยไม่จำเป็น |
| PRN-023 | Reproducibility | สร้างสถานะติดตั้งเดิมได้ภายใต้เงื่อนไขที่รองรับ |
| PRN-024 | Recoverability | ป้องกัน รับมือ และกู้คืนเมื่อเกิดความล้มเหลวตามระดับความเสี่ยง |
| PRN-025 | Explicit Approval | Install, Update, Uninstall, เปลี่ยน Dependency และการเปลี่ยนแปลงสำคัญต้องได้รับอนุมัติตามแผน |
| PRN-026 | Immutable Releases | ไม่แก้เนื้อหา Release ภายใต้ Component ID/Version เดิม; ใช้ Version ใหม่หรือเพิกถอนตามนโยบาย |

**Project-local Management (Owner direction 2026-12-03):** New Framework management resources and temporary files must stay within the authorized Project root. No sibling or shared operational storage. Exact releases may be downloaded anew on demand; preserve original evidence for existing operations. See [Project-local management](../architecture/PROJECT_LOCAL_MANAGEMENT.md). Independent disaster-recovery backups remain Project Owner responsibility.

### 5.4 Knowledge and Quality Principles

| ID | Principle | Rule |
|---|---|---|
| PRN-027 | Single Source of Truth | ข้อมูลแต่ละประเภทมีแหล่งหลัก; สำเนาอ้างอิงกลับได้ |
| PRN-028 | Traceability | ตรวจสอบย้อนกลับการเปลี่ยนแปลง Decision, Requirement, Design, Task และ Artifact |
| PRN-029 | Documentation as Knowledge | จัดการเอกสารเป็นความรู้และปรับเมื่อข้อมูลเปลี่ยน |
| PRN-030 | Validation before Completion | ผ่านเกณฑ์ตรวจสอบก่อนถือว่าเสร็จ; ระบุส่วนที่ยังตรวจไม่ได้ |
| PRN-031 | Continuous Improvement | ปรับปรุงจากประสบการณ์ ปัญหา และ Feedback |
| PRN-032 | Privacy and Security by Design | ไม่ส่ง Source Code, Secrets หรือข้อมูลเฉพาะ Project นอกขอบเขตที่อนุญาต; ตรวจสอบข้อมูลภายนอกก่อนดำเนินการ |
| PRN-033 | Human and Machine Readability | จัดเก็บข้อมูลสำคัญให้ Human อ่านและเครื่องมือตรวจสอบได้ |

## 6. Design Philosophy

แนวทางค่าเริ่มต้นที่ปรับได้เมื่อมีเหตุผลและไม่ขัด Core Principles

| ID | Philosophy | Guidance |
|---|---|---|
| DPH-001 | Simplicity over Complexity | เลือกแนวทางง่ายกว่าเมื่อผลเท่ากัน |
| DPH-002 | Composition over Monolithic Design | ประกอบ Component เฉพาะหน้าที่ |
| DPH-003 | Configuration over Modification | ใช้ Config, Extension, Override ก่อนแก้ต้นฉบับ |
| DPH-004 | Convention with Flexibility | มีค่าเริ่มต้นและปรับได้ภายในขอบเขต |
| DPH-005 | Documentation-Driven Design | กำหนดเป้าหมาย Contract และข้อกำหนดตามความเสี่ยงก่อน Implement |
| DPH-006 | AI-Friendly by Design | ให้ AI ค้นหา เข้าใจ และปฏิบัติตามได้ง่าย ลดความกำกวม |
| DPH-007 | Human-Friendly by Design | Human อ่าน ตรวจสอบ และจัดการได้โดยไม่พึ่ง AI ทุกขั้น |
| DPH-008 | Machine-Readable where Necessary | ข้อมูลที่ต้องประมวลผลแน่นอนใช้โครงสร้าง; คำอธิบายอ่านง่าย |
| DPH-009 | Deterministic over Probabilistic | Version/Dependency Resolution, Integrity, Schema Validation ใช้กลไกตรวจสอบแน่นอน ไม่ให้ AI คาดเดา |
| DPH-010 | Progressive Adoption | เริ่มน้อยแล้วเพิ่มตามความจำเป็น |
| DPH-011 | Evolution over Replacement | Update/Migrate แทนการติดตั้งใหม่ทั้งหมด |
| DPH-012 | Explicit over Implicit | ระบุพฤติกรรม เงื่อนไข Dependency และ Ownership ชัดเจน |
| DPH-013 | Automation with Control | ลดงานซ้ำโดย Human ยังควบคุมและตรวจสอบได้ |
| DPH-014 | Practicality over Perfection | เน้นประโยชน์จริงและการบำรุงรักษา |
| DPH-015 | Open Standards First | เลือกรูปแบบเปิดก่อนผูกกับผู้ให้บริการ |
| DPH-016 | Backward Compatibility where Practical | รักษาความเข้ากันได้เมื่อเหมาะสม; Breaking Change ต้องระบุผลกระทบและ Migration |
| DPH-017 | Local-First Project Knowledge | ข้อมูล Project อยู่ภายใต้การควบคุมของ Project เป็นหลัก |

## 7. Non-Goals

| ID | Non-Goal | Boundary |
|---|---|---|
| NGL-001 | Replace Software Developers | สนับสนุน Developer ไม่ใช่ทดแทน |
| NGL-002 | Uncontrolled Autonomous Development | ไม่ให้ AI ทำงานไร้ขอบเขต สิทธิ์ และการตรวจสอบ |
| NGL-003 | Replace Application Frameworks | ใช้ร่วมกับ React, Spring Boot, .NET ฯลฯ |
| NGL-004 | Replace Project Management Tools | ไม่สร้างระบบทดแทน Jira, Trello โดยตรง |
| NGL-005 | Replace Version Control Systems | ไม่สร้างระบบทดแทน Git |
| NGL-006 | Replace CI/CD Platforms | ไม่ทดแทน GitHub Actions, Jenkins ฯลฯ |
| NGL-007 | Build Proprietary AI Models | ไม่สร้างหรือ Train Model เอง |
| NGL-008 | Enforce a Single Technology Stack | ไม่บังคับ Stack เดียว |
| NGL-009 | Enforce a Single Development Methodology | ไม่บังคับ Scrum, Kanban หรือ Waterfall |
| NGL-010 | Mandatory Full Installation | ไม่บังคับติดตั้งทุก Module |
| NGL-011 | Mandatory Latest Version | ไม่บังคับใช้ Version ล่าสุด |
| NGL-012 | Centralize Private Project Data | ไม่รวมข้อมูลส่วนตัวของ Project ใน Public Repository |
| NGL-013 | Guarantee Error-Free AI | ไม่รับประกัน AI ไร้ข้อผิดพลาด; เน้นตรวจสอบและลดความเสี่ยง |
| NGL-014 | Automatic Application Modification | Install/Update ไม่แก้ Application Source Code อัตโนมัติ; ต้องมอบหมายหรืออนุมัติแยก |
| NGL-015 | Unlimited Backward Compatibility | ไม่รับประกันรองรับ Version เก่าตลอดไป |
| NGL-016 | One-Size-Fits-All Framework | มีรากฐานร่วมแต่ปรับตาม Project |

## 8. Foundation Governance (Proposed)

### 8.1 Authority
Foundation กำกับการออกแบบตัว Framework; ข้อปฏิบัติจริงใน Project อยู่ใน Core และ Module ไม่จำเป็นต้องติดตั้ง Foundation ทั้งหมด

### 8.2 Change Management
บันทึก Foundation Version, Change Description, Rationale, Affected Principles/Objectives, Impact Assessment, Decision Record, Approval Status, History.

### 8.3 Versioning
Foundation มี Document Version แยกจาก Component; เมื่อเปลี่ยนให้ประเมินผลกระทบ ไม่บังคับเปลี่ยนทุก Component.

### 8.4 Traceability
ตัวอย่าง: VIS-001 → MSN-006 → OBJ-003 → SCP-001 → PRN-003 → DPH-002 → Independent Component Architecture → SemVer → Manifest/Lock → Independent Update Test.

### 8.5 Compliance
พิจารณาความสอดคล้องกับ Vision/Mission, Objectives, Scope, Principles, Philosophy, Non-Goals และผลกระทบก่อน Implement; แก้ข้อขัดแย้งก่อนดำเนินการ.

## 9. Document Revision History

| Version | Description | Status |
|---|---|---|
| 0.1.0 | Initial Foundation draft; official name applied; repository transcription with original IDs and condensed descriptions | Draft |
| 0.2.0 | Clarified domain module functional independence and reference-only association (DEC-034) | Draft |

See [Decision Register](../planning/DECISIONS.md) and [Roadmap](../planning/ROADMAP.md).
