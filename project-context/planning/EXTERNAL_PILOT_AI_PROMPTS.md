# External Pilot — AI starter prompts

DEC-058 / DEC-059 / DEC-060 / DEC-061 / DEC-062 | Copy the appropriate prompt into a tool-enabled AI session with access to the trusted checkout and explicitly authorized target. Replace bracketed placeholders; never supply secrets. If tool access is missing, ask for access or provide instructions only, do not claim installation.

UP-06.5: use verified Core 0.2.2 and Manager 0.6.0. Workspace is optional, local and disposable. Do not substitute working-tree source. See [review](AGENT_WORK_MANAGEMENT_REVIEW.md).

## ตัวอย่าง Prompt ภาษาไทย — ติดตั้ง Framework (AI-agnostic / Tool-agnostic)

สำหรับ UP-07.1 ใช้ AI หรือเครื่องมือใดก็ได้ที่มีความสามารถและสิทธิ์เหมาะสม ไม่จำกัด Model, Provider, Desktop/Web Client, IDE, Agent, MCP หรือ Plugin ใดเป็นพิเศษ คัดลอก Prompt ด้านล่างแล้วแทนที่ข้อความในวงเล็บเหลี่ยมด้วยตำแหน่ง Local Checkout ที่เชื่อถือได้และ Project ที่ได้รับอนุญาต หาก AI อ่านไฟล์หรือรันคำสั่งบนเครื่องไม่ได้ ให้เสนอคำสั่งที่ Human สามารถรันเอง แล้วตรวจผลจริงก่อนดำเนินการต่อ ห้ามอ้างว่าติดตั้งสำเร็จจากข้อความ Prompt เพียงอย่างเดียว

### ตัวอย่างที่ 1 — ติดตั้ง PM + RE + Publishing

```text
ผมต้องการติดตั้ง AI-Assisted Software Development Framework
เพื่อทดลองใช้งานใน Project นี้ (UP-07.1)

Framework Repository:
[Absolute Path ของ trusted Framework Repository]

Trusted runtime baseline: Core 5323c41; Manager 7f50fa8; PM/RE/Publishing b1dad73
Local Release Store: [Default: releases/storage/local-pilot-up06.5 ภายใต้ trusted Framework Repository หรือ absolute path ที่อนุมัติ]
Target Project: [Absolute Path ของ Project ใหม่หรือสำเนา Project เดิม]

Component ที่ต้องการ:
- Framework Core 0.2.2
- Project Management 0.1.1
- Requirement Engineering 0.1.1
- Document Publishing 0.11.0

ใช้ Framework Manager 0.6.0 ที่ Extract จาก Local Release Store
ผ่านเครื่องมือเข้าถึงไฟล์และรันคำสั่งที่มีสิทธิ์บนเครื่องเป้าหมาย
โดยใช้ Manager CLI ที่รองรับ ไม่ต้องติดตั้ง Manager
หรือคัดลอก Framework Repository ทั้งหมดเข้า Project เป้าหมาย

อ่าน bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md,
docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md, releases/README.md
และ manager/README.md ก่อน

ตรวจสอบสิทธิ์เข้าถึง Source/Target, Project Structure,
สถานะ Git, Framework ที่ติดตั้งอยู่, Compatibility และ Package Digest
ตามคู่มือ โดยเริ่มจากการตรวจสอบแบบ Read-only เท่านั้น
ตรวจสอบ Registry SHA-256 จาก trusted releases/LOCAL_PILOT_UP06_5_REGISTRY.sha256
ก่อน Extract Manager และ Component ที่เลือกไปยัง Staging Directory ใหม่
นอก Source Repository, Target Project และ Release Store หลังอนุมัติ
หากไม่มี Store ให้เสนอแผน Build จาก releases/LOCAL_PILOT_UP06_5_INPUT.json
และตรวจ Digest ตรงกับ Registry Anchor เดิม ห้ามใช้ Working Source
แทน Package, reset งานเดิม หรือเลือก latest โดยอัตโนมัติ

เสนอขอบเขต Fresh Install และแผนสำรอง/ทดลองกู้คืนข้อมูลเดิม
หากพบ Framework เดิม, ข้อมูลขัดแย้ง, Migration ที่จำเป็น
หรือสถานะ Recovery ค้าง ให้หยุดและรายงานก่อน

จัดทำ Installation Plan สำหรับ Core ก่อน แสดง Target Path, Version,
Source Digest, Payload Changes, Metadata Writes, agentEntryPoint, ข้อจำกัด และ planDigest
ตรวจสอบการสร้าง AGENTS.md เฉพาะเมื่อไม่มีไฟล์เดิม; รักษาไฟล์เดิมและเสนอ Merge แยก
รอให้ผมอนุมัติแผนที่เจาะจงก่อน Apply ทุกครั้ง
หลัง Apply ให้ตรวจ status แล้วจึงเสนอแผน Component ถัดไป
ห้ามนำ planDigest เดิมกลับมาใช้กับแผนอื่น

รักษา Source Code, เอกสาร, ข้อมูลและ Configuration เดิม
ห้ามแก้ Application, สร้าง Artifact จากตัวอย่าง, Migration,
ติดตั้ง Dependency, Publish เอกสาร, Commit หรือ Push
โดยไม่ได้รับอนุญาตแยกต่างหาก

เมื่อเสร็จสิ้น ให้รายงาน Component Version ที่ติดตั้งจริง,
ผลตรวจสอบ Managed State, ไฟล์ที่เปลี่ยน, หลักฐาน Transaction/Backup,
ข้อจำกัด และแนวทางเริ่มต้น PM/RE ในระดับ Draft
```

