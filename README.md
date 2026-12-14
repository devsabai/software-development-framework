# AI-Assisted Software Development Framework

Framework สำหรับกำหนดกฎ มาตรฐาน กระบวนการ และข้อมูลของ Software Project เพื่อให้ Human และ AI ทำงานร่วมกันอย่างต่อเนื่อง โดยใช้บริบทและหลักฐานของ Project จริง เลือก Component ได้อย่างอิสระ และให้ Human ควบคุมการตัดสินใจที่สำคัญ

**สถานะปัจจุบัน: Documentation-First Preview (DFS-DRAFT-01) — Owner-approved Real-project Pilot; ไม่ต้องใช้ Manager. [คัดลอก Prompt เริ่มใช้งาน](#quick-start)**

Controlled V8 — Manager 0.16.0 ยังเป็นเส้นทาง Managed เดิมที่ตรวจรับตาม CPA / DEC-076; Actual AISDF ยังติดตั้ง V7. ทั้งสองเส้นทางไม่ใช่ Stable/Production Release.

[Quick Start](#quick-start) · [Components](#available-components) · [Project Structure](#repository--project-structure) · [Current Status](#current-status) · [Roadmap](#development-roadmap) · [Documentation](#documentation)

**Documentation-First Preview — DEC-077 / DFS-DRAFT-01:** ทดลองใช้ชุดเอกสาร Core/PM/RE โดยไม่ต้องใช้ Manager, Bootstrap, Python, Git หรือ WSL. เริ่มที่ [Windows Quick Start (Preview)](candidates/dfs/WINDOWS_QUICK_START.md) และ [Candidate & evidence](candidates/dfs/README.md). Owner อนุมัติให้นำไปทดลองกับ Project จริงได้ตามขอบเขตที่ Project นั้นอนุญาต; ยังไม่ใช่ Stable/Production Release และยังรอ Native Windows/Independent AI-Human pilot. Controlled V8 ด้านล่างยังเป็นเส้นทาง Managed Release เดิม ไม่ได้ถูกแทนที่.

## Framework Overview

AISDF เป็น Framework สำหรับ Human และ AI ทำงานร่วมกันบน Project Context, กฎร่วม, Domain Workflows และ Canonical Records โดยไม่ผูกกับ AI Provider, IDE, Model หรือเครื่องมือเฉพาะ

| Component | หน้าที่ |
|---|---|
| Project Context | Identity, Scope, Authority และข้อมูลอ้างอิงของ Project |
| Core | Common Rules, Artifact Contracts, Approval และ Session Continuity |
| Manager | ตรวจ Release, Shared Installation, Personal Activation และ Recovery |
| Domain Modules | PM, RE และ Domain อื่นที่พัฒนาและตรวจรับในอนาคต |
| Document Publishing | Derived HTML/XLSX/DOCX จาก Canonical Records |

ข้อมูล Project เป็นของ Project; Derived Outputs ไม่แทน Canonical Records. AI ไม่อนุมานสิทธิ์จาก Context หรือเอกสาร และไม่สร้าง Requirement, Estimate, Approval หรือ Test Evidence ขึ้นเอง. PM/RE เป็น Domain ที่เป็นอิสระต่อกัน. การอ้างอิง ISO/IEC 29110-5-1-2:2025 เป็น selective mapping ไม่ใช่ Certification.

## Setup Modes

Documentation-First ใช้ Core เป็นชุดความรู้หลักและเลือก PM/RE ได้อิสระ ไม่ต้องเลือก Mode หรือ Activation. ตารางนี้ใช้เฉพาะ Managed V8.

| | Mode 01 — Context Only | Mode 02 — Framework + Context |
|---|---|---|
| Project Context | Required | Required |
| Core | ไม่ติดตั้ง | Required |
| Shared PM / RE / Publishing | ไม่ติดตั้ง | Optional |
| Personal Domain Activation | ไม่มี | Explicit allowlist; เลือกว่างได้ |
| AGENTS.md | ไม่สร้างใหม่ | สร้างเมื่อไม่มี; merge ต้องตรวจรับแยก |

Mode 01 อาจมี Manager Resources สำหรับตรวจ Context แต่ไม่มี Installed Core หรือ Domain. Mode 02 แยก Shared Installation ที่ Track ใน Git ออกจาก Personal Activation ใน ignored Workspace (DEC-071).

## Available Components

**Controlled V8 — Native Windows/Linux fresh Mode 01/02, clone, standard LFS and existing policy/Context adoption, exact V4/V5/V6/V7 Manager-only upgrade and recognized recovery.**

| Component | Exact released version | บทบาท |
|---|---|---|
| [Manager](manager/README.md) | 0.16.0 | Cross-platform CPA, verified Git/LFS, existing data adoption, exact V4–V7 → V8 upgrade |
| [Core](core/README.md) | 0.3.1 | Required in Mode 02 |
| [Project Management](modules/project-management/README.md) | 0.1.3 | Optional Domain |
| [Requirement Engineering](modules/requirement-engineering/README.md) | 0.1.3 | Optional Domain |
| [Document Publishing](publishing/README.md) | 0.12.0 | Optional Infrastructure |

Exact V8 Distribution: `227117d96e62d41a3092bd676ccf96e53ca288c0`. See [CPA exact review](project-context/planning/CPA_CONTROLLED_RELEASE_0160_REVIEW.md) and [V8 delivery](releases/cpa-v8/README.md). Historical [actual AISDF V7 adoption](project-context/planning/GSM_ACTUAL_ADOPTION_REVIEW.md) remains installed; no automatic adoption. Authenticate exact release; never use working source or historical CLI to bypass gates.

## Quick Start

### Documentation-First — เริ่มใช้งาน (แนะนำสำหรับ Project ใหม่และ Real-project Pilot)

คัดลอก Prompt ด้านล่างไปยัง AI Session ที่เข้าถึง Project เป้าหมายได้เลย โดยไม่ต้องติดตั้ง Manager, Python, Git หรือ WSL

```text
ต้องการนำ AISDF Documentation-First (DFS-DRAFT-01) มาใช้กับ Project ปัจจุบัน

Repository: https://github.com/devsabai/software-development-framework
Knowledge revision: 36c8e465808cb726988e7b25796ed47902c44aa6
Knowledge directory: candidates/dfs/knowledge/

อ่าน VERSION.md และ ADOPTION.md จาก Knowledge directory ของ revision ที่ระบุ
ตรวจ Project ปัจจุบันและคำสั่ง AI/Project Context เดิมแบบ read-only
เสนอ Core (required) และ PM/RE (optional) ให้ผมเลือกตามความต้องการ
สรุปขอบเขตการนำ Framework มาใช้และขออนุมัติในครั้งเดียว
เมื่อได้รับอนุมัติ ให้คัดลอกเฉพาะชุดเอกสารที่เลือกเข้า .aisdf/
เชื่อม AGENTS.md และ Project Context โดยรักษาข้อมูลและคำสั่งเดิม
ไม่ใช้ Manager, Bootstrap หรือระบบติดตั้ง/Activation แบบเดิม
ห้ามเปลี่ยน Application, Git state, Git/ACL config หรือข้อมูลเดิมโดยไม่ได้รับอนุมัติ
หากมี Managed AISDF เดิม ให้เสนอ Transition แยกก่อน ไม่ลบหรือ Upgrade อัตโนมัติ
หลัง Adoption ให้ตรวจไฟล์ที่คัดลอก แล้วเริ่มทำงานตาม Core และ Module ที่เลือก

AI เป็นผู้ดำเนินงานหลัก วิเคราะห์ เสนอทางเลือก ลงมือทำ ตรวจสอบ และรายงาน
Human เป็นผู้ขอคำปรึกษา กำหนดทิศทาง และตัดสินใจเรื่องสำคัญ
ดำเนินงาน Routine ภายในขอบเขตที่อนุมัติได้โดยไม่ต้องถามซ้ำ
รายงานข้อจำกัดและ Feedback จากการใช้งานจริงโดยไม่ส่งข้อมูลออกอัตโนมัติ
```

ถ้า AI เข้าถึง GitHub ไม่ได้ ให้ [ดาวน์โหลด ZIP ของ Knowledge revision ที่ระบุ](https://github.com/devsabai/software-development-framework/archive/36c8e465808cb726988e7b25796ed47902c44aa6.zip) แตกไฟล์นอก Project แล้วระบุ Path ของ `candidates/dfs/knowledge/` ให้ AI แทน ไม่ต้องคัดลอก Repository ทั้งหมดหรือรัน Script ใด ๆ

อ่าน [Windows Quick Start](candidates/dfs/WINDOWS_QUICK_START.md) สำหรับรายละเอียดเพิ่มเติม. ชุดนี้เป็น Real-project Preview ที่ Owner อนุมัติให้ทดลองใช้งานจริงตามสิทธิ์ของ Project นั้น; ยังไม่ใช่ Stable/Production Release และยังรอผล Native Windows/Independent AI-Human pilot. หากเลือก Documentation-First ให้ใช้ Prompt นี้เท่านั้น ไม่ต้องทำขั้นตอน V8 ด้านล่าง.

### Controlled V8 — historical managed route

**เฉพาะกรณีเลือกใช้ Managed V8 โดยชัดเจนเท่านั้น — ไม่ใช่ขั้นตอนของ Documentation-First.**

ใช้ [Bootstrap](bootstrap.md) เป็น Entry Point สำหรับ Discovery. **Controlled V8 รองรับ Native Windows (NTFS) และ Linux ภายในขอบเขต CPA ที่ตรวจรับ** รวม Standard Git LFS, Existing Git Policy และ Compatible Context Adoption. ตรวจ Platform, ACL, Git และ Conflict ก่อนขออนุมัติ; ไม่แก้ Git/ACL เพื่อบังคับผ่าน. ดู [V8 Setup & Upgrade Guide](releases/cpa-v8/README.md).

คัดลอก Prompt นี้ไปยัง AI Session ของ Project เป้าหมาย:

```text
ต้องการใช้ AI-Assisted Software Development Framework กับ Project ปัจจุบัน
Repository: https://github.com/devsabai/software-development-framework
Target: Controlled V8, Manager 0.16.0
Exact Distribution: 227117d96e62d41a3092bd676ccf96e53ca288c0
อ่าน README.md, bootstrap.md และ releases/cpa-v8/README.md
ตรวจ Project แบบ Read-only และยืนยัน Exact Release จาก independent trust anchors
จำแนก Fresh Setup, Context Reuse, Clone, Existing Installation หรือ Exception
ใช้ authenticated git-discover ก่อนขออนุมัติ ตรวจ Platform, NTFS ACL, Git/LFS, Path Collision
ตรวจ Existing Policy/Context แบบ read-only; ห้ามเปลี่ยน ACL/Git config เพื่อหลบ Gate
รักษา unrelated staged, unstaged, untracked และ ignored files
เสนอ Target, Mode 01/02, Shared Components, Personal Modules, Version,
Runtime, Git Exceptions, Backup/Recovery Scope, Git staging choice,
และ stagePolicies/stageContext ที่อนุญาตอย่างเจาะจง ในคำถามเดียว
เมื่อได้รับอนุมัติ ให้ตรวจ Protected Backup/Restore Rehearsal และ Exact Plan Digest
ดำเนินการเฉพาะ Capability ของ Exact Released Operator
และภายในขอบเขตที่เลือกโดยไม่ถามอนุมัติซ้ำสำหรับงาน Routine
ถ้ารุ่นที่ตรวจรับยังไม่รองรับ ให้หยุดและรายงาน Blocker
ห้ามใช้ Source Candidate, Fixture API หรือ Historical Release เพื่อข้าม Gate
รักษา Application, Context, Canonical Records และ Git History
ไม่ Commit, Push, ติดตั้ง Runtime, Repair, Merge Instructions หรือ Migration
นอกเหนือจากการอนุมัติที่ระบุชัดเจน
```

การส่ง Prompt เป็น Discovery ไม่ใช่การอนุมัติให้เขียนไฟล์. One Approval ครอบคลุม Mode, Shared Selection, Personal Selection และการ Execute/Verify ที่ระบุไว้ในแผนเดียว. แผนย่อย Shared และ Personal ยังคงตรวจ exact digest. Clone เลือก Personal Modules เท่านั้นหาก Shared Baseline ผ่าน. กรณี Scope เปลี่ยน, Drift, Recovery, Runtime provisioning หรือ Migration ต้องอนุมัติแยก.

อ่าน [Setup Workflow](project-context/architecture/SETUP_WORKFLOW.md) และ [V8 exact release review](project-context/planning/CPA_CONTROLLED_RELEASE_0160_REVIEW.md) สำหรับ Acceptance Scope ปัจจุบัน; [INS readiness review](project-context/planning/INSTALLATION_READINESS_REVIEW.md) เป็นหลักฐานย้อนหลัง ไม่ใช่ Release Selection Guide.

### External Project Usage & Feedback (UP-07)

สามารถเริ่ม Discovery และติดตั้ง Controlled V8 ใน Project อื่นบน Native Windows (NTFS) หรือ Linux ตาม Route และขอบเขตที่ตรวจรับ โดยขออนุมัติของ Project นั้นก่อน Apply. เลือกเฉพาะ Component และ Personal Module ที่ต้องการ; PM/RE v0.1.3 ยังเป็น Documentation-first Draft Pilot. UP-07 Real-use Acceptance ยังรอหลักฐาน ไม่ใช่เงื่อนไขก่อนเริ่มทดลองใช้. ส่งเฉพาะ Feedback และหลักฐานที่ได้รับอนุญาตและตัดข้อมูลลับแล้ว ตาม [External Usage & Evidence Guide](project-context/planning/UP07_EXTERNAL_USAGE_GUIDE.md) เพื่อบันทึกใน [Framework Feedback Register](project-context/planning/FRAMEWORK_FEEDBACK_REGISTER.md). ไม่มีการส่งข้อมูลอัตโนมัติ.

## Repository & Project Structure

Source development อยู่ใน `core/`, `manager/`, `modules/`, `publishing/`, `candidates/`, `tests/`, `releases/`. Installed Framework ใน Repository นี้ใช้ layout เดียวกับ Consuming Project หลัง DEC-071:

```text
<project>/
  AGENTS.md
  project-context/                 # Project-owned Context
  .framework/
    project-config.json
    installed/
      manifest.json
      framework.lock.json
      core/
      modules/
        project-management/
        requirement-engineering/
      infrastructure/document-publishing/
    manager/
      bin/<manager-version>/
      bin/release-verifier/<version>/
      releases/                    # ignored local operational store
      recovery/                    # ignored operational evidence
  .workspace/
    config/framework.json          # ignored personal activation
    work/
    runtime/
  documents/
    markdown/                      # canonical
    generated/                     # reviewed derived output
    versions/
```

Track Shared Config, Installed Payload, Manager/Verifier, Context และ Canonical Records; Personal Workspace และ Local Operational Stores ไม่ Track. ใช้ Independent Trust Inputs ภายนอก Target; Recovery/Backup ต้องตรวจ scope, location, inventory และ restore ตาม Gate. Backup บนดิสก์เดียวกันไม่ใช่ off-site protection.

## Current Status

| Workstream | สถานะ |
|---|---|
| DEC-071/072 | Actual AISDF Linux Migration verified; V4 pushed |
| Shared Git Integrity | 115 managed files verified at V7 adoption (V6: 113) |
| Source / Distribution baseline | GSM source 439fb07; V7 distribution 750ca9a; exact remote readback verified |
| INS-01–05 | Fresh/Clone One Approval: 8/8 focused source regressions + 4/4 exact V5 CLI passes |
| INS-06 | Documentation alignment completed |
| INS-07 | Controlled V5 release; remote main/distribution/tag verified on 2026-12-06; historical baseline |
| MUP-01–07 | DEC-073 Manager-only V6 controlled Linux release: 19 focused passes; local distribution/tag verified |
| MUP-08–10 | Historical V6 adoption f512c18 and remote readback verified |
| GSM-01–09 | DEC-074 verified-safe Git state; 29 focused methods passed, local V7 release recorded |
| GSM-10 | Actual AISDF V7 adoption 224e529, preserved personal configuration, remote main/distribution/tag and 476-file readback verified |
| CPA-01–10 | DEC-076 controlled V8 release; native Windows/Linux exact acceptance and historical identities verified; external retest pending |
| UP-07.06–.10 | [External dogfooding & feedback-driven continuation](project-context/planning/UP07_EXTERNAL_DOGFOODING_PLAN.md) — active (DEC-075); awaiting actual external evidence |
| Stable / Production | Not yet accepted |

ผล V4 Linux acceptance 17/17 focused tests และ actual migration รักษา Canonical Documents และ Node runtime ครบ. ไม่มี blanket waiver สำหรับ T06/T07/T08. Personal Activation ต้องตรวจตาม Workspace ของผู้ใช้ ไม่ถือว่าเปิด Module ทั้งหมดจากการติดตั้ง.

## Supported Features & Limitations

- Python เป็น Default Diagram Renderer เสมอ; Node.js เป็น Explicit Optional Backend; ไม่มี automatic fallback. Python drawing engine จะพัฒนาตาม real-use. Required Diagram ที่ยังสร้างไม่ได้ไม่ promote generation (DEC-072).
- Symbolic links อนุญาตเฉพาะ npm executable links ที่ ignored/untracked ภายใน legacy `publishing/diagram-runtime/node_modules/.bin/` และชี้ไป regular file ใน runtime เดียวกันตาม exact policy. ไม่อนุญาตทั่วไปสำหรับ Managed Payload, Context, Git หรือ Recovery.
- V4/V5/V6/V7 acceptance และ Actual AISDF V7 adoption เป็น historical evidence; Controlled V8 เพิ่ม Native Windows NTFS และ Linux ใน scope CPA. ไม่ได้ยืนยัน Browser, arbitrary ACL/SACL/ADS, exhaustive power-loss, cross-host หรือ general migration.
- V8 รองรับ unrelated staged/unstaged/partially staged/untracked/ignored preservation, standard local LFS pointer evidence (ไม่เรียก external filters), exact compatible Context reuse และ approved append-only Git policy/partial Context additions. ตรวจ protected backup/rehearsal, exact plan digest และ explicit staging lists. Unsafe ACL, reparse points, managed transformations, overlapping staged policy, incompatible Context, unknown/pending state block. Recovery apply เฉพาะ recognized upgrade; fresh/clone inspect-only. ดู [CPA guide](releases/cpa-v8/README.md).
- Publishing ไม่สร้าง Records หรือ Publish อัตโนมัติจาก Install; ต้องตรวจ Canonical Inputs และ Runtime พร้อม authorization แยก.

## Validation & Acceptance

- [DEC-076 Controlled V8 Review](project-context/planning/CPA_CONTROLLED_RELEASE_0160_REVIEW.md): exact source, distribution, native Windows/Linux tests and retained historical identities.
- [DEC-072 Controlled V4 Review](project-context/planning/DRE_CONTROLLED_RELEASE_0121_REVIEW.md): 387 files, 23 release identities, 17 focused passes.
- [Installation Readiness Review](project-context/planning/INSTALLATION_READINESS_REVIEW.md) และ [INS V5 Release Review](project-context/planning/INS_CONTROLLED_RELEASE_0130_REVIEW.md): 8 source + 4 exact CLI passes, 414 distribution files / 24 identities.
- [Historical Context Acceptance](project-context/planning/PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) และ [Upgrade Remediation](project-context/planning/UPGRADE_REMEDIATION_REVIEW.md): scoped historical evidence, not current release approval.

## Development Roadmap

CPA V8 controlled Windows/Linux release under DEC-076; actual AISDF V7 adoption remains historical installed baseline. UP-07.06–.10: Owner-approved [external dogfooding and feedback-driven continuation](project-context/planning/UP07_EXTERNAL_DOGFOODING_PLAN.md) active; [usage/evidence guide](project-context/planning/UP07_EXTERNAL_USAGE_GUIDE.md) and [Feedback Register](project-context/planning/FRAMEWORK_FEEDBACK_REGISTER.md) separate technical fixes from actual external-use evidence. Historical records retained; PM/RE not required for AISDF development. External target-specific access, UP-08 migration, UP-09 regression and UP-10 Stable/Production remain independently gated. See [Roadmap](project-context/planning/ROADMAP.md) and [Decision Register](project-context/planning/DECISIONS.md).

## Documentation

### Start here

| เอกสาร | จุดประสงค์ |
|---|---|
| [AGENTS.md](AGENTS.md) | เริ่ม/Resume Session เพื่อพัฒนา Repository นี้; อ่าน Source Rules และแยก Consuming Work |
| [Project Context](project-context/README.md) / [Framework Profile](project-context/framework-profile.md) | Context และ Verified Operator Guidance ของ Internal Project |
| [Bootstrap](bootstrap.md) / [Setup Prompts](core/context/prompts/SETUP.md) | Current Discovery Gate; historical source intent templates |
| [Release Guide](releases/README.md) / [PC-05 Registry](releases/LOCAL_PILOT_PC05_REGISTRY.json) | Current V8 anchors; historical release evidence |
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
| [PC-04](project-context/planning/PROJECT_CONTEXT_FINAL_ACCEPTANCE.md) / [PC-05](project-context/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) / [PC-06](project-context/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) | Historical scoped acceptance chain |
| [Internal Dogfooding](project-context/planning/INTERNAL_DOGFOODING_REVIEW.md) / [UP-07.05 Review](project-context/planning/INTERNAL_DOGFOODING_ADOPTION_REVIEW.md) | Historical baseline and actual draft adoption |
| [UP-07 External Dogfooding Plan](project-context/planning/UP07_EXTERNAL_DOGFOODING_PLAN.md) / [Usage & Evidence Guide](project-context/planning/UP07_EXTERNAL_USAGE_GUIDE.md) / [Feedback Register](project-context/planning/FRAMEWORK_FEEDBACK_REGISTER.md) | Active continuation; real-use evidence pending |
| [Tracked Installation Design](project-context/planning/TRACKED_INSTALLATION_DESIGN.md) / [Release Review](project-context/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md) / [Clone Review](project-context/planning/TRACKED_INSTALLATION_CLONE_REVIEW.md) | UP-07.4 portability evidence |
| [Agent Entry Point](project-context/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md) / [Agent Work Management](project-context/planning/AGENT_WORK_MANAGEMENT_REVIEW.md) | UP-06.4/06.5 historical candidate reviews |
| [Repository Standardization](project-context/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) / [Local Release](project-context/planning/LOCAL_RELEASE_REVIEW.md) | UP-06.3/06.2 historical reviews |
| [Upgrade Remediation](project-context/planning/UPGRADE_REMEDIATION_REVIEW.md) / [Initial Acceptance](project-context/planning/UPGRADE_ACCEPTANCE_REVIEW.md) / [Extended Upgrade](project-context/planning/EXTENDED_UPGRADE_REVIEW.md) | Historical recovery and upgrade evidence |
| [Shared Publishing Package](project-context/planning/SHARED_PUBLISHING_PACKAGE_REVIEW.md) / [Domain Package](project-context/planning/DOMAIN_PACKAGE_REVIEW.md) / [Phase 02/03](project-context/planning/PHASE_02_03_REVIEW.md) | Historical packaging and design evidence |
| [Historical UP-06.5 Registry](releases/LOCAL_PILOT_UP06_5_REGISTRY.json) / [UP-07.4 Registry](releases/LOCAL_PILOT_UP074_REGISTRY.json) | Exact retained historical release identities |

สำหรับผู้พัฒนา: อ่าน [AGENTS.md](AGENTS.md) ก่อนเขียน Source, ตรวจ Source Text ด้วย `python -B releases/check_source_text.py` และทดสอบตาม `tests/run_tests.py` ใน Compatible Isolated Environment ตาม [Publishing Environment Guide](publishing/README.md#environment) เมื่อได้รับอนุญาต ไม่ใช้ Source Packages แทน Installed Framework

---

[PC-05 Controlled Pre-release](https://github.com/devsabai/software-development-framework/releases/tag/manager/v0.8.0) เป็นช่องทางเผยแพร่ Package ที่ได้รับอนุมัติแบบจำกัดขอบเขตตาม DEC-015; ยังไม่มี Signed/Authenticated Remote Catalogue หรือ Stable Release. ชื่อย่อ AISDF และ Official Repository Slug ยังเป็นข้อเสนอ (DEC-029)
