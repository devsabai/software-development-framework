# Document style — DEC-083

Default for generated review/delivery documents across roles and projects: [Sarabun from Google Fonts](https://fonts.google.com/specimen/Sarabun), family name Sarabun for Thai and English. Use [Document conventions](DOCUMENT_CONVENTIONS.md) and [Delivery](DELIVERY.md). Style is presentation, not canonical content. No bundled font binaries, mandatory installation or runtime.

| Element | Font | Weight | Size (pt) |
|---|---|---|---:|
| Title | Sarabun | Bold 700 | 22 |
| Subtitle | Sarabun | Medium 500 | 16 |
| Heading 1 | Sarabun | Bold 700 | 16 |
| Heading 2 | Sarabun | Bold 700 | 14 |
| Heading 3 | Sarabun | SemiBold 600 | 12 |
| Body | Sarabun | Regular 400 | 12 |
| Table header | Sarabun | Bold 700 | 11 |
| Table body | Sarabun | Regular 400 | 11 |
| Caption | Sarabun | Regular 400 | 10 |
| Header/footer | Sarabun | Regular 400 | 10 |
| Mermaid diagram | Sarabun | Regular 400 | 12 |

Page layout: A4 portrait, 2.54 cm all margins, 1.15 line spacing, 6 pt after paragraphs, hierarchical decimal headings, numeric table numbering, black text, simple legible tables, footer page number. Diagram: white background, centered, TD preferred, adjust orientation, split by scenario or landscape where needed for legibility without altering behavior. Render actual Mermaid and retain source/mapping; embed SVG if target supports it reliably, otherwise high-resolution PNG. Markdown viewer can render fenced Mermaid or show a linked rendered asset; normal Markdown cannot enforce font. DOCX/PDF should show diagram, not raw code by default. Caption Flow Source with actual provenance as defined in conventions.

Precedence: explicit authorized current document request > approved document preference > approved Project style preference > Framework default. Record durable approved Project preference in existing Project context/output mapping (no new mandatory file or schema); document-only choice does not silently become Project-wide. Support updates to font, sizes/weights, spacing, margins, orientation, numbering, table theme, header/footer/logo, TOC, revision/approval history and diagram theme. Use actual available font weights and compatible exporter; if not supported disclose actual approximation and seek approval before a substitute or installation. Check actual execution host and recipient requirements, including font availability and Thai/Latin glyphs. Setting fontFamily alone does not prove Sarabun rendered; check actual renderer/font resolution and visual output. Do not auto-download/install fonts or copy font binaries into consumer knowledge. If a requested font or renderer cannot be verified, mark style/render unverified or partial/blocked, propose approved alternative, retain useful content; no silent fallback.

For style-only changes keep canonical IDs and revisions/content unchanged. Regenerate affected derived representations, record style preference/version and output hash, update derived view revision when changed, retain exact previously issued copy and review/issue evidence. Recheck text parity and layout, diagrams, page breaks and actual file. No automatic issue or historical migration. No font files distributed with Framework.

DEC-084 Gantt: readable grouped bars, legend, planned vs actual labels, explicit axis dates/year and missing/invalid list. Prefer landscape A4 or multiple panels when needed, keep source dates and mapping unchanged; no tiny labels or clipped rows. Use Sarabun where verified, retain actual renderer/font evidence and report limitations.