### ตัวอย่างที่ 2 — ติดตั้งเฉพาะ Project Management

```text
ใช้ AI-Assisted Software Development Framework จาก
[Absolute Path ของ trusted Framework Repository]
Trusted runtime baseline: Core 5323c41; Manager 7f50fa8; PM/RE/Publishing b1dad73
Local Release Store: [Default: releases/storage/local-pilot-up06.5 ภายใต้ trusted Framework Repository หรือ absolute path ที่อนุมัติ]
Target Project: [Absolute Path ของ Project ใหม่หรือสำเนา Project เดิม]

อ่าน bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md
และตัวอย่างที่ 1 ใน docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md

ดำเนินการตามขั้นตอนและข้อจำกัดของตัวอย่างที่ 1 โดยใช้เครื่องมือที่มีสิทธิ์จริง
เลือกเฉพาะ Core 0.2.2 และ Project Management 0.1.1
ใช้ Manager 0.6.0 ที่ Extract จาก verified Local Release Store
ไม่ติดตั้ง RE หรือ Publishing เพิ่มเอง
เริ่มตรวจสอบ Read-only แล้วเสนอแผนติดตั้งทีละ Component
รอการอนุมัติ planDigest แต่ละแผนก่อน Apply และตรวจ status ทุกครั้ง
```

### ตัวอย่างที่ 3 — ติดตั้งเฉพาะ Requirement Engineering พร้อม Publishing

```text
ใช้ AI-Assisted Software Development Framework จาก
[Absolute Path ของ trusted Framework Repository]
Trusted runtime baseline: Core 5323c41; Manager 7f50fa8; PM/RE/Publishing b1dad73
Local Release Store: [Default: releases/storage/local-pilot-up06.5 ภายใต้ trusted Framework Repository หรือ absolute path ที่อนุมัติ]
Target Project: [Absolute Path ของ Project ใหม่หรือสำเนา Project เดิม]

อ่าน bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md
และตัวอย่างที่ 1 ใน docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md

ดำเนินการตามขั้นตอนและข้อจำกัดของตัวอย่างที่ 1 โดยใช้เครื่องมือที่มีสิทธิ์จริง
เลือกเฉพาะ Core 0.2.2, Requirement Engineering 0.1.1
และ Document Publishing 0.11.0
ใช้ Manager 0.6.0 ที่ Extract จาก verified Local Release Store
ไม่ติดตั้ง PM เพิ่มเอง
เริ่มตรวจสอบ Read-only แล้วเสนอแผนติดตั้งทีละ Component
รอการอนุมัติ planDigest แต่ละแผนก่อน Apply และตรวจ status ทุกครั้ง
ตรวจ Publishing Runtime และเสนอแผน provision/publish แยกต่างหาก
ไม่ติดตั้ง Dependency หรือ Generate เอกสารโดยอัตโนมัติ
```

