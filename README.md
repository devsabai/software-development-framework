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
| Manager | เครื่องมือจัดการ Framework แยก Version จาก Installed Payload โดย 0.9.0 ใช้ Project-local Storage |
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
| Operator | Trusted Project-local Manager | Trusted Project-local Manager |

Mode 02 ใช้ Context เดิมที่ Compatible ได้ ไม่สร้างซ้ำหรือทับข้อมูลเดิมโดยอัตโนมัติ การ Create Context ใหม่ยังใช้ Exact Context Plan ภายใต้การอนุมัติขอบเขตครั้งเดียว (DEC-069); การ Adopt หรือ Repair ข้อมูลเดิมที่ผิดเงื่อนไขต้องพิจารณาและอนุมัติแยก

รายละเอียด: [Project Context Foundation](project-context/foundation/PROJECT_CONTEXT_FOUNDATION.md) · [Architecture](project-context/architecture/PROJECT_CONTEXT_ARCHITECTURE.md) · [Contract](project-context/architecture/PROJECT_CONTEXT_CONTRACT.md)

## Available Components

Manager 0.10.0 เป็น [Git-native regular-file Windows Controlled Pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.10.0) ที่ผ่าน Remote Git Acceptance ส่วน 0.9.0 เป็น Historical Pre-release ที่พบ Hard Link Permission Incident ใน Clinic One. Component เดิมจาก PC-05 รักษา Exact Release Identity ไว้

| Component | Project-local Pilot Version | การเลือกใช้ | ความสามารถ |
|---|---|---|---|
| [Framework Core](core/README.md) | 0.3.0 | Required ใน Mode 02 | Common Rules, Mandatory Context Contract, Artifact Conventions, Agent Workflow |
| [Framework Manager](manager/README.md) | 0.10.0 | Git-native Project-local Operator | Context Plan/Apply/Validate, Install, Direct Update, Status, Git Check, Recovery |
| [Project Management (PM)](modules/project-management/README.md) | 0.1.2 | Optional Domain | Plan, Objective, Milestone, Task, Risk, Progress, Change; 14 Artifact Types |
| [Requirement Engineering (RE)](modules/requirement-engineering/README.md) | 0.1.2 | Optional Domain | Product Context, Needs, Specification, Requirements, Business Rules; 8 Artifact Types |
| [Document Publishing](publishing/README.md) | 0.11.1 | Optional Infrastructure | Draft HTML/XLSX/DOCX, Style Profile, Portal, Version History |

ตารางนี้เป็นภาพรวมของ Controlled Pre-release Snapshot ไม่ใช่ Desired Pin Authority หรือการรับรอง Domain Workflow ทั้งหมด ให้ใช้ Exact Git distribution และ retained registry ที่ได้รับการตรวจรับสำหรับ 0.10.0, Package Descriptor และ Trusted Manager ตรวจ Version/Compatibility จริงเสมอ ห้ามเลือก latest หรืออัปเดต Component อื่นโดยอัตโนมัติ

## Quick Start

**New Project-local installation policy:** all Framework operational files must be within the authorized Project, under `.framework-manager/`. No new sibling directories or external storage. Manager 0.10.0 is the [verified Git-native Windows controlled pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.10.0). Do not fall back to Manager 0.9.0 after the Clinic One hard-link incident. No hard links, symbolic links or junctions. Verify exact Git identities and obtain target-specific approval before preparation/apply. See [Project-local architecture](project-context/architecture/PROJECT_LOCAL_MANAGEMENT.md). Historical PC-05 instructions are evidence only, not a fallback for new installation.

เริ่มจากการวาง Bootstrap Prompt ใน AI Session ของ Project เป้าหมายได้ทันที ไม่ต้องกรอก Framework Path, Version, Registry Hash หรือ Recovery Store เอง ให้ AI ตรวจสอบและเสนอข้อมูลเหล่านี้ตาม Repository และ Environment จริง

