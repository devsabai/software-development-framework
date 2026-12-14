# Optional tooling — DEC-079 draft

AISDF is documentation-first: AI can read/write Markdown/JSON, compare files, calculate and create ordinary views using its host capabilities. No mandatory tool runtime or special plugin. A module defines meaning, ownership, process, templates and validation; a tool assists with execution and must not become a second authority.

| Tool category | Potential use | Status |
|---|---|---|
| Document publishing/export | Compose customer-facing DOCX, PDF, HTML, XLSX from reviewed records | planned-not-implemented as an AISDF integration |
| Planning and dashboard | Gantt, schedule, progress, risk/task/traceability views | planned-not-implemented |
| Task tracking integration | Optional issue tracker or spreadsheet interoperability; explicit ownership and ID mapping | planned-not-implemented |
| Validation and review | Metadata/reference checks, coverage, review checklists, evidence collection | planned-not-implemented |
| Engineering connectors | Optional Git, test runner, CI, deployment or operational integration | planned-not-implemented |

These categories describe future optional integration, not availability of a host tool. If the AI actually has a suitable authorized file/format/test tool, it may use it under Core without claiming it is an AISDF integration. If capability is missing, report which action/format cannot be produced and offer a supported draft/format; never fabricate output or require a new runtime. Never install, authenticate, send data, trigger external changes, or write a tracker without authorization. Choose canonical ownership explicitly before synchronization; no bidirectional auto-sync or implicit publication. Validation tooling assists, never replaces evidence or Human acceptance. See [Work products](WORK_PRODUCTS.md).
