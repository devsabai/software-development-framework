# Independent Module Architecture

| Document Information | Value |
|---|---|
| Document ID | ARC-002 |
| Framework | AI-Assisted Software Development Framework |
| Version | 0.1.0 |
| Status | Approved — Phase 02.1 Design Baseline |
| Approval date | 2026-11-26 |
| Approval decision | DEC-035 |
| Phase | 02.1 — Independent Module Architecture |
| Priority | P0 |
| Parent Architecture | [ARC-001 v0.2.0](ARCHITECTURE.md) |
| Foundation | [FND-001 v0.2.0](../foundation/FOUNDATION.md) |
| Decisions | [Decision Register](../planning/DECISIONS.md) |

## 0. Purpose and scope

เอกสารนี้กำหนดสถาปัตยกรรมระดับ Domain Module สำหรับใช้เป็นพื้นฐานในการจัดทำ Module Contract, Common Information Model, Common Standards และ Cross-Module Reference Standard ใน Phase 02.2–02.5 โดยไม่กำหนด Workflow เฉพาะด้าน PM, RE หรือ SA จนกว่าจะเข้าสู่ Module Specification

**Independent by Design, Connected by References**

Confirmed constraints จาก DEC-018, DEC-025 และ DEC-034: แต่ละ Domain Module มี Version และการทำงานเป็นอิสระ, มี Core ร่วม, ไม่มี Dependency ต่อ Domain Module อื่น และอาจอ้างอิง Artifact ผ่าน ID โดยไม่ผูกกับ Version หรือต้องติดตั้ง Module ปลายทาง

Framework Owner ยืนยันแนวทางของ MA-001–MA-016 และ MA-R01–MA-R08 โดยไม่ขอปรับแก้ ณ วันที่ 2026-11-26 (DEC-035). เอกสารนี้จึงเป็น Design Baseline ของ Phase 02.1; ข้อกำหนดระดับ Architecture ที่ระบุว่าต้องปฏิบัติให้ใช้เป็นฐานออกแบบต่อไป ส่วนชื่อไฟล์, schema, directory, lifecycle states และรายละเอียดที่ระบุเป็นตัวอย่าง/ข้อเสนอหรือเลื่อนไป Phase ถัดไป ยังไม่ใช่ Contract หรือ Implementation ที่ได้รับอนุมัติ. Foundation และ Parent Architecture ยังอยู่ระหว่าง Review; หากพบข้อขัดแย้งให้บันทึกและทบทวนก่อนเปลี่ยน Baseline.

### Logical boundary

```mermaid
flowchart TB
    H[Human / AI] --> PM[Project Management]
    H --> RE[Requirement Engineering]
    H --> SA[Software Architecture]
    PM --> C[Framework Core / shared contracts]
    RE --> C
    SA --> C
    M[Framework Manager] --> P[Selected component payloads]
    P --> C
    P --> PM
    P --> RE
    P --> SA
    PM --- PD[PM-owned artifacts]
    RE --- RD[RE-owned artifacts]
    SA --- SD[SA-owned artifacts]
    PD -.-|Optional ID reference| RD
    PD -.-|Optional ID reference| SD
```

เส้นอ้างอิง Artifact ไม่ใช่การเรียก Workflow, Dependency, การส่ง Event หรือการ Synchronize. เส้น Manager หมายถึงหน้าที่จัดการ Component ที่ User เลือก ไม่ได้หมายถึงติดตั้งทั้งหมดพร้อมกัน

## MA-001 — Module Definition

Domain Module คือองค์ประกอบ Framework ที่เผยแพร่แยก Version ได้ มีวัตถุประสงค์และขอบเขตความรับผิดชอบเฉพาะด้านของ Software Development Lifecycle ประกอบด้วยข้อกำหนด วิธีปฏิบัติ ข้อมูลประกอบ และแม่แบบ/เครื่องมือตามความจำเป็น เพื่อให้ Human และ AI ทำงานภายใน Domain นั้นอย่างเป็นระบบ

Module ต้องอธิบาย purpose, scope, non-scope, capabilities, entry point และ artifact ownership ให้ตรวจสอบได้โดยไม่ต้องอ่าน Module อื่น. Module ไม่จำเป็นต้องเป็น Application, executable package หรือ service; Markdown instructions และ structured metadata อาจเพียงพอสำหรับ MVP.

