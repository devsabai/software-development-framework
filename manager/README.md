# Framework Manager — 0.11.0 cross-platform Git-native development candidate

**Current released Manager:** Controlled Windows (NTFS)/Linux 0.16.0 V8; see [V8 exact release/setup/upgrade guide](../releases/cpa-v8/README.md) and [CPA review](../project-context/planning/CPA_CONTROLLED_RELEASE_0160_REVIEW.md). This source guide retains historical 0.11.0 contracts; never execute historical mutating CLI as installed V8.

PC-05/0.8.0 and Project-local 0.9.0 are historical releases. Clinic One 0.9 staging failed on denied hard-link creation. 0.10.0 is the retained Windows controlled pre-release. The 0.11.0 source candidate adds native Linux no-replace publication (libc renameat2 with RENAME_NOREPLACE) and exact historical registry lookup in Git distribution V2. Windows keeps native no-replace rename; no hard links, symbolic links, junctions or unsafe fallback. Source only until separately approved, frozen and verified; never substitute working-source Manager in a real pilot. See [Project-local architecture](../project-context/architecture/PROJECT_LOCAL_MANAGEMENT.md) in the source repository.

Use a verified exact Project-local Manager package, including its declared helper inventory; place it at .framework-manager/bin/<exact-version>/. The new Context-required profile uses the byte-identical bundled validator and independent registry anchors. Human selects exact component/version, reviews plan and approves digest; AI operates within authorized scope. Python standard library only. Not a production CLI, remote trust verifier or arbitrary migration runner.

## Context-first candidate operator (DEC-066)

Exactly two setup modes: Project Context Only and Framework with mandatory Project Context. Use independently approved registry stores and SHA-256 anchors; the first pair selects the target release and additional pairs resolve existing origin/component pins. Never fetch latest or treat self-reported hashes as trust. For the Git-native operator, prepare all resources inside the exact target: `.framework-manager/bin/<version>/`, `releases/`, `packages/`, `staging/` and fixed `recovery/`. These resource roots must be mutually disjoint; no hard links, symbolic links or reparse points. Use the verified Git-native distribution tool to fetch an exact approved commit into a fresh bare store at releases/<snapshot>/repository and materialize regular files. Plans bind the Git commit and registry anchor; status compares managed bytes to Git release blobs. No new ZIP transport. Legacy archive identity metadata and explicit historical verification remain compatible. Retain recovery and exact operator; ignore `/.framework-manager/` in Git before preparation. All plan/apply and recovery operations require --recovery-store. Historical examples below are not a bypass. Existing 0.8.0 transactions must use their original operator and evidence; never transplant pending journals.

For a V2 snapshot, supply the primary registry anchor first and repeat the same verified store with the independently accepted historical anchors required by the installed lock or Context origin. The resolver reads exact historical registry blobs under registries/<sha256>/registry.json, verifies their SHA-256 and matching primary rows, and uses the same exact component manifests and payload blobs. It does not automatically trust a catalogue-discovered anchor or rebind existing pins. External verification of the complete pinned catalogue and operator remains mandatory. V1 verification and original historical stores remain supported; no ZIP needed for V2.

Example command shapes (replace placeholders with actual verified inputs; no approval implied):

```text
python -B pilot.py context-validate --project ROOT --core-version 0.3.0 --registry-store REGISTRY --registry-sha256 ANCHOR
python -B pilot.py context-plan --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR
python -B pilot.py context-apply --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B pilot.py plan --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR
python -B pilot.py apply --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B pilot.py status --project ROOT --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR
python -B pilot.py context-recover-plan --project ROOT --recovery-store RECOVERY
python -B pilot.py context-recover --project ROOT --recovery-store RECOVERY --approve RECOVERY_DIGEST
python -B pilot.py recover-plan --project ROOT --recovery-store RECOVERY
python -B pilot.py recover --project ROOT --recovery-store RECOVERY --approve RECOVERY_DIGEST
```

