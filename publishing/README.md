# Document Publishing — 0.8.0 local pilot candidate

Independent shared infrastructure, not a Domain Module. Implements a deliberately narrow draft-only slice of approved ARC-007 v0.5.0 (DEC-044/046/047/049), PM-ART-001 and RE-ART-001. Core 0.2.0 / Manager 0.1.0 payloads unchanged. No automatic install via Manager yet; use a trusted authoring checkout. No public release.

## Environment

Python 3.13.12 and Node.js 24.20.0 tested on Windows with installed Chrome. Isolate the pinned dependencies from application and system environments. The optional local diagram runtime uses Mermaid 12.3.0 and Puppeteer Core 25.19.0; no global npm packages or downloaded browser required. Review the package lock and install in the trusted Framework checkout. From repository root (Windows CMD):

```bat
python -m venv .venv-publishing
.venv-publishing\Scripts\python.exe -m pip install -r publishing\requirements.txt
npm --prefix publishing/diagram-runtime ci --ignore-scripts --no-audit --no-fund
.venv-publishing\Scripts\python.exe -B -m unittest discover -s tests -v
.venv-publishing\Scripts\python.exe -B publishing\demo.py
```

Demo copies seven repository fixtures into ignored .publishing-demo/documents/markdown/{module-id}/records/{type-group}/ and generates .publishing-demo/documents/generated/. Existing changed demo source is preserved and causes a block; no overwrite. The clean demo has no old flat exports or shortcuts; it prints each verified generation directory. Open the HTML in a browser, XLSX in Excel and DOCX in Word. Do not commit project data or environment/generated demos. Non-Windows use equivalent venv Python executable. Python versions pinned, not hash-locked; npm dependency tree locked (package-lock.json). Neither dependency set has received an independent security audit. Only use trusted local runtimes. User approval required before installing in a real project; no global dependency installation.

## Operator / AI workflow

Read the approved design contract, actual installed Module instructions, source and authorized Project style/mapping. First run validate for the selected recipe/root; no writes. Obtain approval for publishing to an explicitly selected, separate output directory within Project-owned scope. Example using synthetic fixtures:

```bat
.venv-publishing\Scripts\python.exe -B publishing\publish.py validate --records .publishing-demo/documents/markdown/project-management/records --mapping docs/architecture/examples/publishing/compositions.json --output .publishing-demo/documents --recipe pm-project-plan --root PLN-001
```

Replace validate with publish or status (same arguments). To generate/check all recipes for the specified plan or specification root, use publish-all/status-all and omit --recipe. Run demo.py first to prepare the synthetic source. For RE use .publishing-demo/documents/markdown/requirement-engineering/records and --root SRS-001. Each root is explicit; no cross-domain discovery or automatic artifact writes. Supported recipe IDs: pm-project-plan, pm-roadmap, pm-task-register, re-specification, re-requirement-register.

After an authorized source change, increment revision and timestamp according to Core; run status-all for affected roots, then publish-all and status-all. This is explicit orchestration, not a filesystem watcher. More than one affected root must be selected by the operator. The batch publishes each deliverable separately, not an atomic transaction spanning all deliverables; check every result. Exit code 0 = source validation or draft data verification; 2 = incomplete/stale/not generated; 1 = blocked/failed. Do not interpret 0 as formal approval, visual quality or full ISO conformance. Demo script reports diagram-pending results explicitly if the runtime is absent or the diagram is unsupported. Integration test test_mermaid_actual_images_and_readback is skipped if the browser/runtime is absent; a skip is not Mermaid acceptance.

## Two-level style configuration (DEC-047)

1. Framework authoring default: publishing/styles/default.json (runtime profile, versioned with Publishing). Index is the visual reference: light background, white cards, blue headings, consistent spacing, typography and links. Change the default only in an authorized Framework revision.
2. Installed Project override: recommended .framework/templates/style-override.json, Project-owned, not part of installed payload; copy publishing/styles/override.example.json once if absent. Supply explicitly with --override. The demo creates an ignored example at .publishing-demo/.framework/templates/style-override.json without activating it or overwriting changes.

