# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ และข้อมูลของ Software Project เพื่อให้ Human และ AI ทำงานร่วมกันอย่างต่อเนื่อง โดยใช้บริบทและหลักฐานของ Project จริง เลือก Component ได้อย่างอิสระ และให้ Human ควบคุมการตัดสินใจที่สำคัญ

**สถานะ: Controlled Pilot — Verified Local Release Candidates (Windows; ยังไม่ใช่ Production Release)**

[Quick Start](#quick-start) · [Components](#available-components) · [Project Structure](#repository--project-structure) · [Current Status](#current-status) · [Roadmap](#development-roadmap) · [Documentation](#documentation)

## Framework Overview

เหมาะกับ Developer, Business Analyst, Project Manager และทีมพัฒนาซอฟต์แวร์ รวมถึงบุคคลที่ทำงานร่วมกับ AI โดยไม่ผูกกับ AI Provider, Model, IDE หรือ Development Methodology ใดเป็นพิเศษ

Framework ไม่ใช่ระบบพัฒนา Application อัตโนมัติทั้งหมด แต่เป็นชุด Context, Instructions, Artifact Contracts, Workflows และเครื่องมือสำหรับช่วย AI เข้าใจ Project วางแผน จัดการ Requirement ติดตามงาน สร้างเอกสาร และตรวจสอบความถูกต้องภายใต้ขอบเขตที่ Human อนุญาต

| ส่วน | หน้าที่ |
|---|---|
| Project Context | ระบุ Identity, Purpose, Scope, Authority, ข้อมูลอ้างอิง และ Gaps ของ Project |
| Core | กฎร่วม, Artifact Identity, Ownership, Human Approval, Agent Workflow และ Session Continuity |
| Manager | เครื่องมือภายนอกสำหรับ Context, Install, Direct Update, Trust, Status และ Transaction Recovery |
| Domain Modules | กฎ, Process และ Artifact เฉพาะ Domain ที่เลือกใช้งาน |
| Shared Infrastructure | ความสามารถสนับสนุน เช่น Document Publishing จาก Canonical Records |

### Key Principles

- **Context-first:** AI เริ่มจาก Project Context ที่ตรวจสอบได้และข้อมูลอ้างอิงที่ได้รับอนุญาต ไม่ใช้ Chat History เป็นแหล่งข้อเท็จจริงเพียงอย่างเดียว Context เป็นข้อมูล ไม่ใช่ Permission Grant
- **AI-agnostic / Tool-agnostic:** ไม่กำหนด Provider, Model, Client, IDE, MCP, Plugin หรือ Connector; ต้องใช้สิทธิ์และผลการทำงานจริง หากเข้าถึงระบบไม่ได้ให้เสนอ Manual Steps ไม่อ้างว่าดำเนินงานสำเร็จ (DEC-059)
- **Modular & Independently Versioned:** Core บังคับเฉพาะ Framework Installation; Domain และ Shared Infrastructure เลือกได้ตาม Compatibility แต่ละ Component มี Version ของตนเอง ไม่มี Unified Framework Version (DEC-018/024/025)
- **Independent Domains:** PM และ RE ไม่พึ่งพา ไม่เรียกใช้ และไม่แก้ข้อมูลของกันโดยอัตโนมัติ; Optional Artifact ID References ไม่สร้าง Dependency (DEC-034)
- **AI-managed, Human-controlled:** Human กำหนด Scope, Version, Approval และ Acceptance; AI ไม่สร้าง Requirement, Estimate, Approval หรือ Test Evidence ขึ้นเอง
- **Project-owned Data:** Canonical Markdown, Project Context และ Project Settings เป็นของ Project; Derived HTML/XLSX/DOCX ไม่ใช่แหล่งข้อมูลหลักใหม่ และ Managed Payload ต้องไม่ถูกแก้โดยตรง
- **Standards-informed:** PM/RE อ้างอิง ISO/IEC 29110-5-1-2:2025 แบบเลือกใช้และเสริมแนวทางของ Framework ไม่อ้าง Conformity หรือ Certification (DEC-040–043)

## Setup Modes

DEC-066 กำหนดสองรูปแบบการเริ่มใช้งาน โดยใช้ Project Context Contract เดียวกัน

| | Mode 01 — Project Context Only | Mode 02 — Framework with Project Context |
|---|---|---|
| เหมาะกับ | ต้องการจัดบริบทให้ AI เข้าใจ Project โดยยังไม่ใช้ Framework เต็มรูปแบบ | ต้องการกฎและ Domain Workflows ที่ติดตั้งและตรวจสอบได้ |
| Project Context | Required | Required |
| Core | ไม่ติดตั้ง | Required |
| PM, RE, Publishing | ไม่ติดตั้ง | Optional ตาม Compatibility และ Scope |
| .framework/ และ AGENTS.md | ไม่สร้างใน Mode นี้ | Managed Installation และ Project-owned Agent Entry Point ตามแผนที่อนุมัติ |
| Operator | Trusted External Manager | Trusted External Manager |

Mode 02 ใช้ Context เดิมที่ Compatible ได้ ไม่สร้างซ้ำหรือทับข้อมูลเดิมโดยอัตโนมัติ หากต้อง Create, Adopt หรือ Repair Context ต้องมี Exact Context Plan แยกต่างหากก่อนติดตั้ง Framework

รายละเอียด: [Project Context Foundation](docs/foundation/PROJECT_CONTEXT_FOUNDATION.md) · [Architecture](docs/architecture/PROJECT_CONTEXT_ARCHITECTURE.md) · [Contract](docs/architecture/PROJECT_CONTEXT_CONTRACT.md)

## Available Components

ชุด PC-05 ที่ผ่าน Scoped Local Release Acceptance ประกอบด้วยห้า Candidate Versions ใหม่และแปด Historical Versions ที่รักษา Exact Release Identity ไว้

| Component | PC-05 Version | การเลือกใช้ | ความสามารถ |
|---|---|---|---|
| [Framework Core](core/README.md) | 0.3.0 | Required ใน Mode 02 | Common Rules, Mandatory Context Contract, Artifact Conventions, Agent Workflow |
| [Framework Manager](manager/README.md) | 0.8.0 | External Operator | Context Plan/Apply/Validate, Install, Direct Update, Status, Git Check, Recovery |
| [Project Management (PM)](modules/project-management/README.md) | 0.1.2 | Optional Domain | Plan, Objective, Milestone, Task, Risk, Progress, Change; 14 Artifact Types |
| [Requirement Engineering (RE)](modules/requirement-engineering/README.md) | 0.1.2 | Optional Domain | Product Context, Needs, Specification, Requirements, Business Rules; 8 Artifact Types |
| [Document Publishing](publishing/README.md) | 0.11.1 | Optional Infrastructure | Draft HTML/XLSX/DOCX, Style Profile, Portal, Version History |

ตารางนี้เป็นภาพรวมของ Candidate Snapshot ไม่ใช่ Desired Pin Authority หรือการรับรอง Domain Workflow ทั้งหมด ให้ใช้ Exact [PC-05 Registry](releases/LOCAL_PILOT_PC05_REGISTRY.json), Package Descriptor และ Trusted Manager ตรวจ Version/Compatibility จริงเสมอ ห้ามเลือก latest หรืออัปเดต Component อื่นโดยอัตโนมัติ

## Quick Start

เส้นทางนี้อ้างอิง PC-05 ที่ Owner รับรองสำหรับ Windows Local Candidate และผล PC-06 ของ Internal Project เท่านั้น การนำไปใช้กับ Project อื่นยังต้องอนุมัติ Target, Scope, Backup/Restore และแผนเฉพาะ Operation

### 1. Prepare trusted environment

- ระบุ Absolute Path ของ Framework Repository, Target Project และ Approved Scope; เริ่มจาก Project ใหม่ที่ไม่ใช่ Production หรือสำเนาที่ใช้ทดลองได้
- เตรียม Git, Compatible Python และ Verified External Manager 0.8.0 จาก Exact Release Package ไม่ใช้ Working Source แทน Released Operator; PC-05 ทดสอบบน Windows/Python 3.13.12
- ใช้ [PC-05 Release Guide](releases/README.md#pc-05-context-required-local-candidate-dec-066), [Build Input](releases/LOCAL_PILOT_PC05_INPUT.json), [Registry](releases/LOCAL_PILOT_PC05_REGISTRY.json) และ [Trusted Anchor](releases/LOCAL_PILOT_PC05_REGISTRY.sha256)
- Release Store เริ่มต้นคือ `releases/storage/local-pilot-pc05/` หรือ Store ภายนอกที่ได้รับอนุมัติ; ZIP Store ถูก Git Ignore จึงอาจไม่อยู่ใน Clone ใหม่
- เตรียม Approved Protected External Recovery Store แยกจาก Target, Candidate และ Trusted Release Store; เก็บ Recovery Evidence เดิมและ Backup ตาม Gate ที่เกี่ยวข้อง ไม่สร้าง Store ใหม่เพื่อหลบ Pending Recovery
- Publishing เป็น Optional; ตรวจ Runtime Descriptor และ Dependencies ของ Package ที่เลือกจริงก่อนใช้งาน โดยแยกการอนุมัติ Provision/Publish ออกจากการติดตั้ง

### 2. Verify release snapshot

ตัวอย่างคำสั่ง Read-only จาก Framework Repository เมื่อ PC-05 Store มีอยู่แล้ว:

```text
python -B releases/local_release.py verify --store releases/storage/local-pilot-pc05 --registry-sha256 e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624
```

ใช้ SHA-256 จาก Trusted Anchor ที่ได้รับการยืนยันอย่างอิสระ ไม่ใช่ค่าที่ Untrusted Store รายงานเอง เมื่อ Store ไม่อยู่หรือ Verification ไม่ผ่าน ให้หยุดและเสนอแผนกู้คืน/สร้างคืนจาก Exact Reviewed Input ตาม Release Guide ห้ามเขียนทับ Snapshot เดิม หรือ Normalize Historical Release Bytes

Extract Package ที่เลือกไปยัง Staging Directory ใหม่ภายนอก Target และ Store หลังได้รับอนุญาต สำหรับ Existing Installation ที่มี Historical Pins ให้ใช้ Registry/Anchor เพิ่มเติมตาม Exact Compatibility Plan

### 3. Start with AI

ใช้ Prompt ต่อไปนี้เป็น Intent Template ใน AI Environment ที่มีสิทธิ์และเครื่องมือจริง ไม่ใช่คำสั่งที่อนุมัติ Apply โดยอัตโนมัติ

```text
ใช้ AI-Assisted Software Development Framework สำหรับ Controlled Pilot

Trusted Framework checkout: [absolute path]
Verified release store / trusted anchors: [approved paths and identities]
External Manager / recovery store: [approved paths]
Target Project: [absolute path]
Setup mode: [01 Project Context Only / 02 Framework with Project Context]
Selected components (Mode 02 only): [Core 0.3.0 + optional PM/RE 0.1.2 / Publishing 0.11.1]

อ่าน Release Guide, Project Context Contract และ Setup Starter Prompts
จาก Trusted Checkout/Verified Package; ตรวจ Actual Target, Permissions,
Existing Context, Managed State, Trust, Compatibility และ Backup/Restore
แบบ Read-only ก่อน

Mode 01: เสนอ Exact Context Plan, รออนุมัติ Digest, Apply และ Validate
โดยไม่ติดตั้ง Framework, Core, Modules หรือสร้าง AGENTS.md
Mode 02: Reuse Context ที่ Compatible หรือเสนอ Create/Repair Plan แยก
จากนั้นเสนอ Exact Package Plan ทีละ Component เริ่มจาก Core สำหรับ
Fresh Install; Existing Upgrade ต้องตรวจ Transition/Consumer Order จริง
แสดง Scope, Before/After Identity, Limitations, Recovery และ planDigest
รอ Human อนุมัติแต่ละแผนก่อน Apply และตรวจผลหลังทุก Operation

ห้ามใช้ latest, เปลี่ยน Application, Migration, Provision Dependencies,
Publish, Commit หรือ Push โดยไม่ได้รับอนุญาตแยก
หากพบ Drift, Conflict, Pending Recovery หรือ Unverified Trust ให้หยุด
หากเข้าถึงไฟล์หรือรันคำสั่งไม่ได้ ให้รายงานข้อจำกัดและ Manual Steps
ห้ามอ้างผลสำเร็จโดยไม่มีหลักฐานจริง
```

อ่าน [Bootstrap](bootstrap.md) และ [สอง Setup Starter Prompts](core/context/prompts/SETUP.md) สำหรับรูปแบบ Intent เพิ่มเติม; เอกสารต้นฉบับมีคำอธิบาย Source Candidate ให้ใช้หลักฐาน PC-05/PC-06 และ Verified Released Package เป็นตัวตัดสินสถานะปัจจุบัน ไม่ใช้คำอธิบายจากรุ่นเก่าแทน Contract ที่ติดตั้งจริง

### 4. Plan, approve and verify

```text
Verify trust and inspect target
    -> Context plan -> Human approval -> Context apply / validate
    -> [Mode 01: finish with verified Context]
    -> [Mode 02: exact component plan -> approval -> apply -> status]
    -> Repeat for each individually selected compatible component
```

ใช้คำสั่ง `context-plan`, `context-apply`, `context-validate`, `plan`, `apply`, `status` และ `git-check` ตาม [Manager Guide](manager/README.md) ของ Exact Verified Operator พร้อม Recovery Store, Registry/Anchor และ Approved Plan Digest ตามที่คำสั่งนั้นกำหนด ตรวจ Exit Code และผลจริง ห้ามนำ Digest จากแผนอื่นมาใช้แทนหรือใช้ Internal Test API เพื่อข้าม Gate

### 5. Work with an installed Framework

ก่อนเริ่มงานใหม่หรือ Resume Session ให้ยืนยัน Target/HEAD/Authority และ Trusted Manager Status; ต้องได้ Readiness ready, Managed Integrity verified, Provenance verified-local-release, Context pass และ Recovery none-observed ก่อนงานเขียนที่พึ่งพา Framework

อ่าน Installed Core Context Contract, Minimum Context และ Authorized Always Entries ก่อนเลือก On-demand Entries ที่เกี่ยวข้อง; Explicit Entries อ่านเมื่อได้รับอนุญาต ไม่โหลด Archived Entries อัตโนมัติ จากนั้นอ่าน Installed Core Rules และ Domain AI/Rules/Artifact/Process/Validation ที่เกี่ยวข้อง บันทึกหลักฐานและ Gaps ตามงานจริง ไม่สร้างตัวอย่างให้เป็นข้อมูลจริง

การ Publish ต้องได้รับอนุมัติแยก Validate Canonical Input และ Runtime แล้วตรวจ Derived Outputs จริง การติดตั้งไม่เท่ากับการสร้าง Record หรือการ Publish

## Repository & Project Structure

### Framework source repository

```text
/
├── README.md, AGENTS.md, bootstrap.md
├── core/                      # Core development source
├── manager/                   # External Manager development source
├── modules/                   # Independent Domain source packages
├── publishing/                # Shared Publishing source
├── docs/                      # Product design, specifications, roadmap, evidence
├── tests/                     # Automated tests
├── releases/
│   ├── local_release.py       # Build / Verify / Extract
│   ├── check_source_text.py   # UTF-8/LF validation
│   ├── LOCAL_PILOT_PC05_*     # Current reviewed input/catalogue/anchor
│   ├── LOCAL_PILOT_UP074_*    # Retained historical metadata
│   ├── manifests/             # Tracked release metadata
│   └── storage/               # Local snapshots and ZIPs (Git ignored)
├── project-context/           # This repository's own Project Context
├── .framework/                # This repository's tracked installed Framework
├── documents/                 # This repository's Project records and derived outputs
└── .workspace/                # Disposable local working data (Git ignored)
```

Repository นี้มีสองบทบาท: พัฒนา Framework จาก Source และใช้ Verified Installed Framework บริหาร Project ของตัวเอง (Internal Dogfooding) ห้ามสับสนระหว่าง Development Source, Release Package, Installed Payload และ Canonical Project Data

Git เก็บ Release Metadata และ Tracked Source/Payload ไม่เก็บ Operational ZIP Store ทั้งหมด; เก็บ Exact Historical Snapshots และ Recovery Evidence แยกตามขอบเขตที่อนุมัติ Source Text ใช้ UTF-8/LF (CRLF สำหรับ .bat/.cmd หากมี) ไม่ Normalize Existing Released Bytes (DEC-060/061)

### Consuming Project

Mode 01 มีเพียง Project-owned `project-context/` โดยไม่สร้าง Framework Installation ส่วน Mode 02 ตัวอย่างต่อไปนี้แสดง Project ที่เลือก PM, RE และ Publishing

```text
<project>/
├── <existing application files and settings>
├── AGENTS.md                  # Project-owned agent entry; preserve existing instructions
├── project-context/
│   ├── README.md              # Context entry point
│   ├── context.json           # Context index, contract and origin
│   ├── project.md             # Identity, purpose and scope
│   └── <optional context files>
├── .framework/
│   ├── core/
│   ├── modules/
│   │   ├── project-management/
│   │   └── requirement-engineering/
│   ├── infrastructure/document-publishing/
│   ├── templates/             # Optional Project-owned settings
│   ├── transactions/          # Local managed transaction evidence where applicable
│   ├── manifest.json          # Desired component pins
│   └── framework.lock.json    # Installed identities and hashes
├── documents/
│   ├── markdown/<module-id>/records/
│   ├── generated/<module-id>/
│   ├── versions/
│   ├── index.html
│   └── version.html
└── .workspace/                # Optional local/resumable work data
```

External Manager, Trusted Registry Store, Candidate Staging และ External Recovery Store อยู่แยกจาก Target ตาม Contract; ตัวอย่างไม่ได้หมายความว่าทุก Directory หรือ Artifact จะถูกสร้างทันทีเมื่อ Install สำเร็จ

### This repository's Project Context

| File | หน้าที่ |
|---|---|
| [README.md](project-context/README.md) | Context Entry Point |
| [context.json](project-context/context.json) | Context Index และ Trusted Contract Origin |
| [project.md](project-context/project.md) | Identity, Purpose, Authority และ Operating Boundaries |
| [framework-profile.md](project-context/framework-profile.md) | Native On-demand Context สำหรับ Manager, Trust, Verification และ Recovery |

`project-context/` เป็น Live Project Context เพียงแห่งเดียว; ไฟล์ Context และ Framework Profile เดิมใน `docs/project/` ถูก Consolidate แล้ว รายงานเก่ายังอ้างถึงตำแหน่งเดิมตามประวัติ โปรดใช้ [Framework Profile](project-context/framework-profile.md) สำหรับ Operator Guidance ปัจจุบัน

### Backup & recovery

Manager มี Scoped Transaction Backup, Restore Rehearsal และ Explicit Recovery สำหรับ Affected State; ไม่ใช่ Full Project Disaster Recovery. Tracked Installation ช่วยเก็บ Shared State ใน Git แต่ไม่ได้เก็บ Untracked/Ignored Files, External Release Stores หรือ Recovery Journals

[Git-first Backup Proposal](docs/planning/GIT_FIRST_BACKUP_PROPOSAL.md) เสนอสามระดับ: Manager Transaction Backup, Dedicated Git Backup Branch และ Independent Backup/Restore ตามความเสี่ยง เป็นข้อเสนอสำหรับ UP-08 ยังไม่ใช่ Feature หรือ Approved Policy ใหม่ และไม่ยกเลิก Backup/Restore Gate เดิม Local Branch ไม่ใช่สำเนาอิสระจาก Disk ต้นทาง ห้าม Reset หรือ Checkout เพื่อข้าม Pending Manager Recovery

## Current Status

สถานะตามหลักฐานที่บันทึกถึง 2026-12-03; ไม่ใช่ผล Live Verification ทุกครั้งที่เปิด README

| Workstream | สถานะ |
|---|---|
| Foundation & Architecture | Working Design References; Foundation และ Parent Architecture ยังเป็น Draft |
| UP-06.1 Upgrade Remediation | 14 Pass / 3 Unverified / 0 Fail (17 Historical Acceptance Scenarios) |
| UP-06.2–06.5 | Local Release Foundation, Repository Standardization, Agent Entry Point และ Work Management ผ่านในขอบเขต Candidate ของแต่ละรอบ |
| UP-07.4 Tracked Installation | Same-host portability acceptance ผ่าน |
| UP-07.05 Internal Adoption | Scoped Draft Adoption; 9 PM และ 11 RE Canonical Records |
| PC-01–03 Context Design | Working drafts; รายละเอียดสถานะการ Review ตาม Roadmap |
| PC-04 Source Acceptance | Owner accepted scoped source acceptance และข้อจำกัด |
| PC-05 Release Acceptance | Completed; Owner accepted PC-R01–09 และ Exact PC-REV-013 |
| PC-06 Internal Context Adoption | Completed; Actual trusted Context, four verified component upgrades, 79 shared files, 20 canonical records preserved |
| UP-07.06 PM Real-use | Next task; ต้องมี Scope/Authorization แยก |
| UP-07.1 External Pilot | Historical guide/preparation available; รออนุมัติ Target, Scope และ Actual Pilot |
| Public / Production Release | ยังไม่พร้อม |

Internal installation ปัจจุบันใช้ Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1 และ External Manager 0.8.0; Desired Pins และ Observed Identity ให้ตรวจจาก [Manifest](.framework/manifest.json), [Lock](.framework/framework.lock.json) และ Trusted Manager ไม่ใช้ README เป็น Pin Authority

Actual PC-T15 scoped PM/RE Context use ผ่าน แต่ไม่ใช่ Full Domain Workflow Acceptance. Optional Actual-record Publishing validation ยัง Blocked ด้วย `Invalid priority` จากค่า Priority ที่ยังไม่กำหนด; ไม่เดาค่าเพื่อให้ Validate ผ่าน

## Supported Features & Limitations

| ความสามารถ | ขอบเขตที่รองรับจริง |
|---|---|
| Project Context | Minimum Context, Trusted Contract, Exact Create/Update/Repair Plan และ Context Gate |
| Install / Direct Update | Exact pins, one component per approved operation, declared compatible transitions, payload integrity |
| Backup / Recovery | Affected-state backup, restore rehearsal, transaction journal, scoped recovery; preserve independently created Context during managed recovery |
| Local Releases | Exact-version Registry, deterministic ZIP, file/payload/archive/manifest SHA-256 และ verified extraction; 13 retained candidate version identities ใน PC-05 |
| PM / RE | Independent artifact templates, draft workflows, ownership and reference-only associations |
| Draft Publishing | 5 recipes: PM Project Plan, Roadmap, Task Register; RE Specification, Requirement Register. HTML/XLSX/DOCX, style, timeline, register controls, rich narrative และ Mermaid PNG เมื่อ Runtime รองรับ |
| Presentation / History | Framework default + explicit Project override, relative links, per-version history, freshness; Required Diagram failure ไม่ promote current generation |

ข้อจำกัดสำคัญ:

- UPG-T06 Configuration, T07 Artifact Schema และ T08 Directory/Layout migrations ยังไม่ผ่าน Actual Transition Acceptance; Supported Manager CLI Block การดำเนินงานดังกล่าว ไม่มี CLI Waiver
- Full PM/RE Domain Acceptance, Formal Lifecycle/Issued Automation, Word/Excel GUI/Print Visual QA และ Independent Live AI Session ยังไม่ครบ
- Windows Local Pilot ไม่รับรอง Linux/macOS, Hostile-host Security, Physical Power-loss หรือ Whole-project Recovery; ต้องรักษา Single Writer และ Backup/Restore ตาม Gate
- Fresh Publishing Install เป็น Payload-only; ต้อง Verify Runtime จริง และ Publish แยก; ไม่รองรับ Export ทุก Artifact Type
- ยังไม่มี Public Release, Signed Provenance, Remote Discovery/Registry หรือ General Downgrade/Uninstall; ไม่มี Automatic Latest, Arbitrary Migration Script หรือ Implicit Cross-domain Writes

## Validation & Acceptance

ผลด้านล่างอ้างถึงการตรวจตาม Scope และ Exact Release ในแต่ละรอบ ไม่ใช่การรัน Test ใหม่หรือรับรองทุก Environment

| Evidence | ผลที่บันทึก |
|---|---|
| [PC-04 Final Source Acceptance](docs/planning/PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) | 246 methods: 245 passed, 1 environmental symlink-permission skip, 0 failures |
| [PC-05 Extracted Release Review](docs/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) | PC-R01–09 scoped pass; 13 verified extractions / 174 files; 18 focused source regression methods passed; five publishing recipes / 15 draft outputs in disposable fixtures |
| [PC-06 Actual Adoption Review](docs/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) | Actual independent backup/restore; ready trusted Context and four component transitions; 79 shared files; 20 canonical records preserved; scoped PC-T15 pass |
| [UP-07.4 Clone Review](docs/planning/TRACKED_INSTALLATION_CLONE_REVIEW.md) | Historical same-host portability: 260 tracked bytes checks / 70 shared hashes |
| [UP-06.1 Remediation Review](docs/planning/UPGRADE_REMEDIATION_REVIEW.md) | Historical 14 pass / 3 unverified / 0 fail; 43 automated checks |

PC-04 environmental skip และ independent live AI/cross-platform limitations ยังไม่ถือว่าผ่านการทดสอบ; PC-05 fixture publishing ไม่ใช่การ Publish จาก Actual Project Records. UP-09 จะประเมิน Combined Regression และ Applicable Acceptance ใหม่

## Development Roadmap

| Workstream | ทิศทาง |
|---|---|
| Phase 00–05 | Foundation/Architecture, Common Contracts, Core/Manager/PM/RE Pilot |
| UP-01–06.5 | Upgrade, Recovery, Local Release, Repository Standardization และ Agent Work Management |
| UP-07 / PC-01–06 | Internal Dogfooding in progress; Context engineering/adoption prerequisites complete within accepted scope |
| UP-07.06–.10 | PM real-use, RE real-use, Agent continuity, draft publishing และ Owner feedback/acceptance; แยก Scope/Approval ของแต่ละงาน |
| UP-07.1 | Separately approved External Controlled Pilot |
| UP-08 | Actual Migration Acceptance T06–08 เมื่อมี Transition ที่เกี่ยวข้อง; ทบทวน [Git-first Backup Proposal](docs/planning/GIT_FIRST_BACKUP_PROPOSAL.md) |
| UP-09 | Final Regression & Domain Acceptance |
| UP-10 | Release Readiness, trust/distribution, retention และ Owner Approval |
| Phase 06 / 09 / 10 | Software Architecture Foundation / Full SA / Expansion หลัง PM/RE Feedback |

Roadmap เป็น High-level Sequence ไม่ใช่ Delivery Calendar หรือ Approval Grant; รายละเอียดงาน Internal Scope ใช้ [PLN-001](documents/markdown/project-management/records/plans/PLN-001.md) เป็น Canonical PM Plan และ [Roadmap](docs/planning/ROADMAP.md), [Decisions](docs/planning/DECISIONS.md) เป็นแหล่งกำหนดทิศทางและ Gate

## Documentation

### Start here

| เอกสาร | จุดประสงค์ |
|---|---|
| [AGENTS.md](AGENTS.md) | เริ่ม/Resume Session เพื่อพัฒนา Repository นี้; อ่าน Source Rules และแยก Consuming Work |
| [Project Context](project-context/README.md) / [Framework Profile](project-context/framework-profile.md) | Context และ Verified Operator Guidance ของ Internal Project |
| [Bootstrap](bootstrap.md) / [Setup Prompts](core/context/prompts/SETUP.md) | สอง Setup Modes และ Intent Templates |
| [Release Guide](releases/README.md) / [PC-05 Registry](releases/LOCAL_PILOT_PC05_REGISTRY.json) | Exact Local Releases, Build/Verify/Extract |
| [Core](core/README.md) / [Manager](manager/README.md) | Source Rules, CLI, Compatibility และ Recovery |
| [Publishing](publishing/README.md) / [Installed Publishing](publishing/INSTALLED.md) | Authoring, Runtime, Draft Publishing |
| [External Pilot Guide](docs/planning/EXTERNAL_PROJECT_PILOT.md) / [AI Prompts](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md) | Historical UP-06.5/Manager 0.6.0 walkthrough; ใช้เฉพาะ Legacy Scope ที่อนุมัติ ไม่ใช่ Setup Instructions สำหรับ PC-05 |

### Foundation & Architecture

| เอกสาร | ขอบเขต |
|---|---|
| [Framework Foundation](docs/foundation/FOUNDATION.md) / [Framework Architecture](docs/architecture/ARCHITECTURE.md) | Parent Working Design |
| [Independent Module Architecture](docs/architecture/MODULE_ARCHITECTURE.md) / [Module Contract](docs/architecture/MODULE_CONTRACT.md) | Component Boundaries, Compatibility และ Ownership |
| [Common Information Model](docs/architecture/INFORMATION_MODEL.md) / [Common Standards](docs/standards/README.md) / [Cross-Module References](docs/architecture/MODULE_REFERENCES.md) | Information, Artifact Identity และ References |
| [Context Foundation](docs/foundation/PROJECT_CONTEXT_FOUNDATION.md) / [Context Architecture](docs/architecture/PROJECT_CONTEXT_ARCHITECTURE.md) / [Context Contract](docs/architecture/PROJECT_CONTEXT_CONTRACT.md) | Context-first Design และ Schema |
| [Artifact & Template Contract](docs/architecture/TEMPLATE_CONTRACT.md) / [Publishing Architecture](docs/architecture/DOCUMENT_PUBLISHING.md) | Canonical Data และ Derived Output |
| [Upgrade & Migration Policy](docs/architecture/UPGRADE_MIGRATION_POLICY.md) | Transition, Backup, Restore และ Acceptance Gates |

### Domain Specifications

| Domain | Foundation | Process | Artifact |
|---|---|---|---|
| PM | [Foundation](docs/modules/project-management/FOUNDATION.md) | [Process](docs/modules/project-management/PROCESS_SPECIFICATION.md) | [Artifact Specification](docs/modules/project-management/ARTIFACT_SPECIFICATION.md) |
| RE | [Foundation](docs/modules/requirement-engineering/FOUNDATION.md) | [Process](docs/modules/requirement-engineering/PROCESS_SPECIFICATION.md) | [Artifact Specification](docs/modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) |

[ISO Reference Mapping](docs/modules/ISO_MAPPING.md) — Selective PM/RE mapping, ไม่ใช่เอกสารรับรองมาตรฐาน

### Planning, Reviews & Historical References

| เอกสาร | จุดประสงค์ |
|---|---|
| [Roadmap](docs/planning/ROADMAP.md) / [Decision Register](docs/planning/DECISIONS.md) / [Pilot Readiness](docs/planning/PILOT_READINESS.md) | Current direction and gates |
| [Git-first Backup Proposal](docs/planning/GIT_FIRST_BACKUP_PROPOSAL.md) | UP-08 design review |
| [PC-04](docs/planning/PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) / [PC-05](docs/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) / [PC-06](docs/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) | Current scoped acceptance chain |
| [Internal Dogfooding](docs/planning/INTERNAL_DOGFOODING_REVIEW.md) / [UP-07.05 Review](docs/planning/INTERNAL_DOGFOODING_ADOPTION_REVIEW.md) | Historical baseline and actual draft adoption |
| [Tracked Installation Design](docs/planning/TRACKED_INSTALLATION_DESIGN.md) / [Release Review](docs/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md) / [Clone Review](docs/planning/TRACKED_INSTALLATION_CLONE_REVIEW.md) | UP-07.4 portability evidence |
| [Agent Entry Point](docs/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md) / [Agent Work Management](docs/planning/AGENT_WORK_MANAGEMENT_REVIEW.md) | UP-06.4/06.5 historical candidate reviews |
| [Repository Standardization](docs/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) / [Local Release](docs/planning/LOCAL_RELEASE_REVIEW.md) | UP-06.3/06.2 historical reviews |
| [Upgrade Remediation](docs/planning/UPGRADE_REMEDIATION_REVIEW.md) / [Initial Acceptance](docs/planning/UPGRADE_ACCEPTANCE_REVIEW.md) / [Extended Upgrade](docs/planning/EXTENDED_UPGRADE_REVIEW.md) | Historical recovery and upgrade evidence |
| [Shared Publishing Package](docs/planning/SHARED_PUBLISHING_PACKAGE_REVIEW.md) / [Domain Package](docs/planning/DOMAIN_PACKAGE_REVIEW.md) / [Phase 02/03](docs/planning/PHASE_02_03_REVIEW.md) | Historical packaging and design evidence |
| [Historical UP-06.5 Registry](releases/LOCAL_PILOT_UP06_5_REGISTRY.json) / [UP-07.4 Registry](releases/LOCAL_PILOT_UP074_REGISTRY.json) | Exact retained historical release identities |

สำหรับผู้พัฒนา: อ่าน [AGENTS.md](AGENTS.md) ก่อนเขียน Source, ตรวจ Source Text ด้วย `python -B releases/check_source_text.py` และทดสอบตาม `tests/run_tests.py` ใน Compatible Isolated Environment ตาม [Publishing Environment Guide](publishing/README.md#environment) เมื่อได้รับอนุญาต ไม่ใช้ Source Packages แทน Installed Framework

---

Public GitHub Distribution เป็นเป้าหมาย (DEC-015) แต่ยังไม่มี Public Release Endpoint หรือ Authenticated Catalogue ที่ Framework รองรับ ชื่อย่อ AISDF และ Official Repository Slug ยังเป็นข้อเสนอ (DEC-029)
