# AISDF Architectural Decision Register

This register captures the architectural direction agreed for the new AISDF baseline. It is not a substitute for detailed specifications or Project-specific approval records.

## DEC-001 — AI Operating Framework

AISDF is an AI Operating Framework for Software Project Development. It defines how AI roles collaborate with humans, execute Project processes, manage Work Products, and follow governance. It is not centered on a mandatory installer, CLI, or additional runtime tool.

## DEC-002 — Hybrid AI Role Operating Model

Adopt both PM-centric orchestration and direct specialist-role access. Both paths share Project Context, Work Products, Decisions, Workflow, and Governance. Direct access does not bypass workflow controls, authority, or traceability.

## DEC-003 — User Intent Understanding

Interpret what the User wants the AI to do, not only the topic mentioned. Recognize inquiry, action request, advice request, review request, information/context, decision/approval, and discussion/exploration. Multiple intents may coexist. Apply the corresponding response, prerequisite, authority, and clarification rules.

## DEC-004 — Methodology Tailoring

Do not mandate one Project methodology. Support Agile, Waterfall, iterative, incremental, evolutionary, and hybrid approaches, tailored to Project context while retaining applicable ISO base coverage.

## DEC-005 — Formora as Separate Format and Editor Owner

Formora is a separate Project and owns the XML-based file-format specifications and the Human-facing Formora Application Editor. AISDF must follow published Formora specifications and must not create a competing format or duplicate schemas. The Application's View/Edit role and the AI's direct file access are specified in DEC-015.

## DEC-006 — Formora File-Based Integration Boundary

AISDF integrates with Formora primarily through the native XML files and the applicable published file-format specifications. AI reads and modifies those files directly; it does not depend on the Formora Application or require an API, SDK, MCP server, or runtime for file operations. Do not assume or invent schemas, extensions, attributes, or other format behavior before Formora defines them. Any future API-based integration is optional and outside the required AI file-operation path; it must be separately specified before use.

## DEC-007 — Project Data and Update Separation

Separate Framework-managed definitions, Project configuration, Project Context, and Project-owned Work Products. Framework updates must preserve Project customization, human edits, and generated Work Products. Changes require appropriate traceability and governance.

## DEC-008 — Human Authority and Governed Collaboration

Human direction, decisions, and approvals remain explicit. AI acts within assigned role and delegated authority. Work Product governance distinguishes editing, review, approval, and baselining; direct role access cannot bypass these controls.

## DEC-009 — ISO/IEC 29110-5-1-2:2025 as the Non-removable Base

Use ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile*, as the base for AISDF's software Project Management and Software Implementation coverage. Retain traceability to the full standard structure, including main-body clauses, roles, Work Products, tool considerations, and Annexes A–E. AISDF may add suitable extensions but must not silently remove or omit ISO-derived elements. Project tailoring records applicability and rationale without deleting the Framework mapping. Preserve the distinction between main-body requirements and informative annex guidance. Do not claim conformity or certification without a separate evidence-based assessment.

## DEC-010 — Specification and Usability Develop Together

Develop AISDF specifications and practical usability in parallel. Provide a usable initial Framework and draft Work Products early; use evidence and feedback from real Project adoption to refine the Framework through controlled revisions. Foundation and Architecture are established before detailed implementation.

## DEC-011 — Three Project Adoption Scenarios

Support (a) new Projects, (b) existing Projects without AISDF, and (c) existing AISDF Projects requesting a Framework update. New Projects receive an appropriate starter workspace and draft Work Products. Existing Projects are inspected and documented in Project Context before Work Product generation is expanded. Framework updates are explicitly initiated by the User.

## DEC-012 — Project Workspace Separation

Adopt the target separation:
- `.aisdf/framework/`: revision-identified Framework snapshot;
- `.aisdf/config/`: Project-owned Framework configuration and tailoring;
- `.aisdf/metadata/`: installation revision and update history;
- `.context/`: Project facts, architecture, constraints, decisions, and discovery;
- `document/`: Project-owned Work Products collaboratively used by humans and AI.

The exact metadata schema and detailed folder taxonomy remain open for specification. Existing Project conventions and data must be inspected and preserved during adoption.

## DEC-013 — Safe Framework Installation and Update

The canonical AISDF Repository is the source of Framework revisions; each adopting Project holds a local snapshot. Installation and update require an explicit User request. Update operations compare revisions, inspect local changes, update only Framework-managed content, and preserve Project configuration, Context, Work Products, source code, and human edits. Project-owned migrations are separate governed changes.

## DEC-014 — README as the Adoption Entry Point