Without --profile/--override, use the Framework default. --profile selects an explicitly authorized complete alternative base (legacy full profiles remain supported); --override applies a partial JSON patch to the selected base. Only existing keys allowed, nested objects merged, arrays replaced, invalid final values rejected. Override requires distinct profileId and profileVersion. No arbitrary CSS or scripts. The portal and all recipes use one effective Project profile; pass the same selection to validate/publish/status/index. Automatic discovery/packaging not yet implemented.

```bat
.venv-publishing\Scripts\python.exe -B publishing\demo.py
.venv-publishing\Scripts\python.exe -B publishing\demo.py --override .publishing-demo/.framework/templates/style-override.json
```

First command regenerates all five with default; second uses the example green palette and Project branding; either updates the same demo portal and preserves previous generations. For real projects pass --override .framework/templates/style-override.json on the CLI. Update override version for style changes. Manifest records default/override IDs, versions, source hashes and effective profile hash. Any layer change marks old exports stale (even if only formatting changed); regenerate affected roots, not canonical source revisions. Portal labels profile mismatches until all current documents are regenerated with the same profile. No live monitoring.

HTML uses shared embedded CSS (theme.py); document-specific sections remain distinct. Office uses common style helpers (office_style.py) for all Word tables including narrative, named headings, header/footer, and Excel cells including diagram captions, sheet tabs and print settings. Read-back verifies CSS, Word font/heading/table fills/borders/header/footer/page properties and XLSX cell font/fill/borders/worksheet print settings. Chrome checks actual computed theme properties for all five HTML pages against index. Office GUI/page pagination/print rendering not visually verified; different formats naturally have different layout capabilities. Mermaid retains its neutral diagram theme; configured font used for diagram render. Sarabun is installed in the tested Windows environment, not guaranteed on other machines; no font embedding.

## Project Document Portal

Use one approved Project document root (DEC-049: documents/ for a real project, .publishing-demo/documents/ for these fixtures). --output identifies this root, not generated/. Open <output>/index.html in a browser. The publisher writes generated/, versions/ and managed portal files; canonical records under markdown/ are read-only inputs. The portal groups current export entries by PM/RE, lists the root revision, generation date/folder, publisher version and last checked state, and links to HTML/XLSX/DOCX with relative paths. All three generated formats link back: HTML at top/footer, DOCX near title, XLSX in Publication worksheet. Keep the whole export root together when moving/copying; Word/Excel may prompt for local-file trust and clicking has not been tested in Office itself. Older immutable generations are not retrofitted. Use the clean demo portal at .publishing-demo/documents/index.html; no legacy redirect is created. No separate index.docx or index.xlsx required.

Successful publish and publish-all refresh the portal automatically. The portal scans only known module/deliverable/root directories in the explicitly authorized export root, follows validated current pointers, checks manifest and output hashes, suppresses links for missing/busy/changed exports, and never reads other modules' canonical sources implicitly. The portal is a static snapshot, not a watcher. Source freshness is only verified for explicitly checked recipes; other entries say source not rechecked. The demo checks all five before final refresh. Manual refresh: `python publishing/publish.py index --output .publishing-demo/documents`. To check source freshness for an explicit root at refresh, also provide --records, --mapping and --root (no --recipe); add the same --profile/--override when used. Stale links can point to the last intact generation, clearly labeled; do not use as approved/current without verification. A changed/unowned index.html is preserved and reported as portal-blocked; a successful document publication remains valid even if portal refresh fails. CLI exit 2 if portal blocked. Index refresh uses a separate marker and atomic file replacement, not a transaction spanning document generations. No automatic recovery of a crash marker. No arbitrary path or external links. Portal styling uses the same effective style profile as generated documents; mixed profiles are flagged.

## Document Version History

