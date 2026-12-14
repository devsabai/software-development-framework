# Common artifact conventions — Core 0.2.2

Operational baseline for DFS-DRAFT-01; see selected Module for domain rules. New records use UTF-8 Markdown: title, first fenced json block with canonical metadata, then human-readable domain body. An existing record format can be adopted by explicit mapping that preserves the logical fields; never duplicate authoritative data.

Example (not a Domain specification):

```json
{
  "id": "EXM-001",
  "type": "example.record",
  "title": "Example record",
  "revision": 1,
  "createdAt": "2026-11-26T00:00:00Z",
  "updatedAt": "2026-11-26T00:00:00Z",
  "references": ["EXM-002"]
}
```

Required fields: id, type, title, revision, createdAt, updatedAt. references and metadata object optional. Domain body, status, priority and approval fields are domain-defined. Type is owning module ID + dot + stable local kebab-case name. ID uses exactly three uppercase ASCII letters + hyphen + decimal serial padded to at least three digits (`^[A-Z]{3}-[0-9]{3,}$`, DEC-044), unique within Project. Declare prefixes in Module specification; inspect existing IDs and retired/reserved IDs before allocating; do not reuse or change stable IDs when renaming/moving records. Legacy IDs that do not match the new grammar require an explicit approved mapping/adoption plan; do not rename existing Project records automatically. Serial allocation assumes a single writer; concurrent writers require coordination. New records revision 1; meaningful edits increment revision, preserve createdAt, update updatedAt in UTC RFC 3339; don't invent history for adopted records. Git commits or explicit change logs preserve rationale/history. Module version is separate from artifact revision.

References: optional unique local artifact IDs, no target version, path or required lookup. Missing target does not block local work. If explicitly authorized to resolve: exact ID, report resolved, unresolved, ambiguous or unverified, never fabricate or auto-install. Reference owner is source record; target owner controls target. No synchronization, cascade deletes, cross-domain writes or mandatory reverse link. External citations belong to domain content in this pilot.

AWR working records are not canonical Project artifacts; their local IDs, filenames and disposable lifecycle follow [Agent Work Record](AGENT_WORK_RECORD.md). They must not enter canonical artifact inputs or references. Use lowercase kebab-case new ordinary file/folder names; preserve legacy paths. Managed templates are Framework-owned; filled documents, records, local settings and code are Project-owned. Check local metadata, unique IDs, valid owner/type, revisions/timestamps, references syntax and domain criteria; report unresolved checks. These are rules for AI/Human, not an implemented artifact validator.
