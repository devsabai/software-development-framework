# Fallback and output evidence

If a renderer/exporter/checker is not required, work with source documents. If required but unavailable, unverified or failed, tell Human what is missing, what was checked and what output cannot honestly be delivered. Keep actual source and exact revision references; do not manufacture a rendered artifact or mark a check passed.

| Requested outcome | Supported fallback | Limit |
|---|---|---|
| Mermaid preview | Versioned .mmd or fenced Mermaid source plus text explanation | Source only; not a rendered preview |
| Image export | Same source, node/edge or scenario table, approved alternate viewer | Not SVG/PNG until produced and checked |
| Customer DOCX/PDF | Reviewed Markdown draft, or authorized host export if verified | Not the requested final format until created and reviewed |
| Automated validation | Manual/AI checklist with actual evidence and not-run/unverified gaps | Not an executable validator or independent verification |

For each derived output retain source IDs/revisions, representation/version, actual tool/version, check result/evidence, limitations and custody as applicable. Distinguish source prepared, preview viewed, render generated, semantic comparison performed, layout reviewed and issued. Do not substitute a preview for a final export or a screenshot for an editable diagram. Record partial output honestly and ask approval before a materially different deliverable or environment change.

A failed optional tool must not block unrelated documentation work; pause only the affected output/gate. If the requested format is essential, report the blocker and propose an approved route. Never silently lower browser protection, bypass access controls, download packages, transfer confidential inputs or issue documents to a third party. Actual independent review and Human/customer approval remain separate. See [Capability detection](CAPABILITY_DETECTION.md).
