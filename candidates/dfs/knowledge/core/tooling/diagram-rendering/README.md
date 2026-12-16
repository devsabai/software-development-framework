# Diagram rendering — optional capability

Read [Core tooling policy](../../TOOLING.md), [Capability detection](../CAPABILITY_DETECTION.md), [Mermaid guide](MERMAID.md), [Offline setup](OFFLINE.md), [Troubleshooting](TROUBLESHOOTING.md) and [Fallback](../FALLBACK.md) as needed. No renderer is required for AISDF adoption, update or diagram source creation.

Choose the smallest level required:

| Level | Output | Prerequisite |
|---|---|---|
| 1 — Source | Markdown Mermaid block or .mmd | Authorized text access |
| 2 — Preview | Viewed diagram | Existing compatible IDE/viewer or authorized host preview |
| 3 — Render/export | Actual SVG/PNG/PDF diagram | Verified host exporter or local renderer with compatible browser/fonts/settings |

Treat diagrams as derived views of authoritative records or reviewed external sources. Respect applicable module contracts (SD/UX candidates use explicit entries, actor handoffs, terminals and MM- aliases). Selected authorized SD/UX candidates can produce formal candidate diagrams with disclosed limits; unselected or missing capabilities may use informal diagrams under Core. No acceptance claim. Keep the canonical keys separate from presentation aliases and retain exact source and mapping per representation. External diagram services can expose inputs; prefer local/approved host processing and do not send confidential data without explicit authority.

Review source structure, rendered nodes/edges/labels and readability separately. Split a large diagram by scenario or use an approved layout without changing its canonical meaning; verify the selected output in the actual customer document. Render evidence does not establish semantic correctness, application behavior, accessibility compliance or independent review.

DEC-084: [Mermaid Gantt](GANTT.md) describes date mapping, source safety, actual render checks and optional fallback for schedules. No required new dependency.
