# Framework Manager — 0.6.0 development candidate

The verified local release remains 0.5.1 until 0.6.0 is committed, packaged from that exact commit, and verified. Do not substitute working-source Manager in an approved real pilot.

Use a trusted local checkout including pilot.py, migrations.py and style_contract.py. Human selects exact component/version, reviews plan and approves digest; AI operates within authorized scope. Python standard library only. Not a production CLI, remote trust verifier or arbitrary migration runner.

## Supported operations

- Explicit Core install, independent Domain Module or optional Publishing shared infrastructure install. Core mandatory for consumers. One component per operation. Stable exact SemVer and bounded ranges only; exactly one declared direct or migration transition. Same-version changed payload, downgrade, implicit multi-hop, unrecognized descriptor/schema and unsafe paths fail closed.
- Core 0.2.1 declares directFrom 0.2.0; Core update checks every installed consumer's declared compatibility without updating those consumers. Core migration is not implemented. Older Core releases without a declared transition cannot be upgraded by guessing.
- Publishing 0.11.0 declares directFrom 0.9.0 and 0.10.0. Manager checks recognized input/runtime contract, dependency descriptor equality and effective default/Project style on Publishing updates. Bind the observed override hash, selected Manager Python executable hash, version and exact installed dependency version metadata to plan. Use the isolated Publishing interpreter for plan/apply; actual dependency incompatibility blocks before writes. Fresh payload-only install remains runtime not-run. Actual publication checks its own interpreter/dependencies and required Mermaid rendering; Node 24 required when rendering a diagram. No runtime installation or candidate code execution by Manager. When updating PM/RE with Publishing installed, require the recognized artifact specification version; incompatible artifact-field migration blocks pending reviewed consumer compatibility. These are declared-contract, selected runtime metadata and structural checks, not full dependency integrity, execution or semantic acceptance.
- Exact desired pins in manifest.json, observed payload hashes and source identity in framework.lock.json. Legacy state format 0.1.0 for Core/Domain only; format 0.2.0 with Publishing. No change to state formats in 0.5.1. Old Manager 0.1.0 cannot read 0.2.0. Managed roots: .framework/core/, modules/<id>/, infrastructure/document-publishing/. Project data and config preserved except explicitly approved migration file changes. No implicit publication, pip/npm installation, executable hooks or remote actions.
- Verified plan/apply/status and explicit recovery plan/apply; installation and update share a persistent transaction engine. No arbitrary script, uninstall, automatic repair, shared-schema installation, unknown transition or later downgrade.

## Project Agent entry point (UP-06.4 / DEC-062)

On a fresh Core install, 0.6.0 includes root AGENTS.md creation in the approved plan if neither agent.md nor agents.md (case-insensitive) exists. The trusted template is embedded in pilot.py (project-agent-v1), byte-matches the authoring example, and adds no payload files or Core version change. The plan agentEntryPoint binds expected absence and exact SHA-256; transaction journals and restore rehearsal include the affected root file. Exclusive creation never replaces an existing file. On failure/recovery, restore absence only for the matching candidate; conflicting bytes or aliases block and preserve evidence. Use Manager 0.6.0 for its own pending Agent transaction; older Manager cannot interpret the expanded recovery file scope. No new lock/state format. Retain the exact Manager used for recovery.

Existing regular Agent instruction files are preserved and their paths/hashes appear in the fresh Core plan; directories, symlinks/reparse points at a conflicting path block installation. No automatic merge, duplicate entry point, or mutation during optional install, update or no-op. Status reports entry-point presence/review/absence separately from managed integrity; does not validate Project-owned content. The created file is Project-owned and editable. It uses actual installed Core/Module rules and trusted external Manager/registry commands; no hardcoded machine path or automatic latest resolution. For existing installations or existing Agent files, follow a separately approved manual adoption/merge procedure in the [Agent design and adoption guide](../docs/planning/PROJECT_AGENT_ENTRY_POINT_PROPOSAL.md); no automated adoption CLI. Auto-discovery by arbitrary AI hosts is not verified.

## Conditional release gates (DEC-057)

UPG-T06 (configuration), T07 (artifact/schema) and T08 (directory/layout) remain unverified. The supported operator CLI (plan/apply) rejects any selected declared migration with its gate ID; there is no CLI override. Imported engine functions and synthetic transitions below are internal disposable test machinery, not a supported operator API. Never bypass the gate on real Projects. UP-08 reviews actual source/target releases and exact transition evidence before enabling affected migration paths; the trusted evidence admission mechanism is not yet implemented. The Manager does not infer every undeclared contract change; mandatory release classification/review must prevent mislabeling migration as direct update. Fresh installs, compatible declared direct updates and recovery remain available with explicit approval. See ARC-008 §11 and roadmap UP-07–10.

## Declarative migration pilot (MC-010 / DEC-054)

The target declares exactly one applicable update.migrations entry with id, exact fromVersion, mode instructions, declared JSON payload path, dataImpact and recovery backup-only. Manager executes only recognized built-in operations. The migration descriptor and exact before/after hashes are bound to the approved plan. No executable code supplied by a component is invoked.

