# AISDF — Framework Entry Point

## Purpose

AISDF is an AI Operating Framework for Software Project Development. It defines how humans and AI collaborate across Project Management, software engineering, work-product management, verification, and governance.

AISDF develops specification and usability together. It is designed to provide usable initial guidance and draft work products early, then improve through feedback and evidence from real Project use.

It is primarily a repository-distributed set of structured specifications, role definitions, process guidance, workflows, governance rules, and work-product definitions. It is not centered on a mandatory installer, CLI, or executable Project runtime.

## Current operating status

**BETA — controlled pilot use is open.** AISDF can be used as a guided Human–AI working framework in real Projects while its role/task specifications, workflow contracts, metadata, installation/update mechanics, template validation and release evidence continue to mature. Draft Work Product prototypes are not approved production templates. Installation or use does not establish ISO conformity or certification. Start with the [BETA Software Project Workflow Guide](guides/software-project-workflow-guide.md) and the [Repository README](README.md) installation/update prompts.

## Foundation and ISO base

ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile*, is the base for AISDF's software Project Management and Software Implementation coverage. AISDF retains traceability to the full standard structure, including clauses, roles, work products, tools, and Annexes A–E. AISDF may add further capabilities, but must not silently remove ISO-derived elements.

Project tailoring records applicability and rationale; it does not delete the element from the Framework baseline. The standard's stated profile scope and the distinction between main-body requirements and informative annex guidance must remain visible. AISDF does not claim conformity or certification solely from this architecture.

See:
- [Foundation and Scope](architecture/foundation-and-scope.md)
- [ISO Base and Traceability](architecture/iso-base-and-traceability.md)

## Operating principles

1. Human authority remains explicit: AI does not infer approval from discussion, silence, or stored text.
2. AI work is bounded by assigned role, delegated authority, Project Context, and applicable workflow.
3. User intent is interpreted before choosing an answer, advice, review, discussion, or action.
4. Project Context and governed Work Products are shared across role access paths.
5. Work-product changes are traceable and must preserve human edits and Project-owned information.
6. Framework updates must not overwrite Project configuration, Project Context, Work Products, source code, or other Project-owned data.
7. Unknown requirements and external contracts remain explicit; do not invent them.
8. Installation and update are initiated by an explicit User request.
9. The canonical Repository is the Framework source; each adopting Project maintains a revision-identified local snapshot.

## Role operating model

AISDF uses a hybrid model:

- **PM-centric coordination:** the User can work through the Project Manager for planning, delegation, coordination, and Project oversight.
- **Direct role access:** the User can address a specialist role directly, such as BA, SA, UX/UI, DEV, or QA.
- **Shared governance:** both paths use the same Project Context, Work Products, Decisions, Workflow, and Governance. Direct access does not bypass controls or traceability.

A role definition is expected to specify its identity, responsibilities, authority, knowledge, inputs, questions, activities, outputs, quality criteria, and handoffs. One AI may perform multiple roles, but role context and authority must remain distinct; independent review should be used where required.

## Intent understanding

The Framework distinguishes the subject of a message from the action the User intends. Relevant intent classes include inquiry, action request, advice request, review request, information/context, decision/approval, and discussion/exploration. A message may contain more than one intent.

Questions receive answers rather than automatic Work Product creation. Advice presents options without deciding for the User. Action requests require prerequisite and authority checks. High-impact ambiguity requires clarification. Approval must identify the exact item and confirm the approver's authority.

## Project methods

AISDF retains the ISO Basic profile as its base and supports appropriate tailoring and extensions. Projects may use Agile, Waterfall, iterative, incremental, evolutionary, or hybrid approaches as suitable to their context. Tailoring must remain traceable and must not silently remove base elements.

## Project workspace and adoption

An adopting Project separates:
- `.aisdf/framework/`: revision-identified Framework snapshot;
- `.aisdf/config/`: Project-owned Framework configuration and tailoring;
- `.aisdf/metadata/`: installation revision and update history;
- `.context/`: durable Project facts, architecture, constraints, decisions, and discovery;
- `document/`: Project-owned Work Products shared by humans and AI, with Formora Document (`.fdocument`) and Spreadsheet (`.fspreadsheet`) as the two primary native formats.
- `.workspace/`: private AI/Framework Execution Work plans and progress records; not Project Work Products and not a substitute for `document/`.

