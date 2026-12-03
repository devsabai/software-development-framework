# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ และข้อมูลที่ใช้ในการพัฒนา Software Project ร่วมกันระหว่าง Human และ AI โดยเลือกใช้ Component ตามความต้องการของแต่ละ Project ได้อย่างอิสระ

**สถานะ: Controlled Pilot — Local Release Candidates (ยังไม่ใช่ Production Release)**

**Project Context (DEC-066):** [Foundation](docs/foundation/PROJECT_CONTEXT_FOUNDATION.md), [Architecture](docs/architecture/PROJECT_CONTEXT_ARCHITECTURE.md) and [Contract](docs/architecture/PROJECT_CONTEXT_CONTRACT.md) define exactly two setup modes: Project Context Only, or Framework with mandatory Project Context. [PC-05 release acceptance](docs/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) and [PC-06 actual adoption](docs/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) are complete in scoped Windows local pilot. This repository now consumes Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1 via external Manager 0.8.0 and [Project Context](project-context/README.md). See [current Framework profile](project-context/framework-profile.md); historical walkthroughs retain their original pins. UP-07.06 is a separate next gate, not automatically executed.

[เริ่มติดตั้ง](#quick-start) · [AI Starter Prompts](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md) · [Components](#available-components) · [Roadmap](#development-roadmap) · [Documentation](#documentation)

For AI-assisted development of this repository, read [AGENTS.md](AGENTS.md) first. It defines repository collaboration, Q&A, planning, implementation and handoff; it does not replace Bootstrap or installed Framework rules.

Consuming-Project agent entry point and component management: [UP-06.4 design](docs/planning/PROJECT_AGENT_ENTRY_POINT_PROPOSAL.md) and [implementation review](docs/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md). Verified local Manager 0.6.0 supports journaled fresh-Core AGENTS.md creation; use the UP-06.5 snapshot, retaining 0.5.1 as historical. Verified Core 0.2.2 adds [disposable workspace and resumable work](docs/planning/AGENT_WORK_MANAGEMENT_REVIEW.md). สำหรับ Tracked Installation ใช้ [UP-07.4 local snapshot / Manager 0.7.0](docs/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md) ตาม exact approval; legacy external walkthrough ด้านล่างยัง pin UP-06.5 / Manager 0.6.0.

## Framework Overview

เหมาะสำหรับ Developer, Business Analyst, Project Manager และทีมพัฒนาซอฟต์แวร์ รวมถึงผู้ที่ทำงานคนเดียวร่วมกับ AI โดยไม่บังคับ Development Methodology หรือ AI Provider ใดเป็นพิเศษ

Framework ช่วยให้ AI เข้าใจบริบท กฎ ขอบเขตงาน และ Artifact ของ Project จากข้อมูลที่จัดเก็บจริง เพื่อวางแผน จัดการ Requirement ติดตามงาน และสร้างเอกสารที่สอดคล้องกัน ไม่ใช่ระบบที่อนุมัติการเปลี่ยนแปลงหรือพัฒนา Application โดยอัตโนมัติทั้งหมด

## Current Status

ข้อมูลสถานะ ณ 2026-12-01 — PM/RE-first pilot

| Workstream | สถานะ |
|---|---|
| Foundation & Architecture | Working references; Foundation และ parent Architecture ยังเป็น Draft |
| Core, Manager, PM, RE, Publishing | Local candidates; มี Package แยก Version ครบ 5 Component |
| UP-06.1 Upgrade Remediation | 14 Pass / 3 Unverified / 0 Fail จาก 17 Acceptance Scenarios |
| UP-06.2 Component Release Foundation | ดำเนินการและทดสอบในขอบเขต Local แล้ว |
| UP-06.3 Repository & Release Storage Standardization | ดำเนินการและทดสอบในขอบเขต Local แล้ว |
| UP-06.4 Project Agent & Component Management | Manager 0.6.0 verified local candidate; UP-06.4 completed in local release scope |
| UP-06.5 Agent Work Management | Core 0.2.2 verified local candidate; [review](docs/planning/AGENT_WORK_MANAGEMENT_REVIEW.md) |
| UP-07 Internal Dogfooding | DEC-064 in progress; ติดตั้งและ Verify ครบ 4 Components (UP-07.04); UP-07.4.01–.07 portable transition verified; Exact Git Policy applied; UP-07.4 complete (same-host acceptance); UP-07.05 adoption complete (draft scope); UP-07.06 รออนุมัติ |
| UP-07.1 External Project Pilot | คู่มือและ Release Packages พร้อม; รออนุมัติ Target และ Scope |
| Public / Production Release | ยังไม่พร้อม; ต้องผ่าน Release Gates และ Owner Approval |

สามารถเริ่มวางแผน Controlled Pilot ได้จาก Release Packages ที่ตรวจสอบแล้ว ไม่ใช่การอนุมัติติดตั้งในทุก Project หรือการรับรองว่า Workflow ทั้งหมดผ่าน Acceptance แล้ว

## Key Principles

- **AI-agnostic / Tool-agnostic:** ไม่บังคับ AI Model, Provider, Desktop/Web Client, IDE, MCP, Plugin หรือ Connector ใด (DEC-059) ใช้เครื่องมือที่มีสิทธิ์อ่าน/เขียนไฟล์และรันคำสั่งจริง หรือให้ Human รัน CLI เอง หากทำได้เพียง Chat ให้ช่วยวิเคราะห์และร่างเอกสารโดยไม่อ้างว่าติดตั้งสำเร็จ
- **Modular & Independently Versioned:** Core เป็นองค์ประกอบบังคับ; Domain Module และ Shared Infrastructure เลือกได้ตามขอบเขตที่รองรับ แต่ละ Component มี Version และ Release Lifecycle ของตนเอง ไม่มี Unified Framework Version (DEC-018/024/025)
- **Independent Domains:** PM และ RE ไม่พึ่งพา ไม่เรียกใช้ และไม่เปลี่ยนข้อมูลของกันโดยอัตโนมัติ อ้างอิงข้าม Module ผ่าน Artifact ID ได้โดยไม่บังคับติดตั้ง Module เจ้าของข้อมูล (DEC-034)
- **AI-managed, Human-controlled:** Human เลือก Version, กำหนดสิทธิ์และอนุมัติการเปลี่ยนแปลงที่สำคัญ AI อ่านกฎที่ติดตั้งจริง ใช้หลักฐานจริง และไม่สร้าง Approval, Requirement, Estimate หรือ Test Result ขึ้นเอง
- **Project-owned Data:** Markdown เป็น Canonical Records; HTML/XLSX/DOCX เป็น Derived Output จากข้อมูลเดียวกัน ไม่แก้ Managed Payload หรือทับข้อมูลเดิมโดยอัตโนมัติ
- **Standards-informed, Methodology-independent:** PM/RE อ้างอิง ISO/IEC 29110-5-1-2:2025 แบบเลือกใช้และเสริมแนวทางเฉพาะ Framework รองรับบุคคล/ทีม ไม่อ้าง conformity หรือ certification (DEC-040–043)
- **Think Together, Build Incrementally:** ทดลอง PM/RE และปรับปรุงจาก Feedback จริงก่อนพัฒนา Software Architecture และ Domain อื่น (DEC-036)

## Quick Start

### 1. เตรียม Environment

- Trusted local Framework checkout ที่มี Runtime Source Commits `5323c41` (Core), `7f50fa8` (Manager) และ `b1dad73` (PM/RE/Publishing) และ Release Guide/Registry ที่ตรวจสอบแล้ว; Git และ Python ที่ใช้งานได้ (ทดสอบ Local Release บน Windows, Python 3.13.18)
- Project เป้าหมายใหม่ที่ไม่ใช่ Production หรือสำเนา Project เดิมที่ใช้ทดลองได้; ระบุ Absolute Path, ขอบเขตที่อนุญาต และตรวจ Backup/Restore ก่อนเขียนไฟล์
- Local Release Store เริ่มต้นคือ `releases/storage/local-pilot-up06.5/` ภายใน Framework Repository หรือ Store ภายนอกที่อนุมัติแล้ว; ZIP ถูก Ignore โดย Git จึงอาจยังไม่มีเมื่อ Clone Repository ใหม่
- หาก Store ยังไม่มี ให้เสนอแผนสร้างจาก [Release Guide](releases/README.md) และ [Pinned Build Input](releases/LOCAL_PILOT_UP06_5_INPUT.json) แล้วตรวจ Registry SHA-256 กับ [Trusted Anchor](releases/LOCAL_PILOT_UP06_5_REGISTRY.sha256) เดิม ห้ามใช้ Working Source ที่ Normalize เป็น LF แทน Package Version เดิม
- Publishing เป็น Optional; ต้องตรวจ Python 3.13 และ Dependency Versions ตาม Runtime Descriptor; Node 24, Mermaid Runtime และ Browser ที่เข้ากันได้สำหรับ Diagram ที่ต้อง Render แยกการอนุมัติ Provision/Publish ออกจากการติดตั้ง

### 2. เลือก Component

เลือก Core พร้อม PM อย่างเดียว, RE อย่างเดียว หรือทั้งสอง; เพิ่ม Document Publishing เฉพาะเมื่อจำเป็น Manager ใช้จาก Verified Extracted Package ภายนอก Project ไม่ใช่ Component ที่ติดตั้งลง `.framework/`

### 3. เริ่มด้วย AI Prompt

คัดลอก Prompt ต่อไปนี้ไปยัง AI Environment ที่คุณเลือก และแทนที่ Placeholder ด้วยตำแหน่งจริงที่ได้รับอนุญาต

```text
ใช้ AI-Assisted Software Development Framework สำหรับ Controlled Pilot

Trusted Framework checkout: [absolute path]
Trusted local release store: [absolute path หรือ default releases/storage/local-pilot-up06.5]
Target Project: [absolute path ของ Project ใหม่ที่ไม่ใช่ Production หรือสำเนา Project เดิม]
Component ที่เลือก: [Core 0.2.2 + PM 0.1.1 / RE 0.1.1 / ทั้งสอง; Publishing 0.11.0 ถ้าต้องการ]

อ่าน bootstrap.md, releases/README.md,
docs/planning/EXTERNAL_PROJECT_PILOT.md และ
docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md จาก Trusted Checkout

ตรวจ Source/Target, สิทธิ์, Existing Project, Backup/Restore และ Registry
แบบ Read-only ก่อน เสนอแผน Build/Extract หากจำเป็น
ใช้ Manager 0.6.0 และ Package ที่ Verify/Extract จาก Local Release Store เท่านั้น
เสนอแผนติดตั้งทีละ Component เริ่มจาก Core
แสดง Version, Source Digest, Scope, Limitations และ planDigest
รอ Human อนุมัติแต่ละแผนก่อน Apply และตรวจ status หลังทุก Operation
ห้ามเลือก latest, Migration, แก้ Application, ติดตั้ง Dependency,
Adopt Records, Publish, Commit หรือ Push โดยไม่ได้รับอนุญาตแยกต่างหาก
หากเข้าถึงไฟล์หรือรันคำสั่งไม่ได้ ให้เสนอ Manual Steps และตรวจผลจริง
ห้ามอ้างว่าทำสำเร็จโดยไม่มีหลักฐาน
```

ดู [ตัวอย่าง Prompt ฉบับเต็มภาษาไทยและภาษาอังกฤษ](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md) สำหรับ PM + RE + Publishing, PM-only, RE + Publishing และการเริ่ม Session ใหม่

### 4. ตรวจสอบและติดตั้ง

อ่าน [Bootstrap](bootstrap.md), [Release Guide](releases/README.md) และ [External Installation Guide](docs/planning/EXTERNAL_PROJECT_PILOT.md) ก่อนดำเนินการจริง รองรับการใช้ AI หรือ Human รันคำสั่งตามคู่มือ โดยไม่ผูกกับ Shell หรือ Client เฉพาะตัว

```text
Trusted Release → Verify → Approved External Extraction
→ Inspect Target → Plan Core → Human Approval → Apply → Status
→ Repeat for each selected optional Component
```

ตัวอย่างคำสั่ง Read-only จาก Root Framework Repository เมื่อ Store มีอยู่แล้ว:

```text
python -B releases/local_release.py verify --store releases/storage/local-pilot-up06.5 --registry-sha256 a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c
```

ใช้ Digest จาก Trusted Anchor ที่ตรวจสอบได้ ไม่ใช่ Hash ที่ Store ที่ไม่น่าเชื่อถือรายงานเอง เมื่อ Verify ผ่านจึงเสนอการ Extract ไปยัง Staging Directory ใหม่ภายนอก Source, Store และ Target; ใช้ Manager CLI ตามคู่มือ ตรวจ Exit Code และหยุดเมื่อพบ Drift, Conflict, Recovery ค้าง หรือ Migration ที่จำเป็น ห้ามใช้ Digest จากแผนอื่นแทนการอนุมัติ

### 5. เริ่มใช้งานหลังติดตั้ง

ตรวจ Managed State ผ่าน Manager ก่อนเขียนไฟล์ อ่าน Core และ Module Instructions ที่ติดตั้งจริงตาม [Prompt B](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md#prompt-b--start-or-resume-an-installed-pilot) กำหนด Roles, Delegation, Record Root และ Draft Scope จากข้อมูล Project จริง ไม่สร้าง Artifact ตัวอย่างให้เป็นข้อมูลจริงโดยอัตโนมัติ

สำหรับ Publishing ให้ Validate แล้วขออนุมัติ Publish แยกต่างหาก ตรวจผลด้วย Status และตรวจเอกสารจริงก่อนใช้งานหรือส่งมอบ การติดตั้งไม่ได้สร้าง Project Records หรือ Generated Documents ให้เอง

## Available Components

| Component | Local Version | การเลือกใช้ | ความสามารถหลัก |
|---|---|---|---|
| [Framework Core](core/README.md) | 0.2.2 verified local candidate; 0.2.1 retained | Required | Common Rules, Artifact Identity, Ownership, Human Approval |
| [Framework Manager](manager/README.md) | 0.7.0 (verified local portable candidate); 0.6.0 legacy pilot and 0.5.1 retained | External tool | Install, Direct Update, Status, Approved Plan, Scoped Recovery |
| [Project Management (PM)](modules/project-management/README.md) | 0.1.1 | Optional Domain | Planning, Milestones, Tasks, Risk, Progress, Change — 14 Artifact Types |
| [Requirement Engineering (RE)](modules/requirement-engineering/README.md) | 0.1.1 | Optional Domain | Context, Needs, Specification, Requirements, Business Rules, Review/Change/Baseline design — 8 Artifact Types |
| [Document Publishing](publishing/README.md) | 0.11.0 | Optional Shared Infrastructure | Draft HTML/XLSX/DOCX, Style Profile, Portal, Version History |

ทั้งหมดเป็น Local Release Candidates ไม่ใช่ Stable Releases; Artifact/Process Design ไม่เท่ากับการรับรอง Domain Workflow หรือ Formal Lifecycle PM, RE และ Publishing ระบุ Compatibility กับ Core ช่วง 0.2.x; Manager ตรวจ Compatibility ของ Version ที่เลือกจริง ไม่ติดตั้ง Domain อื่นตาม Reference โดยอัตโนมัติ

## Repository & Project Structure

### Framework Source Repository

```text
/
├── README.md, bootstrap.md
├── core/                      # Core source
├── manager/                   # Manager source
├── modules/                   # Independent Domain source packages
├── publishing/                # Shared Publishing source
├── docs/                      # Product design, specifications, planning & evidence
├── tests/                     # Automated tests
├── releases/
│   ├── local_release.py       # Build / Verify / Extract
│   ├── check_source_text.py   # Source UTF-8/LF policy check
│   ├── LOCAL_PILOT_INPUT.json / LOCAL_PILOT_REGISTRY.*  # retained UP-06.2
│   ├── LOCAL_PILOT_UP06_4_INPUT.json
│   ├── LOCAL_PILOT_UP06_4_REGISTRY.json
│   ├── LOCAL_PILOT_UP06_4_REGISTRY.sha256
│   ├── LOCAL_PILOT_UP06_5_INPUT.json
│   ├── LOCAL_PILOT_UP06_5_REGISTRY.json
│   ├── LOCAL_PILOT_UP06_5_REGISTRY.sha256
│   ├── manifests/             # Tracked release metadata
│   └── storage/               # Local snapshots & ZIPs (Git ignored)
│       ├── local-pilot-up06.2/  # retained
│       ├── local-pilot-up06.4/  # retained
│       └── local-pilot-up06.5/  # current local candidate
├── .gitattributes
├── .editorconfig
└── .gitignore
```

Release Store แยกจาก Source ตามหน้าที่ แต่อยู่ภายใน Root Project ตามค่าเริ่มต้น แต่ละ Snapshot เก็บ `registry.json` และ `<component-id>/<version>/package.zip` คู่กับ `release.json` เป็น Package ที่มี Byte Identity คงเดิม ไม่ใช่ Installed Framework

Git เก็บ Source, Release Tool, Input, Registry, Anchor และ Manifest Copies; ไม่เก็บ Operational ZIP Store ทั้งหมด การกู้คืน Store ใช้ Backup ที่ตรวจสอบแล้วหรือสร้างซ้ำจาก Commit และ Input เดิม Source Text ใช้ UTF-8/LF (CRLF สำหรับ .bat/.cmd); Existing Release Bytes ไม่ Normalize (DEC-060/061)

### Consuming Project — หลังติดตั้งและเริ่มใช้งาน (ตัวอย่าง)

```text
<project>/
├── <existing application files and settings>
├── AGENTS.md                  # Created on approved 0.6.0 fresh Core install; existing file preserved
├── .framework/
│   ├── core/
│   ├── modules/
│   │   ├── project-management/
│   │   └── requirement-engineering/
│   ├── infrastructure/document-publishing/
│   ├── templates/             # Optional Project-owned override
│   ├── transactions/          # Manager journals / scoped recovery data
│   ├── manifest.json
│   └── framework.lock.json
└── documents/
    ├── markdown/<module-id>/records/
    ├── generated/<module-id>/
    ├── versions/
    ├── index.html
    └── version.html
```

แสดงกรณีเลือกทั้ง PM, RE และ Publishing; Directory และ Artifact บางส่วนเกิดขึ้นเมื่อมีการใช้งานที่ได้รับอนุมัติ ไม่ได้ถูกสร้างทั้งหมดเมื่อ Install สำเร็จ

สำหรับ UP-07 ที่จะนำ Framework มาใช้บริหารการพัฒนาตัวเอง: Source และ Product Specifications เดิมยังคงอยู่; `.framework/` คือ Version ที่ติดตั้งใช้งาน ส่วน `documents/` จะเก็บข้อมูลบริหาร Project และผลลัพธ์ที่ Generate แล้ว ตาม [UP-07 Strategy & Review](docs/planning/INTERNAL_DOGFOODING_REVIEW.md) (DEC-064) Core 0.2.2, PM/RE 0.1.1 และ Publishing 0.11.0 ติดตั้งจริงและ Verify ครบหลัง Backup/Restore ผ่าน (UP-07.04); [UP-07.4 Tracked Installation](docs/planning/TRACKED_INSTALLATION_DESIGN.md) เป็น prerequisite ก่อน [UP-07.05 Adoption Plan](docs/planning/INTERNAL_DOGFOODING_ADOPTION_PLAN.md); Candidate Manager 0.7.0 พัฒนาและทดสอบใน Disposable Projects แล้ว ([Acceptance Review](docs/planning/TRACKED_INSTALLATION_ACCEPTANCE_REVIEW.md)); [Local Release 0.7.0](docs/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md) Verify แล้ว (UP-07.4.06); [Actual Portable Transition](docs/planning/TRACKED_INSTALLATION_TRANSITION_REVIEW.md) สำเร็จแล้ว (State 0.3.0); [Git Policy](docs/planning/TRACKED_INSTALLATION_GIT_POLICY_REVIEW.md) Apply และ Verify แล้ว; [Shared baseline commit](docs/planning/TRACKED_INSTALLATION_COMMIT_REVIEW.md) และ History Check ผ่านแล้ว; [Actual Clone Verification](docs/planning/TRACKED_INSTALLATION_CLONE_REVIEW.md) ผ่านแล้ว; UP-07.4 complete ในขอบเขต same-host. [UP-07.05 Adoption Review](docs/planning/INTERNAL_DOGFOODING_ADOPTION_REVIEW.md): Context/Profile, Agent routing, 9 PM + 11 RE draft records verified; detailed task state follows [PLN-001](documents/markdown/project-management/records/plans/PLN-001.md). Canonical records ยังไม่ Stage; Publishing validation blocked by unassigned priority; UP-07.06 รออนุมัติ

## Supported Features & Limitations

| ความสามารถ | ขอบเขตที่รองรับจริง |
|---|---|
| Install / Direct Update | Exact pins, one component per approved operation, declared compatible transitions, payload integrity |
| Backup / Recovery | Affected-state restore rehearsal, transaction journal, scoped rollback และ explicit recovery ในกรณีที่ทดสอบแล้ว |
| Local Releases | Deterministic ZIP, exact-version Registry, SHA-256 ตรวจ File/Payload/Archive/Manifest, verified extraction; 8 Local Tags (รวม Manager 0.7.0 ที่ 5534d5f); [UP-07.4 release review](docs/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md) |
| PM / RE | Independent draft artifact templates, AI entry points, proposed workflows, reference-only associations |
| Draft Publishing | 5 recipes, HTML/XLSX/DOCX จาก Markdown, HTML Roadmap timeline, register search/filter/sort, rich narrative, basic Mermaid PNG เมื่อ Runtime รองรับ |
| Presentation / History | Framework default style + explicit Project override (`.framework/templates/style-override.json`), relative portal links, per-version history, freshness checks; required diagram failure ไม่ promote current generation ใหม่ |

Publishing รองรับ PM Project Plan, Roadmap, Task Register และ RE Specification, Requirement Register; ไม่ได้รองรับ Export ทุก Artifact Type หากพบประเภทที่ยังไม่รองรับใน Record Root ให้รายงานข้อจำกัด ไม่ลบข้อมูลจริงเพื่อให้ Export ผ่าน

### Known Limitations / Release Gates

- **Migration:** UPG-T06 Configuration, T07 Artifact Schema และ T08 Directory/Layout ยัง Unverified สำหรับ Actual Reviewed Release Transitions; Manager 0.6.0 CLI Block declared migrations ทั้งหมด ไม่มี CLI Waiver และยังไม่สามารถอนุมานทุก Undeclared Contract Change ได้ (DEC-057)
- **Lifecycle & Validation:** Full PM/RE Workflow Acceptance, full domain semantic validation, formal approval/issued automation และ Word/Excel GUI/print Visual QA ยังไม่ครบ; data-verified-draft ไม่ใช่ Formal Acceptance
- **Recovery & Runtime:** ไม่รับประกันการกู้คืนทั้ง Project หรือ Physical Power-loss; ต้องมี Independent Backup และ Single Writer; Fresh Publishing Install เป็น Payload-only ไม่ได้ยืนยันว่า Runtime พร้อมใช้งาน
- **Distribution:** ยังไม่มี Public Release, Signed Provenance, Remote Discovery/Registry, automated cross-snapshot identity enforcement สำหรับทุก Version, retention policy หรือ universal platform/host acceptance; Local Candidate Tags ไม่ใช่ Public Releases
- **Unsupported Operations:** ไม่มี Automatic Latest, arbitrary migration/script execution, general downgrade/uninstall หรือ implicit cross-domain changes; ห้ามนำ Test Fixture API ไปใช้ข้าม Release Gates

## Validation & Acceptance

ผลที่บันทึกไว้ใน Repository เป็นหลักฐานตามขอบเขตของแต่ละรอบ ไม่ใช่การรับรองทุก Component ในทุก Environment

| Evidence | ผลที่บันทึก | ขอบเขต |
|---|---|---|
| [UP-06.1 Remediation](docs/planning/UPGRADE_REMEDIATION_REVIEW.md) | 14 Pass / 3 Unverified / 0 Fail; 43/43 automated executions | 17 ARC-008 scenarios; Manager 0.5.0 และ Package Identities ที่ระบุในรายงาน |
| [UP-06.2 Local Release Review](docs/planning/LOCAL_RELEASE_REVIEW.md) | 4/4 release-tool tests; 1/1 actual snapshot install | สร้าง Release ZIP และใช้ Released Manager ใน disposable Project |
| [UP-06.3 Standardization Review](docs/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) | 7/7 release-tool tests; 1/1 relocated-store install + 1/1 rerun; 2/2 conditional-gate tests | LF source policy, retained historical identities, actual released-package install and one PM draft recipe |
| [UP-06.4 Agent Review](docs/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md) | 9/9 released-Manager Agent tests; 1/1 historical UP-06.4 walkthrough; 30/30 development targeted tests | Verified extracted Manager 0.6.0 + exact Component packages; no live AI acceptance |
| [UP-06.5 Workspace Review](docs/planning/AGENT_WORK_MANAGEMENT_REVIEW.md) | 33/33 development targeted; 11/11 released-Core suite; 2/2 walkthrough executions | Verified Core 0.2.2, Manager 0.6.0; no live AI claim |
| Historical combined regression | 61/61 passed | รอบก่อน final semantic test และ Manager 0.5.1/Release Tool additions; ไม่ใช่ผล combined regression ล่าสุด |

UP-09 จะรัน Full Regression และ Applicable Acceptance ใหม่หลัง Pilot; ไม่ถือว่า T06–08 ผ่านเพียงเพราะ Synthetic Tests ผ่าน ดู [machine-readable remediation evidence](docs/planning/UPGRADE_REMEDIATION_EVIDENCE.json) สำหรับ Package Digests และ Scenario Results

สำหรับผู้พัฒนา: ตรวจ Source Text ด้วย `python -B releases/check_source_text.py` และรันชุดทดสอบใน Compatible Isolated Python Environment ตาม [Publishing Environment Guide](publishing/README.md#environment) และ `tests/run_tests.py` โดยจัดเตรียม Dependencies ที่จำเป็นผ่านการอนุมัติก่อน ไม่ถือว่าการ Skip Test คือ Pass

## Development Roadmap

| งาน | สถานะ / ขั้นตอนถัดไป |
|---|---|
| Phase 00–05 | Foundation/Architecture working drafts; Common Contracts baseline; Core/Manager/PM/RE pilot packages |
| UP-01–06.1 | Upgrade policy, package implementation, bounded recovery และ re-acceptance; migration gates remain |
| UP-06.2 | Local Release Foundation — ดำเนินการแล้วในขอบเขต Local |
| UP-06.3 | Repository & Release Storage Standardization — ดำเนินการแล้ว |
| UP-06.4 | Project Agent & Component Management — completed local candidate release |
| UP-06.5 | Agent Work Management & Session Continuity — completed local candidate release; [review](docs/planning/AGENT_WORK_MANAGEMENT_REVIEW.md) |
| UP-07 | **In progress:** [Full Internal Dogfooding](docs/planning/INTERNAL_DOGFOODING_REVIEW.md); backup/restore and all four installs verified (UP-07.04 complete); UP-07.4 source/fixture acceptance passed (107 tests), Manager 0.7.0 local release verified (15/15 extracted tests); actual portable transition and exact Git policy verified; local shared baseline committed and history verified; actual clone verified (260/260 tracked bytes, 70/70 shared hashes); UP-07.4 same-host complete; UP-07.05 scoped draft adoption complete, real PM/RE workflows และ feedback pending |
| UP-07.1 | External Controlled Pilot — ทำคู่ขนานกับ UP-07 ได้เมื่ออนุมัติ Target/Scope |
| UP-08 | Actual Migration Acceptance — ทำก่อน Transition ที่เกี่ยวข้องทันที; หากยังไม่มีให้ทบทวนหลัง Pilot |
| UP-09 | Final Regression & Domain Acceptance |
| UP-10 | Release Readiness, trust/distribution, retention และ Owner Approval |
| Phase 06 / 09 / 10 | Software Architecture Foundation / Full SA / Expansion — หลัง PM/RE real-use feedback ตาม Roadmap |

เลข Phase เป็น ID เดิม ไม่ใช่ลำดับ Waterfall; ไม่มีวันที่ส่งมอบที่อนุมัติแล้ว ดู [Development Roadmap](docs/planning/ROADMAP.md), [Pilot Readiness](docs/planning/PILOT_READINESS.md) และ [Decision Register](docs/planning/DECISIONS.md) สำหรับรายละเอียดและสถานะการอนุมัติ

## Documentation

### Getting Started & Operations

| เอกสาร | จุดประสงค์ |
|---|---|
| [Bootstrap](bootstrap.md) | Tool-neutral entry point |
| [External Project Pilot](docs/planning/EXTERNAL_PROJECT_PILOT.md) | Fresh-install scope, approval, commands, first session, draft publishing |
| [AI Starter Prompts](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md) | Thai installation examples / English installation and session prompts |
| [Release Guide](releases/README.md) | Build, Verify, Extract, exact identities and retention limitations |
| [Local Registry](releases/LOCAL_PILOT_UP06_5_REGISTRY.json) | Exact candidate versions, source commit and digests |
| [Core](core/README.md) / [Manager](manager/README.md) | Common operating rules / supported operations and recovery |
| [Publishing](publishing/README.md) / [Installed Publishing](publishing/INSTALLED.md) | Authoring/demo and installed runtime instructions |

### Foundation & Architecture

| เอกสาร | Design Status |
|---|---|
| [Framework Foundation](docs/foundation/FOUNDATION.md) | Draft 0.2.0 |
| [Framework Architecture](docs/architecture/ARCHITECTURE.md) | Draft 0.2.0 |
| [Independent Module Architecture](docs/architecture/MODULE_ARCHITECTURE.md) | Approved design baseline 0.1.0 |
| [Module Contract](docs/architecture/MODULE_CONTRACT.md) | Accepted pilot baseline 0.1.0 (delegated) |
| [Common Information Model](docs/architecture/INFORMATION_MODEL.md) | Pilot design baseline |
| [Common Standards](docs/standards/README.md) | Pilot design baseline |
| [Cross-Module References](docs/architecture/MODULE_REFERENCES.md) | Pilot design baseline |
| [Artifact & Template Contract](docs/architecture/TEMPLATE_CONTRACT.md) | Approved design baseline 0.5.0 |
| [Document Publishing Architecture](docs/architecture/DOCUMENT_PUBLISHING.md) | Draft 0.3.0 — approved default paths |
| [Upgrade & Migration Policy](docs/architecture/UPGRADE_MIGRATION_POLICY.md) | Working design 0.1.0 — bounded implementation, conditional acceptance |

### Domain Specifications

| Domain | Foundation | Process | Artifact |
|---|---|---|---|
| PM | [Draft 0.1.0](docs/modules/project-management/FOUNDATION.md) | [Draft 0.1.0](docs/modules/project-management/PROCESS_SPECIFICATION.md) | [Approved design 0.4.0](docs/modules/project-management/ARTIFACT_SPECIFICATION.md) |
| RE | [Draft 0.1.0](docs/modules/requirement-engineering/FOUNDATION.md) | [Draft 0.1.0](docs/modules/requirement-engineering/PROCESS_SPECIFICATION.md) | [Approved design 0.4.0](docs/modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) |

[ISO Reference Mapping](docs/modules/ISO_MAPPING.md) — Draft 0.1.0, selective PM/RE mapping; ไม่ใช่เอกสารรับรองมาตรฐาน

### Planning, Reviews & Development History

| เอกสาร | ขอบเขต |
|---|---|
| [Roadmap](docs/planning/ROADMAP.md) / [Decision Register](docs/planning/DECISIONS.md) / [Pilot Readiness](docs/planning/PILOT_READINESS.md) | Current direction and gates |
| [UP-06.3 Repository Standardization Review](docs/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) | Source standards and relocated release storage |
| [UP-06.2 Local Release Review](docs/planning/LOCAL_RELEASE_REVIEW.md) | First local candidate ZIPs and verification evidence |
| [UP-06.1 Upgrade Remediation Review](docs/planning/UPGRADE_REMEDIATION_REVIEW.md) | Re-acceptance; 14/3/0 |
| [UP-06 Initial Acceptance Review](docs/planning/UPGRADE_ACCEPTANCE_REVIEW.md) | Historical 10/6/1; superseded by UP-06.1 |
| [Extended Upgrade & Recovery Review](docs/planning/EXTENDED_UPGRADE_REVIEW.md) | Historical Manager 0.4.0 / Core 0.2.1 implementation evidence |
| [Shared Publishing Package Review](docs/planning/SHARED_PUBLISHING_PACKAGE_REVIEW.md) | UP-03 historical packaging evidence |
| [Domain Package Review](docs/planning/DOMAIN_PACKAGE_REVIEW.md) | UP-02 historical package evidence |
| [Phase 02/03 Review](docs/planning/PHASE_02_03_REVIEW.md) | Historical design and synthetic tests |

---

Public GitHub Distribution เป็นเป้าหมายที่กำหนดไว้ (DEC-015) แต่ยังไม่มี Public Release Endpoint หรือ Authenticated Catalogue ที่ Framework รองรับ ชื่อย่อ AISDF และ Repository Slug อย่างเป็นทางการยังเป็นข้อเสนอ (DEC-029)
