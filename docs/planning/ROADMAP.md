# Framework Development Roadmap

Agreed direction: Think Together, Build Incrementally. ลำดับด้านล่างเป็นแนวทาง ไม่ใช่ Waterfall; สามารถทบทวน Core และ Contract จากผลการทดลองได้

| Phase | Work | Deliverable | Status |
|---|---|---|---|
| 00 | Foundation | Reviewed Foundation Baseline | Draft review |
| 01 | Framework Architecture | Architecture Baseline | Draft review |
| 02 | Module Architecture & Common Standards | Module Contract, information model, ownership, ID, metadata, traceability | Pilot design baseline ready (delegated) |
| 03 | Minimum Viable Core & Manager | Bootstrap, Core/Manager local candidates, install/direct update/status | Local pilot slice implemented; synthetic tests passed; broader features deferred |
| 04 | Project Management MVP | [PM Foundation](../modules/project-management/FOUNDATION.md), [Process Specification](../modules/project-management/PROCESS_SPECIFICATION.md), artifacts and workflow | Foundation/process drafts; artifact design approved (DEC-044) |
| 05 | Requirement Engineering MVP | [RE Foundation](../modules/requirement-engineering/FOUNDATION.md), [Process Specification](../modules/requirement-engineering/PROCESS_SPECIFICATION.md), artifacts and workflow | Foundation/process drafts; artifact design approved (DEC-044) |
| 07 | PM/RE Pilot Projects & Dogfooding | ทดลอง PM/RE กับ Framework เองและ Project จริงหลัง Module พร้อม | Planned — before SA |
| 08 | Improvement & Stable Releases | Feedback, compatibility, release gates and update testing | Planned — iterate after early pilot |
| 06 | Software Architecture Foundation | System context/boundary, constraints, drivers, overview, ADR | Deferred until PM/RE real-use feedback |
| 09 | Full Software Architecture | Detailed component, API, data, integration, deployment design | Future |
| 10 | Expansion | Development, QA, Security, DevOps และ Module อื่น | Future |

Phase numbers are retained as stable roadmap IDs; actual execution order now puts the PM/RE pilot and feedback before SA (DEC-036). See [Pilot Readiness](PILOT_READINESS.md) and [Phase 02/03 Review](PHASE_02_03_REVIEW.md). Public release is a separate gate, not required for domain design.

## Phase 02 design breakdown

| Phase | Deliverable | Status |
|---|---|---|
| 02.1 | [Independent Module Architecture (ARC-002)](../architecture/MODULE_ARCHITECTURE.md) | Approved design baseline 0.1.0 (DEC-035) |
| 02.2 | [Module Contract (ARC-003)](../architecture/MODULE_CONTRACT.md) | Accepted pilot baseline (delegated) |
| 02.3 | [Common Information Model](../architecture/INFORMATION_MODEL.md) | Pilot baseline |
| 02.4 | [Common Standards](../standards/README.md) | Pilot baseline |
| 02.5 | [Cross-Module Reference Standard](../architecture/MODULE_REFERENCES.md) | Pilot baseline |
| 02.6 | [Phase Review & Validation](PHASE_02_03_REVIEW.md) | Design review done; runtime tests separate |

## Phase 04/05 — domain design and publishing

- Confirmed Owner inputs: DEC-040–043 (Hybrid ISO-informed, solo/team, methodology independent, Markdown/Mermaid, derived HTML/XLSX/DOCX, project-defined delegation and templates).
- [ISO reference mapping](../modules/ISO_MAPPING.md), PM and RE Foundation and Process Specification drafts available for review. Each process specification has nine Framework process groups, roles, proposed lifecycle/approval defaults and ten unexecuted pilot scenarios. Approved artifact design baselines [PM-ART-001](../modules/project-management/ARTIFACT_SPECIFICATION.md), [RE-ART-001](../modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) and [ARC-007 Template Contract](../architecture/TEMPLATE_CONTRACT.md) now available with synthetic Markdown records and style/composition JSON examples. [Document Publishing MVP](../../publishing/README.md) v0.2.0 implements draft-only source validation, five recipes, style, rich narrative and basic local Mermaid PNG with read-back HTML/XLSX/DOCX, per-root batch/status. Next: PM/RE AI entry points and installable payloads for draft pilot; complete needed domain validators, visual QA and approval/issued support before formal delivery. Selective ISO work product mapping completed for draft; exhaustive task/conditional coverage remains open.
- [Document Publishing Architecture ARC-006](../architecture/DOCUMENT_PUBLISHING.md) is a cross-cutting design draft, not a Domain Module. A draft-only publishing slice now generates all five initial recipes and verifies table data, narrative and embedded basic Mermaid PNG; 15 publishing + 12 Manager tests passed. All five synthetic recipes data-verified-draft. No other Domain dependency. Unsupported diagram syntax/runtime failure remains explicitly pending; no full ARC-007 acceptance. Prioritize one PM plan/task view and one RE deliverable, then expand required work products. Real-use gate includes configured output consistency and project templates; no full publishing platform required.
- Core candidate v0.2.0 implements the approved three-letter ID convention in instructions; Manager remains v0.1.0. Further publishing changes require independent versioning. No real Module release or publication yet.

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
- [ ] PM/RE canonical Markdown และ Mermaid สามารถสร้าง HTML/XLSX/DOCX ที่กำหนดให้ตรงกันตาม source snapshot
- [ ] Project ปรับแต่ง template โดยไม่เปลี่ยนข้อมูลต้นฉบับ; ตรวจจับ stale/failed output และรักษา issued snapshots

ทุก Component มี Release Lifecycle อิสระ; Core/Manager มี local pilot candidates เท่านั้น ยังไม่มี PM/RE หรือ public Release จริง. MVP criteria ด้านบนยังไม่ถือว่าผ่านจาก synthetic helper tests. ยังไม่ได้กำหนดวันที่ส่งมอบ