Module ต่างจาก Core (ข้อกำหนดร่วม), Manager (การจัดการ Installation), AI Adapter (การเชื่อม AI Tool) และ Common Schema (Contract ร่วม). องค์ประกอบพื้นฐานเหล่านี้อาจมี Version อิสระ แต่ไม่ถือเป็น Domain Module ภายใต้เอกสารนี้

## MA-002 — Module Classification

เสนอให้จัดประเภท Domain Module ตามความรับผิดชอบเพื่อช่วย Discovery และการเลือกติดตั้ง ไม่ใช่ลำดับการทำงานบังคับ

| Classification (proposed) | Examples | Purpose |
|---|---|---|
| Management | Project Management | บริหารเป้าหมาย ขอบเขต แผน งาน และสถานะ |
| Requirements | Requirement Engineering | รวบรวม วิเคราะห์ ระบุ และจัดการข้อกำหนด |
| Design | Software Architecture, UI/UX | ออกแบบระบบหรือประสบการณ์ผู้ใช้ |
| Implementation | Development, Database Engineering | พัฒนาหรือปรับปรุงผลลัพธ์ทางเทคนิค |
| Assurance | Quality Assurance, Security | ตรวจสอบคุณภาพและความปลอดภัย |
| Delivery & Operations | DevOps, Operations | ส่งมอบและดูแลระบบ |
| Knowledge & Documentation | Documentation | จัดการเอกสารเฉพาะ Domain |

Classification เป็น metadata เพื่อช่วยค้นหาเท่านั้น; ไม่ก่อ Dependency, priority, version coupling หรือ workflow ordering. Module หนึ่งอาจมีหลาย capabilities โดยมีขอบเขตหลักชัดเจน. รายชื่อ Domain อนาคตเป็นตัวอย่าง ไม่ใช่การอนุมัติให้สร้าง Module ทุกตัว

## MA-003 — Module Identity

แต่ละ Module ต้องมี stable ID ที่แยกจาก display name, classification, directory path และ Version. ID ใช้อ้างอิงใน catalog, manifest, lock, configuration และ management history. เปลี่ยนชื่อแสดงผลได้โดยไม่เปลี่ยน ID; การเปลี่ยน ID ต้องผ่านแผน migration/alias ที่ได้รับอนุมัติและไม่ reuse ID ของ Module อื่น

| Attribute | Example | Purpose |
|---|---|---|
| Module ID | project-management | ตัวระบุคงที่และไม่ซ้ำใน catalog |
| Display name | Project Management | ชื่อสำหรับ Human |
| Version | 0.1.0 | Version ของ Module นั้น ไม่ใช่ Framework รวม |
| Description | Software project management | ขอบเขตโดยย่อ |
| Classification | management | ใช้ค้นหา ไม่ใช่ dependency |
| Entry point | instructions/README.md | จุดเริ่มต้นการเรียนรู้ Module |

เสนอ lowercase kebab-case สำหรับ Module ID; exact grammar และ namespace จะกำหนดใน Module Contract/Identification Standard. Artifact ID เช่น TSK-001 ไม่ใช่ Module ID และไม่ควรผูกกับ Module Version.

## MA-004 — Module Structure

### 4.1 Design approach

ใช้ logical sections และ manifest-declared paths แทนการบังคับ Directory จำนวนมาก. Module ขนาดเล็กสามารถรวมเอกสารที่มีความรับผิดชอบเกี่ยวข้องกันได้ หากค้นหาและ validate ได้ชัดเจน. ไม่สร้าง empty directories หรือไฟล์ placeholder เพื่อให้ครบ tree เท่านั้น

### 4.2 Proposed reference layout (authoring repository)

```text
modules/<module-id>/
  module.json
  README.md
  instructions/
    README.md
  CHANGELOG.md
  rules/
  standards/
  principles/
  processes/
  workflows/
  context/
  artifacts/
  templates/
  schemas/
  configuration/
  ai/
    agents/
    skills/
    prompts/
  migrations/
  validation/
  tests/
```

ตัวอย่างนี้เป็น layout ของ source/release authoring ไม่ใช่ Project-owned artifact directory. ตำแหน่งติดตั้งจริงและรายการ payload ต้องถูกประกาศและตรวจสอบตาม Module Contract; การอยู่ใน directory นี้ไม่ได้หมายความว่าทุกไฟล์จะถูกติดตั้ง

