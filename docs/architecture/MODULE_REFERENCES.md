# Cross-Module Reference Standard

ARC-005 | v0.2.0 | Pilot design baseline (DEC-038/044) | Phase 02.5
Parent: [ARC-002](MODULE_ARCHITECTURE.md), [ARC-003](MODULE_CONTRACT.md), [ARC-004](INFORMATION_MODEL.md)

DEC-034: Optional reference-only association. In pilot use a JSON array of unique strings of local Project artifact IDs. Example: "references": ["REQ-015", "ADR-003"]. IDs are case-sensitive, stable, project-scoped and match `^[A-Z]{3}-[0-9]{3,}$` (DEC-044). This does not require the target Module, its version, path, schema, status or workflow. No relationship taxonomy, mandatory back-link, auto-sync or cross-project resolver in pilot. External reference handling deferred; store external citations as domain content where useful without treating them as local IDs.

- Source record owns its reference list; target owner remains authoritative for target.
- Validate syntax and duplicates locally. If user requests lookup and access exists, resolve by exact ID in authorized records, never by guessed title.
- Report resolved (one verified target), unresolved (searched authorized scope and none found), ambiguous (multiple targets), or unverified (not searched / access limited); these are lookup outcomes, not persisted target status.
- Missing/removed target never triggers install, cascade change or deletion. Preserve the reference; note issue only when relevant. Malformed local metadata is a local validation error.
- AI must not automatically read foreign Module instructions or update its artifacts. A separately authorized cross-domain analysis may read target information; writes require separate task scope.
- Artifact revision may be cited in narrative evidence when a decision depends on a specific revision; ID remains stable. No moduleVersion field in reference.

Review scenarios: PM-only with REQ-015, RE update while PM unchanged, missing/ambiguous reference, target archived, separate authorized analysis. These remain design scenarios, not operational domain tests. See [installed common rules](../../core/ARTIFACTS.md).
