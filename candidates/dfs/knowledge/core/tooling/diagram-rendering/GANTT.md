# Mermaid Gantt — optional rendering guidance (DEC-084)

Use `modules/project-management/SCHEDULE.md` when PM is selected, [document conventions](../../DOCUMENT_CONVENTIONS.md), [style](../../DOCUMENT_STYLE.md), [delivery](../../DELIVERY.md) and [Mermaid capability guide](MERMAID.md). Core remains usable without PM; this is on-demand guidance, not automatic module activation. Use an actual authorized existing renderer, no mandatory installation or external data transfer. Prefer Mermaid Gantt if verified, otherwise authorized renderer with equivalent source mapping and actual checks.

## Source and calendar
Build reviewed source from valid date rows; preserve invalid/TBD rows in adjacent visible list and full table. Dates ISO YYYY-MM-DD in Mermaid, explicit dateFormat YYYY-MM-DD and axisFormat with readable month/day/year context. For inclusive date-only source, specify exclusive end = finish + one day (including same-day activities); verify actual renderer semantics by checking parsed start/end and rendered bar positions; no automatic excludes/weekend shift. Explicit milestone only for genuine point checkpoint: use milestone with exact date and 0d if supported and verified; multi-day activities remain bars. Do not use done/active/crit tags without actual evidence. Use safe per-diagram MM-001 etc aliases, stable mapping to source row/record, distinct from canonical TSK/MLS and FL identities. Escape or replace unsafe syntax in display labels with traceable safe labels; reject untrusted directives, links, HTML and control characters; no raw interpolation. Use reviewed labels, no external fetches.

Illustrative synthetic source (not actual plan):
```mermaid
gantt
    title Proposed schedule
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Planning
    Scope review :MM-001, 2027-01-04, 2027-01-09
    Review checkpoint :milestone, MM-002, 2027-01-08, 0d
```
First bar is inclusive 4–8 January. Check point is 8 January. No completion claimed. Parser behavior/version must be tested, not inferred from source syntax.

## Verification and layout
Record exact source revision/hash, mapping, excluded invalid/TBD rows, date interpretation, tool/version/host, actual parser/renderer result and image hash. Inspect parsed dates against expected inclusive-to-exclusive mapping, one bar per valid activity, actual rendered row/ID and label coverage, chronological geometry and milestones. Check axis limits/year boundaries and same-day representation; visual check readability, clipped labels, legend, actual font resolution (Sarabun where supported) and page layout. Do not call source-only or syntactically valid source a rendered diagram. Keep source and SVG or high-resolution PNG as approved; readable Markdown links to rendered asset, DOCX embeds verified image (SVG if reliable, else PNG). Split charts by group/time as needed, label each panel and preserve consistent or explicit axis, avoid unreadable shrink-to-fit. Caption Schedule Source: exact PLN/TSK revisions or approved external source, not a fictitious revision. Show all invalid/TBD items separately. Missing renderer/font: follow [fallback](../FALLBACK.md), report actual limitations and partial/blocked, retain useful table and source. No automatic software/font install, no fabricated checks or customer issue.
