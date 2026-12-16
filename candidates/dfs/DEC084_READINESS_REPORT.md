# DEC-084 implementation readiness — candidate publication report

Owner approved implementation and publication of exactly 24 reviewed paths. DEC-083 is the pre-publication baseline. See [PM schedule](knowledge/modules/project-management/SCHEDULE.md) and [Mermaid Gantt](knowledge/core/tooling/diagram-rendering/GANTT.md). Existing canonical contracts, status, templates and two setup entry points unchanged. No new runtime or required font installation.

## Clinic One (Case Study) — aggregate results only

From Owner-provided schedule and current Plan review context: 33 dated activity rows plus an undated training heading. 32 valid inclusive calendar-day ranges; one reversed range retained as invalid and the training heading retained as TBD, both outside bars. The private render fixture transcribes group, activity and date fields; it is not a complete canonical import or evidence of actual schedule approval. No data repair, invented actual status, dependency, effort, commitment or customer approval.

| Actual check | Result |
|---|---|
| Planning/design Mermaid panel | 15/15 activities |
| Execution Mermaid panel | 17/17 activities |
| Synthetic boundary panel | 3/3 (one day, point milestone, cross-year) |
| Parser start/end | Match expected inclusive-to-exclusive conversion |
| Rendered positions, widths and IDs | Match expected range mapping within pixel rounding tolerance |
| Labels and text bounds | Match; no text bounding box outside SVG in tested panels |
| Font | Sarabun-Regular confirmed on inspected rendered task label per panel |
| Runtime | Existing Mermaid 11.16.0, Playwright 1.65.2, Chromium 159.0.8154.6 |
| Errors | No page errors in final renders |

Actual SVG/PNG and Mermaid sources plus evidence are retained in authorized private test storage, excluded from Git and consumer Knowledge. No raw case data, file hashes or sample artifacts in this report. Used existing isolated renderer, offline page and network blocking; prior sandbox limitation (disabled for trusted synthetic/review input only) remains, not a consumer instruction. Initial verification harness assumptions about SVG-prefixed IDs, axis origin and transformed text coordinates were corrected and tests rerun; source dates unchanged.

Actual Mermaid checks are bounded renderer evidence, not a new executable consumer validator, full visual/print QA or independent acceptance. The preceding private Project Plan sample embeds an actual Matplotlib Gantt; this retest rendered Mermaid SVG/PNG separately, did not regenerate that DOCX or verify its final Sarabun layout. No live Project or canonical changes, no customer issue. Full canonical reconciliation, actual consumer AI behavior, native Windows and independent pilot remain pending. ISO alignment unchanged: schedule guidance supports PM planning/control, no new conformity claim.

## Verification
22/22 focused authoring tests passed; 432 active local link targets checked. 124 knowledge files, 85 PM/RE subset, 116 all-four subset, 37 unchanged domain templates, 31 inherited files retained. All 33 private drafts preserved; 24 implementation paths reviewed. Owner subsequently authorized publication of those paths only; private case data and evidence excluded. Full independent acceptance and final Mermaid-in-DOCX verification remain pending.
