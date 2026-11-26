# Framework Development Roadmap

Agreed direction: Think Together, Build Incrementally. ลำดับด้านล่างเป็นแนวทาง ไม่ใช่ Waterfall; สามารถทบทวน Core และ Contract จากผลการทดลองได้

| Phase | Work | Deliverable | Status |
|---|---|---|---|
| 00 | Foundation | Reviewed Foundation Baseline | Draft review |
| 01 | Framework Architecture | Architecture Baseline | Draft review |
| 02 | Module Architecture & Common Standards | Module Contract, information model, ownership, ID, metadata, traceability | In design — 02.1 approved; 02.2 draft review |
| 03 | Minimum Viable Core & Manager | Bootstrap, discovery, install, update, dependency validation, lock, recovery | Planned |
| 04 | Project Management MVP | Charter, objectives, scope, roadmap, milestones, tasks, status | Planned |
| 05 | Requirement Engineering MVP | Elicitation, requirements, acceptance criteria, baseline, traceability | Planned |
| 06 | Software Architecture Foundation | System context/boundary, constraints, drivers, overview, ADR | Planned |
| 07 | Pilot Projects & Dogfooding | ทดลองกับ Framework เอง, Project ใหม่และ Project เดิม | Planned |
| 08 | Improvement & Stable Releases | Feedback, compatibility and update testing | Planned |
| 09 | Full Software Architecture | Detailed component, API, data, integration, deployment design | Future |
| 10 | Expansion | Development, QA, Security, DevOps และ Module อื่น | Future |

## Phase 02 design breakdown (proposed)

| Phase | Deliverable | Status |
|---|---|---|
| 02.1 | [Independent Module Architecture (ARC-002)](../architecture/MODULE_ARCHITECTURE.md) | Approved design baseline 0.1.0 (DEC-035) |
| 02.2 | [Module Contract (ARC-003)](../architecture/MODULE_CONTRACT.md) | Draft 0.1.0 — Pending Review |
| 02.3 | Common Information Model | Planned |
| 02.4 | Common Standards | Planned |
| 02.5 | Cross-Module Reference Standard | Planned |
| 02.6 | Phase Review & Validation | Proposed |

## Priorities

P0: Foundation, Framework Architecture, Module Contract/Common Standards, Core, Manager, AI Integration, Knowledge/Context, PM, RE.
P1: Software Architecture Foundation.
P2: Full Software Architecture.
Future: Domain อื่น ๆ.

PM และ RE ออกแบบและพัฒนาควบคู่กัน; SA contract ถูกพิจารณาตั้งแต่ Phase 02 เพื่อรองรับมาตรฐานอ้างอิงร่วม แต่ทุก Domain Module ทำงานแยกกัน ไม่มี Inter-Module Dependency (DEC-034).

## Proposed MVP acceptance criteria (ยังไม่ทดสอบ)

- [ ] AI ที่มีเครื่องมือและสิทธิ์สามารถอ่าน Public Repository และเข้าใจ Bootstrap
- [ ] User เลือก Component และ Version ได้
- [ ] ติดตั้ง PM อย่างเดียว, RE อย่างเดียว หรือทั้งสองร่วมกันได้
- [ ] สร้าง Project Context และ Artifact ตามมาตรฐานได้
- [ ] อ้างอิง Objective, Requirement และ Task ผ่าน ID โดยไม่สร้างข้อมูลซ้ำหรือบังคับติดตั้ง Module เจ้าของข้อมูล
- [ ] Domain Module ทำงานตามขอบเขตของตนได้แม้ไม่มี Module อื่น หรือ Reference ยังตรวจสอบปลายทางไม่ได้; ไม่เรียกใช้หรือปรับข้อมูล Module อื่นอัตโนมัติ
- [ ] AI Session ใหม่ทำงานต่อจากข้อมูลที่จัดเก็บได้
- [ ] เพิ่ม SA ภายหลังได้
- [ ] Update Module แยก Version และรักษา Project data/local overrides
- [ ] ตรวจจับ incompatible dependencies และกู้คืนเมื่อ Update ล้มเหลวภายในขอบเขตที่รองรับ
- [ ] ติดตั้งใน Project ใหม่และ Project เดิมได้
- [ ] ใช้ Framework บริหารการพัฒนา Framework เองได้

ทุก Component มี Release Lifecycle อิสระ; ยังไม่มี Release จริง และยังไม่ได้กำหนดวันที่ส่งมอบ