Open documents/version.html, or select Version History in the current portal. The clean demo uses .publishing-demo/documents/version.html directly. Each versions/v<generatorVersion>/index.html is a reconstructed historical index, not a copy of an original portal or a formal release/baseline. It lists the newest intact generation per recipe/root and expandable older generations, original draft status, revision and timestamp; links all three formats. Versions refer to Document Publishing, not source artifact revision. History scans known generation folders only, checks identity/path and output hashes against retained manifests; no independent authentication of historical manifests or proof of promotion/current source freshness. Existing historical documents and current pointers are not modified by history refresh. A previous document backlink may go to the current portal; use browser Back to return to its historical index.

History pages refresh automatically with index/publish/publish-all; managed files are hash-marked, edited/unowned pages are preserved and block refresh. Invalid or inaccessible entries are omitted and counted; old standalone historical pages may remain on disk but are not listed when all their entries become invalid. History is a static snapshot. No automatic archive deletion, global transaction or crash repair. Default scope is generated/ within the selected document root. The Owner reset the demo before v0.8.0; previous versions are no longer present and are not fabricated. Optional --legacy-history explicitly selects an existing flat export root (read-only), not needed for clean demo. Old layout is not migrated automatically. Original HTML styling remains unchanged, while reconstructed historical indexes use the active common theme.

```bat
.venv-publishing\Scripts\python.exe -B publishing\publish.py index --output .publishing-demo/documents
```

Add the same explicit style selection when using a Project override. For real Projects no legacy root is scanned unless explicitly supplied.

## Generation layout and verification

```text
<output>/  (default: documents/)
  index.html
  version.html
  versions/v<generatorVersion>/index.html
  markdown/<module-id>/records/<type-group>/ID.md
  generated/<module-id>/<deliverable-folder>/<root-id>/
    current.json
    GEN-001_2026-11-30_074227Z/
      <recipe>.html
      <recipe>.xlsx
      <recipe>.docx
      generation.json
```

The return link from generated files is ../../../../../index.html. Do not pass the generated subdirectory as --output. Source inputs may be in documents/markdown or an explicitly selected external records root; generated/, versions/, index.html and version.html are reserved output targets and must not overlap inputs. The previous flat or nested portal layout is rejected to avoid breaking existing history.

Readable generation folders use GEN-NNN_YYYY-MM-DD_HHMMSSZ (sequence within each recipe/root; UTC timestamp, Z = UTC; sequence is not artifact revision). The technical UUID remains generationId in the manifest; generationFolder records the directory name in manifest/current pointer/status. Legacy UUID folders and pointers are still supported and retained without renaming. New readable numbering starts at 001 independently of legacy generations. Current pointer swaps after staged outputs are read back and input snapshot rechecked. Prior generations retained as working history, not approved/issued documents. Status recomputes input stamp and hashes and reads back current tables; manually edited output or manifest blocks replacement. Revision regression or changed source bytes without higher revision blocks regeneration (conservative, including formatting-only edits). A source/template change invalidates applicable current views; no silent overwrite. Source files never modified. Unrelated output directories remain untouched. Single-writer local usage only; do not edit input/managed export paths during generation. Bounded retries for transient Windows PermissionError on staged-directory rename; recheck inputs and prior pointer before promotion. A stale .publishing marker or orphan generation from a crash requires manual inspection. No automatic crash repair or malicious-tampering authentication. Use status before opening old exports; a static historical file cannot self-detect edits to its sources.

## Scope implemented