**One-selection setup (DEC-069):** AI ตรวจสอบ Project เดิมก่อน แล้วเลือก Install หรือ Update/Extend จากสถานะจริงโดยอัตโนมัติ แสดง Target, Exact Release, Mode และ Module ที่เลือกได้ในคำถามเดียว เมื่อ Human เลือกตามคำถามที่ระบุขอบเขตการอนุมัติชัดเจน AI ดำเนินการต่อได้เลยโดยไม่ต้องถามทุกขั้นตอน ยังใช้ Exact Plan Digest และตรวจสอบผลแต่ละ Operation; ถ้ามี Recovery ค้างหรือข้อยกเว้นต้องหยุดและขออนุมัติเฉพาะเรื่องนั้น ดู [Setup Workflow](project-context/architecture/SETUP_WORKFLOW.md).

### 1. Copy the Bootstrap Prompt

```text
ผมต้องการนำ AI-Assisted Software Development Framework มาใช้กับ Project ปัจจุบัน

Framework Repository:
https://github.com/sarankon/software-development-framework

เข้าถึง Repository แล้วอ่าน README.md และ bootstrap.md เพื่อเรียนรู้
Installation Workflow และ Release ที่ได้รับอนุมัติจาก Framework

ตรวจสอบ Project ปัจจุบันแบบ Read-only
ถ้ายังไม่มี Framework ให้ Install; ถ้ามีที่ตรวจสอบได้ให้ Update/Extend
แสดง Target, Release, Mode 1/2 และ Module ที่เลือกได้ในคำถามเดียว
ระบุว่าการเลือกเป็นการอนุมัติขอบเขต Setup ที่แสดง
เมื่อผมตอบ ให้ดำเนินการจนเสร็จโดยไม่ถามอนุมัติแต่ละขั้นตอน
ใช้ Exact Plan Digest และตรวจผลจริงทุก Operation
ใช้พื้นที่ทั้งหมดภายใน Project เท่านั้น ไม่ใช้ ZIP หรือ Filesystem Links
รักษา Context, Application และ Module เดิมที่ไม่ได้เลือก
หากพบ Recovery ค้าง, Drift, Trust ไม่ผ่าน, Update ไม่รองรับ
หรือมีงานนอกขอบเขต ให้หยุดและขออนุมัติเฉพาะข้อยกเว้น
```

Prompt นี้เริ่ม Discovery เท่านั้น การตอบเลือก Mode และ Module ต่อคำถามที่ระบุขอบเขตและผลของการอนุมัติอย่างชัดเจน คือการอนุมัติ Setup ครั้งเดียว ไม่ใช่การอนุมัติ Recovery, Migration หรือการแก้ข้อมูลนอกขอบเขต

### 2. AI discovers the Framework and Project