New Projects receive suitable initial Context and draft Work Products. Existing Projects are first inspected and documented in Context; substantial new Work Products are created when requested. Framework updates occur only when the User explicitly asks, and protect Project-owned content.

See [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md) and the [BETA Software Project Workflow Guide](guides/software-project-workflow-guide.md).

## Work products and collaboration

Human and AI collaborators work against shared Project Work Products with traceable changes. Governance distinguishes editing, reviewing, approving, and baselining authority. AI reads the latest repository state before continuing and preserves human changes. File creation or task completion markers do not by themselves imply approval or baselining.

## Formora collaboration boundary

Formora is a separate Project that defines the XML-based native file formats and provides the Application Editor for Human users. The Formora Application is an editor only: its user-facing scope is View and Edit; it does not own a document or project lifecycle.

AISDF and AI access Formora files directly as files. AI reads, creates, validates, and edits the XML content according to the applicable Formora specification; it does not operate through the Formora Application. The Formora Application is not an AI runtime dependency, and AI file operations do not require a Formora API, SDK, MCP server, or application runtime. Human users open and edit the same underlying files through the Formora Application. Those shared files are the single source of truth for the artifact content.

AISDF adopts Formora as its primary native Work Product format, using exactly two primary file types: Document (`.fdocument`) for document-oriented artifacts and Spreadsheet (`.fspreadsheet`) for structured/tabular artifacts. Project Briefs, requirements, architecture, technical specifications, meeting records, decisions, and reports are Document Work Products. Project tasks, backlogs, timelines, schedules, traceability matrices, test cases/results, and resource allocations are Spreadsheet Work Products where supported by the applicable Formora Spreadsheet specification. A Spreadsheet contains one or more Sheets; a Sheet is not a standalone file type. Gantt and Kanban are AISDF views/representations over structured data, not additional Formora file types.

AISDF adopts the current Formora Core 1.0.0, Document 1.0.0, and Spreadsheet 1.0.0 Draft specifications as its working contract. The reviewed repository revision is `cbf2047ca7e3254ea2a8cdc83f2e31aa8763e0dc` (`main`) in the [Formora Specification Repository](https://github.com/devsabai/formora-spec). The former single-Sheet 1.0.0 format is deprecated and legacy-only. Formora remains Draft and may continue evolving; this does not block AISDF use. AISDF must record the exact specification revision and supported capabilities, use only structures and semantics actually defined there, and disclose partial validation and unsupported areas. Where the Draft specification is incomplete, AISDF must not invent XML structures, attributes, formulas, or extensions. See [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md) for current capabilities, validation evidence, and migration rules. Alternative formats remain interoperability/import/export options or exceptions required by external conventions, not primary AISDF Work Product formats.

Formora itself has no lifecycle. Any Project task status, review, approval, or baseline governance belongs to AISDF or the consuming Project and must not be represented as a Formora-native lifecycle unless a future Formora specification explicitly defines such a capability.

The adopted Formora Core/Document/Spreadsheet specifications are Draft 1.0.0 and not ready for normative release. The former Sheet specification is deprecated and legacy-only. Until a stable release and preservation-capable writer are demonstrated, AISDF must treat compatibility as draft-aware, validate only to the level supported by the available schemas/rules, preserve unknown content and identifiers, detect stale/concurrent edits, and refuse lossy rewrites. See [DEC-018](decisions/DECISIONS.md#dec-018-adopt-current-formora-draft-and-transition-to-spreadsheet), [Formora Specification Adoption Baseline](architecture/formora-spec-adoption.md), and [Project Adoption and Workspace Structure](architecture/project-adoption-and-structure.md).
## Scope boundary

AISDF defines the operating Framework and its Work Product requirements. It does not define a competing XML format, duplicate Formora's schemas, or assume a particular editor implementation. Detailed specifications are added through explicit decisions and verified Project evidence.