- Strict JSON envelope (duplicate keys rejected), exact 3-letter ID, filename/type/title/revision/timestamp, required metadata, basic local membership/types, task dependencies/cycles, nonnegative amounts/date order, selected requirement criteria and draft-state gates.
- 11 selected artifact types for five recipes; no full domain schema, lifecycle, approval verification or approved/issued publication. Optional foreign ID references are retained without resolution. Other catalog types not accepted by this narrow input profile; use a dedicated record directory of supported types. No PM/RE installable payload yet.
- Document-specific primary sections (recipe mapping v0.2.0): Plan Overview/scope/objectives/resources/milestones/estimates/risks/quality/delivery; Roadmap Schedule; Task Register Tasks; SRS Product Context/Needs/Functional/Quality/Constraints/Business Rules/Acceptance Criteria/Traceability/Approval; Requirement Register Requirements. Each uses reviewed projections.py, not five independently editable source documents. Primary sheets first in XLSX; corresponding headings and readable vertical tables in DOCX; distinct HTML sections. Shared audit Details remain last (collapsed HTML, separate worksheet, DOCX appendix); they intentionally retain all selected metadata and source text. Only relevant narrative is promoted to readable sections. Roadmap suppresses rich narrative, plan selects plan/agreement/objective/risk narrative, registers select their own record narrative, SRS selects all. Diagram checks apply to promoted narrative; excluded diagrams remain literal source in the audit appendix. Mapping v0.1.0 no longer accepted by this candidate; use reviewed v0.2.0 recipes, old exports retained.
- Snapshot-derived tables; details preserve all selected metadata and literal Markdown narrative (including Mermaid source). PM task count completion is count-based, not effort. HTML is offline escaped text, navigation/print style and native progress indicator; XLSX has typed numeric and schedule date cells, literal strings, filters/freeze panes; DOCX uses narrow vertical register tables and header/footer/page fields. Read-back of actual generated HTML table cells, XLSX values/types, DOCX table cells against same IR. Semantic read-back is not visual or source-evidence verification.
- Two-level JSON style profile (Framework default plus explicit Project partial override) for branding, paper/margins, typography, heading/text/table/background/surface/muted/link colors, row alternation/borders, Excel date/number format, format options and some localized labels. No arbitrary CSS/JS, macros, custom logos, external office templates, additional inheritance layers or full localization. Unsupported keys fail closed; exact cross-format visual fidelity not claimed.
- Rich Markdown derived view: headings, paragraphs, emphasis/code, basic numbered/bullet lists, blockquotes, code fences and tables; HTML and DOCX render narrative and tables, XLSX includes Narrative sheet with block text/table rows. Source and metadata preserved in Details. Hyperlinks and Markdown images display as text/reference only; no remote fetch or active links. HTML raw markup escaped. Lists/heading levels and other Markdown extensions have limited formatting fidelity; no claim of full CommonMark visual parity.
- Mermaid: narrow flowchart subset (graph/flowchart TD/TB/BT/LR/RL, named nodes with plain square/decision labels, one simple arrow per line and optional edge label). Strict local Mermaid, no interactive bindings, page requests blocked, restrictive CSP, SVG checks and PNG dimensions/size limits; same static PNG embedded as HTML data URI, Excel Diagrams sheet, Word inline image. Verify actual image bytes from all formats against source-linked manifest SHA-256; status does not invoke browser. Record browser version. No arbitrary HTML, directives, click/link, class/style, subgraph, external images or unsupported diagram types. Missing runtime, invalid/unsupported syntax or render failure retains source and marks incomplete-diagram; no claim of complete sandbox/security audit. No CDN at document viewing time.
- Roadmap includes an offline HTML SVG planned-date timeline (milestone diamonds, task bars), with full planned/actual schedule tables in every format. Unknown planned dates are never inferred; unplottable rows remain in table. HTML timeline data attributes checked against source-derived schedule. XLSX and DOCX use schedule tables, not graphical Gantt. Task/Requirement Register HTML has search, status filter and ascending column sort, tested with real Chrome and multiple records; fixed script allowed by SHA-256 CSP, no project scripts, no network. Full Gantt scheduling/critical path, arbitrary declarative section layouts and advanced visualizations deferred. Thai Unicode values tested in rich narrative; visual Word/Excel layout, Thai glyph rendering and print QA remain unverified; default Sarabun font is installed locally (other environments not checked). Draft-only, no full ARC-007 acceptance.

Next: PM/RE AI entry points and installable packages for draft-only pilot, remaining domain validators and approved/issued baseline support before formal delivery; expand diagram types, styles and visual QA according to actual pilot feedback. Keep source-of-truth, approval and independent module boundaries intact.
