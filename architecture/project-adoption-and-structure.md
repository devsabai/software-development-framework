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
│   ├── project-management/
│   ├── requirements/
│   ├── architecture/
│   ├── development/
│   ├── testing/
│   └── quality/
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
- `document/` is the source for the current state of its Work Products, including plans and task status where the Project defines them.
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

## 8. Work Product collaboration

Work Products in `document/` are shared working artifacts:
- AI may create a draft based on approved context and task instructions.
- User may edit files directly in the repository.
- Before continuing work, AI reads the current Work Product and checks its status and changes.
- AI may update task status and related plans when authorized by the Project workflow.
- AI must preserve human edits and resolve conflicting changes transparently.
- Approval and baselining remain explicit governance events; file creation or a task checkbox alone does not imply approval.

Task status should be maintained in the designated Project Work Product or system of record. If a Gantt, Kanban, or spreadsheet view is introduced later, it must derive from or synchronize with the authoritative task data under a separately defined contract.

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