Core เป็น Component บังคับ ส่วน PM, RE และ Publishing เลือกได้อย่างอิสระตามขอบเขตที่รองรับ การติดตั้งสำเร็จไม่ได้แปลว่า Workflow หรือเอกสารผ่าน Formal Acceptance แล้ว หาก Source/Target เข้าไม่ถึง ให้แจ้งข้อจำกัดแทนการอ้างว่าติดตั้งสำเร็จ

## Prompt A — plan installation

```text
Use the AI-Assisted Software Development Framework local pilot from:
[absolute path of trusted Framework checkout]
Trusted runtime baseline commits: Core 5323c41; Manager 7f50fa8; PM/RE/Publishing b1dad73
Local release store: [default: releases/storage/local-pilot-up06.5 under trusted checkout, or approved absolute path]
Target Project: [absolute path of new Project or disposable copy]
Requested components: [Core + PM / RE / both, optional Publishing]

Read bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md, releases/README.md and manager/README.md.
Verify the trusted registry SHA-256 and exact package identities/digests. Propose approved staging outside source, target and store, then extract exact selected versions and Manager from the verified snapshot; do not use working-tree payloads. If the store is absent, propose a separate build from reviewed input and compare its registry against the trusted anchor. Verify target access. Use any authorized host with filesystem and command execution capability; if unavailable, provide manual commands and wait for actual results, without claiming execution.
Inspect existing Project and managed state read-only. Propose backup/restore and
path/ownership checks. Explain whether this is a supported fresh install.
Do not write, install dependencies, adopt records, migrate, edit application
source, push or publish without separate approval.
Use the supported Manager CLI, not imported internal APIs.
Prepare a plan for Core first; show exact paths, version, digest, changes,
limitations and planDigest for my approval. Apply only that approved plan,
verify status, then plan each selected optional component independently.
Stop if there is drift, conflict, unknown state or required migration.
Report actual installed pins and verification, with evidence and limitations.
```

## Prompt B — start or resume an installed pilot

```text
Work on [absolute target Project path] using its installed Framework.
Trusted Manager source: [absolute path of verified extracted compatible Manager package]
Trusted release store and registry anchor: [approved locations]
Use available authorized tools; no specific AI model, provider or host required.
If filesystem/command execution is unavailable, assist read-only or provide
manual steps and verify returned evidence before claiming execution.
My goal for this session: [actual request]
Selected Domain: [PM or RE; separate work if both]
Authorized inputs and draft work scope: [describe or ask me to agree scope]

Read installed Core AGENT_WORKFLOW.md, AGENT_WORK_RECORD.md and AGENT_WORKSPACE.md after the Core entry point. Classify intent, verify authorized Git freshness and reconcile before resume. Persist per-step progress in optional ignored local .workspace/ only for authorized execution; no shared workspace history or reverse Project dependency. Read root AGENTS.md if present; explicitly load it if your host does not auto-discover it. Preserve existing instructions and request separate approval for integration. Verify target identity and managed state through the trusted compatible
Manager CLI before any writes. Read the installed Core README.md and
ARTIFACTS.md, then the selected installed Module AI.md, README.md, RULES.md,
ARTIFACT_SPECIFICATION.md, PROCESS_SPECIFICATION.md, VALIDATION.md and relevant
templates. Use only installed versions, not upstream latest.
If status fails or is unverified, restrict work to read-only analysis and
propose recovery; do not delete markers, update or migrate implicitly.
Inspect actual authorized Project records, IDs, revisions, context and evidence.
Agree draft scope, roles, authority and canonical paths before writing.
Use real information; leave unknowns explicit, never invent approval,
requirements, estimates or test results. Do not automatically change other
Domains, application code, project settings or installed files.
Show intended record changes and ask approval for consequential decisions.
If Publishing is selected, verify runtime and ask separate publication approval;
generate only supported draft recipes from actual records and preserve last
verified current generation on failure. Do not delete unsupported artifacts.
Report actual record IDs/revisions/paths, validation status, gaps, generated
output freshness, pilot feedback and next action. Keep evidence in Project
controlled records and do not disclose confidential data.
```

For each new session replace goal and authority scope; no blanket permission from previous installation approval. Report unsupported operations explicitly. See [pilot guide](EXTERNAL_PROJECT_PILOT.md).
