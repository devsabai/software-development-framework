# Document Publishing — 0.1.0 local pilot candidate

Independent shared infrastructure, not a Domain Module. Implements a deliberately narrow draft-only slice of approved ARC-007 v0.2.0 (DEC-044), PM-ART-001 and RE-ART-001. Core 0.2.0 / Manager 0.1.0 payloads unchanged. No automatic install via Manager yet; use a trusted authoring checkout. No public release.

## Environment

Python 3.13 tested on Windows. Isolate the pinned dependencies from application and system Python. From repository root (Windows CMD):

```bat
python -m venv .venv-publishing
.venv-publishing\Scripts\python.exe -m pip install -r publishing\requirements.txt
.venv-publishing\Scripts\python.exe -B -m unittest discover -s tests -v
.venv-publishing\Scripts\python.exe -B publishing\demo.py
```

Demo writes only synthetic outputs into ignored .publishing-demo/; it prints each verified generation directory. Open the HTML in a browser, XLSX in Excel and DOCX in Word. Do not commit project data or environment/generated demos. Non-Windows use equivalent venv Python executable. Dependency versions pinned, not hash-locked or independently audited. User approval required before installing in a real project; no global dependency installation.

## Operator / AI workflow

Read the approved design contract, actual installed Module instructions, source and authorized Project style/mapping. First run validate for the selected recipe/root; no writes. Obtain approval for publishing to an explicitly selected, separate output directory within Project-owned scope. Example using synthetic fixtures:

```bat
.venv-publishing\Scripts\python.exe -B publishing\publish.py validate --records docs/modules/project-management/examples --mapping docs/architecture/examples/publishing/compositions.json --profile docs/architecture/examples/publishing/style-profile.json --output .publishing-demo --recipe pm-project-plan --root PLN-001
```

Replace validate with publish or status (same arguments). To generate/check all recipes for the specified plan or specification root, use publish-all/status-all and omit --recipe. For RE use its examples directory and --root SRS-001. Each root is explicit; no cross-domain discovery or automatic artifact writes. Supported recipe IDs: pm-project-plan, pm-roadmap, pm-task-register, re-specification, re-requirement-register.

After an authorized source change, increment revision and timestamp according to Core; run status-all for affected roots, then publish-all and status-all. This is explicit orchestration, not a filesystem watcher. More than one affected root must be selected by the operator. The batch publishes each deliverable separately, not an atomic transaction spanning all deliverables; check every result. Exit code 0 = source validation or draft data verification; 2 = incomplete/stale/not generated; 1 = blocked/failed. Do not interpret 0 as formal approval, visual quality or full ISO conformance. Demo script reports diagram-pending results deliberately.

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
- Mermaid diagrams are preserved as source and status incomplete-diagram; no pinned Mermaid renderer installed, no diagram images yet. Basic narrative appears as source text rather than rich Markdown layout. Roadmap uses milestone/task schedule table, not Gantt; advanced views deferred. No visual Word/Excel/font inspection in this run. These are deliberate MVP limits, not passed ARC-007 acceptance as a whole.

Next: optional trusted pinned Mermaid rendering, rich narrative/layout and visual QA, fuller domain validators, approved/issued baseline support, then PM/RE AI entry points and package integration. Keep source-of-truth, approval and independent module boundaries intact.