The repository README must provide copy-ready prompts for installing AISDF into a new or existing Project and for checking/updating an installed Framework. Prompts must require inspection, planning, preservation of Project data, validation, and a clear report.

## DEC-015 — Formora as the Shared Native Collaboration Format

Formora is the native file-format owner and Human-facing Application Editor for AISDF's shared Work Products. The Formora Application provides View/Edit only and does not define or manage a document lifecycle. AI/AISDF reads, creates, validates, and edits the underlying XML files directly according to the applicable Formora specification; it does not use the Formora Application, and AI file operations do not depend on a Formora API, SDK, MCP server, or runtime. Human users View/Edit the same files through the Formora Application. The shared files are the single source of truth for artifact content.

Formora is the primary native collaboration format for AISDF Work Products from the outset, using Document (`.fdoc`) and Sheet (`.fsheet`) as the two primary file types. Markdown, Word, Excel, and other formats are not primary AISDF Work Product outputs; they may be added later for interoperability or used where external tools/repository conventions require them. AISDF must not invent Formora structures or extensions. DEC-017 defines the Formora-first Work Product strategy and Draft adoption policy. Formora itself has no lifecycle; any Project task status, review, approval, or baseline governance is owned by AISDF/Project processes.

The reviewed Formora Core/Document/Sheet 1.0.0 specifications are Draft and not release-ready. Until normative specifications and preservation-capable write behavior are demonstrated, AISDF must use explicit Draft compatibility gates, report partial validation limits, preserve IDs/references/order/unknown content, detect stale/concurrent edits where possible, and refuse lossy rewrites.

## DEC-016 — Separate Project Work Management from Framework Execution Work

Project Work Management Tasks are delivery/project activities assigned to Project roles or people, governed by Project plans/schedules/status and represented in Project Work Products (normally under `document/`). Framework Execution Work is the AI's own operational plan and step-by-step record for performing a Framework/repository task; it is kept under the private `.workspace/` area. These are distinct work domains: `.workspace/` is not the Project Work Product repository, and Project task status must not be conflated with AI execution progress.

## DEC-017 — Formora-first Work Product Strategy

AISDF adopts Formora as its primary native Work Product format from the outset and does not make Formora's normative completion a prerequisite for AISDF adoption or use. AISDF has exactly two primary native Work Product file types: Document (`.fdoc`) for document-oriented artifacts and Sheet (`.fsheet`) for structured Project data. Document covers artifacts such as Project Briefs, requirements, architecture, technical specifications, meeting records, decisions, and reports. Sheet covers tasks, backlogs, timelines, schedules, traceability, test cases/results, and resource allocation where supported by the adopted Formora Sheet specification. Gantt and Kanban are views over Sheet data, not separate file types.

AISDF adopts the current published Formora Core, Document, and Sheet specifications as its working contract even while Draft. The reviewed 1.0.0 specifications were Draft and not release-ready at AWR-045 reference revision `52229cd2fa1165c83e96078c52efc66925a03cc3`. Implementations must record the exact specification revision and supported capability level, use only defined structures and semantics, disclose partial validation, preserve unknown content and identifiers where required, and refuse unsupported or lossy writes. Incomplete Draft areas are tracked as constraints and future Formora specification work, not filled by AISDF invention.

Markdown, Word, Excel, CSV, JSON, and other formats are not primary AISDF Work Product output formats. Import/export, conversion, and external-tool-specific formats may be added later as interoperability capabilities without changing AISDF's Formora-first architecture.

## Open details

Detailed role catalogue, authority matrix, component interfaces, process/task definitions, Work Product catalogue, lifecycle transitions, task-status and board synchronization, traceability model, quality criteria, manifest schema, installation/update procedure, conflict resolution, and conformity evidence criteria remain to be designed and validated. No unresolved detail is silently treated as decided.

## DEC-018 — Adopt Current Formora Draft and Transition to Spreadsheet

**Status: Accepted by User — 2026-12-25.** This decision supersedes the format-selection and specification-baseline portions of DEC-015 and DEC-017 wherever they refer to `.fdoc` / `.fsheet` as the current primary outputs or treat the former Sheet extension as the current structured-data contract.

AISDF shall use the current published Formora specifications as its working contract now, even while they remain Draft and continue to evolve. The reviewed Formora repository is `devsabai/formora-spec`, branch `main`, revision `cbf2047ca7e3254ea2a8cdc83f2e31aa8763e0dc`.