The candidate contains exactly proposed project-context/ files; no automatic discovery or deletion. Invalid/incomplete existing minimum requires explicit --repair on context-plan and context-apply with the complete proposed minimum, exact old-byte/absence hashes and separate approved digest. Independently valid existing identity and contract pin cannot be replaced by repair. Context-only creates no .framework or AGENTS. Existing valid identical bytes are a no-op. Integrated setup validates the separately prepared Context before a distinct managed package approval. Core 0.3.0 requires portable trusted state and compatible selected consumers. Context-required fresh AGENTS uses project-agent-context-v2; legacy fresh installations retain v1 and existing instructions are never replaced.

The only runtime dependency byte transition exception is trusted, coordinated document-publishing 0.11.0 to 0.11.1. The three declared dependency files must match their original release raw SHA-256 values and the target trusted bytes must equal their exact CRLF-to-LF transformation (or unchanged LF). The plan binds both release identities, raw and normalized file hashes; no other versions or content changes qualify. Runtime Python preflight and external diagram runtime exact-byte checks remain unchanged. Revalidate any previously prepared external diagram runtime separately; no implicit runtime replacement or provisioning.

Status separates managedIntegrity, gitReleaseIntegrity, provenance, context, recovery and readiness. Context-required public setup and mutation require a Git-native primary registry; historical archive-only status cannot claim ready. Exit 0 verified operation/ready status (legacy inspection not new readiness), 1 blocked, 2 unverified, 3 recovery required. A durable managed commit can remain verified while Context readiness is blocked. Recover managed bytes without needing valid Context; do not revert unrelated Context data. Common marker and Project-local recovery journal bind the inner managed transaction; retain recovery evidence, never clear markers manually. No claim of hostile-host sandbox, cross-store marker-loss discovery, physical power-loss guarantee or actual release/adoption acceptance. Manager 0.11.0 requires separate source review, Git distribution acceptance and target approval. Capability preflight precedes transaction journaling; exclusive regular-file publication uses the native no-replace primitive for Windows or Linux. The read-only status result reports transactionCapability=not-assessed; managed readiness is not a write-capability probe. The actual apply path must pass capability preflight. Unsupported kernels, libc, filesystems or permissions fail closed. A staging-only Context recovery plan reports abort-staging and can close a marker-publication failure without creating the marker again. Actual historical linked markers require separately reviewed recovery. Diagnostics report operation, stage, error type and available OS error code.

## Supported operations (legacy behavior and retained contracts)

- Explicit Core install, independent Domain Module or optional Publishing shared infrastructure install. Core mandatory for consumers. One component per operation. Stable exact SemVer and bounded ranges only; exactly one declared direct or migration transition. Same-version changed payload, downgrade, implicit multi-hop, unrecognized descriptor/schema and unsafe paths fail closed.
- Core 0.2.1 declares directFrom 0.2.0; Core update checks every installed consumer's declared compatibility without updating those consumers. Core migration is not implemented. Older Core releases without a declared transition cannot be upgraded by guessing.
- Publishing 0.11.0 declares directFrom 0.9.0 and 0.10.0. Manager checks recognized input/runtime contract, dependency descriptor equality and effective default/Project style on Publishing updates. Bind the observed override hash, selected Manager Python executable hash, version and exact installed dependency version metadata to plan. Use the isolated Publishing interpreter for plan/apply; actual dependency incompatibility blocks before writes. Fresh payload-only install remains runtime not-run. Actual publication checks its own interpreter/dependencies and required Mermaid rendering; Node 24 required when rendering a diagram. No runtime installation or candidate code execution by Manager. When updating PM/RE with Publishing installed, require the recognized artifact specification version; incompatible artifact-field migration blocks pending reviewed consumer compatibility. These are declared-contract, selected runtime metadata and structural checks, not full dependency integrity, execution or semantic acceptance.
- Exact desired pins in manifest.json, observed payload hashes and source identity in framework.lock.json. Legacy state format 0.1.0 for Core/Domain only; format 0.2.0 with Publishing. Legacy operations remain supported without registry options; new portable state 0.3.0 is opt-in with independently trusted registry options and is not understood by Manager 0.6.0 or older. Managed roots: .framework/core/, modules/<id>/, infrastructure/document-publishing/. Project data and config preserved except explicitly approved migration file changes. No implicit publication, pip/npm installation, executable hooks or remote actions.
- Verified plan/apply/status and explicit recovery plan/apply; installation and update share a persistent transaction engine. No arbitrary script, uninstall, automatic repair, shared-schema installation, unknown transition or later downgrade.

