# Common Information Model

ARC-004 | v0.4.0 | Pilot design baseline (DEC-038/044/046/049) | Phase 02.3
Parent: [ARC-002](MODULE_ARCHITECTURE.md), [ARC-003](MODULE_CONTRACT.md)

## Scope

Common model is an envelope, not a shared domain database. Each Module owns its artifact definitions, fields, statuses, rules and storage. Core defines identification and provenance only. No shared workflow, required external artifact, cross-module synchronization or hidden dependency (DEC-034).

## Logical envelope

| Field | Requirement | Meaning |
|---|---|---|
| id | Required | Stable artifact ID within the Project, e.g. TSK-001 (illustrative) |
| type | Required | Owning module ID + dot + local type, e.g. project-management.task |
| title | Required | Human-readable name |
| revision | Required | Positive integer; starts 1, increases on semantic edit |
| createdAt | Required | UTC RFC 3339 timestamp |
| updatedAt | Required | UTC RFC 3339 timestamp, not earlier than createdAt |
| references | Optional | Array of local Project artifact IDs, see ARC-005 |
| metadata | Optional | Module-defined object; no secrets |
| body | Domain-defined | Human-readable artifact content; not a universal field schema |

Type conveys logical owner; actual record is Project-owned. No duplicate owner field required. Module version belongs in lock, not in artifact identity. Status, priority, approval state, author and other domain fields are module-specific. Existing projects may map external data through explicit adoption; do not fabricate revision/history.

## Pilot representation

UTF-8 Markdown with JSON metadata in the first fenced json block after title, then domain-specific content. JSON metadata is canonical for common envelope; do not maintain a second authoritative register. A generated index is optional, derived from records. Exact domain fields and template layout are determined in PM/RE specifications. If a domain needs a different storage format, it must preserve equivalent logical fields and be explicitly approved; no second source of truth.

IDs are unique across the Project, stable on title/path/status change and never recycled; use exactly three uppercase ASCII letters + hyphen + decimal serial padded to at least three digits (regex `^[A-Z]{3}-[0-9]{3,}$`, DEC-044), e.g. TSK-001. Prefix ownership and collision checks are local to the Project; each domain must declare its prefix before creating records; avoid concurrent allocation. IDs for framework design documents and local criterion keys are separate from installed Project artifact IDs. Existing nonconforming IDs require an explicitly approved adoption/mapping plan; never rename existing Project records automatically. Do not create a global numbering service; use actual records and reserved/deleted IDs. A record can be archived rather than deleted. An unresolved reference is not authority to create a matching ID.

## Boundaries

Project data defaults outside managed payload. DEC-049 supersedes DEC-046 paths: documents/markdown/{module-id}/records/ for canonical Domain records, documents/generated/{module-id}/ for derived views, documents/index.html and documents/version.html for the portal/history. Module-owned type-group names follow each Module specification; existing Project mapping requires explicit approval. These defaults are for consuming Projects, not Framework authoring documentation. Project identity/context is owned by Project, not by PM; Core can point to it even without PM installed. See [Core artifact rules](../../core/ARTIFACTS.md) and [references](MODULE_REFERENCES.md).

## Validation

Check local ID uniqueness, valid type ownership, revision, timestamps and local metadata shape; verify only available authorized facts; optional target availability never blocks normal domain work. Domain status transitions and acceptance criteria are deferred to domain specs. Pilot design review only; not a production schema or record validator.