The current `spec-index.json` declares Core 1.0.0 Draft, Document 1.0.0 Draft, Spreadsheet 1.0.0 Draft, and the former single-Sheet 1.0.0 extension Deprecated. AISDF has exactly two primary native Work Product file types:
- Document (`.fdocument`) for narrative/document-oriented Work Products.
- Spreadsheet (`.fspreadsheet`) for structured Project data. A Spreadsheet contains one or more Sheets; Sheet is not a standalone primary file type.

The former `.fdoc` and `.fsheet` are legacy filenames/formats, not targets for new AISDF outputs. They may be handled only through explicit legacy compatibility/import paths; filename changes alone are not migration. Do not apply deprecated single-Sheet formulas or semantics to the new Spreadsheet format.

Formora's Draft status is not a blocker to AISDF adoption. AISDF must pin the exact repository revision and specification versions, use only defined XML structures and semantics, declare actual validation/preservation capability, preserve IDs/references/order/unknown content, and refuse lossy writes. Future Formora changes trigger a compatibility review; AISDF does not silently float to new semantics or wait for normative release before using the currently adopted Draft.

At the reviewed revision, the Formora repository's 142 unit/semantic tests and repository validator passed locally. This evidence covers the published checks and fixtures only. It does not establish a preservation-capable Writer, complete security assurance, independent interoperability, a completed legacy importer, or Application runtime behavior. Formora itself still marks the specifications Draft and release readiness Not ready for normative release.

The authoritative detailed inventory, capability boundary, validation evidence, and implementation rules are in [Formora Specification Adoption Baseline](../architecture/formora-spec-adoption.md).

## DEC-019 — Refresh Formora Draft Baseline and Adopt Spreadsheet Formulas

**Status: Accepted as the current AISDF technical baseline — 2026-12-26.** This decision updates the revision pin established by DEC-018; it does not change the decision to use Formora Draft specifications while they continue evolving.

AISDF's reviewed Formora source is `devsabai/formora-spec`, branch `main`, revision `740012e4ce9cc094c37d93477612d0d7f515443a`. The index continues to declare Core 1.0.0, Document 1.0.0, and Spreadsheet 1.0.0 as Draft. The two primary AISDF output types remain `.fdocument` and `.fspreadsheet`; legacy `.fdoc` / `.fsheet` are not new-output targets.

Spreadsheet 1.0.0 now includes computed Fields and the companion Formula Language 1.0.0 contract. AISDF may use only its specified formula XML representation, A1 references/ranges, same-Spreadsheet cross-Sheet references through the required target Grid View reference, structural-edit preservation rules, deterministic safe evaluation semantics, and explicit supported function catalog. Formula source is authoritative; cached values are not. Unknown functions must not be approximated. Arbitrary external references, external-service entities, advanced analytics, automation, named styles, conditional formatting, charts, and pivot tables remain unsupported in this contract.

Latest reviewed validation evidence: 128 local unit/semantic tests passed; repository validation passed for 32 XML-family files, five XSDs, five Schematron sets and fixtures; GitHub Actions run #60 succeeded. These checks do not prove preservation-capable Reader/Writer behavior or independent AI interoperability. Four independent-AI interoperability prompts are prepared but execution remains pending; no independent pass is claimed. Formora specifications remain Draft.

The detailed capability, safety, validation, and interoperability boundaries are maintained in [Formora Specification Adoption Baseline](../architecture/formora-spec-adoption.md).

## DEC-020 — Human Accept in Formora Applies an AI Suggestion Atomically

**Status: Accepted by User — 2026-12-28.**

For changes to an existing authoritative AISDF Work Product, an AI role may prepare and submit a supported Formora Collaboration suggestion, but may not Accept or Reject it. The human reviewer uses the Formora Application to inspect the suggestion and make the decision. Under Formora Collaboration Extension 1.0.0, the human's Accept action is the approval decision and the canonical-content application in one atomic operation; Reject changes the suggestion state without changing canonical content. AISDF must not require a separate AI-operated Apply step after Accept or misrepresent the native operation as two independent events.

Each native suggestion contains exactly one operation. Formora does not define group atomicity or multi-suggestion partial approval. AISDF may split changes only when each suggestion is independently safe and meaningful; dependent/all-or-nothing changes must not be represented as separately actionable suggestions. The suggestion author descriptor is not authentication or authorization evidence. The deployed Application/governance environment must authenticate the human and establish decision authority.

