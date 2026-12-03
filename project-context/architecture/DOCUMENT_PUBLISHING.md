# Multi-format Document Publishing Architecture

ARC-006 | v0.3.0 | Draft — Pending Review; default paths approved (DEC-046/049)
Cross-cutting capability for independently usable PM/RE, not another Domain Module or a dependency between them. Approved user intent: Markdown/Mermaid for AI/developers, HTML for other stakeholders (pure HTML/CSS/JavaScript graphs where needed), XLSX/DOCX for delivery, consistent data on changes and project-customizable styles. Details below are proposed design, not implemented.

Upgrade and preservation requirements for this independent shared infrastructure are described in [ARC-008 Upgrade & Migration Policy](UPGRADE_MIGRATION_POLICY.md) (DEC-050). UP-03 (DEC-052) supplies Publishing 0.9.0 as a separately selected shared infrastructure payload installable via Manager 0.2.0; runtime preparation remains explicit and migration/recovery implementation pending.

## 1. Ownership and flow

```mermaid
flowchart LR
  H[Human + AI] --> M[Canonical Markdown records]
  M --> V[Parse and validate source snapshot]
  V --> G[Deterministic generator]
  T[Project templates and styles] --> G
  G --> HTML[HTML views]
  G --> XLSX[XLSX delivery]
  G --> DOCX[DOCX delivery]
  G --> R[Output manifest and validation]
```

Markdown records (UTF-8, ARC-004 JSON metadata) are authoritative. Mermaid source is part of Markdown; derived diagrams are not independently edited. Structured table/graph values come from canonical fields, not separate generated data stores. Renderers consume only relevant authorized records of selected Domain, and optional explicitly selected external/reference data; absence of RE must not block PM publishing or vice versa. Aggregate views can combine records of one Module; no required cross-module report. Generated files are Project-owned derived artifacts, separate from managed payload. Approved default locations under Project root (DEC-049 supersedes DEC-046 paths): documents/markdown/{module-id}/records/ for canonical records; documents/generated/{module-id}/{deliverable-folder}/{root-id}/{generation-folder}/ for derived working generations; documents/index.html and documents/version.html for the Project portal and history, documents/versions/v{generatorVersion}/index.html for historical indexes; .framework/templates/ for Project overrides (not payload). Each deliverable/root has a current.json pointer. Formal issued layout and retention policy remain open; working history is not issued. Existing Project path mapping takes precedence only when explicitly approved. No installation writes to existing project docs without approved mapping.

## 2. Format roles and fidelity

| Format | Role | Fidelity requirement |
|---|---|---|
| MD | Canonical source + JSON metadata + Mermaid | Author/edit only here, preserve IDs and revisions |
| HTML | Local-readable stakeholder view, navigation, graphs | Same semantic fields and source snapshot; readable offline by default; accessible table fallback |
| XLSX | Registers, schedule/metrics tables, traceability matrix | Same rows, IDs, dates, values, units/status and computed results; no unsupported formula injection |
| DOCX | Formal plans, specifications, minutes, delivery reports | Same selected content and revision, headings/tables/diagrams, template layout |

Not every tiny record needs four separate files: each publishable work product declares required output formats and mapping; working default for formal work products all three derived formats where suitable, register records may feed aggregate workbook/report. Explicit exclusions require approved Project policy and documented mapping. Same semantic content across formats for mapped fields; XLSX is structured and can include a narrative sheet where needed, DOCX/HTML may show richer narrative/diagrams. No silently dropped material facts; report any unsupported projection. A user can ask for a particular subset as an additional view, not a different source.

Mermaid: validate syntax; use a reviewed local renderer and pin version when selected, embed SVG/PNG for office outputs and offline HTML. If not available, do not claim diagram rendered; show source or fallback with explicit limitation. Native HTML/CSS/SVG/JS graphs use generated dataset from same snapshot; escape data, no remote network by default, no arbitrary script from Markdown/template input; trusted reviewed JS only. Accessible table fallback and readable print view. Never execute macros or template code by default.

## 3. Update and consistency contract (proposed)

