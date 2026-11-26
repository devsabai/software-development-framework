# PM / RE First — Pilot readiness and scope

Version 0.1.0 | Delegated working plan (DEC-036–039)

Goal: design and use Project Management and Requirement Engineering on real Projects first; improve based on feedback; Software Architecture and other modules after early pilot. Do not define PM/RE domain workflows, artifact catalog, status model or approval gates before Owner joins that phase.

## Before module design

- Phase 02.1 approved. Phase 02.2 accepted as delegated pilot design baseline; structural schema not a production validation certificate.
- Phase 02.3–02.5: minimum information model, common standards and reference contract defined; Phase 02.6: design consistency review, operational checks separate.
- Phase 03: tool-neutral bootstrap and versioned Core/Manager instructions; deterministic local pilot helper supports selected packages, preflight, explicit plan approval, integrity/ownership and direct update. No network publish, full release infrastructure, automatic migration or production CLI required to design PM/RE.
- Phase 04/05: Owner checkpoint — choose PM/RE capabilities, actual artifacts and workflow based on real work. Design independent Modules; no mutual dependency. Implement and validate on Framework itself and at least one existing Project after approval.
- Move SA Foundation to after PM/RE pilot feedback. Keep references open to future artifacts without implementing SA now.

## Pilot limits / release gates

Local trusted source snapshot only; no remote discovery/publisher authentication implemented. Manager and Core version 0.1.0 are working candidates, not published releases. Never install documentation examples as packages. No actual PM/RE module release yet. Real use requires approved domain specs, actual module payloads, test of independent installs and targeted updates, and validated user project mapping. Public distribution additionally requires trusted immutable release descriptors, publication and bootstrap test from remote; no Push without explicit authorization. No automated migration, uninstall, repair, shared schema installation, plugin runtime or recovery after process crash in this slice; fail closed/report unsupported. Before publishing, close any required safety/recovery gaps and decide release policy.

## Owner checkpoint

Bring Owner back at PM/RE scope definition. Ask only consequential questions (actual work practices, wanted outputs and approval levels, existing data/tooling). No need to approve each small framework decision individually before that checkpoint; record delegated decisions and any limitation.
