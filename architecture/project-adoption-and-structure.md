# Project Adoption and Workspace Structure

**Status:** Agreed operating direction and target structure; exact metadata schema and automation behavior remain open for detailed design.

## 1. Purpose

This specification describes how a Project adopts AISDF and how Framework definitions are separated from Project knowledge and collaborative work products.

AISDF supports three adoption scenarios:
1. a new Project with no existing Project structure;
2. an existing Project that has not previously used AISDF;
3. a Project already using AISDF that the User explicitly asks to update.

Installation and update are user-initiated. The Framework Repository is the canonical source; the Project keeps a revision-identified local snapshot for AI reference during work.

## 2. Target workspace structure

The following is the agreed target direction. Exact filenames and deeper subfolders may be refined by later specifications.

```text
project-root/
├── .aisdf/
│   ├── framework/
│   │   ├── core/
│   │   ├── architecture/
│   │   ├── roles/
│   │   ├── processes/
│   │   ├── work-products/
│   │   ├── standards/
│   │   └── governance/
│   ├── config/
│   │   ├── project-profile.md
│   │   ├── methodology.md
│   │   └── role-configuration.md
│   └── metadata/
│       ├── manifest.md
│       └── update-history.md
├── .context/
│   ├── project-overview.md
│   ├── software-architecture.md
│   ├── technology-stack.md
│   ├── system-context.md
│   └── discovery/
├── document/
│   ├── project-management/   # Formora Document (.fdoc) and Sheet (.fsheet) Work Products
│   ├── requirements/
│   ├── architecture/
│   ├── development/
│   ├── testing/
│   └── quality/
├── .workspace/               # AI/framework execution work; private, not Project Work Products
├── src/
└── README.md
```

This is a target example, not a requirement to create every listed file or folder in every Project. Existing Project conventions and folder names must be inspected before adoption; AISDF must avoid collisions and preserve existing content.

## 3. Ownership boundaries

| Location | Purpose | Ownership and update rule |
|---|---|---|
| `.aisdf/framework/` | Installed Framework snapshot used by AI | Framework-managed; updated only through explicit adoption/update procedure |
| `.aisdf/config/` | Project's selected methodology, role setup, and Framework tailoring | Project-owned configuration; preserve and reconcile, never blindly replace |
| `.aisdf/metadata/` | Installed revision, source, compatibility, and update history | Mixed ownership by field; exact schema remains to be specified |
| `.context/` | Project facts, architecture, constraints, technology, decisions, and discovery | Project-owned source of Project knowledge; AI may propose/update under governance |
| `document/` | Work Products collaboratively used by User and AI | Project-owned; AI can create/update within authority; preserve direct human edits |
| Source folders | Application and other Project assets | Project-owned; never treated as Framework installation targets |

### 3.1 Source-of-truth rules

- The canonical AISDF Repository is the source of Framework revisions.
- `.aisdf/framework/` is the Project's installed snapshot, not an independent canonical Framework.
- `.aisdf/config/` records how the Project uses or tailors the Framework.
- `.context/` is the durable source for Project context facts and decisions designated there.
- `document/` is the source for the current state of Project Work Products, including Project plans and Project Work Management Task status where defined. Formora Document (`.fdoc`) and Sheet (`.fsheet`) are the primary formats for these shared artifacts; AI accesses the XML directly and Human users use the Formora Application to View/Edit the same files.
- `.workspace/` holds AISDF/AI Framework Execution Work such as the AI's execution plans, progress records, and validation notes. It is not a Project Work Product repository, is not a substitute for `document/`, and should remain private/local unless explicitly designated otherwise.
- Source code and other Project assets remain authoritative for their respective implementation content.
- Conversation history can provide context but must not replace the current repository files as the durable Project record.

A fact or status should have one designated authoritative location. Other documents may link or reference it rather than create conflicting copies.

## 4. Scenario A — New Project

When the User asks the AI to install AISDF from the Repository in a new Project:

1. Read the Framework entry point, installation guidance, and required specifications.
2. Inspect the target directory and confirm it is genuinely new or identify any existing files.
3. Prepare a plan and identify any missing Project decisions or assumptions.
4. Create the agreed AISDF workspace structure without generating unnecessary empty directories.
5. Install a revision-identified Framework snapshot in `.aisdf/framework/`.
6. Create the initial `.aisdf/config/` and `.aisdf/metadata/` records.
7. Elicit the Project purpose, goals, constraints, stakeholders, and other required inputs.
8. Create initial Project Context and appropriate starter Work Products in `.context/` and `document/`.
9. Report created files, selected assumptions, unresolved decisions, and next steps.

AI-generated plans/specifications are initial drafts unless an authorized human approves them. Do not imply that installation itself approves a Project baseline.

## 5. Scenario B — Existing Project without AISDF

When the User asks to install AISDF into an existing Project:

1. Inspect the repository structure, source code, existing documentation, configuration, and available project history.
2. Identify existing authoritative documents and avoid creating duplicate sources of truth.
3. Prepare a discovery report and record supported Project facts, architecture, technology, constraints, and uncertainties in `.context/`.
4. Create `.aisdf/` and install a revision-identified Framework snapshot.
5. Establish only the minimum configuration needed to adopt AISDF.
6. Do not create a large set of new Work Products automatically. Wait for the User to request work by role or outcome, then create or adopt the relevant Work Products.
7. Preserve existing documents and link/map them to AISDF Work Product definitions where appropriate.
8. Report discovered facts, assumptions, conflicts, gaps, and recommended next actions.