1. AI reads source, effective project policy and existing outputs; obtains approval if required for domain change.
2. Edit only authorized canonical records; validate schema, revisions and evidence. Compute affected deliverables using explicit source mapping including aggregates (e.g. roadmap and project plan view). Capture source file hashes + IDs/revisions, template/version/hash, generator version and selected output set.
3. Generate all required affected current outputs from the same frozen snapshot into staging. Use deterministic data extraction/rendering, not AI independently rewriting each file.
4. Validate expected content fields, counts, IDs, dates/numerics, totals and source/template stamp across formats; visual checks for layout/diagrams when appropriate; recheck source snapshot before publication.
5. Promote staged outputs as one consistent generation where possible; record generation manifest with source hashes/revisions, selected templates, output file hashes, generation time and verification status. Use journal/staging to handle failure; if promotion not atomic, mark incomplete/stale until recovery. Do not silently replace signed/issued snapshots, unrelated files or manually changed generated files; report conflict.
6. If renderer unavailable/fails, source edit can remain saved, but required outputs become stale/pending and task cannot be reported fully published. Preserve last good outputs labeled with revision and stale status in generation metadata; retry after fixing. A direct manual edit in canonical source outside AI is detected by hash comparison at next validation/generation; no background watcher guaranteed. Goal: every completed AI update includes regenerated affected outputs or explicit incomplete status. External edits to generated documents are feedback proposals; import/review changes to MD before regeneration, no automatic two-way sync.

Current outputs vs issued snapshots: current views track latest approved/draft source (state labeled); an issued/exported/signed document is tied to a fixed source snapshot and is never rewritten when later revisions change. Publish new version for new delivery. Approval/signature is actual Human evidence, not auto-generated as approved. Concurrent edits require lock/optimistic recheck and explicit conflict resolution. Do not present partial outputs as current.

## 4. Project template and style model (proposed)

Separate content templates (canonical field mapping and document sections) from presentation settings. Framework ships default templates; Project can override in separate Project-owned folder with version/hash provenance, not edit release files. Precedence: Framework default → module/work product default → approved project profile and per-document format overrides, within non-overridable Core and required content mapping. Define allowed settings and fallback; invalid style/template reports diagnostic, never alters data.

| Category | Customization |
|---|---|
| Branding | Logo/local asset, organization, project name, document code, watermark |
| Page | A4/other, margin, orientation, header/footer, page numbering |
| Typography | Font family, size, headings, line spacing |
| Palette | Heading, background, table header/row/border, status colors (accessible contrast) |
| Tables | Column order/width, number/date formats, wrapping, freeze panes/filter, sheet names |
| Structure | Approved optional sections, cover/TOC, chart layout, field labels and language |
| HTML | Approved CSS/theme, navigation, print view, accessible tables |
| DOCX/XLSX | Approved format-specific template/style assets, named placeholders, validation |

Templates cannot suppress required evidence or modify IDs, dates, statuses, amounts, approvals or required fields; computed graphs use source-derived values. No arbitrary code, network calls, macros, shell commands or external links requiring access by default. Licensed fonts/assets subject to user rights; no public distribution of project branding/private data. Project may set output requirements and language (Thai/English), with explicit mapping if localized labels. Validate placeholder coverage and unsupported styles; regenerate if template changes even if content revision unchanged; do not bump content revision solely for visual change.

## 5. Implementation boundaries

Existing local pilot (Core 0.2.0 / Manager 0.1.0 after DEC-044) does not implement publishing, configuration merging, renderers or document parity checks; do not alter its released/candidate bytes under same version. Design publishing as shared reusable infrastructure/helper usable by either Domain, independently versioned if released; no dependency on other Domain. Tool choices, versioned package contract, migration, specific file paths, templates, semantic validation/extraction and transaction mechanics require follow-up implementation spec and version decision. Do not require the full publishing infrastructure for initial module design; real-use delivery gate requires selected output formats working for approved artifacts. No renderer installed or generated HTML/XLSX/DOCX in this design task. Initial implementation can prioritize one plan/task and one requirements deliverable end-to-end, then expand to other configured work products.

## 6. Acceptance criteria (not yet tested)

- Same canonical source produces HTML, XLSX and DOCX with same mapped data, IDs and revision stamps; aggregate outputs reflect changed records.
- Project style override changes layout only; output manifest tracks source/template/generator and hashes.
- Missing format/tool, failed render, invalid template, manual edit and concurrent source change detected; no false success or stale output presented current.
- Mermaid with supported renderer appears in each relevant view or explicit fallback; HTML works offline and graphs match source.
- Signed/issued version untouched after new revision; independent PM-only and RE-only export; no required foreign Module.
- Validate selected outputs for readability (including Thai), structure, semantic content and delivery formatting. Actual tests deferred.

Version 0.1.0 initial draft. Version 0.2.0 incorporates the Owner-approved directory default (DEC-046, 2026-11-30); remaining design and acceptance gaps stay open.