## Project Agent entry point (UP-06.4 / DEC-062)

On a fresh Core install, 0.6.0 includes root AGENTS.md creation in the approved plan if neither agent.md nor agents.md (case-insensitive) exists. The trusted template is embedded in pilot.py (project-agent-v1), byte-matches the authoring example, and adds no payload files or Core version change. The plan agentEntryPoint binds expected absence and exact SHA-256; transaction journals and restore rehearsal include the affected root file. Exclusive creation never replaces an existing file. On failure/recovery, restore absence only for the matching candidate; conflicting bytes or aliases block and preserve evidence. Use Manager 0.6.0 for its own pending Agent transaction; older Manager cannot interpret the expanded recovery file scope. No new lock/state format. Retain the exact Manager used for recovery.

Existing regular Agent instruction files are preserved and their paths/hashes appear in the fresh Core plan; directories, symlinks/reparse points at a conflicting path block installation. No automatic merge, duplicate entry point, or mutation during optional install, update or no-op. Status reports entry-point presence/review/absence separately from managed integrity; does not validate Project-owned content. The created file is Project-owned and editable. It uses actual installed Core/Module rules and trusted external Manager/registry commands; no hardcoded machine path or automatic latest resolution. For existing installations or existing Agent files, follow a separately approved manual adoption/merge procedure in the [Agent design and adoption guide](../project-context/planning/PROJECT_AGENT_ENTRY_POINT_PROPOSAL.md); no automated adoption CLI. Auto-discovery by arbitrary AI hosts is not verified.

## Tracked installation and portable state (UP-07.4 / DEC-065)

Development candidate only; no approved real transition or release yet. With explicit --registry-store and --registry-sha256, fresh installs use format 0.3.0 and supported direct updates preserve it. Without registry options, legacy install/update behavior and legacy status/recovery are retained for existing approved legacy local workflows; portable writes without trust are blocked. Portable install/update on legacy state is blocked until a separate metadata transition. Manager 0.6.0 rejects 0.3.0. Retain exact prior Manager for its historical recovery operations.

The manifest contains exact desired pins; each portable lock entry contains kind, version, digest, files and release {sourceCommit, componentTag, packageSha256, releaseManifestSha256, registrySha256}. Canonical ASCII-escaped UTF-8 JSON, sorted keys, compact separators, LF. The current registry schema supports full SHA-1 Git commit IDs and known local candidate components. Same selected releases/anchors yield identical shared bytes independently of install order and local path. Registry anchors must come from independent reviewed release evidence, not from the lock or an automatically discovered file. Verify selected registry, manifest, ZIP, file maps, descriptor/byte profile and actual installed payload. This proves local release identity, not signatures or full supply-chain trust. Multiple paired stores/anchors allowed; first selects newly admitted package; existing portable entries bind their own anchor. Legacy conversion prefers first equivalent identity, rejects conflicting identities or missing evidence. Status without registry verifies integrity only and labels provenance unverified. Local plan binds Manager bytes, exact local paths, state/metadata hashes, trust and Git inspection. Never reuse an approval on another target.

Example operator commands (replace all placeholders and approve exact digest separately):

```text
python -B pilot.py plan --project <existing-project> --package <verified-extracted-package> --registry-store <trusted-local-store> --registry-sha256 <approved-anchor>
python -B pilot.py apply --project <existing-project> --package <same-package> --registry-store <same-store> --registry-sha256 <same-anchor> --approve <planDigest>
python -B pilot.py status --project <existing-project> --registry-store <trusted-local-store> --registry-sha256 <approved-anchor>
python -B pilot.py portable-plan --project <legacy-project> --registry-store <trusted-local-store> --registry-sha256 <approved-anchor>
python -B pilot.py portable-apply --project <legacy-project> --registry-store <same-store> --registry-sha256 <same-anchor> --approve <planDigest>
python -B pilot.py git-check --project <existing-project> --registry-store <trusted-local-store> --registry-sha256 <approved-anchor>
python -B pilot.py git-check --project <existing-project> --registry-store <trusted-local-store> --registry-sha256 <approved-anchor> --history-base <full-base-commit> --history-tip <full-tip-commit>
```

