# Document presentation conventions — DEC-083

Apply to new or regenerated human-readable Markdown and deliverable documents. [Delivery](DELIVERY.md) governs composition and evidence; [Document style](DOCUMENT_STYLE.md) governs typography. Project-specific approved presentation may override display defaults, but not canonical contracts, traceability, required validation or the default Mermaid alias contract. No implicit migration.

| Item | Default | Boundary |
|---|---|---|
| Revision | REQ-001 (Rev.1) | Keep integer revision and canonical ID; never invent an unobserved revision |
| Flow display ID | FL-001 — full flow title | Project-unique positive running number, ASCII ^FL-[0-9]{3,}$, minimum three digits; 1000+ allowed |
| Mermaid flowchart node alias | MM-001, MM-002, ... | Positive running number, ASCII ^MM-[0-9]{3,}$, unique within diagram, deterministic view order, one-to-one canonical mapping |
| Numbering | 1, 2, 3, ...; headings 1, 1.1, 1.1.1 | Presentation order is not stable artifact identity or dependency |
| Acceptance criteria | Acceptance Criteria — เกณฑ์การยอมรับ; AC01 (TEST) | Explain criterion key local to REQ; preserve condition, method, expected result and evidence status |
| Open questions | Open Questions — ประเด็นรอยืนยัน; Q01 | Explain local question key, actual unresolved status |
| Method | (TEST), (INSPECTION), (DEMONSTRATION), (ANALYSIS), (REVIEW) when corresponding canonical value exists; uppercase any other actual permitted method | Uppercase presentation only; preserve actual contract value, never infer test result |
| Flow caption | Flow Source: FL-001 (Rev.1) | Use exact source revision where an actual revisioned flow exists; otherwise identify exact upstream source revisions and label proposed view/unassigned flow revision |

Map FL display IDs to actual flow record IDs/revisions (SDF/UXF or approved external business flow/source) and title in the existing approved project mapping or derived manifest. Reuse existing assigned FL identities; allocate noncolliding positive numbers after inspecting existing mappings. Do not create a new canonical FL artifact type, rename SDF/UXF/REQ/MLS IDs, renumber old references or label a proposed view as an approved flow. Existing F1 or Flow-001 presentation labels may map to FL-001 if identity is verified and mapping authorized. Keep historical issued representations unchanged, including old mm_ aliases. New/regenerated flowcharts use MM- aliases; maintain exact node/edge mapping and source revision. Alias safety does not sanitize labels; apply SD/UX escaping/security and actual parser/render checks. No fabricated canonical revisions.

Tables: separate numeric display order from stable IDs and actual dependencies; if dependencies shown using row numbers, map them unambiguously to selected stable work items. Numbers do not imply sequential execution. Explain acronym/full term on first use and use meaningful section/column labels; preserve source language/meaning. Do not silently expand unknown abbreviations. For full SRS include all selected requirement statements and criteria. Use same presentation labels/numbering and content model in Markdown and DOCX; keep source metadata out of customer views except relevant provenance. Human-readable Flow Source capitalization is exactly as shown. Display rendered diagrams by default when supported, retain source separately; do not expose code in customer documents by default. A missing required render is partial/blocked, with explicit fallback. No change to template schemas, approval or issue gates.