At the time DEC-020 was accepted, this decision established the AISDF workflow direction only; it did not yet adopt Formora revision `f1cf1549b281afa12e5cfe76b04652fd2724f187` or change the then-current pin `740012e4ce9cc094c37d93477612d0d7f515443a`. It did not assert that any Formora Application build implements the required UI, authentication, authorization, atomic persistence, or audit evidence. Those capabilities require implementation-level verification. The detailed interaction contract is in [Document Suggestion and Human Review Interaction](../architecture/document-suggestion-and-approval-interaction.md).

The revision-pin statement above records the state when DEC-020 was accepted. DEC-021 subsequently adopts the reviewed `f1cf1549...` revision as the current Draft working contract; it does not change DEC-020's human-approval authority or waive the Application-level verification requirements.


## DEC-021 — Adopt Formora Collaboration Extension 1.0.0 as Working Contract

**Status: Accepted by User — 2026-12-28.**

AISDF adopts `devsabai/formora-spec`, branch `main`, revision `f1cf1549b281afa12e5cfe76b04652fd2724f187` as its current Formora Draft working specification contract. This updates the prior pin `740012e4ce9cc094c37d93477612d0d7f515443a`. Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, Repository, and Collaboration Extension 1.0.0 remain Draft. Adoption is not a Formora release, Stable designation, certification, or claim of full implementation conformance.

AISDF may use the Collaboration Extension 1.0.0 structures and semantics for supported `.fdocument` and `.fspreadsheet` collaboration payloads. A suggestion contains exactly one operation and uses the specified typed stable target and target snapshot digest. Suggest leaves canonical content unchanged. The human's Accept validates the target/snapshot and atomically applies the operation together with Accepted status; Reject changes suggestion state only. There is no native group transaction or all-or-nothing acceptance across multiple suggestions. Dependent changes must not be split into independently actionable suggestions unless each is independently safe and meaningful.

AI roles may prepare/submit supported suggestions but must not Accept or Reject on behalf of a human. The `author` descriptor is descriptive and is not identity or authorization evidence. Authentication, authorization, reviewer authority, Application UI, atomic persistence, and audit evidence remain deployment/Application responsibilities and are not proven by the specification. Stale or ambiguous targets must conflict without mutation; unsupported payload must be preserved or editing refused. Document targets are limited to supported plain-text Paragraph/Heading ranges; Spreadsheet targets require stable Sheet/Record/Field IDs, not coordinates.

The upstream extension's schemas, examples, and test tooling were inspected. Local independent execution was blocked because `pytest` and `lxml` are unavailable; no packages were installed. No local test pass, preservation-capable Reader/Writer behavior, deployed Application support, or independent AI interoperability is claimed. Formora remains not ready for normative release.

The authoritative revision inventory, detailed capability limits, and validation constraints are maintained in [Formora Specification Adoption Baseline](../architecture/formora-spec-adoption.md). This decision supersedes DEC-019's revision pin only; it does not alter the Formora-first file strategy, canonical `.fdocument` / `.fspreadsheet` formats, or DEC-020's human approval authority.


## DEC-022 — Adopt Formora Revision 0faf93b as Working Baseline

**Status:** Approved by User on 2026-12-28.

AISDF adopts `devsabai/formora-spec`, branch `main`, revision `0faf93b2399b5705e21fbabd488e5371fdce557f` as its current Formora Draft working specification contract, superseding the prior adopted revision `f1cf1549b281afa12e5cfe76b04652fd2724f187`. Core 1.0.0, Document 1.0.0, Spreadsheet 1.0.0, Repository, and Collaboration Extension 1.0.0 remain Draft. The canonical AISDF native Work Product formats remain `.fdocument` and `.fspreadsheet`.

This adoption incorporates the Document Image asset-path rule: binary assets are stored outside XML in the shared Project Folder top-level `images/` directory; Document Image `asset` values use safe Project-relative `images/...` paths; binary/Base64 payloads are prohibited in Document XML; unsafe/traversal paths are rejected; and missing assets must be reported without silently removing the Image element or reference. The rule applies to Documents within the Project and permits shared references across Documents and Spreadsheets.

AISDF shall revalidate applicable templates, prototypes, and generated Documents against this exact revision. Existing files must not be bulk-migrated or destructively rewritten without the applicable approval and preservation safeguards. The prior Collaboration Extension 1.0.0 adoption constraints and limitations remain unchanged.

This decision does not assert Formora Stable/release status, certification, full conformance, deployed Application UI/authentication/authorization support, audit evidence, or preservation-capable Reader/Writer interoperability. The review's 19/19 semantic unit-test result is limited evidence and is not a full conformance claim.

See [Formora Specification Adoption Baseline](../architecture/formora-spec-adoption.md) and review plan `.workspace/work/AWR-097.md`.
