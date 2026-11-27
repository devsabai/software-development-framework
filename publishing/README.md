# Document Publishing — 0.2.0 local pilot candidate

Independent shared infrastructure, not a Domain Module. Implements a deliberately narrow draft-only slice of approved ARC-007 v0.2.0 (DEC-044), PM-ART-001 and RE-ART-001. Core 0.2.0 / Manager 0.1.0 payloads unchanged. No automatic install via Manager yet; use a trusted authoring checkout. No public release.

## Environment

Python 3.13.12 and Node.js 24.20.0 tested on Windows with installed Chrome. Isolate the pinned dependencies from application and system environments. The optional local diagram runtime uses Mermaid 12.3.0 and Puppeteer Core 25.19.0; no global npm packages or downloaded browser required. Review the package lock and install in the trusted Framework checkout. From repository root (Windows CMD):

```bat
python -m venv .venv-publishing
.venv-publishing\Scripts\python.exe -m pip install -r publishing\requirements.txt
npm --prefix publishing/diagram-runtime ci --ignore-scripts --no-audit --no-fund
.venv-publishing\Scripts\python.exe -B -m unittest discover -s tests -v
.venv-publishing\Scripts\python.exe -B publishing\demo.py
```

Demo writes only synthetic outputs into ignored .publishing-demo/; it prints each verified generation directory. Open the HTML in a browser, XLSX in Excel and DOCX in Word. Do not commit project data or environment/generated demos. Non-Windows use equivalent venv Python executable. Python versions pinned, not hash-locked; npm dependency tree locked (package-lock.json). Neither dependency set has received an independent security audit. Only use trusted local runtimes. User approval required before installing in a real project; no global dependency installation.

## Operator / AI workflow

Read the approved design contract, actual installed Module instructions, source and authorized Project style/mapping. First run validate for the selected recipe/root; no writes. Obtain approval for publishing to an explicitly selected, separate output directory within Project-owned scope. Example using synthetic fixtures:

```bat
.venv-publishing\Scripts\python.exe -B publishing\publish.py validate --records docs/modules/project-management/examples --mapping docs/architecture/examples/publishing/compositions.json --profile docs/architecture/examples/publishing/style-profile.json --output .publishing-demo --recipe pm-project-plan --root PLN-001
```

Replace validate with publish or status (same arguments). To generate/check all recipes for the specified plan or specification root, use publish-all/status-all and omit --recipe. For RE use its examples directory and --root SRS-001. Each root is explicit; no cross-domain discovery or automatic artifact writes. Supported recipe IDs: pm-project-plan, pm-roadmap, pm-task-register, re-specification, re-requirement-register.

After an authorized source change, increment revision and timestamp according to Core; run status-all for affected roots, then publish-all and status-all. This is explicit orchestration, not a filesystem watcher. More than one affected root must be selected by the operator. The batch publishes each deliverable separately, not an atomic transaction spanning all deliverables; check every result. Exit code 0 = source validation or draft data verification; 2 = incomplete/stale/not generated; 1 = blocked/failed. Do not interpret 0 as formal approval, visual quality or full ISO conformance. Demo script reports diagram-pending results explicitly if the runtime is absent or the diagram is unsupported. Integration test test_mermaid_actual_images_and_readback is skipped if the browser/runtime is absent; a skip is not Mermaid acceptance.

## Generation layout and verification

```text
<output>/<recipe>/<root-id>/
  current.json
  GEN-001_2026-11-27_083457Z/
    <recipe>.html
    <recipe>.xlsx
    <recipe>.docx
    generation.json
```