- ใช้ [Framework Repository](https://github.com/sarankon/software-development-framework) เป็น Discovery Entry Point แล้วอ่าน [Bootstrap](bootstrap.md), [Release Guide](releases/README.md) และใช้ Bootstrap 0.10 เป็นเส้นทางหลัก; [Setup Prompts](core/context/prompts/SETUP.md) ของ Core 0.3.0 มีตัวอย่าง Storage รุ่นเดิม ห้ามใช้ขัดกับ Project-local policy
- อ่าน Repository ผ่านช่องทาง Read-only ที่ได้รับอนุญาต ไม่สร้าง Checkout ภายนอก Project และไม่ Clone Framework Source เข้า Target
- ตรวจ Absolute Path, Existing Context, Git/Backup, Managed State, Runtime, Permissions และ Recovery Evidence จาก Environment จริง ห้ามเดา Path หรือแก้ไข Application
- AI จำแนก Fresh Install, Context-only Reuse หรือ Verified Update/Extend จากสถานะจริง และเสนอ Mode 01/02 พร้อม Compatible Components, Installed/Target Versions, Exact Release Identities และขอบเขตในคำถามเดียว Human เลือก Mode 2 + PM/RE/Publishing (เลือกหลายรายการหรือ Core only ได้) หรือ Mode 1; ตอบแล้วดำเนินการได้ภายในขอบเขตที่แจ้ง

### 3. AI prepares verified releases

Manager 0.10.0 is published and remote Git acceptance passed 5/5. Use [Bootstrap](bootstrap.md), [Git-native design](project-context/architecture/GIT_NATIVE_DISTRIBUTION.md) and [exact release identities](project-context/planning/PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md). Stop on unverified identity, unsupported capability or missing target-specific approval.

- Fetch only the approved Git commit into a separate bare repository under .framework-manager/releases/<snapshot>/repository, verify exact catalogue/registry and regular blobs with the trusted release tool, then materialize selected regular files into packages/. No ZIP or checkout.
- The Manager runs from .framework-manager/bin/0.10.0/. Context candidates are under staging/; recovery/ is the fixed target-bound recovery store. All operational data stays within the target, never a sibling.
- Preserve approval and backup/restore gates, Git policy, original data and historical recovery evidence. Do not replace a pending recovery store, run working-source code or use automatic latest.
- PC-05/0.8.0 remains historical evidence for previously authorized operations only ([remote distribution review](project-context/planning/PC05_REMOTE_DISTRIBUTION_REVIEW.md)); do not use it for a new install.

### 4. Execute and verify

```text
Read-only discovery -> Install / Update / Reuse classification
    -> One mode/module selection + bounded Human authorization
    -> Prepare/verify exact Git release and required local policies
    -> Create missing Context (exact checked plan) or reuse valid Context
    -> [Mode 01: finish with verified Context]
    -> [Mode 02: Core, then selected compatible components]
    -> Each: plan -> scope check -> exact digest apply -> status
    -> Final verification and summary; ask again only on exception
```

ใช้คำสั่ง `context-plan`, `context-apply`, `context-validate`, `plan`, `apply`, `status` และ `git-check` ตาม [Manager Guide](manager/README.md) ของ Exact Verified Operator พร้อม Recovery Store, Registry/Anchor และ Exact Plan Digest ตามที่คำสั่งนั้นกำหนด AI ตรวจแผนกับขอบเขตที่ Human อนุมัติครั้งเดียวและบันทึกผล ไม่อ้างว่า Human อนุมัติแต่ละ Digest โดยตรง ตรวจ Exit Code และผลจริง ห้ามนำ Digest จากแผนอื่นมาใช้แทนหรือใช้ Internal Test API เพื่อข้าม Gate. หากพบ Recovery/Drift/Unsupported Transition ให้หยุด ไม่ติดตั้งทับ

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
├── tests/                     # Automated tests
├── releases/
│   ├── local_release.py       # Build / Verify / Extract
│   ├── check_source_text.py   # UTF-8/LF validation
│   ├── LOCAL_PILOT_PC05_*     # Current reviewed input/catalogue/anchor
│   ├── LOCAL_PILOT_UP074_*    # Retained historical metadata
│   ├── manifests/             # Tracked release metadata
│   └── storage/               # Local snapshots and ZIPs (Git ignored)
├── project-context/           # Central Project Knowledge and Context
│   ├── foundation/
│   ├── architecture/          # Design, contracts, schemas and examples
│   ├── modules/               # Product authoring specifications
│   ├── planning/              # Decisions, roadmap and evidence
│   └── standards/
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
│   ├── manifest.json          # Desired component pins
│   └── framework.lock.json    # Installed identities and hashes
├── .framework-manager/       # Git-ignored Project-local operations
│   ├── bin/0.10.0/
│   ├── releases/<snapshot>/repository/
│   ├── packages/
│   ├── staging/
│   ├── transactions/
│   └── recovery/
├── documents/
│   ├── markdown/<module-id>/records/
│   ├── generated/<module-id>/
│   ├── versions/
│   ├── index.html
│   └── version.html
└── .workspace/                # Optional local/resumable work data
```

สำหรับการติดตั้งใหม่ตาม Project-local policy: Manager, Registry, Packages, Candidate Staging, Recovery และ Transaction อยู่ภายใน `.framework-manager/` ของ Target; ไม่สร้าง sibling folders. PC-05 เดิมใช้ external resources และต้องรักษาหลักฐานเดิมไว้. ตัวอย่างไม่ได้หมายความว่าทุก Directory หรือ Artifact จะถูกสร้างทันทีเมื่อ Install สำเร็จ

### This repository's Project Context

| File | หน้าที่ |
|---|---|
| [README.md](project-context/README.md) | Context Entry Point |
| [context.json](project-context/context.json) | Context Index และ Trusted Contract Origin |
| [project.md](project-context/project.md) | Identity, Purpose, Authority และ Operating Boundaries |
| [framework-profile.md](project-context/framework-profile.md) | Native On-demand Context สำหรับ Manager, Trust, Verification และ Recovery |

`project-context/` เป็นศูนย์กลาง Project Knowledge รวม Foundation, Architecture, Module Specifications, Planning และ Standards; ไฟล์ Context และ Framework Profile เดิมใน `docs/project/` ถูก Consolidate แล้ว รายงานเก่ายังอ้างถึงตำแหน่งเดิมตามประวัติ โปรดใช้ [Framework Profile](project-context/framework-profile.md) สำหรับ Operator Guidance ปัจจุบัน

### Backup & recovery

Manager มี Scoped Transaction Backup, Restore Rehearsal และ Explicit Recovery สำหรับ Affected State; ไม่ใช่ Full Project Disaster Recovery. Tracked Installation ช่วยเก็บ Shared State ใน Git แต่ไม่ได้เก็บ Untracked/Ignored Files, External Release Stores หรือ Recovery Journals

[Git-first Backup Proposal](project-context/planning/GIT_FIRST_BACKUP_PROPOSAL.md) เสนอสามระดับ: Manager Transaction Backup, Dedicated Git Backup Branch และ Independent Backup/Restore ตามความเสี่ยง เป็นข้อเสนอสำหรับ UP-08 ยังไม่ใช่ Feature หรือ Approved Policy ใหม่ และไม่ยกเลิก Backup/Restore Gate เดิม Local Branch ไม่ใช่สำเนาอิสระจาก Disk ต้นทาง ห้าม Reset หรือ Checkout เพื่อข้าม Pending Manager Recovery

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
| Public Controlled Pre-release | 0.9.0 historical: remote verification passed but Clinic One hit a hard-link permission incident; 0.10.0 Git-native published; Remote Git Acceptance 5/5 passed |
| Stable / Production Release | ยังไม่พร้อม |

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
- Manager 0.9.0 และ PC-05 เป็น Historical Release; Manager 0.10.0 Git-native เป็น Verified Controlled Pre-release; ยังไม่มี Stable/Production Release, Signed Provenance, Automated Remote Discovery/Registry หรือ General Downgrade/Uninstall; ไม่มี Automatic Latest, Arbitrary Migration Script หรือ Implicit Cross-domain Writes

## Validation & Acceptance

ผลด้านล่างอ้างถึงการตรวจตาม Scope และ Exact Release ในแต่ละรอบ ไม่ใช่การรัน Test ใหม่หรือรับรองทุก Environment

| Evidence | ผลที่บันทึก |
|---|---|
| [PC-04 Final Source Acceptance](project-context/planning/PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) | 246 methods: 245 passed, 1 environmental symlink-permission skip, 0 failures |
| [PC-05 Extracted Release Review](project-context/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) | PC-R01–09 scoped pass; 13 verified extractions / 174 files; 18 focused source regression methods passed; five publishing recipes / 15 draft outputs in disposable fixtures |
| [PC-06 Actual Adoption Review](project-context/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) | Actual independent backup/restore; ready trusted Context and four component transitions; 79 shared files; 20 canonical records preserved; scoped PC-T15 pass |
| [UP-07.4 Clone Review](project-context/planning/TRACKED_INSTALLATION_CLONE_REVIEW.md) | Historical same-host portability: 260 tracked bytes checks / 70 shared hashes |
| [UP-06.1 Remediation Review](project-context/planning/UPGRADE_REMEDIATION_REVIEW.md) | Historical 14 pass / 3 unverified / 0 fail; 43 automated checks |

PC-04 environmental skip และ independent live AI/cross-platform limitations ยังไม่ถือว่าผ่านการทดสอบ; PC-05 fixture publishing ไม่ใช่การ Publish จาก Actual Project Records. UP-09 จะประเมิน Combined Regression และ Applicable Acceptance ใหม่

## Development Roadmap

| Workstream | ทิศทาง |
|---|---|
| Phase 00–05 | Foundation/Architecture, Common Contracts, Core/Manager/PM/RE Pilot |
| UP-01–06.5 | Upgrade, Recovery, Local Release, Repository Standardization และ Agent Work Management |
| UP-07 / PC-01–06 | Internal Dogfooding in progress; Context engineering/adoption prerequisites complete within accepted scope |
| UP-07.06–.10 | PM real-use, RE real-use, Agent continuity, draft publishing และ Owner feedback/acceptance; แยก Scope/Approval ของแต่ละงาน |
| UP-07.1 | Separately approved External Controlled Pilot |
| UP-08 | Actual Migration Acceptance T06–08 เมื่อมี Transition ที่เกี่ยวข้อง; ทบทวน [Git-first Backup Proposal](project-context/planning/GIT_FIRST_BACKUP_PROPOSAL.md) |
| UP-09 | Final Regression & Domain Acceptance |
| UP-10 | Release Readiness, trust/distribution, retention และ Owner Approval |
| Phase 06 / 09 / 10 | Software Architecture Foundation / Full SA / Expansion หลัง PM/RE Feedback |

Roadmap เป็น High-level Sequence ไม่ใช่ Delivery Calendar หรือ Approval Grant; รายละเอียดงาน Internal Scope ใช้ [PLN-001](documents/markdown/project-management/records/plans/PLN-001.md) เป็น Canonical PM Plan และ [Roadmap](project-context/planning/ROADMAP.md), [Decisions](project-context/planning/DECISIONS.md) เป็นแหล่งกำหนดทิศทางและ Gate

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
| [External Pilot Guide](project-context/planning/EXTERNAL_PROJECT_PILOT.md) / [AI Prompts](project-context/planning/EXTERNAL_PILOT_AI_PROMPTS.md) | Historical UP-06.5/Manager 0.6.0 walkthrough; ใช้เฉพาะ Legacy Scope ที่อนุมัติ ไม่ใช่ Setup Instructions สำหรับ PC-05 |

### Foundation & Architecture

| เอกสาร | ขอบเขต |
|---|---|
| [Framework Foundation](project-context/foundation/FOUNDATION.md) / [Framework Architecture](project-context/architecture/ARCHITECTURE.md) | Parent Working Design |
| [Independent Module Architecture](project-context/architecture/MODULE_ARCHITECTURE.md) / [Module Contract](project-context/architecture/MODULE_CONTRACT.md) | Component Boundaries, Compatibility และ Ownership |
| [Common Information Model](project-context/architecture/INFORMATION_MODEL.md) / [Common Standards](project-context/standards/README.md) / [Cross-Module References](project-context/architecture/MODULE_REFERENCES.md) | Information, Artifact Identity และ References |
| [Context Foundation](project-context/foundation/PROJECT_CONTEXT_FOUNDATION.md) / [Context Architecture](project-context/architecture/PROJECT_CONTEXT_ARCHITECTURE.md) / [Context Contract](project-context/architecture/PROJECT_CONTEXT_CONTRACT.md) | Context-first Design และ Schema |
| [Artifact & Template Contract](project-context/architecture/TEMPLATE_CONTRACT.md) / [Publishing Architecture](project-context/architecture/DOCUMENT_PUBLISHING.md) | Canonical Data และ Derived Output |
| [Upgrade & Migration Policy](project-context/architecture/UPGRADE_MIGRATION_POLICY.md) | Transition, Backup, Restore และ Acceptance Gates |

### Domain Specifications

| Domain | Foundation | Process | Artifact |
|---|---|---|---|
| PM | [Foundation](project-context/modules/project-management/FOUNDATION.md) | [Process](project-context/modules/project-management/PROCESS_SPECIFICATION.md) | [Artifact Specification](project-context/modules/project-management/ARTIFACT_SPECIFICATION.md) |
| RE | [Foundation](project-context/modules/requirement-engineering/FOUNDATION.md) | [Process](project-context/modules/requirement-engineering/PROCESS_SPECIFICATION.md) | [Artifact Specification](project-context/modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) |

[ISO Reference Mapping](project-context/modules/ISO_MAPPING.md) — Selective PM/RE mapping, ไม่ใช่เอกสารรับรองมาตรฐาน

### Planning, Reviews & Historical References

| เอกสาร | จุดประสงค์ |
|---|---|
| [Roadmap](project-context/planning/ROADMAP.md) / [Decision Register](project-context/planning/DECISIONS.md) / [Pilot Readiness](project-context/planning/PILOT_READINESS.md) | Current direction and gates |
| [Git-first Backup Proposal](project-context/planning/GIT_FIRST_BACKUP_PROPOSAL.md) | UP-08 design review |
| [PC-04](project-context/planning/PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) / [PC-05](project-context/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) / [PC-06](project-context/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) | Current scoped acceptance chain |
| [Internal Dogfooding](project-context/planning/INTERNAL_DOGFOODING_REVIEW.md) / [UP-07.05 Review](project-context/planning/INTERNAL_DOGFOODING_ADOPTION_REVIEW.md) | Historical baseline and actual draft adoption |
| [Tracked Installation Design](project-context/planning/TRACKED_INSTALLATION_DESIGN.md) / [Release Review](project-context/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md) / [Clone Review](project-context/planning/TRACKED_INSTALLATION_CLONE_REVIEW.md) | UP-07.4 portability evidence |
| [Agent Entry Point](project-context/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md) / [Agent Work Management](project-context/planning/AGENT_WORK_MANAGEMENT_REVIEW.md) | UP-06.4/06.5 historical candidate reviews |
| [Repository Standardization](project-context/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) / [Local Release](project-context/planning/LOCAL_RELEASE_REVIEW.md) | UP-06.3/06.2 historical reviews |
| [Upgrade Remediation](project-context/planning/UPGRADE_REMEDIATION_REVIEW.md) / [Initial Acceptance](project-context/planning/UPGRADE_ACCEPTANCE_REVIEW.md) / [Extended Upgrade](project-context/planning/EXTENDED_UPGRADE_REVIEW.md) | Historical recovery and upgrade evidence |
| [Shared Publishing Package](project-context/planning/SHARED_PUBLISHING_PACKAGE_REVIEW.md) / [Domain Package](project-context/planning/DOMAIN_PACKAGE_REVIEW.md) / [Phase 02/03](project-context/planning/PHASE_02_03_REVIEW.md) | Historical packaging and design evidence |
| [Historical UP-06.5 Registry](releases/LOCAL_PILOT_UP06_5_REGISTRY.json) / [UP-07.4 Registry](releases/LOCAL_PILOT_UP074_REGISTRY.json) | Exact retained historical release identities |

สำหรับผู้พัฒนา: อ่าน [AGENTS.md](AGENTS.md) ก่อนเขียน Source, ตรวจ Source Text ด้วย `python -B releases/check_source_text.py` และทดสอบตาม `tests/run_tests.py` ใน Compatible Isolated Environment ตาม [Publishing Environment Guide](publishing/README.md#environment) เมื่อได้รับอนุญาต ไม่ใช้ Source Packages แทน Installed Framework

---

[PC-05 Controlled Pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.8.0) เป็นช่องทางเผยแพร่ Package ที่ได้รับอนุมัติแบบจำกัดขอบเขตตาม DEC-015; ยังไม่มี Signed/Authenticated Remote Catalogue หรือ Stable Release. ชื่อย่อ AISDF และ Official Repository Slug ยังเป็นข้อเสนอ (DEC-029)
