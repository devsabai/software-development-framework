# Module catalog — availability and routing

Status: DEC-079/081/082 implementation candidate catalog. Core is mandatory; roles are shared guidance. Modules are independent capability and work-product domains, not roles, permissions, or runtime packages.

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
- **implemented-pending-pilot**: documented artifact/process/rule/template/validation contracts exist; selectable in actual Projects through the same Adopt or Update flow after Human acknowledges status, outstanding checks and risks and explicitly approves selection. Use the candidate contracts and normal Project workflows; no separate pilot prompt, disposable Project or mandatory session change. No independent acceptance, Stable/Production readiness or ISO conformity claim. Only change to available-pilot after actual pilot evidence and Owner approval; synthetic tests alone do not satisfy this gate.
- **planned-not-implemented**: authoring scope draft only, no active AI instructions, formal artifact schema, process, validation or templates. Do not copy these folders into a consumer or treat their draft as implementation. Notify Human when a requested workflow needs such a module: name it, describe what is missing, offer relevant available module support or clearly labeled informal advice under Core. Do not claim formal AISDF conformance, generate fictitious IDs or acceptance, or substitute an archive.
- If status, version or file availability is uncertain, stop the affected formal workflow and report the gap; never infer availability from role mapping or a directory name. Keep selected modules independent; read other module records only when authorized and do not automatically change them.

New implementations require approved scope, ownership and artifact contract, processes, rules, templates, validation and focused checks before implemented-pending-pilot; actual independent pilot evidence and Owner readiness approval before available-pilot. Roles can still advise or perform ordinary delegated application work under Core when a planned module is absent. Formal module workflows are never claimed in that case.

## DEC-082 — real-use selection and feedback

Selectable means available-pilot or implemented-pending-pilot, present at the reviewed revision and explicitly selected within Project authority. At Adopt, Update, role change or material use, disclose relevant Role guidance maturity, Module status, missing features/evidence and implications before initial or changed selection. Human may choose candidate functionality with these limitations; record actual selection, reviewed revision, acknowledged limitations and scope in the existing Project selection. No automatic activation or promotion. Planned-not-implemented remains unavailable for formal module workflows; use labeled Core advice or an approved existing Project workflow. Report observed problems during normal work and propose sanitized feedback for Human review under [Adoption & update](../ADOPTION.md). No automatic external transfer.
