# AI-Assisted Software Development Framework (AISDF)

> **STATUS: BETA — Pilot use is open.** AISDF is ready for controlled trial use in real software Projects. Expect incomplete specifications, Draft templates and evolving installation/update guidance. Use feedback to improve the Framework; do not treat Beta as a production-readiness, ISO conformity or certification claim.

AISDF is an **AI Operating Framework for Software Project Development**. It defines how AI roles collaborate with people, follow Project processes, manage shared Work Products, and operate within human-directed governance.

AISDF develops its specification and practical usability together: the Framework provides a useful starting point early, Projects use it in real work, and evidence from that use informs controlled improvements.

## Operating model

- **Human directs and decides.** People establish goals, resolve consequential questions, and approve governed outcomes.
- **AI performs delegated work.** AI analyzes, proposes, creates and updates Work Products, coordinates roles, verifies work, and reports evidence within its authority.
- **The Framework defines the way of working.** A consuming Project provides its own context, constraints, decisions, and Work Products.
- **Shared files are the working record.** AI must read the current Project files before continuing work; conversation history does not replace the repository's authoritative records.
- **Formora-first Work Products.** AISDF creates shared Project Work Products primarily as Formora Document (`.fdocument`) and Spreadsheet (`.fspreadsheet`) files. The current Formora Core/Document/Spreadsheet Draft specifications are adopted as the working contract with explicit limitations; legacy `.fdoc` and `.fsheet` are import-only, and alternative formats/conversion are future interoperability capabilities. AI works directly with the XML files; Human users View/Edit those same files through the Formora Application, which has no lifecycle and is not an AI runtime dependency.
- **Separate Project work from AI execution work.** Project Work Management Tasks and Work Products belong to the Project (normally `document/`); AI Framework Execution Work belongs in the private `.workspace/` area.
- **No mandatory methodology.** Projects may use Agile, Waterfall, iterative, incremental, evolutionary, or hybrid approaches as appropriate.
- **ISO-based, extensible.** ISO/IEC 29110-5-1-2:2025 is the base for the software Basic profile coverage. AISDF retains traceability to the full base and adds extensions without silently removing ISO-derived elements.

## Start here