| Operation | Supported scope |
|---|---|
| rename-style-keys | Publishing-owned transition, configuration impact; exact .framework/templates/style-override.json; branding.company -> branding.organization or colors.primary -> colors.heading. Validate merged profile and preserve values; block conflicts/invalid settings. |
| rename-artifact-field | PM/RE-owned transition, artifacts impact; records under documents/markdown/<owner>/records; task estimatedHours -> estimateHours or requirement needIDs -> needIds. Only unapproved todo/draft records, valid target required metadata, preserve IDs, createdAt, references, narrative, all other values, increment revision. Explicit UTC migration-at timestamp required; same value in plan/apply, later than prior updatedAt and not future. Preserve explicit null/gap reasons, rename only exact gap locators corresponding to the alias; ambiguous gaps, invalid evidence, selected numeric/criterion semantics, conflicts or unknown transforms block. |
| move-record-root | PM/RE-owned transition, artifacts impact; exact docs/markdown/<owner>/records to documents/markdown/<owner>/records. Enumerate and validate owned envelopes, preserve exact bytes/IDs/revisions, stage copies then remove only matching old files, retain backups. Destination root must be absent. Old generated trees, historical manifests and portals stay at original paths so old links are not rewritten. Empty old source directories may remain. New catalogue does not merge old nested archive automatically. |

Examples of recipe shapes (illustrative, not actual release transitions):

```json
{"operation":"rename-artifact-field","type":"project-management.task","from":"estimatedHours","to":"estimateHours"}
```

```json
{"operation":"move-record-root","from":"docs/markdown/project-management/records","to":"documents/markdown/project-management/records"}
```

Existing PM/RE 0.1.1 and Publishing 0.11.0 do not declare data migrations. PM/RE 0.1.1 updates recovery-safe AI instructions without schema changes; directFrom 0.1.0. These built-in transforms were exercised with synthetic transition fixtures; a real future release must declare a reviewed transition. Additional schema/layout changes require new trusted transforms and validation. No arbitrary path rewriting, baseline modification, cross-domain migration or full domain semantic validation.

## Transaction and recovery

Plan includes scope, before-state digest, target hashes, migration changes, created directories and applicable preflight. After approval, create private transaction under .framework/transactions/<operation-id>/ with durable initial journal and lock before publishing complete exclusive marker via hard link. Requires same-filesystem hard-link support. No live writes before prepared checkpoint. Stage and hash-check payload/backup and before/after files. Before prepared, copy the affected before-state into an isolated temporary tree; verify old payload identity/hash, exact metadata/config/record hashes and expected absences; record restoreRehearsal evidence in journal. Failed rehearsal blocks before live mutation. This rehearses affected bytes and metadata, not restored code execution or whole-project backup. Recheck approved plan after rehearsal. Use file fsync and atomic replacement, POSIX directory fsync where available. Record phase/time/digest before live mutation, validate observed state, commit then remove marker. Retain backups and journal; no automatic pruning. Single writer; never edit affected records or run publishing concurrently with Manager. Journal hashes are not authentication.

- Before marker/journal publication: no live mutation; incomplete private staging evidence retained, safe status/retry when recognized.
- After marker, before prepared: approved recovery verifies old state and aborts staging.
- Prepared through verified: verify backup and affected hashes, restore original payload/config/records/manifest/lock or prior absence, remove only transaction-created empty directories.
- Committed: verify new state and finalize marker removal, not rollback.
- Missing marker with a unique intact nonterminal prepared journal: block ordinary operations and recover after explicit approval; corrupt/ambiguous journal, manual edits, incompatible state or bad backup fail closed. Replan after interrupted recovery. Legacy markers from older implementations are not automatically recovered.

Power loss: process termination and missing-marker/corrupt-journal simulations passed; hardware power-cut durability is not proven. Windows has no portable directory fsync in Python; device/filesystem write ordering, lost journal/backup and unsupported hard links can still require manual recovery. Never delete markers or backups to force progress. No recovery guarantee on corrupted storage. Keep independent backups.

## Operator workflow

```text
python -B manager/pilot.py plan --project <existing-directory> --package <trusted-local-package>
python -B manager/pilot.py apply --project <existing-directory> --package <same-package> --approve <planDigest>
python -B manager/pilot.py status --project <existing-directory>
python -B manager/pilot.py recover-plan --project <existing-directory>
python -B manager/pilot.py recover --project <existing-directory> --approve <recoveryDigest>
```

For artifact revision migration include --migration-at <UTC-RFC3339-timestamp> on both plan and apply. Review precise scope, source trust, compatibility, backup and expected data effects before approving. Digest is not a signature or independent proof of authorization. Runtime provision and publication are separate approved tasks. Verify actual installed Publisher runtime and affected outputs with its installed guide. Do not use design examples as install packages.

UP-06.1 evidence: DEC-056, see docs/planning/UPGRADE_REMEDIATION_REVIEW.md. All 17 scenarios re-evaluated, 14 pass / 3 unverified / 0 fail; 43 checks passed. Real Core, Publishing and PM/RE direct update paths tested. Actual migration release transitions T06/T07/T08, full domain semantics, physical power-cut testing, trust/release and retention policy remain open. No real Project adoption implied.
