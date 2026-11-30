# PM / RE First — Pilot readiness and scope

Version 0.2.0 | Working plan (DEC-036–043); updated for confirmed Owner domain-design inputs

Goal: design and use Project Management and Requirement Engineering on real Projects first; improve based on feedback; Software Architecture and other modules after early pilot. Do not define PM/RE domain workflows, artifact catalog, status model or approval gates before Owner joins that phase.

## Before module design

- Phase 02.1 approved. Phase 02.2 accepted as delegated pilot design baseline; structural schema not a production validation certificate.
- Phase 02.3–02.5: minimum information model, common standards and reference contract defined; Phase 02.6: design consistency review, operational checks separate.
- Phase 03: tool-neutral bootstrap and versioned Core/Manager instructions; deterministic local pilot helper supports selected packages, preflight, explicit plan approval, integrity/ownership and direct update. No network publish, full release infrastructure, automatic migration or production CLI required to design PM/RE.
- Phase 04/05: Owner checkpoint — choose PM/RE capabilities, actual artifacts and workflow based on real work. Design independent Modules; no mutual dependency. Implement and validate on Framework itself and at least one existing Project after approval.
- Move SA Foundation to after PM/RE pilot feedback. Keep references open to future artifacts without implementing SA now.

## Pilot limits / release gates

Local trusted source snapshot only; no remote discovery/publisher authentication implemented. Manager 0.1.0 and Core 0.2.0 are working candidates, not published releases. Never install documentation examples as packages. No actual PM/RE module release yet. Real use requires approved domain specs, actual module payloads, test of independent installs and targeted updates, and validated user project mapping. Public distribution additionally requires trusted immutable release descriptors, publication and bootstrap test from remote; no Push without explicit authorization. No automated migration, uninstall, repair, shared schema installation, plugin runtime or recovery after process crash in this slice; fail closed/report unsupported. Before publishing, close any required safety/recovery gaps and decide release policy.

## Upgrade readiness gate (DEC-050)

[ARC-008](../architecture/UPGRADE_MIGRATION_POLICY.md) defines common upgrade requirements and 17 planned scenarios. Current local helpers do not implement Publishing installation/version pinning, migration, durable transaction rollback or crash recovery. Before a supported real Project upgrade, verify exact source/target packages, declared compatibility and transition, approved scope, restorable backup, staged validation and recovery tests. Keep Project overrides, canonical source and history. Unsupported transitions fail closed. Fresh disposable package tests may proceed within existing narrow capabilities; real adoption requires Owner-approved supported scope and relevant tests. See roadmap UP-01–07. No upgrade acceptance claimed.

## Owner checkpoint

Owner confirmed hybrid ISO-informed design, solo/team, method independence, repository Markdown/Mermaid, project-defined AI authority, generated HTML/XLSX/DOCX and customizable templates (DEC-040–043). PM/RE Foundations, initial ISO mapping and PM-PRC-001 / RE-PRC-001 process drafts are available for review; proposed role/approval defaults and lifecycle are not finalized. PM-ART-001 and RE-ART-001 v0.4.0, ARC-007 v0.5.0 approved design baselines (DEC-044/046/047/049) define artifact catalogs, selective WP field mapping, source/format/template contracts and synthetic fixtures. Publishing local candidate v0.8.0 implements documents/ root and clean demo (DEC-049); v0.7.0 adds offline version history and per-version indexes; v0.6.0 adds shared Index/HTML/Office styling and two-level default/Project override (DEC-047), implements documents/markdown and documents/generated module-grouped defaults (DEC-049 supersedes DEC-046) and adds the offline document portal with relative links in all formats and now generates/reads back all three formats for five document-specific synthetic recipes, HTML roadmap timeline and register controls, rich narrative and basic Mermaid diagrams (see ../../publishing/README.md); all five data-verified-draft. Visual review and formal approval/issued support pending. Next implement Module AI instructions and packages for draft pilot; follow ARC-008 and UP-03–06 before real Project adoption; Project policy, exact schemas and complete ISO conditional mapping remain to be refined. Publishing design ARC-006 is a draft; implement/verify selected formats from canonical source before real-use delivery. Ask only consequential questions; document proposed decisions and limitations.