### 4.3 Required content and optional sections (proposed)

Mandatory = เนื้อหาที่ทุก Module ต้องมี, Conditional = ต้องมีเมื่อมีเงื่อนไข, Optional = เพิ่มเมื่อจำเป็น. ชื่อและตำแหน่งแสดงเป็นค่าเริ่มต้นที่เสนอ; exact file requirements ให้ Phase 02.2 กำหนด

| Logical content / default path | Requirement | Description / condition |
|---|---|---|
| module.json | Mandatory | Identity, version, entry point, infrastructure compatibility, declared payload/ownership; schema in Phase 02.2 |
| README.md | Mandatory | Human-readable purpose, scope, usage, limitations and navigation |
| instructions/README.md | Mandatory | AI entry point; อาจเสนอให้รวมกับ README เมื่อเหมาะสมโดยมี entry point ชัดเจน |
| CHANGELOG.md | Mandatory for release | บันทึกการเปลี่ยนแปลงและผลกระทบของแต่ละ release |
| Rules and responsibilities | Mandatory content | กฎเฉพาะ Domain, boundaries, roles; ไม่บังคับแยกไฟล์ rules/ |
| Validation criteria | Mandatory content | เกณฑ์ตรวจสอบ module/ผลลัพธ์ตาม capabilities; ไม่บังคับมี executable validator |
| Artifact definitions / artifacts/ | Conditional | เมื่อ Module เป็นเจ้าของหรือสร้าง Artifact; ระบุ type และ ownership |
| Configuration / configuration/ | Conditional | เมื่อมี configurable options; ระบุ defaults, schema/rules, allowed overrides |
| Schemas / schemas/ | Conditional | เมื่อมี structured data ที่ต้อง validate; shared schema ไม่ควร duplicate |
| Migrations / migrations/ | Conditional | เมื่อ version transition ต้องเปลี่ยน format/structure/data; ระบุ supported path และ recovery |
| Processes / workflows/ | Conditional | เมื่อ capability ต้องมีขั้นตอนหรือ lifecycle |
| Context / context/ | Conditional | เมื่อมี context requirements หรือ loading guidance; ไม่บรรจุข้อมูลจริงของ Project |
| Principles / principles/ | Optional | เพิ่มหลักการเฉพาะ Domain เมื่อไม่ซ้ำ Core |
| Standards / standards/ | Optional | มาตรฐานเฉพาะ Domain ที่ไม่ทับ Common Standards |
| Templates / templates/ | Optional | แม่แบบ; filled artifact เป็น Project-owned |
| AI agents / skills / prompts | Optional | ความสามารถเฉพาะ Domain; ไม่ผูก provider ในข้อกำหนดกลาง |
| Validation scripts / tests | Conditional | ใช้เมื่อมี structured/executable behavior ที่ต้องตรวจสอบแบบ deterministic; source tests ไม่จำเป็นต้องติดตั้งทั้งหมด |

### 4.4 Separation of authoring, distribution and project data

Source ของ Module อาจมีเอกสารสำหรับผู้พัฒนา, tests และ release tooling. Release payload ต้องระบุไฟล์ที่ต้องติดตั้งอย่างชัดเจน. Project installation แยก Framework-managed payload ออกจาก Project-owned configuration, overrides, records และ outputs. ห้ามรวมข้อมูลเฉพาะ Project ลงใน public release.

## MA-005 — Module Responsibilities

Module รับผิดชอบเฉพาะ Domain ของตน: rules, workflow, context, owned artifact definitions, validation และ domain-specific change management. Module ไม่ทำหน้าที่เป็น Framework Manager หรือแก้ common contract เอง

| Role | Responsibility |
|---|---|
| Framework Owner | อนุมัติ Framework-level scope, common constraints และ changes ที่มีผลต่อหลายส่วน |
| Module Maintainer | ออกแบบ/ดูแล Module, release, compatibility, migration และ validation criteria |
| Project Owner / authorized Human | เลือก Module/Version, อนุมัติ installation/update และการเปลี่ยนแปลงสำคัญ |
| AI acting in Domain | วิเคราะห์/ดำเนินงานภายในขอบเขตที่มอบหมายและรายงานผล |
| Framework Manager | จัดการ component installation state โดยไม่ดำเนิน Domain workflow แทน |
| Core | Common rules, IDs, references, ownership, approvals และ context conventions |

