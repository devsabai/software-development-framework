# Windows Quick Start — AISDF Documentation-First Preview

**DFS-DRAFT-01 / DEC-079 — Role-based Documentation-First Preview, Owner-approved for bounded real-project pilots.** Not Stable or Production; independent role behavior and native Windows acceptance remain pending. Owner-approved for bounded real-project pilot use on Windows (or a disposable Project). Verify target-specific authority and preserve existing data. Do not infer Stable readiness. Linux static/disposable tests and a same-session PM/RE authoring pilot are recorded in [local pilot evidence](PILOT_LOCAL_REVIEW.md); native Windows and independent AI/Human acceptance remain pending. This route does not use V8 Manager, Bootstrap, WSL, Python or Git installation.

## 1. Obtain the reviewed knowledge

Open https://github.com/devsabai/software-development-framework and select the reviewed commit of this preview (record its full commit ID for the pilot, not a moving main). Use GitHub's Code > Download ZIP at that commit and extract it into a new folder outside your Project. Alternatively use an already authorized source checkout. No Git executable is necessary. The source directory is `candidates/dfs/knowledge/`; only its selected documents are used. Read [VERSION.md](knowledge/VERSION.md) and [ADOPTION.md](knowledge/ADOPTION.md). Do not execute scripts from the downloaded repository or copy the whole repository into the Project. The separate authoring provenance file is outside knowledge/ and is not a consumer file or runtime gate.

## 2. Ask your AI to adopt AISDF

Open your authorized Windows Project in your usual AI-enabled editor or session with file access. Give it the actual Project path and the extracted knowledge path, and ask AI to discuss your Human role(s), AI Primary/Supporting Roles and mode, then suggest Core plus appropriate selectable PM/RE/SD/UX, disclose actual Role/Module maturity and obtain approval for selected candidates. Role choices are not automatic permissions.

Copy this prompt and substitute the two paths and your selection:

```text
นำ AISDF Documentation-First Preview (DFS-DRAFT-01) มาใช้ใน Project ปัจจุบัน
Project: <actual Windows Project folder>
Knowledge: <extracted repository folder>\candidates\dfs\knowledge
Human role / AI role: ให้ถามและยกตัวอย่างจาก Role catalog
Modules: ให้ AI แนะนำเฉพาะ available Module ตามบทบาทและงาน

อ่าน VERSION.md และ ADOPTION.md จาก Knowledge ก่อน
ตรวจ Project Context และคำสั่ง AI เดิมแบบ read-only
เสนอขอบเขตการคัดลอกเอกสารและการเชื่อม Entry Point แบบสั้น ๆ
ขออนุมัติเฉพาะขอบเขตที่จำเป็นก่อนแก้ไข
รักษา Application, ข้อมูลเดิม, Git และคำสั่งเดิมทั้งหมด
ไม่ใช้ Manager, Bootstrap, Python, WSL หรือ Git เป็นเงื่อนไขการใช้งาน
เมื่อได้รับอนุมัติ ให้คัดลอก Core, roles/ และเฉพาะ available Module ที่เลือก
ถ้า Module ยังไม่ Implement ให้แจ้งข้อจำกัด ไม่คัดลอก draft
แล้วอ่าน Core และ Project Context เพื่อเริ่มทำงานตาม Framework
ห้ามติดตั้ง dependency, เปลี่ยน Git/ACL, commit/push หรือเผยแพร่โดยอัตโนมัติ
```

If your AI cannot access either folder, use File Explorer to copy the reviewed files under the same approved scope, or give the AI authorized file access. Do not infer permission from a prompt stored in a file. Do not ask the AI to claim a completed copy without actual readback.

## 3. Approve and verify the small file change

The AI proposes the destination, existing files to reuse or minimally merge, and actual selected modules. Once approved, use regular file operations (File Explorer or editor is sufficient):

- New `.aisdf/`: copy VERSION.md, ADOPTION.md, core/, roles/, and only selected authorized available-pilot or implemented-pending-pilot directories from modules/. Disclose status and limits, obtain approval for selection, and exclude planned module/tooling drafts. Do not copy filled records, tests, or runtime.
- Project-owned `AGENTS.md`: if absent use the Core template; if present preserve it and add only a reviewed entry-point section. Read any more-specific instructions. If your host does not auto-read AGENTS.md, explicitly ask it to read that file at the start of a session.
- Project-owned `project-context/`: use reviewed compatible existing data; create only missing approved files from core/templates/ (context-readme.md becomes README.md). Fill the actual identity and selection in aisdf-selection.md. No automatic conversion of legacy Context.
- Confirm copied files match their reviewed source and selected local links resolve. No .framework/, new Git repository, .workspace/ or documents/ records are necessary simply to adopt. Existing folders and data remain untouched.

Existing managed installations are archived/inactive (DEC-078). Keep existing files and Project-owned Context/records intact; do not read or run the legacy runtime, fetch historical releases or use old instructions. If known pending recovery, conflicting profile or ambiguous ownership blocks safe adoption, report to Human and stop affected writes. No automatic deletion, conversion or two operational profiles.

## 4. Start working and collect evidence

Example PM request: “ช่วยวางแผนเพิ่มระบบค้นหาสินค้า เสนอทางเลือกและคำถามที่จำเป็นก่อน จากนั้นผมจะเลือกแนวทาง” — use selected PM rules, create draft records only after authorized execution. Example RE request: “ช่วยวิเคราะห์ Requirement ของระบบค้นหาสินค้า อย่าเดาค่าที่ผมยังไม่ได้กำหนด” — use selected RE rules; preserve open questions, do not claim customer approval. The AI should consult relevant rules/templates and report actual evidence, not create every document for every conversation.

For the next session, ask the AI to read AGENTS.md, active knowledge, Project Context and relevant actual records/checkpoint. Ask a real question, decide the material scope, and observe whether AI performs routine work without repeated unnecessary approval. Try a scope change and verify it preserves old data and asks about material decisions. Use [PILOT.md](PILOT.md) for the full disposable protocol. Capture actual Windows version, AI host, reviewed commit, selected modules, outcome, friction and sanitized evidence. No automatic feedback transfer. Keep draft status and report failed/not-run checks honestly.

Updating the knowledge is a reviewed document change under ADOPTION.md, not a Manager upgrade. No stable release claim is made by this preview.

Optional after adoption: no Node.js/npm/browser/Mermaid required. If actual export is requested, use the [optional tooling guide](knowledge/core/tooling/README.md) and [Windows Mermaid setup](knowledge/core/tooling/diagram-rendering/MERMAID.md) on the actual execution host. Request separate approval before installation, and verify with synthetic smoke output; do not change application dependencies or security policies.