Readable generation folders use GEN-NNN_YYYY-MM-DD_HHMMSSZ (sequence within each recipe/root; UTC timestamp, Z = UTC; sequence is not artifact revision). The technical UUID remains generationId in the manifest; generationFolder records the directory name in manifest/current pointer/status. Legacy UUID folders and pointers are still supported and retained without renaming. New readable numbering starts at 001 independently of legacy generations. Current pointer swaps after staged outputs are read back and input snapshot rechecked. Prior generations retained as working history, not approved/issued documents. Status recomputes input stamp and hashes and reads back current tables; manually edited output or manifest blocks replacement. Revision regression or changed source bytes without higher revision blocks regeneration (conservative, including formatting-only edits). A source/template change invalidates applicable current views; no silent overwrite. Source files never modified. Unrelated output directories remain untouched. Single-writer local usage only; do not edit input/managed export paths during generation. A stale .publishing marker or orphan generation from a crash requires manual inspection. No automatic crash repair or malicious-tampering authentication. Use status before opening old exports; a static historical file cannot self-detect edits to its sources.

## Scope implemented

- Strict JSON envelope (duplicate keys rejected), exact 3-letter ID, filename/type/title/revision/timestamp, required metadata, basic local membership/types, task dependencies/cycles, nonnegative amounts/date order, selected requirement criteria and draft-state gates.
- 11 selected artifact types for five recipes; no full domain schema, lifecycle, approval verification or approved/issued publication. Optional foreign ID references are retained without resolution. Other catalog types not accepted by this narrow input profile; use a dedicated record directory of supported types. No PM/RE installable payload yet.
- Snapshot-derived summary/register/details tables; details preserve all selected metadata and literal Markdown narrative (including Mermaid source). PM task count completion is count-based, not effort. HTML is offline escaped text, navigation/print style and native progress indicator; XLSX has typed numeric and schedule date cells, literal strings, filters/freeze panes; DOCX uses narrow vertical register tables and header/footer/page fields. Read-back of actual generated HTML table cells, XLSX values/types, DOCX table cells against same IR. Semantic read-back is not visual or source-evidence verification.
- Complete style JSON profile for supported keys: organization/header/footer, paper/margins, font/size, heading/text/table colors, row alternation/borders, Excel date/number format, format options and some localized section labels. No arbitrary CSS/JS, macros, custom logos, external office templates, profile inheritance/merging, full localization or font availability check. Profile overrides are complete explicit JSON files, not patches. Unsupported keys fail closed; exact cross-format visual fidelity not claimed.
- Rich Markdown derived view: headings, paragraphs, emphasis/code, basic numbered/bullet lists, blockquotes, code fences and tables; HTML and DOCX render narrative and tables, XLSX includes Narrative sheet with block text/table rows. Source and metadata preserved in Details. Hyperlinks and Markdown images display as text/reference only; no remote fetch or active links. HTML raw markup escaped. Lists/heading levels and other Markdown extensions have limited formatting fidelity; no claim of full CommonMark visual parity.
- Mermaid: narrow flowchart subset (graph/flowchart TD/TB/BT/LR/RL, named nodes with plain square/decision labels, one simple arrow per line and optional edge label). Strict local Mermaid, no interactive bindings, page requests blocked, restrictive CSP, SVG checks and PNG dimensions/size limits; same static PNG embedded as HTML data URI, Excel Diagrams sheet, Word inline image. Verify actual image bytes from all formats against source-linked manifest SHA-256; status does not invoke browser. Record browser version. No arbitrary HTML, directives, click/link, class/style, subgraph, external images or unsupported diagram types. Missing runtime, invalid/unsupported syntax or render failure retains source and marks incomplete-diagram; no claim of complete sandbox/security audit. No CDN at document viewing time.
- Roadmap remains milestone/task schedule table, not Gantt; advanced views deferred. Thai Unicode values tested in rich narrative; visual Word/Excel layout, actual font availability, Thai glyph rendering and print QA remain unverified. Draft-only, no full ARC-007 acceptance.

Next: PM/RE AI entry points and installable packages for draft-only pilot, remaining domain validators and approved/issued baseline support before formal delivery; expand diagram types, styles and visual QA according to actual pilot feedback. Keep source-of-truth, approval and independent module boundaries intact.