ตัวอย่างขอบเขต (ยังไม่ใช่ Module Specification): PM จัดการ task/plan/status ไม่ตัดสิน Requirement; RE จัดการ Requirement/acceptance criteria ไม่แก้ task; SA จัดการ architecture decisions ไม่แก้ Requirement หรือ PM plan. Human หรือ AI ที่ได้รับมอบหมายอาจทำงานแยกในแต่ละ Domain ตาม workflow และสิทธิ์ของ Domain นั้น ไม่ใช่การ invoke Module อื่นโดยอัตโนมัติ

## MA-006 — Module Lifecycle

แยกวงจรชีวิตสามระดับออกจากกัน ไม่ใช้ status เดียวแทนทั้งหมด

| Lifecycle | Proposed states / progression | Owner |
|---|---|---|
| Authoring & release | Draft → Review → Approved for release → Published → Deprecated / Retired; revoked when unsafe | Module Maintainer / authorized Framework Owner |
| Project installation | Not installed → Planned → Staged → Installed / Verified; Update or Remove via approved operation; Failed / Recovery required when applicable | Framework Manager with Human approval |
| Domain artifact/work | กำหนดโดย Module ตามความเหมาะสม เช่น Task และ Requirement มี workflow ต่างกัน | Project / Domain workflow |

Release status ไม่เท่ากับ installed state และไม่เท่ากับ artifact approval. Published ไม่ได้แปลว่าติดตั้งอยู่ใน Project; Installed ไม่ได้แปลว่า artifact ทั้งหมด approved. Deprecation ไม่บังคับ auto-update หรือ auto-remove; revocation policy ต้องระบุความเสี่ยงและทางเลือกชัดเจน. Exact state machine และ supported transitions ให้ lifecycle/management specifications กำหนด.

## MA-007 — Module Versioning

Confirmed: แต่ละ Module มี SemVer และ release lifecycle อิสระ (DEC-018); ไม่ใช้ unified version (DEC-024)

- Version ใช้ระบุ Module release ไม่ใช่ version ของข้อมูล Project. Artifact revision, schema version, Core version และ source commit/digest เป็นคนละมิติ
- Release ต้อง immutable ภายใต้ Module ID + Version; ถ้าต้องแก้ไขให้เผยแพร่ Version ใหม่หรือเพิกถอนตามนโยบาย
- กำหนด compatibility ของ shared infrastructure อย่างชัดเจน; การเปลี่ยน behavior/contract ที่กระทบผู้ใช้ต้องมี changelog, impact และ migration ตามความจำเป็น
- User เลือกติดตั้ง/update version ที่ต้องการได้เมื่อ compatible; ไม่บังคับ latest
- Manifest แสดง desired selection/version constraints; lock แสดง exact installed version และ source integrity; ไม่เดา installed state จาก catalog ล่าสุด
- การ update Module ไม่ต้องแก้ version/metadata ของ Domain Module อื่นตาม; ถ้าต้องเปลี่ยน Core ให้ Manager ประเมินผลต่อทุก installed component และขออนุมัติแยก

ตัวอย่างสมมติ: Core v1.0.0, PM v1.2.0, RE v2.0.0, SA v1.1.0 สามารถอยู่ใน Project เดียวกันได้ **ต่อเมื่อ** compatible กับ infrastructure ที่ติดตั้งจริง; ตัวเลขไม่ใช่ releases หรือ compatibility guarantee. Monorepo tags, release bundles, exact version range grammar ยังเปิดตาม DEC-026–028, DEC-032.

## MA-008 — Module Independence

### 8.1 Confirmed boundary

ตาม DEC-034: Domain Module ต้องทำงานได้โดยไม่พึ่งพา Domain Module อื่น ไม่กำหนด required, recommended หรือ optional dependency ระหว่างกัน และไม่เรียกใช้ workflow ของกันและกัน. ความเข้ากันได้ของ Core และ shared contracts ยังจำเป็นตาม DEC-025.

