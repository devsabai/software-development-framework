# Publishing MVP — implementation review

Date: 2026-11-27 | Document Publishing 0.1.0 local candidate | ARC-007 v0.2.0

## Evidence

Windows active project, Python 3.13.12, project-local .venv-publishing, pinned requirements in publishing/requirements.txt. Command: .venv-publishing\Scripts\python.exe -B -m unittest discover -s tests -v. Latest result 23 tests passed in 27.825 seconds (12 Manager, 11 Publishing); no real project or domain workflow tests. Demo command publishing/demo.py generated and read back the following current synthetic generations in ignored .publishing-demo/ (previous development generations retained).

| Recipe | HTML cells | XLSX cells | DOCX cells | Status |
|---|---:|---:|---:|---|
| pm-project-plan | 241 | 241 | 254 | data-verified-draft |
| pm-roadmap | 241 | 241 | 254 | data-verified-draft |
| pm-task-register | 232 | 232 | 234 | data-verified-draft |
| re-specification | 217 | 217 | 219 | incomplete-diagram |
| re-requirement-register | 217 | 217 | 219 | incomplete-diagram |

DOCX uses vertical register layout, so cell counts differ; verified against deterministic transformed table representation of same source. All 15 current output files exist, actual tables read back. RE source Mermaid retained literally; no graphic rendered. This is not visual QA, document approval or ISO conformance. Generation manifests also store source IDs/revisions/hashes and output hashes. Current pointer records one staged generation per root/recipe; actual output not committed.

## ARC-007 acceptance coverage

| Criterion | Evidence | Remaining |
|---|---|---|
| A07-01 | strict JSON, envelope/ID, 11 selected types, local selection, dependencies, criterion and basic status checks | complete typed domain schemas, approval and evidence rules, other types |
| A07-02 | actual HTML/XLSX/DOCX table read-back, typed numeric/date Excel values, count completion | richer narrative/diagram/visual parity; formal work products |
| A07-03 | source revision change and profile hash change detected; batch refreshes affected recipes for explicit root | cross-root impact discovery, no background watcher |
| A07-04 | approved root/approval evidence rejected by draft-only helper | verified approval binding and issued/baseline publication |
| A07-05 | injected renderer error preserves prior pointer; source change mid-render blocked; path/unsafe data tests; diagram pending | process crash recovery, full security audit, Mermaid |
| A07-06 | independent synthetic PM and RE publishing; absent optional foreign reference | installed Module / real project workflow tests |
| A07-07 | explicit style profile, header change and source hash preservation; some localized labels | font availability, actual visual QA, logos/layout assets/inheritance and full localization |
| A07-08 | current output tamper detected; replacement blocked; old generation retained | formal issued retention policy and approved import |

## Choices and boundaries

DEC-045 is a proposed implementation direction demonstrated in local tests. Python dependencies isolated and pinned but not hash-locked; no global environment changes. Source parser uses a deliberately strict Markdown envelope; narrative stored verbatim in visible details, no full rich Markdown renderer. Roadmap is schedule table, native HTML progress indicator, not a Gantt chart. Only complete explicit style profile, no merge/inheritance. Batch is per-root with separate deliverable pointers and final status recheck, not a global transaction. No standalone installable PM/RE packages, new Core/Manager versions, public release, formal issuance or automated synchronization. Source writes remain AI/Human responsibility under Core. No actual project data modified. See publishing/README.md for commands.

## Readable generation folders — follow-up (2026-11-27)

Owner feedback: UUID directory names are difficult to understand. Before initial candidate commit, implemented GEN-NNN_YYYY-MM-DD_HHMMSSZ per recipe/root; UUID retained in metadata, old pointers supported and old folders left unchanged. Numbering starts at 001 for new readable folders, not a source revision. New demo generated all 15 outputs, including pm-project-plan/PLN-001/GEN-001_2026-11-27_093109Z. 24/24 tests passed (12 Manager + 12 Publishing), including legacy pointer compatibility, sequence, preservation and path traversal rejection. Mermaid status remains incomplete for RE. No real project migration or commit.

## Rendering follow-up — 2026-11-27

Publishing v0.2.0 candidate. Python 3.13.12, Node 24.20.0, npm 11.8.0, pinned markdown-it-py 4.0.0, Pillow 12.1.1, Mermaid 12.3.0, Puppeteer Core 25.19.0 plus installed Chrome; package-lock committed only after review, no node_modules. Added derived Markdown narrative and local static PNG, source-linked diagram manifest, actual image read-back in all three formats. HTML raw source escaped and details collapsible; XLSX Narrative and Diagrams sheets; DOCX narrative headings/tables and inline PNG. No network access needed to open outputs. Narrow Mermaid flowchart grammar only; no arbitrary links/HTML/config/directives; local runtime absence and unsafe syntax pending. No comprehensive security audit.

Latest test: 27/27 passed in 57.126s (12 Manager, 15 Publishing, no skips). Added actual renderer and image validation, runtime absence/unsafe syntax, rich Markdown including Thai Unicode and table. Latest demo all five recipes / 15 files data-verified-draft. Paths under .publishing-demo/: pm-project-plan/PLN-001/GEN-003_2026-11-27_103055Z; pm-roadmap/PLN-001/GEN-003_2026-11-27_103056Z; pm-task-register/PLN-001/GEN-002_2026-11-27_103056Z; re-specification/SRS-001/GEN-003_2026-11-27_103057Z; re-requirement-register/SRS-001/GEN-002_2026-11-27_103100Z. First demo attempt encountered Windows access denied on stage rename; retry completed and retained previous generations. No automatic crash recovery. No Word/Excel visual QA, font availability check or approved/issued workflow. All prior full-contract gaps not resolved by this slice.

## Next

PM/RE AI instructions and installation payloads for draft-only pilot; visual quality checks, expanded rendering, domain schema and approval gates as needed for real use and before formal delivery. Keep PM/RE independently usable; do not interpret partial output parity as full ARC-007 acceptance. Review with Owner before formal delivery/public release.
