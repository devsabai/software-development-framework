# Formora Specification Adoption Baseline

**Status:** Adopted working contract for AISDF; source specifications remain Draft and continue to evolve.
**Reviewed repository:** https://github.com/devsabai/formora-spec
**Reviewed revision:** `740012e4ce9cc094c37d93477612d0d7f515443a` (`main`, 2026-12-26)
**Decision:** [DEC-018](../decisions/DECISIONS.md#dec-018-adopt-current-formora-draft-and-transition-to-spreadsheet)

## 1. Adoption decision

AISDF uses the current published Formora specifications as its working file-format contract now. Formora remaining Draft or changing in future is not a reason to pause AISDF development. This adoption is controlled and revision-aware: each implementation or adopting Project records the exact Formora repository revision, specification versions, and capability level it uses.

This document records the source state reviewed at the revision above. It does not freeze Formora, promote Draft specifications to Stable/Released, or claim conformance beyond the checks actually performed. When Formora changes, AISDF reviews the new revision and updates this baseline deliberately.

## 2. Current specification inventory

The source `spec-index.json` at the reviewed revision declares the following:

| Specification | Version | Status | Namespace / role | Canonical file |
|---|---:|---|---|---|
| Core | 1.0.0 | Draft | `urn:formora:core:1`; shared XML contract | Used by both formats |
| Document | 1.0.0 | Draft | `urn:formora:document:1` | `.fdocument` |
| Spreadsheet | 1.0.0 | Draft | `urn:formora:spreadsheet:1` | `.fspreadsheet` |
| Legacy Sheet | 1.0.0 | Deprecated | `urn:formora:sheet:1`; prior single-Sheet format | `.fsheet`, legacy input only |

The index itself is Draft. Version directory names do not mean that a specification has been released.

**Important transition:** `.fdoc` is a legacy filename for the unchanged Document XML root/namespace; `.fdocument` is the canonical Document filename. `.fsheet` is the legacy single-Sheet format; `.fspreadsheet` is the new Spreadsheet container format. A Sheet is now an entity inside a Spreadsheet, not a separate primary file type. Renaming a legacy file is not migration.

## 3. AISDF primary Work Product formats

AISDF has exactly two primary native Formora Work Product file types:

1. **Document — `.fdocument`** for narrative and document-oriented Work Products: Agreement, Project Brief, Requirements Specification, Software Design, meeting/review records, decisions, reports, and delivery/acceptance documentation.
2. **Spreadsheet — `.fspreadsheet`** for structured Project data where supported: Project task data, backlogs, schedules/timelines, traceability, test cases/results, structured registers, and resource allocation.

Spreadsheet 1.0.0 defines a single Spreadsheet file with one or more Sheets. Each Sheet contains one or more Tables, records, typed Fields, and Views. Grid is a View, not a file type or identity container. Gantt and Kanban remain AISDF views/representations over structured data; they are not separate Formora formats and must not be assumed to exist as native Formora view types.

AISDF must not create new `.fdoc` or `.fsheet` files. Existing legacy files may be read/imported only through an explicit compatibility path supported by the applicable specification. Migration must not happen by filename change, silent rewrite, or data loss.

## 4. Supported capability baseline

### 4.1 Core 1.0.0

Core defines the common XML contract, including:
- XML 1.0 and UTF-8 requirements, extension-owned roots, namespace-based vocabulary identity, and root identity/version attributes;
- Semantic Version and Core Version Range parsing/compatibility;
- Core metadata and extension manifests/dependency manifests;
- explicit selection of Draft dependencies for an operation;
- shared data types, stable IDs, typed references, and identity rules;
- semantic preservation of unknown elements/attributes, namespace context, comments, processing instructions, and CDATA character content;
- validation stages/diagnostics and secure XML processing requirements.

Core distinguishes Reader, Preservation Reader, and Writer conformance levels. Successful parsing or schema validation alone does not prove preservation-capable Writer behavior. If preservation cannot be guaranteed, destructive whole-document writes must be refused.

### 4.2 Document 1.0.0

Document is a flow-based rich-document model. The Draft defines Sections, page setup/layout, headers/footers, paragraphs/headings, inline formatting, lists/numbering, quotes, images/assets, text boxes, tables, bookmarks/references/hyperlinks, footnotes, citations/bibliography, TOC, index, styles, and explicit page/section breaks. It excludes nested Text Boxes, Endnotes, collaboration annotations/comments/suggestions, macros, arbitrary code, and live external entities.

The canonical file is `.fdocument`. `.fdoc` is accepted only as an explicitly handled legacy filename for the unchanged Document root/namespace.

### 4.3 Spreadsheet 1.0.0

Spreadsheet is a multi-Sheet structured-data container. The Draft defines:
- Spreadsheet, Sheet, Table, Field, Record, Value, and View identity/scope;
- typed fields: text, integer, decimal, boolean, date, date-time, enum, and reference;
- missing, explicit null, and empty string as distinct states;
- Grid Views over records and fields, with stable IDs independent of row/column positions;
- inline enum dropdowns with stable option IDs;
- cross-Sheet reference dropdowns using target Sheet/Table/Field IDs and target Record IDs;
- reference deletion policies `restrict` and `clear`, including atomic deletion behavior;
- basic Field/Value formatting for width, alignment, wrapping, emphasis, colors, number display, and date display;
- computed Fields with formula source stored separately from optional non-authoritative cached values;
- A1 formula references, ranges, absolute/mixed references, and same-Spreadsheet cross-Sheet references; cross-Sheet references must identify the target Sheet's Grid View via `formula-view-ref`;
- atomic formula-reference maintenance for structural edits: preserve logical cell identity or fail atomically;
- deterministic, safe, locale-independent formula evaluation without executing formula text as host-language code;
- the explicit initial function catalog in the companion Formula Language 1.0.0 specification;
- legacy import mapping constraints for the old single-Sheet format.

Formula syntax, XML representation, function behavior, dependency evaluation, and error semantics are defined by `extensions/spreadsheet/1.0.0/formula-language.md`. Formula source begins with `=` and is stored in a `formula` child; optional `cached-value` is never authoritative; formula Fields are marked `computed="true"`. The initial function catalog includes aggregation (`SUM`, `AVERAGE`, `MIN`, `MAX`, `COUNT`, `COUNTA`, `COUNTBLANK`), logical (`IF`, `AND`, `OR`, `NOT`, `IFERROR`), text (`CONCATENATE`, `CONCAT`, `LEFT`, `RIGHT`, `LEN`, `LOWER`, `UPPER`, `TRIM`), numeric (`ABS`, `ROUND`, `ROUNDUP`, `ROUNDDOWN`, `INT`, `MOD`, `POWER`, `SQRT`), and information (`ISBLANK`, `ISNUMBER`, `ISTEXT`, `ISERROR`, `ISERR`, `ISNA`, `VALUE`) functions. Unknown functions produce defined formula errors, not approximations.

Cross-Sheet formulas are supported only under the explicit same-Spreadsheet and `formula-view-ref` rules above. Arbitrary external references, live external-service entities, advanced spreadsheet analytics, and automation remain outside the initial Spreadsheet 1.0 contract. Reserved `styles` and `rules` containers must be omitted; named styles, style inheritance, conditional formatting, charts, and pivot tables are not defined and must not be generated.

A legacy `.fsheet` import is not yet an implemented Formora Application feature according to the transition plan. The written mapping requires a new destination, validation, source preservation, a transformation report, and user selection of a display Field where the legacy source does not define one. Unsupported formulas/charts/pivots/semantics require an explicit user-approved conversion/preservation decision or the import must stop.

### 4.4 Deprecated Sheet 1.0.0

The former single-Sheet format remains described for explicit legacy import/compatibility only. It is not the target for new AISDF Work Products. Do not apply its formula language or other legacy semantics to Spreadsheet 1.0.0.

## 5. Validation evidence and limitations at reviewed revision

The Formora repository's local validation was run using its existing `/tmp/formora-spec-venv` environment:
- Unit/semantic suite at the latest reviewed revision: **128 tests passed**.
- Repository validator: **PASS** for index, JSON Schema/registry/coverage, 32 XML-family files, five XSDs, five Schematron sets, validation reports, and positive/negative fixtures.
- GitHub Actions validation run **#60** for revision `740012e` completed successfully.

This is evidence for the repository's current specification/fixture checks only. It does **not** prove full implementation conformance or safe file editing. The Formora source explicitly records these remaining limitations:
- no real preservation-capable Reader/Writer round-trip harness;
- independent third-party interoperability review remains open; the new AI interoperability suite has four prepared prompts (create Document, create multi-Sheet Spreadsheet with formulas, edit Document preserving unrelated content, edit Spreadsheet preserving formulas and other Sheets), but independent execution is pending and no interoperability pass is claimed;
- security/resource-limit and hostile-input assurance is not complete;
- actual legacy import implementation and source-preservation behavior remain open;
- Application discovery/open/save and multi-Sheet editing implementation remain open;
- Spreadsheet reference deletion and formula calculation/reference-maintenance runtime behavior still require implementation-level verification;
- release readiness remains **Not ready for normative release**; G3 and G4 remain pending in the current release-readiness record.

Do not report a file as fully conformant solely because it passes XSD, Schematron, repository fixtures, or these tests.

### Release-readiness and interoperability note

At revision `740012e`, `RELEASE-READINESS.md` aligns its current candidate inventory with `.fdocument` and `.fspreadsheet` and states **Not ready for normative release**. It separately marks the authoring workflow ready for independent AI file-authoring trials, while G3 validation/diagnostics and G4 conformance/interoperability remain pending. The new four-prompt AI interoperability suite is prepared but has not been independently executed; no pass is claimed. Treat local CI and repository fixtures as specification-maintainer evidence, not as proof of independent AI interoperability or preservation-capable editing.

## 6. AISDF implementation rules

1. Pin the Formora repository revision and Core/extension versions in each Framework adoption baseline and relevant Project metadata.
2. Inspect each file's XML root expanded name, namespace URI, format version, Core version range, and extension dependencies before reading or editing.
3. Explicitly select the exact Draft artifacts required for an operation; mere presence in the index does not implicitly select Draft dependencies.
4. Use only structures, attributes, values, and semantics defined by the pinned specification. Never invent XML structures, attributes, formulas, workflow states, extension points, or application behavior.
5. Declare the actual Reader/Preservation Reader/Writer capability. Treat XSD/Schematron/semantic checks as partial evidence unless all required stages and preservation guarantees are established.
6. Preserve IDs, references, source order, unknown content, comments, processing instructions, and CDATA character content as required by Core and the owning extension.
7. Detect stale/concurrent edits before writes where possible. If safe semantic preservation cannot be guaranteed, refuse destructive writes and provide read-only analysis or ask for a decision.
8. Do not silently upgrade, downgrade, migrate, rename, or reinterpret `.fdoc`/`.fsheet` files. Use explicit migration to new canonical extensions and retain original sources.
9. Re-review this baseline whenever Formora changes its index, specification, schema, Schematron, conformance fixtures, or release status.

## 7. Source files reviewed

- `spec-index.json`
- `FORMORA.md`
- `core/1.0.0/specification.md`
- `extensions/document/1.0.0/specification.md`
- `extensions/spreadsheet/1.0.0/specification.md`
- `extensions/spreadsheet/1.0.0/formula-language.md`
- `extensions/sheet/1.0.0/specification.md` (deprecated legacy)
- `extensions/spreadsheet/1.0.0/schemas/spreadsheet.xsd`
- `extensions/spreadsheet/1.0.0/schematron/spreadsheet.sch`
- `FORMAT-TRANSITION-PLAN.md`
- `RELEASE-READINESS.md`
- `SESSION-HANDOFF.md`
- `AI-AUTHORING-GUIDE.md`
- `AI-INTEROPERABILITY-STATUS.md`
- `conformance/ai-interoperability/` (four prompts and result-report template)
- `validation/README.md`
- `conformance/README.md`

## Latest upstream re-review — 2026-12-28

**Latest inspected upstream:** `devsabai/formora-spec` `main` at `f1cf1549b281afa12e5cfe76b04652fd2724f187` (2026-12-27T17:42:35Z). This is newer than the currently adopted pin above. This section is an impact assessment only; it does not silently move the adopted pin.

### Material change

The upstream revision adds **Formora Collaboration Extension 1.0.0** (`urn:formora:collaboration:1`, Draft), plus its XSD, Schematron, dependency manifest, Document/Spreadsheet attachment points, conformance vectors, example files, and reference validation/test tooling. It is designed for `.fdocument` and `.fspreadsheet` and stores a `collab:collaboration` payload in the same file immediately after `core:extensions`, declared in the Core extension manifest. The Document and Spreadsheet 1.0 specifications now explicitly describe this optional attachment. The canonical content model remains unchanged until a suggestion is accepted.

The extension defines participant operation modes View, Edit, Suggest, Review, and Cleanup. A suggestion has a unique UUID v4, author descriptor, timestamp, typed stable target, SHA-256 target snapshot digest, rationale, and exactly one Insert/Delete/Replace/Format operation. Suggest creates Pending without changing canonical content. Accept re-resolves the target, checks its snapshot, validates the operation, and applies canonical content plus Accepted status atomically. Reject changes suggestion state only; Archive retains resolved records; Cleanup has guarded resolved-only defaults and explicit destructive protection for Pending items. Stale/ambiguous targets conflict without changes. Unsupported payload must be preserved or editing refused.

### Important limitations and design impact

- Extension status remains **Draft**; Core, Document, Spreadsheet, and repository status remain Draft. The new extension does not make Formora ready for normative release.
- The extension defines a file-level suggestion lifecycle and operation semantics, not proof that a particular Formora Application build exposes the required UI or implements every operation.
- Authentication and authorization are explicitly deployment responsibilities. The `author` field is descriptive and is not proof of identity or permission.
- The native suggestion statuses are only `pending`, `accepted`, and `rejected`; Archive is a separate logical marker. There is no native multi-item partial-approval transaction. Multiple independent suggestions can be reviewed individually, subject to stale-snapshot conflicts.
- Accept combines approval and canonical application in one atomic operation and changes the suggestion to Accepted. It does not provide the separate approval event followed by a later independently auditable apply event required by the AISDF interaction proposal. AISDF must decide whether to adopt this coupling or require an additional governed workflow layer; it must not misrepresent Accept as a distinct approval record.
- The extension's single operation per suggestion means a multi-change proposal should be decomposed into independently reviewable suggestion records only when safe. There is no guarantee of all-or-nothing acceptance across a group of suggestions.
- Target support is deliberately constrained: Document text ranges require plain-text Paragraph/Heading content and deterministic Unicode code-point offsets; Spreadsheet cells require stable Sheet/Record/Field IDs, not coordinates. Unsupported or ambiguous targets must be rejected.
- Collaboration metadata does not itself authorize the human reviewer. Project governance must establish the authenticated reviewer and authority.

### Validation evidence and remaining gaps

Upstream adds collaboration XSD/Schematron, semantic and conformance test code, 12 minimum conformance scenarios, and Document/Spreadsheet payload examples. In this AISDF environment, direct execution was blocked: `pytest` is not installed, and `tools/validate_repo.py` cannot start because `lxml` is not installed. No packages were installed. The new CI/test artifacts were inspected but not independently executed here. This does not establish preservation-capable Formora Application Reader/Writer behavior, end-to-end human review UI, identity/authorization integration, or independent AI interoperability.

### AISDF pin decision

Keep the existing adopted revision `740012e4ce9cc094c37d93477612d0d7f515443a` unchanged until the User explicitly approves a new adoption baseline. The latest upstream is a significant candidate update and should be considered for adoption, but it changes the available collaboration contract and has unresolved product-level/authentication and workflow gaps. Review the detailed impact before changing the pin or generating new templates against the new extension.

### AISDF workflow decision — human Accept applies the suggestion

On 2026-12-28, the User confirmed the intended AISDF interaction direction: the human uses the Formora Application as the review surface; the human's Accept action is both the decision and the atomic application of that suggestion. Reject changes suggestion state without changing canonical content. AI roles may prepare suggestions but must not Accept/Reject for the human. This direction aligns with the Collaboration Extension's atomic Accept semantics and is recorded in [DEC-020](../decisions/DECISIONS.md#dec-020--human-accept-in-formora-applies-an-ai-suggestion-atomically).

This workflow decision does not change the adopted Formora revision pin. The current adopted baseline at `740012e4ce9cc094c37d93477612d0d7f515443a` does not include the reviewed Collaboration Extension. The candidate extension is Draft, supports one operation per suggestion, and has no group transaction or multi-suggestion partial approval. Its author descriptor is not authentication/authorization evidence. The reviewed specification also does not prove that a deployed Formora Application build exposes Suggest/Review/Accept/Reject UI or provides authentication, authorization, atomic persistence, and audit evidence. These require Application-level implementation and end-to-end verification.

AISDF therefore records the workflow direction as accepted while retaining the new Formora revision as a candidate pending a separate baseline decision. See [Document Suggestion and Human Review Interaction](document-suggestion-and-approval-interaction.md) for the proposed interaction contract and implementation acceptance criteria.