Discovery must distinguish verified facts from inference and unknowns. The AI must not invent missing architecture or Project decisions.

## 6. Scenario C — Update an existing AISDF Project

Framework updates are never automatic. The User explicitly asks the AI to check and update the Framework.

1. Read the installed manifest and identify the exact current Framework revision and any local Framework customizations.
2. Inspect the canonical Repository and identify the candidate target revision.
3. Compare revisions and summarize changes, deprecations, additions, compatibility impacts, and migration requirements.
4. Inspect Project configuration and affected references before changing files.
5. Prepare an update plan that identifies conflicts and protected Project-owned paths.
6. Update only Framework-managed content under `.aisdf/framework/` using a controlled adopt/update process.
7. Reconcile `.aisdf/config/` changes explicitly; do not overwrite Project choices.
8. Do not rewrite `.context/`, `document/`, source code, or unrelated Project files as part of a Framework update. If migration of a Project-owned artifact is necessary, treat it as a separate proposed change with explicit review and authority.
9. Update revision metadata and history only after successful validation.
10. Report adopted changes, retained local customizations, unresolved conflicts, validation, and follow-up actions.

A newer Repository revision does not itself authorize an update. The User's request initiates the update process; consequential conflicts and Project-owned migrations remain governed.

## 7. Installation and update safety

- Inspect before creating, renaming, or replacing files.
- Preserve all existing Project files and local edits.
- Never use a broad copy/overwrite operation across the Project root.
- Keep Framework-managed content, Project configuration, Project Context, and Work Products separate.
- Detect local modifications to Framework-managed files before updating; do not silently discard them.
- Prefer revision-aware comparison and explicit conflict resolution over blind replacement.
- Record the exact source revision, installed revision, operation date, and outcome in metadata when the metadata schema is specified.
- Validate internal links, required files, compatibility, and affected work-product references after an update.
- If safe reconciliation is not possible, stop the affected change and ask the User for a decision.

## 8. Work Product collaboration and Formora files

Work Products in `document/` are shared working artifacts. Formora is the primary native file format for these artifacts from the outset, using exactly two primary file types: Document (`.fdoc`) for document-oriented content and Sheet (`.fsheet`) for structured Project data. Tasks, backlogs, timelines, schedules, traceability, test cases/results, and resource allocation belong in Sheet where supported by the adopted specification. Gantt and Kanban are views over Sheet data, not separate file types. The current published Formora Core/Document/Sheet Draft specifications are adopted as the working contract; AISDF can be used before Formora reaches normative release.

- AI reads and writes the XML files directly; it does not use the Formora Application to perform file operations.
- Human users open and edit the same underlying files through the Formora Application, whose scope is View/Edit only.
- The shared file is the single source of truth for artifact content; neither an AI-only copy nor an editor-only copy is authoritative.
- Formora has no document lifecycle. Project task status, review, approval, and baseline governance are defined by AISDF/Project processes and remain separate from the editor and file format.
- Before continuing work, AI reads the current file and checks for newer changes. It must preserve IDs, references, ordering, and unknown content where required by the format contract.
- AI must detect stale/concurrent edits where possible and must not overwrite newer human changes. If safe preservation cannot be guaranteed, it must stop or use a read-only path rather than perform a lossy rewrite.
- Approval and baselining remain explicit Project governance events; file creation or a task checkbox alone does not imply approval.

Task status belongs in the designated Project Work Product or Project system of record. Gantt, Kanban, and other views must derive from or synchronize with authoritative Project task data under a separately specified contract.

### 8.1 Formora Draft adoption and compatibility policy

AISDF does not wait for Formora to reach normative release. It adopts the current published Core, Document, and Sheet specifications as the working file contract from the outset. The AWR-045 review examined the [Formora Specification Repository](https://github.com/devsabai/formora-spec) at revision `52229cd2fa1165c83e96078c52efc66925a03cc3`; Core, Document, and Sheet 1.0.0 were Draft and not release-ready at that revision. Record the exact specification revision used by each Framework release or adopting Project.

The two primary Work Product types are Document (`.fdoc`) and Sheet (`.fsheet`). AISDF creates these as its default outputs. Other formats are not parallel primary formats; import/export, conversion, or external-tool-specific formats may be added later as interoperability capabilities.

The Formora Core, Document, and Sheet specifications reviewed for this architecture are Draft 1.0.0 and are not ready for normative release. Until normative specifications and preservation-capable Writer behavior are demonstrated:
- treat the XML structures and extensions as draft contracts and record the exact specification revision used;
- use available XSD/Schematron validation only as partial evidence, not proof of full conformance;
- do not destructively rewrite existing files when unknown-content preservation cannot be guaranteed;
- refuse unsupported or lossy updates and report the reason;
- AISDF adoption explicitly authorizes creating new `.fdoc` and `.fsheet` artifacts using capabilities defined by the adopted Draft specifications; a consuming Project may impose stricter local restrictions.

## 9. Open specifications

The following details require subsequent design:
- manifest fields and revision identification;
- exact installation package and snapshot composition;
- Framework file ownership markers and customization detection;
- merge/conflict strategy for Framework-local edits;
- Project discovery checklist and confidence/evidence model;
- exact Work Product directory taxonomy and naming;
- task status model and synchronization with schedules/boards;
- backup, rollback, and recovery requirements;
- compatibility and migration policy between Framework revisions.