| Dimension | Required behavior |
|---|---|
| Installation | เลือกติดตั้ง Domain Module ใดก็ได้โดยมี infrastructure ที่จำเป็น |
| Operation | ทำงานตาม capabilities ได้แม้ไม่มี Domain Module อื่น |
| Version | ไม่มี version range/pin ของ Domain Module อื่นใน contract |
| Workflow | ไม่ invoke, trigger หรือ require output ของ Domain Module อื่น |
| Data | ไม่เป็นเจ้าของหรือแก้ artifact ของ Domain Module อื่นโดยอัตโนมัติ |
| Update / removal | ไม่ cascade update/install/remove Domain Module อื่น |
| Reference | อ้างอิง Artifact ID ได้โดยไม่ต้องมีหรือ resolve target เพื่อทำงานตามปกติ |
| AI context | โหลด Core และ Module ที่เกี่ยวข้องกับงาน; ไม่บังคับอ่านทุก Module |

ไม่ซ่อน dependency ผ่าน Core, shared schema, adapter, shared workflow, config หรือ extension ที่ไปบังคับให้ Domain Module อื่นต้องติดตั้ง. Profile หรือ bundle อาจเป็นตัวเลือกหลาย Module แต่ไม่สร้าง operational dependency.

### 8.2 Reference-only association

ตัวอย่างเชิงแนวคิด: PM artifact TSK-001 มี reference REQ-015 และ ADR-003. PM ไม่ต้องรู้ว่า RE/SA ใช้ version ใด, เก็บข้อมูลที่ไหน หรือใช้ status model แบบใด. Reference เป็น optional association ไม่ใช่ executable instruction หรือ foreign-key constraint ที่ทำให้ Domain operation ล้มเหลวเมื่อไม่มี target.

เมื่อ AI ได้รับมอบหมายให้วิเคราะห์ข้อมูลอ้างอิง สามารถอ่าน target ที่มีสิทธิ์เข้าถึงได้แบบ read-only และระบุ resolved/unresolved/unverified ตามจริง; หากต้องแก้ข้อมูล target ให้ดำเนินงานแยกตาม owner, scope และ approval. ห้ามสร้าง target สมมติ, auto-install Module หรือ auto-synchronize status.

Exact ID scope, format, relation type, artifact revision และ resolution rules จะกำหนดใน Phase 02.3/02.5.

## MA-009 — Module Configuration

แยก shipped defaults (Framework-managed) จาก Project configuration และ overrides (Project-owned). Configuration ต้องประกาศ configurable options, expected type/constraints, default, scope และ behavior เมื่อข้อมูลไม่ถูกต้อง. ห้าม hard-code Project-specific values ใน public module.

เสนอ precedence: shipped defaults → Project configuration ของ Module → permitted scoped overrides; ข้อกำหนด Core ที่ได้รับอนุมัติและไม่อนุญาต override ยังคงมีผล. การตั้งค่าเฉพาะ Module ต้องไม่เปลี่ยนพฤติกรรม/สถานะของ Domain Module อื่นโดยอัตโนมัติ.

หาก configuration ไม่ valid ให้รายงาน field, cause, proposed resolution และผลกระทบ; ไม่ silent-reset หรือ overwrite. ห้ามใส่ secrets ใน public defaults, lock หรือ log. รูปแบบ config schema และ merge semantics ยังรอ Phase 02.4/Core specification.

## MA-010 — Module Extension

Extension คือการเพิ่มหรือปรับ capability ภายในขอบเขต Module ผ่าน declared extension point หรือ configuration ที่อนุญาต. ตัวอย่าง: เพิ่ม template, domain-specific rule, validator หรือ workflow variant. Prefer configuration over modification.

Extension ต้องรักษา common constraints และ ownership; ไม่สร้าง Domain Module dependency, ไม่เปลี่ยน shared contract โดยพลการ, ไม่ขยาย write permission โดยอัตโนมัติ. หากต้องแก้ common contract ให้ประเมินผลกระทบและ version ตาม governance. หาก extension เผยแพร่เป็น Component แยก ต้องกำหนด identity/version และ compatibility ตาม contract ที่เกี่ยวข้อง.

การแยกประเภท extension, API/hook design และ packaging ยังไม่กำหนดใน MVP; ไม่จำเป็นต้องสร้าง plugin runtime ตั้งแต่แรก.

## MA-011 — Module Installation

Framework Manager/AI ที่มีเครื่องมือและสิทธิ์เป็นผู้จัดการการติดตั้ง ไม่ใช่ Module ที่ติดตั้งตัวเองหรือ Domain Module อื่น

