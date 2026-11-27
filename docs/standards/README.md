# Common Standards — MVP

STD-MVP | v0.2.0 | Pilot design baseline (DEC-038/044) | Phase 02.4

This compact index covers all 16 proposed standards; avoid one file per standard until actual complexity warrants it. Installed operational authority is versioned Core [README](../../core/README.md) and [ARTIFACTS](../../core/ARTIFACTS.md), plus applicable installed Module. Design detail in [ARC-003](../architecture/MODULE_CONTRACT.md), [ARC-004](../architecture/INFORMATION_MODEL.md), [ARC-005](../architecture/MODULE_REFERENCES.md). No domain workflow mandated.

| ID | Standard | MVP rule |
|---|---|---|
| STD-001 | Identification | Stable Project artifact IDs with exactly three uppercase ASCII letters (`^[A-Z]{3}-[0-9]{3,}$`); module IDs kebab-case; declared prefix/type ownership |
| STD-002 | Naming | Lowercase kebab-case for new folders/ordinary filenames; artifact filename may begin with stable ID; preserve existing paths |
| STD-003 | Metadata | Common JSON envelope in Markdown; no duplicate authoritative records |
| STD-004 | Version & Revision | Independent SemVer for components, positive integer artifact revision |
| STD-005 | Reference & Traceability | Optional project-scoped ID list; evidence and rationale linked, no dependency |
| STD-006 | Ownership | Managed payload separated from project artifacts/config/source; no automatic overwrite |
| STD-007 | Document & Artifact | UTF-8 Markdown default, canonical metadata, domain body and validation; use existing mapping when approved |
| STD-008 | Status & Lifecycle | Separate release, install and domain status; domain defines transitions |
| STD-009 | Change Management | Describe scope, reason, affected records and validation; preserve history via Git or explicit change log |
| STD-010 | Approval | Human approves install/update/removal and significant changes; routine delegated domain edits within approved task |
| STD-011 | Context | Read installed Core + active Module + relevant project records only; persist handoff and uncertainties |
| STD-012 | Configuration | Project-owned local configuration; defaults then approved overrides, permitted top-level keys only; no secrets |
| STD-013 | Validation | Verify relevant local metadata/quality, report unverified; deterministic checks where possible |
| STD-014 | AI Instructions | Tool-neutral entry point; host constraints then Core non-overridable rules then applicable module/allowed local config; surface conflicts |
| STD-015 | Templates | Optional versioned managed templates; filled records Project-owned |
| STD-016 | Logging & History | Record actual operation and decisions; no secrets; revision and Git history are distinct |

MVP excludes mandatory naming changes to legacy files, central database, global status vocabulary, shared domain schema, advanced logging, automatic cross-module data exchange and provider-specific adapter. Configuration merging beyond declared top-level settings is deferred. No script may silently implement unsupported contract features.
