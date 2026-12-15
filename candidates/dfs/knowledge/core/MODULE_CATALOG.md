# Module catalog — availability and routing

Status: DEC-079/081 implementation candidate catalog. Core is mandatory; roles are shared guidance. Modules are independent capability and work-product domains, not roles, permissions, or runtime packages.

| ID | Folder | Status | Scope |
|---|---|---|---|
| PM | project-management | available-pilot | Planning, tracking, risk, review and project acceptance |
| RE | requirement-engineering | available-pilot | Needs, requirements, business rules, specification and traceability |
| PD | product-development | planned-not-implemented | Product vision, product goals, value hypotheses, roadmap prioritization and backlog |
| SD | software-design | implemented-pending-pilot | Architecture and functional/technical design, interfaces, system behavior, tradeoffs |
| UX | user-experience | implemented-pending-pilot | User research, interaction design, accessibility and usability |
| IMP | implementation | planned-not-implemented | Coding practices, implementation planning, code review and unit verification |
| VV | verification-validation | planned-not-implemented | Test planning, test design/execution, defects, traceability and acceptance evidence |
| CM | configuration-management | planned-not-implemented | Configuration items, baselines, change control, version identity and traceability |
| RM | release-management | planned-not-implemented | Build, delivery, release readiness, deployment and rollback |
| SEC | security-engineering | planned-not-implemented | Threat modeling, security requirements, controls and security verification |
| DM | data-management | planned-not-implemented | Data model, dictionary, governance, integrity, migration and quality |
| OM | operation-maintenance | planned-not-implemented | Operational readiness, monitoring, support, incidents and maintenance |

- **available-pilot**: existing reviewed draft contracts/templates; not Stable or independent acceptance. Use only if selected, present, relevant and authorized. If absent/unselected, offer scoped adoption of the available module; do not copy it silently.
- **implemented-pending-pilot**: documented artifact/process/rule/template/validation contracts exist; authoring/disposable pilot only. Do not copy/select for ordinary consumers or claim formal Project support. Explain the pending independent actual Human/AI pilot and readiness approval, offer selected available modules, approved existing Project process or labeled informal advice. Only change to available-pilot after actual pilot evidence and Owner approval; focused synthetic tests alone do not satisfy this gate.
- **planned-not-implemented**: authoring scope draft only, no active AI instructions, formal artifact schema, process, validation or templates. Do not copy these folders into a consumer or treat their draft as implementation. Notify Human when a requested workflow needs such a module: name it, describe what is missing, offer relevant available module support or clearly labeled informal advice under Core. Do not claim formal AISDF conformance, generate fictitious IDs or acceptance, or substitute an archive.
- If status, version or file availability is uncertain, stop the affected formal workflow and report the gap; never infer availability from role mapping or a directory name. Keep selected modules independent; read other module records only when authorized and do not automatically change them.

New implementations require approved scope, ownership and artifact contract, processes, rules, templates, validation and focused checks before implemented-pending-pilot; actual independent pilot evidence and Owner readiness approval before available-pilot. Roles can still advise or perform ordinary delegated application work under Core when a planned module is absent. Formal module workflows are never claimed in that case.