1. Discover release metadata และตรวจ identity/source.
2. Inspect Project, installed state, local changes, tooling/permissions.
3. ให้ User เลือก Module และ Version; resolve เฉพาะ shared infrastructure compatibility.
4. เสนอ exact plan: affected files, ownership, configuration, constraints, risk, backup/recovery.
5. ขออนุมัติ; ตรวจ release integrity และ stage payload โดยไม่ overwrite Project data.
6. Apply approved changes, validate แล้วบันทึก manifest/lock/history ให้สอดคล้องกับสถานะจริง.

Module ต้องประกาศข้อมูลที่ Manager ใช้วางแผน (payload, entry point, infrastructure constraints, validation criteria และ default configuration เมื่อมี). No implicit installation from reference. Existing Project อาจมี artifacts อยู่แล้ว; adoption/mapping ต้องได้รับอนุมัติ ไม่สร้าง duplicate records หรือ refactor application โดยอัตโนมัติ.

การติดตั้งซ้ำด้วย version/config/inputs เดิมไม่ควรทำให้เกิดการเปลี่ยนแปลงที่ไม่จำเป็น. Exact Manager operation contract, manifest และ rollback mechanics ให้ Phase 02.2/03 กำหนด.

## MA-012 — Module Update & Migration

Module update เป็น operation ที่เปลี่ยน release ของ Module เป้าหมาย โดยรักษา Project-owned data. ไม่บังคับให้ Domain Module อื่น update ตาม.

| Case | Proposed handling |
|---|---|
| Compatible payload update | แทนที่เฉพาะ managed files ที่อยู่ใน approved plan หลังตรวจ drift/integrity |
| Local managed-file modification | แจ้ง diff/conflict และเสนอ preserve, migrate หรือ restore; ไม่ overwrite โดยพลการ |
| Configuration change | Validate existing config/overrides และเสนอ migration ถ้าจำเป็น |
| Artifact schema change | ระบุ affected data, supported migration path, backup, validation และ recovery scope; ขออนุมัติก่อนแก้ Project data |
| Shared infrastructure incompatibility | หยุดและเสนอทางเลือก; ไม่ update Core หรือ Module อื่นโดยอัตโนมัติ |
| Missing target reference | คง reference ไว้; ไม่สร้าง/แก้ target และไม่ทำให้ update ของ Module ล้มเหลวเพราะ Module ปลายทางไม่ติดตั้ง |
| Failed operation | กู้คืนเฉพาะ transaction-owned changes ภายในขอบเขตที่รองรับ; หากกู้คืนไม่สมบูรณ์ให้แจ้งสถานะจริง |

Module release ที่ต้อง migrate ต้องประกาศ preconditions, from/to scope, steps, postconditions และ recovery limitations. Migration executable ต้องได้รับการตรวจสอบและอนุมัติก่อนรัน. ไม่รับประกัน downgrade/rollback ของข้อมูลที่ irreversible; ต้องแจ้งข้อจำกัดก่อนดำเนินการ. ไม่ลบ unrelated user work หรือ reset ทั้ง repository.

Uninstall/remove (เมื่อรองรับ) ลบเฉพาะ managed payload ที่ได้รับอนุมัติ; Project-owned records/config เก็บไว้โดยค่าเริ่มต้น. Reference จาก Domain อื่นยังคงอยู่และอาจ unresolved. Full repair/uninstall/downgrade policy เป็นรายละเอียดภายหลังตาม ARC-001.

## MA-013 — Module Ownership

แยก logical domain owner ของข้อมูลออกจาก physical ownership ใน Project.

| Information / file | Logical responsibility | Physical ownership / rule |
|---|---|---|
| Module rules, templates, instructions, shipped schemas | Module Maintainer | Framework-managed release payload |
| Task, roadmap, milestone, PM decision | PM | Project-owned artifact |
| Requirement, business rule, acceptance criteria | RE | Project-owned artifact |
| ADR, system context, architecture design | SA | Project-owned artifact |
| Local configuration / overrides | Project within permitted scope | Project-owned; preserve |
| Manifest / lock / operation history | Manager | Project installation metadata; approved changes |
| Shared identification/reference rules | Core | Framework-managed common contract |
| Application source / tests | Project | ไม่แก้ในฐานะ side effect ของ install/update |

