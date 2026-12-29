# AI-Assisted Software Development Framework (AISDF)

AISDF is an **AI Operating Framework for Software Project Development**. It defines how AI roles collaborate with people, follow project processes, manage shared work products, and operate within human-directed governance.

AISDF develops its specification and practical usability together: the Framework provides a useful starting point early, Projects use it in real work, and evidence from that use informs controlled improvements.

## Operating model

- **Human directs and decides.** People establish goals, resolve consequential questions, and approve governed outcomes.
- **AI performs delegated work.** AI analyzes, proposes, creates and updates work products, coordinates roles, verifies work, and reports evidence within its authority.
- **The Framework defines the way of working.** A consuming Project provides its own context, constraints, decisions, and work products.
- **Shared files are the working record.** AI must read the current Project files before continuing work; conversation history does not replace the repository's authoritative records.
- **Formora-first Work Products.** AISDF creates shared Project Work Products primarily as Formora Document (`.fdocument`) and Spreadsheet (`.fspreadsheet`) files. The current Formora Core/Document/Spreadsheet Draft specifications are adopted as the working contract with explicit limitations; legacy `.fdoc` and `.fsheet` files are import-only, and alternative formats/conversion are future interoperability capabilities. AI works directly with the XML files; Human users View/Edit those same files through the Formora Application, which has no lifecycle and is not an AI runtime dependency.
- **Separate Project work from AI execution work.** Project Work Management Tasks and Work Products belong to the Project (normally `document/`); AI Framework Execution Work belongs in the private `.workspace/` area.
- **No mandatory methodology.** Projects may use Agile, Waterfall, iterative, incremental, evolutionary, or hybrid approaches as appropriate.
- **ISO-based, extensible.** ISO/IEC 29110-5-1-2:2025 is the base for the software Basic profile coverage. AISDF retains traceability to the full base and adds extensions without silently removing ISO-derived elements.

## Start here

1. Read [AISDF Framework Entry Point](AISDF.md).
2. Review [Architecture Overview](architecture/overview.md).
3. Understand [Foundation and Scope](architecture/foundation-and-scope.md), [Component Architecture](architecture/component-architecture.md), [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md), and [ISO Base and Traceability](architecture/iso-base-and-traceability.md).
4. Review the [Formora collaboration boundary](AISDF.md#formora-collaboration-boundary) and [Decision Register](decisions/DECISIONS.md).
5. Review the [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md) for the currently pinned Draft formats and compatibility rules.
5. Use one of the prompts below to ask an AI to install or update AISDF in a Project.

## Install AISDF into a Project

Copy the following prompt into the AI working in the target Project. The AI must inspect the Project and the Repository instructions before changing files.

```text
Install AISDF into the current Project from the official Repository:
https://github.com/devsabai/software-development-framework

Please:
1. Read the Repository README and the required Framework specifications, including installation/adoption guidance.
2. Inspect the current Project and determine whether it is new, an existing Project without AISDF, or already an AISDF Project.
3. Prepare an installation plan before changing any files. Explain scope, assumptions, risks, and protected existing content.
4. For an existing Project, inspect source code and existing documentation first. Record verified architecture, technology, constraints, decisions, and uncertainties in .context/. Do not invent missing facts.
5. Establish the target .aisdf/, .context/, and document/ responsibilities described by AISDF. Respect existing Project conventions and avoid duplicate sources of truth.
6. Install a revision-identified Framework snapshot under .aisdf/framework/ and establish Project-specific configuration and installation metadata.
7. For a new Project, create appropriate initial Context and draft Work Products. For an existing Project, create discovery Context first and wait for my direction before generating a large set of new Work Products.
8. Preserve all existing files, Project customizations, human edits, source code, and private data. Do not blindly overwrite, rename, or delete anything.
9. Validate the installation and report created/changed files, Framework revision, assumptions, unresolved issues, and recommended next steps.

Treat generated Work Products as drafts unless I explicitly approve them. Ask before any consequential change that cannot be safely reconciled.
```

## Update an installed AISDF Framework

Copy the following prompt into the AI working in the AISDF-enabled Project when you want to check for a newer Framework revision.

```text
Check the official AISDF Repository for a newer Framework revision and prepare to update this Project:
https://github.com/devsabai/software-development-framework

Please:
1. Read the installed .aisdf/metadata/manifest.md and identify the exact current Framework revision.
2. Inspect the official Repository and identify the candidate target revision.
3. Compare the current and target Framework revisions. Summarize additions, changes, deprecations, compatibility impacts, and migration needs.
4. Inspect local Framework modifications and Project-specific configuration before changing anything.
5. Prepare an update plan with explicit scope, risks, protected paths, and validation criteria.
6. Update only Framework-managed content under .aisdf/framework/ through a controlled, revision-aware process.
7. Preserve .aisdf/config/, .context/, document/, source code, existing Project documentation, and all human edits. Do not overwrite Project-owned files as part of a Framework update.
8. If a Project-owned artifact needs migration, propose it separately and wait for my approval before changing it.
9. Validate the result, update installation metadata/history only after successful validation, and report the installed revision, changes, conflicts, and remaining actions.

Do not update automatically merely because a newer revision exists. Do not discard local changes or resolve consequential conflicts by assumption.
```

## Architecture and decisions

- [Architecture Overview](architecture/overview.md)
- [Foundation and Scope](architecture/foundation-and-scope.md)
- [Component Architecture](architecture/component-architecture.md)
- [Role Model and Collaboration Workflow](architecture/role-model-and-collaboration-workflow.md)
- [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md)
- [ISO Base and Traceability](architecture/iso-base-and-traceability.md)
- [Architectural Decision Register](decisions/DECISIONS.md)

## Status

This repository is the clean-start baseline for AISDF. Foundation and architecture direction are documented; detailed role catalogues, task specifications, work-product definitions, workflow states, metadata contracts, installation/update mechanics, and evidence-based conformity criteria remain to be developed and validated.

The Framework does not claim ISO conformity or certification merely by being installed. Project applicability and implementation evidence must be assessed separately.

## Master Roadmap

See [`roadmap.md`](roadmap.md) for the reconciled AISDF Framework and WP.01–WP.23 execution roadmap, current approval/prototype status, validation gaps, dependencies, and decision gates. The roadmap is a planning baseline, not an approval or ISO conformity claim.