Portable-plan/apply is an explicit incompatible Manager-metadata-only transition for 0.1.0/0.2.0 to 0.3.0. It verifies all release identities, binds exact before/after metadata hashes, preserves all component payloads, local settings, records, Agent entry and old journals; stages only manifest/lock, rehearses affected metadata restoration and uses the same exclusive marker and journal/approval/recovery discipline. Recovery does not require source staging/registry and does not roll back a committed transaction. No directory move, style/schema/record migration, automatic conversion, downgrade or changed Component identity. Independent complete pre-transition backup/restore, release/transition evidence review and explicit real-target approval are mandatory operator gates; candidate CLI does not authenticate those human decisions or implement a general migration admission mechanism. T06–08 remain blocked.

Proposed root Git policy (review/apply separately, not automatically installed):

```gitignore
/.framework/transactions/
/.framework/.operation-in-progress
/.workspace/
```

```gitattributes
.framework/** -text !eol
```

Track all declared managed payloads plus manifest and portable lock together; never track local journals, marker, workspace, runtime or generated outputs under the selected local-output policy. Git-check is read-only and requires a complete staged/tracked shared set matching verified working bytes and trusted releases, explicit ignore rules and byte-preserving attributes in working tree/index. It checks exact blobs and optional explicit base..tip history including intermediate commits; provide the newly reachable range before any shared integration. Local mutation preflight blocks staged changes, unmerged or active Git operations, detached HEAD, tracked managed drift, unsafe attributes and cached upstream behind/divergence; bind branch/HEAD/upstream and policy hashes. Operator must actually fetch with permission and reconcile remote freshness; the CLI never contacts Git remote or stages, commits, pulls or pushes. No Git hooks or distributed lock; arbitrary Git commands are not intercepted. Resolve conflicts through reviewed coherent Manager state, not manual lock/payload merge. Shared settings/overrides are not yet admitted to the Git allowlist; keep reviewed local overrides outside shared state until separately designed. Moving/copying local journals to another absolute path is blocked. Clone omits local journals, and a new approved operation creates them lazily. No automatic installation on clone. No secret scanner, multi-host acceptance or hardware durability guarantee.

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

Plan includes scope, before-state digest, target hashes, migration changes, created directories and applicable preflight. In 0.9.0 after approval, create private transaction under .framework-manager/transactions/<operation-id>/ (historical journals under .framework/transactions/ are preserved) with durable initial journal and lock before publishing complete exclusive marker via hard link. Requires same-filesystem hard-link support. No live writes before prepared checkpoint. Stage and hash-check payload/backup and before/after files. Before prepared, copy the affected before-state into an isolated temporary tree; verify old payload identity/hash, exact metadata/config/record hashes and expected absences; record restoreRehearsal evidence in journal. Failed rehearsal blocks before live mutation. This rehearses affected bytes and metadata, not restored code execution or whole-project backup. Recheck approved plan after rehearsal. Use file fsync and atomic replacement, POSIX directory fsync where available. Record phase/time/digest before live mutation, validate observed state, commit then remove marker. Retain backups and journal; no automatic pruning. Single writer; never edit affected records or run publishing concurrently with Manager. Journal hashes are not authentication.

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

UP-06.1 evidence: DEC-056, see project-context/planning/UPGRADE_REMEDIATION_REVIEW.md. All 17 scenarios re-evaluated, 14 pass / 3 unverified / 0 fail; 43 checks passed. Real Core, Publishing and PM/RE direct update paths tested. Actual migration release transitions T06/T07/T08, full domain semantics, physical power-cut testing, trust/release and retention policy remain open. No real Project adoption implied.