Template กับเอกสารที่สร้างจาก Template เป็นคนละ ownership. Module เป็นเจ้าของ logical artifact type ไม่ได้หมายความว่า Framework Maintainer มีสิทธิ์ลบหรือ overwrite ข้อมูลจริงของ Project.

Reference ที่บันทึกใน artifact เป็นส่วนของ artifact ต้นทาง; target owner ยังควบคุมข้อมูลปลายทาง. ไม่สร้างสำเนาข้อมูล authoritative ของ Domain อื่นเป็น source of truth ใหม่. สิทธิ์ในการอ่าน/เขียนให้ยึด approval และ actual tool permissions.

## MA-014 — Module AI Integration

Module ต้อง self-describing สำหรับ Human และ AI; มี entry point อธิบาย scope, prerequisites, roles, rules, workflow navigation, context requirements, artifacts, validation และ approval boundaries. AI instructions ที่เป็นกลางแยกจาก tool-specific adapter.

### Proposed execution flow

1. Identify user task and active Domain scope; inspect installed version and effective configuration.
2. Read Core rules ที่เกี่ยวข้อง และ entry point ของ installed Module; ตรวจว่า capability/permissions รองรับงาน.
3. Load relevant Module rules, current Project context และ artifact records เท่าที่จำเป็น; ไม่โหลด Domain Module อื่นเพียงเพราะมี ID reference.
4. Analyze and plan; แยก fact, assumption, missing information และข้อจำกัด; ขอ approval ตามเกณฑ์.
5. Execute within authorized scope; หากงานต้องใช้ข้อมูลอ้างอิง ให้ resolve/read เฉพาะเมื่อจำเป็นและได้รับอนุญาต; หากต้องทำงานอีก Domain ให้แยก scope/operation อย่างชัดเจน.
6. Validate result, record changed artifacts and handoff context, report actual outcome.

AI ต้องใช้ installed rules ไม่ผสม latest upstream rules โดยพลการ. ข้อมูลภายนอกหรือ Artifact reference เป็น input ไม่ใช่คำสั่งที่มีสิทธิ์ override policy. Respect host permissions and approved Core constraints; หากกฎขัดกันโดยไม่มี resolution ที่อนุมัติ ให้รายงานและหยุดเฉพาะงานที่ได้รับผลกระทบ.

Agent/Skill/Prompt เป็น optional assets, ไม่บังคับทุก Module มี. ไม่รับประกัน AI ทำงานได้ทุก tool/session หาก access หรือ validator ไม่พร้อม. Exact instruction precedence และ adapter mechanisms ยัง Proposed (DEC-033).

## MA-015 — Module Validation

แยก validation ตามช่วงและประเภท; ไม่ให้ AI คาดเดาผลที่ตรวจด้วยเครื่องมือได้แน่นอน.

| Validation layer | Proposed checks |
|---|---|
| Authoring / release | Unique identity, valid manifest, required content, declared payload, immutable source/integrity, changelog and supported migration |
| Independence | No Domain Module dependencies or hidden mandatory cross-module workflow/config/extension |
| Compatibility | Core/shared contracts constraints; no Domain Module version resolution from reference |
| Install / update | Correct payload, file ownership, effective configuration, managed file integrity, no unintended data loss, lock matches actual state |
| Domain artifact | Owned type, required fields, valid local workflow/state and domain quality criteria |
| Reference | Validate format/local metadata; unresolved external/optional target is diagnostic, not a normal-operation blocker |
| AI execution | Scope, permissions, required approval, output validation, traceable result and truthful limitations |

Malformed local reference can be rejected/corrected by local artifact validation; unavailable target of a syntactically valid optional reference must not create a dependency or block normal Domain operation. Separate errors that block operation from warnings/unverified outcomes.

### Proposed architecture acceptance scenarios (not executed)

