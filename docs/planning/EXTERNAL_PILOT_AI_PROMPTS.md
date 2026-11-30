# External Pilot — AI starter prompts

DEC-058 | Copy the appropriate prompt into a tool-enabled AI session with access to the trusted checkout and explicitly authorized target. Replace bracketed placeholders; never supply secrets. If tool access is missing, ask for access or provide instructions only, do not claim installation.

## ตัวอย่าง Prompt ภาษาไทย — ติดตั้ง Framework ผ่าน Serena

สำหรับ UP-07.1 ให้เปิด AI Session ที่เข้าถึง Framework Repository และ Project เป้าหมายได้จริง คัดลอก Prompt ด้านล่างแล้วแทนที่ข้อความในวงเล็บเหลี่ยมด้วยข้อมูลของ Project ที่ได้รับอนุญาต หากใช้เครื่องอื่นให้เปลี่ยน Framework Repository เป็นตำแหน่ง Local Checkout ที่เชื่อถือได้

### ตัวอย่างที่ 1 — ติดตั้ง PM + RE + Publishing

```text
ผมต้องการติดตั้ง AI-Assisted Software Development Framework
เพื่อทดลองใช้งานใน Project นี้ (UP-07.1)

Framework Repository:
C:\Serena\Project\software-development-framework

Trusted runtime baseline: b1dad73
Target Project: [Absolute Path ของ Project ใหม่หรือสำเนา Project เดิม]

Component ที่ต้องการ:
- Framework Core 0.2.1
- Project Management 0.1.1
- Requirement Engineering 0.1.1
- Document Publishing 0.11.0

ใช้ Framework Manager 0.5.1 จาก Framework Repository ต้นทาง
ผ่าน Serena และ Manager CLI ที่รองรับ ไม่ต้องติดตั้ง Manager
หรือคัดลอก Framework Repository ทั้งหมดเข้า Project เป้าหมาย

อ่าน bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md,
docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md และ manager/README.md ก่อน

ตรวจสอบสิทธิ์เข้าถึง Source/Target, Project Structure,
สถานะ Git, Framework ที่ติดตั้งอยู่, Compatibility และ Package Digest
ตามคู่มือ โดยเริ่มจากการตรวจสอบแบบ Read-only เท่านั้น
ตรวจว่า Manager และ Package ที่เลือกตรงกับ trusted runtime baseline
แม้ HEAD จะเป็น Commit เอกสารที่ใหม่กว่า ห้าม reset หรือ checkout
ทับงานที่ยังไม่ได้ Commit และห้ามเลือก latest โดยอัตโนมัติ

เสนอขอบเขต Fresh Install และแผนสำรอง/ทดลองกู้คืนข้อมูลเดิม
หากพบ Framework เดิม, ข้อมูลขัดแย้ง, Migration ที่จำเป็น
หรือสถานะ Recovery ค้าง ให้หยุดและรายงานก่อน

จัดทำ Installation Plan สำหรับ Core ก่อน แสดง Target Path, Version,
Source Digest, Payload Changes, Metadata Writes, ข้อจำกัด และ planDigest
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
C:\Serena\Project\software-development-framework
Trusted runtime baseline: b1dad73
Target Project: [Absolute Path ของ Project ใหม่หรือสำเนา Project เดิม]

อ่าน bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md
และตัวอย่างที่ 1 ใน docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md

ดำเนินการผ่าน Serena ตามขั้นตอนและข้อจำกัดของตัวอย่างที่ 1
เลือกเฉพาะ Core 0.2.1 และ Project Management 0.1.1
ใช้ Manager 0.5.1 จาก Repository ต้นทาง
ไม่ติดตั้ง RE หรือ Publishing เพิ่มเอง
เริ่มตรวจสอบ Read-only แล้วเสนอแผนติดตั้งทีละ Component
รอการอนุมัติ planDigest แต่ละแผนก่อน Apply และตรวจ status ทุกครั้ง
```

### ตัวอย่างที่ 3 — ติดตั้งเฉพาะ Requirement Engineering พร้อม Publishing

```text
ใช้ AI-Assisted Software Development Framework จาก
C:\Serena\Project\software-development-framework
Trusted runtime baseline: b1dad73
Target Project: [Absolute Path ของ Project ใหม่หรือสำเนา Project เดิม]

อ่าน bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md
และตัวอย่างที่ 1 ใน docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md

ดำเนินการผ่าน Serena ตามขั้นตอนและข้อจำกัดของตัวอย่างที่ 1
เลือกเฉพาะ Core 0.2.1, Requirement Engineering 0.1.1
และ Document Publishing 0.11.0
ใช้ Manager 0.5.1 จาก Repository ต้นทาง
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
C:\Serena\Project\software-development-framework
Trusted runtime baseline commit: b1dad73
Target Project: [absolute path of new Project or disposable copy]
Requested components: [Core + PM / RE / both, optional Publishing]

Read bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md and manager/README.md.
Verify actual source commit, exact package identities/digests and target access.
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
My goal for this session: [actual request]
Selected Domain: [PM or RE; separate work if both]
Authorized inputs and draft work scope: [describe or ask me to agree scope]

Verify target identity and managed state through the trusted compatible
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