1. Read [AISDF Framework Entry Point](AISDF.md).
2. Review [BETA Software Project Workflow Guide](guides/software-project-workflow-guide.md) before starting a Project. It shows the end-to-end process, ISO activity positions, User inputs, AI roles, Work Products and handoffs.
3. Review [Architecture Overview](architecture/overview.md).
4. Understand [Foundation and Scope](architecture/foundation-and-scope.md), [Component Architecture](architecture/component-architecture.md), [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md), and [ISO Base and Traceability](architecture/iso-base-and-traceability.md).
5. Review the [Formora collaboration boundary](AISDF.md#formora-collaboration-boundary), [Decision Register](decisions/DECISIONS.md), and [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md).
6. Use one of the prompts below to ask an AI to install or update AISDF in a Project.

## Install AISDF into a Project

Copy the following prompt into the AI working in the target Project. It is designed for a new or existing repository. The AI must inspect the Project and this Repository before changing files.

```text
Install AISDF BETA into the current Project from the official Repository:
https://github.com/devsabai/software-development-framework

Please work in a safe, inspect-first manner:

1. Read the official Repository README, AISDF.md, the BETA Software Project Workflow Guide, Project Adoption and Workspace Structure, ISO Base and Traceability, and the current Master Roadmap. Identify the exact Repository commit/revision you are using; do not rely on the word "latest".
2. Inspect the target Project's branch, working tree, directory structure, existing documentation, source code, configuration, and current AISDF files. Classify it as:
   - a new Project;
   - an existing Project without AISDF; or
   - an already AISDF-enabled Project.
3. Prepare an installation plan before changing anything. State the target paths, exact Framework revision, method, assumptions, protected paths, conflicts, risks and validation criteria. Wait for my approval of the plan.
4. Preserve all existing Project files, human edits, local configuration, source code, private data, and uncommitted changes. Do not clone or extract the Framework over the Project root.
5. The intended separation is:
   - `.aisdf/framework/`: revision-identified Framework snapshot;
   - `.aisdf/config/`: Project-owned role/method/tailoring configuration;
   - `.aisdf/metadata/`: installation manifest and update history;
   - `.context/`: Project facts, architecture, constraints, decisions and discovery;
   - `document/`: Project Work Products;
   - `.workspace/`: private AI execution plans and notes.
   Inspect existing conventions first; do not create unnecessary empty folders or duplicate sources of truth.
6. If Git and network access are available, retrieve the exact reviewed Repository commit into a temporary staging area inside `.aisdf/` (not the Project root), export its tracked files as a snapshot, inspect the inventory, and then install into `.aisdf/framework/`. Exclude Git internals, temporary staging data, secrets, local caches and private execution notes. If this cannot be done safely with available tools, stop and ask me; do not fabricate an installed snapshot.
7. The manifest schema is still BETA and not a finalized contract. Create a clearly labelled human-readable `.aisdf/metadata/manifest.md` recording at least the source URL, exact commit SHA, branch/tag if applicable, installation date, installation method, snapshot scope, validation result, and a SHA-256 inventory of installed Framework files. Record local overrides/customizations separately. Create/update `update-history.md` only after successful validation.
8. For an existing Project, perform discovery first. Record only supported facts in `.context/`, distinguishing verified facts, User-provided facts, inferences, assumptions and unknowns. Do not generate a large set of new Work Products unless I request them.
9. For a new Project, guide me through the checklist in the Workflow Guide. Ask one useful question at a time. Do not invent customer, scope, budget, dates, technology or acceptance decisions.
10. Treat all generated Work Products as Draft until the authorized human approves them. Preserve ISO WP.01–WP.23 and applicable task/role assignments. Do not claim ISO conformity or certification.
11. Validate installed files, links, revision identity, checksum inventory and path ownership. Report created/changed files, exact revision, checks performed/not run, assumptions, conflicts, and recommended next step.

Do not overwrite, rename or delete existing content. Do not commit, push, or publish Project changes unless I explicitly authorize that action.
```

## Review / update an installed AISDF Framework

Use this prompt in an AISDF-enabled Project when you want to inspect a newer Framework revision. It separates review from applying the update.

```text
Review the installed AISDF Framework and prepare a controlled BETA update from:
https://github.com/devsabai/software-development-framework

Please:

1. Read `.aisdf/metadata/manifest.md` and `update-history.md`, if present. Identify the exact installed commit and the recorded SHA-256 inventory.
2. Inspect `.aisdf/framework/` and detect local edits, added files, missing files, and customizations by comparing actual files with the recorded inventory and installed revision. Do not assume the snapshot is pristine.
3. If the manifest is missing, incomplete, or does not identify an exact installed revision, do not guess. Report the uncertainty and prepare a recovery/re-baselining proposal for my decision before any replacement.
4. Inspect the official Repository and identify the candidate target commit SHA. Read its README, AISDF.md, Workflow Guide, adoption guidance, release notes (if any), and roadmap.
5. Compare the installed and target revisions. Summarize additions, changes, removals, deprecations, compatibility impacts, migration requirements and any changes to ISO mappings or Work Product definitions.
6. Classify every affected file as unchanged, safe Framework update, locally modified conflict, Project-owned customization, or obsolete. Never discard a local change merely because the upstream file changed.
7. Prepare an update plan listing exact files/paths to add, update, retain or remove; protected paths; conflicts; migration proposals; validation and rollback approach. Do not apply it until I explicitly approve the plan.
8. After approval, stage the target snapshot under a temporary path inside `.aisdf/`. Update only approved Framework-managed files under `.aisdf/framework/`. Preserve `.aisdf/config/`, `.context/`, `document/`, source code, Project documentation, human edits and all other Project-owned data.
9. Do not automatically migrate Project-owned Work Products or configuration. Propose each required migration separately and wait for explicit approval.
10. Validate the resulting snapshot, links, checksums, revision identity and affected references. Update the manifest and append update history only after successful validation. Keep the previous snapshot recoverable until validation passes.
11. Report the previous and new commit SHAs, files changed, local customizations preserved, conflicts, checks run/not run, rollback location/approach and remaining actions.

A newer commit is not by itself approval to update. Do not use a broad copy/overwrite operation, force reset, clean, or delete local changes. Do not commit or push Project changes unless I explicitly authorize it.
```

## BETA usage notes

- Start with `@PM` when you want coordinated discovery and project management, or address a specialist role directly when you know the task. Follow the active Project's role configuration.
- Use the [Workflow Guide](guides/software-project-workflow-guide.md) to prepare customer, requirements, design, development and test inputs. Unknown information can be discovered collaboratively; do not make up answers to complete a form.
- Treat the current Work Product prototypes as Draft. Check their individual review/approval records and the [Master Roadmap](roadmap.md) before using them as authoritative templates.
- Installation is a guided repository snapshot/adoption process, not a claim that a complete automated installer or runtime has been implemented. Metadata conventions are BETA and may evolve.
- Give feedback by recording the observed behavior, expected behavior, exact Framework commit, affected file/Work Product, and reproducible example. Separate a bug report from a proposed design change.

## Architecture and decisions

- [Architecture Overview](architecture/overview.md)
- [Foundation and Scope](architecture/foundation-and-scope.md)
- [Component Architecture](architecture/component-architecture.md)
- [Role Model and Collaboration Workflow](architecture/role-model-and-collaboration-workflow.md)
- [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md)
- [ISO Base and Traceability](architecture/iso-base-and-traceability.md)
- [Architectural Decision Register](decisions/DECISIONS.md)

## Status and limitations

**AISDF is BETA and open for controlled pilot use.** The Foundation, architecture direction, core WP catalogue and a number of Draft template prototypes are documented. Detailed role catalogues, task specifications, workflow contracts, metadata contracts, installation/update automation, complete ISO traceability/evidence mapping, technical validation and release evidence remain in progress. See [Master Roadmap](roadmap.md) for current status and decision gates.

The Framework is usable as a guided working method, but not yet a fully automated or formally released product. The current Formora Core/Document/Spreadsheet specifications are Draft working contracts; prototype validation and Application preservation checks are incomplete. Do not treat a Draft prototype as an approved production template.

AISDF does not claim ISO conformity or certification merely because it is installed or used. Project applicability, tailoring and implementation evidence must be assessed separately.

## Master Roadmap

See [`roadmap.md`](roadmap.md) for the reconciled AISDF Framework and WP.01–WP.23 execution roadmap, current approval/prototype status, validation gaps, dependencies, and decision gates. The roadmap is a planning baseline, not an approval or ISO conformity claim.

---

*BETA feedback and controlled iteration are part of the intended adoption model.*