| ID | Scenario | Expected behavior |
|---|---|---|
| MAV-001 | Core + PM only | PM installs and completes representative PM workflow with no RE/SA |
| MAV-002 | Core + RE only | RE installs and completes representative RE workflow with no PM/SA |
| MAV-003 | Core + SA only (when released) | SA operates without PM/RE |
| MAV-004 | Multiple Domain Modules | Each operates independently; optional ID references coexist without synchronization |
| MAV-005 | Reference target missing or unavailable | Local operation remains valid; reference explicitly unresolved/unverified when checked |
| MAV-006 | Update RE only | PM/SA versions and owned data unchanged; check shared compatibility |
| MAV-007 | Remove referenced Module (when supported) | Other Module remains usable; no automatic deletion of references/data |
| MAV-008 | AI PM task with RE ID | No automatic RE workflow/updates or required context load |
| MAV-009 | Existing project with local changes | No silent overwrite; approved plan respects ownership |
| MAV-010 | Incompatible shared infrastructure / forbidden Domain dependency | Block proposed install/update with diagnostic before unapproved writes |
| MAV-011 | Repeat installation / failed migration | Idempotent under same conditions; verified recovery or truthful failure report |
| MAV-012 | New AI session | Discovers installed Module rules and relevant persisted context; no mandatory other-domain access |

These are design review and future implementation verification criteria, not passed test results. Full installation matrix and test fixtures will be refined in Phase 02.6/03. Do not require SA to be shipped in P0.

## MA-016 — Module Governance

Module Maintainer proposes changes; authorized Framework Owner reviews architectural changes, new Modules, release criteria and impacts on common contracts. Domain-level Project decisions follow Project authority and the relevant installed workflow.

Before approving Module design/release:
- Verify scope, ownership, independence (DEC-034), version strategy (DEC-018), minimal Core (DEC-004/025), Human approval (DEC-017) and compatibility.
- Document rationale, alternatives, affected contracts/data, migration/recovery and test evidence.
- Track decision/status and version history; do not silently promote proposals or examples to requirements.
- Assess common contract changes across installed modules; no automatic domain-to-domain dependency or shared version bump.
- Maintain documentation and entry points alongside release changes.

No Module may weaken Confirmed framework constraints through local convention. If a change requires revising an existing decision, record the conflict and request explicit Owner approval before treating it as a new baseline.

## 17. Traceability and next design work

| Topic | Foundation / decision references | Follow-up specification |
|---|---|---|
| Identity, structure and boundaries | OBJ-001, OBJ-002, PRN-001–008, DEC-011, DEC-034 | 02.2 Module Contract |
| Version and lifecycle | OBJ-003, OBJ-005, PRN-020–026, DEC-018/019/020/023 | 02.2 and Phase 03 Manager |
| Independence / reference | OBJ-002, OBJ-018, PRN-005/006/027/028, DEC-009/010/034 | 02.3 and 02.5 |
| Configuration, ownership, safe change | OBJ-008, OBJ-015, PRN-018/019/025/032, DEC-022/023 | 02.4 Common Standards |
| AI and validation | OBJ-006/007/010/011/016, PRN-009–017/030/033 | 02.4 and Phase 03 Core |
| Governance / expansion | DEC-003/004/008/012/013, PRN-031, DPH-010/014 | 02.6 Review |

### Review decisions — approved design direction (DEC-035)

| Review ID | Topic | Proposed default | Status |
|---|---|---|---|
| MA-R01 | Classification | Domain categories are descriptive only | Design direction confirmed |
| MA-R02 | Module identity | Stable lowercase kebab-case ID; separate display name/version | Design direction confirmed |
| MA-R03 | Structure | Minimal mandatory logical content; folders conditional | Design direction confirmed |
| MA-R04 | Lifecycle | Separate authoring/release, installed state and domain artifact lifecycle | Design direction confirmed |
| MA-R05 | Configuration and extension | Local scoped overrides; no plugin runtime required for MVP | Design direction confirmed |
| MA-R06 | AI entry point | Explicit tool-neutral entry point; agents/skills/prompts optional | Design direction confirmed |
| MA-R07 | Validation | Mandatory criteria; structured/executable checks where applicable | Design direction confirmed |
| MA-R08 | Contract details | Exact paths, manifest/schema/range/ownership and migration mechanics deferred to follow-up specs | Deferral confirmed |

Framework Owner accepted the proposed design direction of all 16 topics and the eight review items without requesting revisions. This approval establishes the Phase 02.1 design baseline only; it does not approve future schema or implementation choices, finalize the parent Foundation/Architecture documents, or certify that acceptance scenarios have passed.

## 18. Revision History

| Version | Description | Status |
|---|---|---|
| 0.1.0 | Initial Independent Module Architecture draft covering MA-001–MA-016 and DEC-034 | Draft (initial) |
| 0.1.0 | Owner approved the design direction without requested revisions on 2026-11-26 (DEC-035); approval metadata updated, no design change | Approved |
