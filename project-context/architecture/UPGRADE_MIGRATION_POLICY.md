# Framework Upgrade & Migration Policy

ARC-008 | v0.1.0 | Working design baseline — Owner authorized direction (DEC-050); detailed implementation and acceptance pending

Related: [ARC-001](ARCHITECTURE.md), [ARC-002](MODULE_ARCHITECTURE.md), [ARC-003](MODULE_CONTRACT.md) MC-001–012 (especially MC-005/006/008/010/011), [ARC-004](INFORMATION_MODEL.md), [ARC-005](MODULE_REFERENCES.md), [ARC-006](DOCUMENT_PUBLISHING.md), [ARC-007](TEMPLATE_CONTRACT.md), DEC-017–023, DEC-034, DEC-044, DEC-047–050.

## 1. Purpose and scope

Define one non-destructive upgrade policy for independently versioned Core, Domain Modules, shared infrastructure (including document-publishing), independently released contracts/schemas, and applicable adapters/Manager tooling. Project selection and Human approval remain authoritative. This policy refines existing design contracts, not a new Module or a claim of production implementation. Manager itself may run from a trusted pinned checkout rather than installed payload; its update is a separate operator-controlled tool selection. No automatic latest, fleet update, Domain-to-Domain dependency, hidden cross-domain execution or rewrite of unrelated application files.

MUST denotes intended implementation/acceptance requirements. At initial design, Manager 0.1.0 supported local Core install and direct Domain Module update; Publishing 0.8.0 was a standalone local helper. UP-03 adds Manager 0.2.0 payload-only install of Publishing 0.9.0; no Project-data migration or shared update. All new upgrade mechanisms below remain unimplemented unless separately evidenced.

## 2. UPG-001 — Identity, compatibility and ownership

Each component has stable kind/ID, independent exact SemVer and immutable trusted release identity (source + digest). Same ID/version with different payload bytes is conflict. Version numbers alone do not prove compatibility, especially 0.x. Project desired manifest and resolved lock retain exact selected versions and verified identities; no new lock schema is adopted by this document. A supported prior version may remain pinned; revoked/untrusted release requires explicit diagnostic and approved safe resolution, never automatic substitution.

Compatibility must evaluate recognized component contract, Core/shared schema constraints where applicable, actual installed state, data/config/layout versions, supported recipe mappings, runtime capabilities and required checks. For Publishing, format/record contracts are capabilities of accepted input, not requirements to install PM or RE. Evaluate only authorized installed/selected domains and data. Shared infrastructure change evaluates impacted consumers; incompatible consumers block that operation, not ordinary work in unrelated domains. Changes to another component require separate explicit selection and approval. Artifact references never participate in dependency resolution.

| Owned class | Policy |
|---|---|
| Framework-managed payload (rules, defaults, recipe definitions, validator, renderer) | Replace only exact declared paths on approved transition; verify old and new digests. |
| Project config, custom templates, .framework/templates/style-override.json | Preserve bytes on direct update; migrate only explicitly listed keys/paths with Human approval. |
| Canonical documents/markdown and adopted record roots | Preserve data, identity, narrative, evidence and references; no implicit conversion. |
| documents/generated and issued/baseline snapshots | Preserve previous generations and issued bytes; add new generation, never rewrite historical output. |
| documents/index.html, version.html, versions/ and current.json | Managed derived navigation/state, Project-owned; update only recognized unmodified paths in approved scope. |
| Desired manifest, lock and journal | Manager-controlled approved transaction state; reconcile actual disk before claiming success. |
| Application files, other Domain-owned records, unrelated files | Out of scope. No cascade changes, blanket git reset or directory cleanup. |

## 3. UPG-002 — Classify change before release

| Change class | Typical examples | Required action |
|---|---|---|
| Compatible payload | bug fix, additive rules, supported style tokens | Declared directFrom, no Project-owned writes during component update; validate affected configurations. |
| Derived regeneration | visual style, output formatting, new supported composition | Separate approved publication plan; mark previous outputs stale when input stamp changes; preserve old generations. |
| Configuration migration | rename/remove override keys, changed semantics | Explicit transform and value mapping, validate effective old/new profile, report unresolved keys. No silent reset or removal. |
| Artifact migration | incompatible envelope/metadata schema | Explicit owner-scoped transform, validate field preservation/semantics, revisions and evidence; no fabricated facts. |
| Layout/manifest migration | docs to documents, incompatible generation metadata | Approved path mapping and collision/relative-link checks; retain historical bytes and readable navigation. |
| Runtime/infrastructure change | new renderer dependency, Core/contract compatibility | Verify trusted runtime/install scope, all affected consumers and isolated environment; no global install or silent fallback. |

One release can include multiple classes. Highest-risk required action controls plan; classify by actual contract impact, not patch/minor/major number. Changelog must state affected contracts, supported source releases, required tools, data impacts and known limitations. Existing MC-005 directFrom means no Project-owned migration; regeneration is a separate operation, not hidden in direct update.

## 4. UPG-003 — Transition declaration and resolution

Reuse MC-005 and MC-010 logical semantics: update.directFrom (supported source constraints) and update.migrations (exact fromVersion, id, mode, path, dataImpact, recovery). Retain recognized stable exact/bounded range grammar; no guessed missing path, overlap, implicit multi-hop or downgrade. Fresh install differs from update. Same verified version is no-op. No transition declared means unsupported, not universal compatibility.

Each migration descriptor/companion instructions must identify source/target contract versions, affected owned paths and transformations, prerequisites, required tools, validation, recovery mode and evidence. Exact paths resolved in plan. Instructions are declarative guidance reviewed by AI/Human; no arbitrary scripts or hooks executed from manifest. Script mode requires separately approved reviewed code and capability. Irreversible changes blocked for pilot; backup-only requires verified restoration feasibility. Data-dependent decisions unresolved at plan time block apply, not guessed by AI.

Publishing is shared infrastructure, not a Domain Module: future descriptor must express equivalent identity, payload, accepted input/recipe/profile/layout/manifest contracts, update transitions and required runtime. No fake module.json, no Domain dependency. Exact shared infrastructure descriptor/lock schema and runtime packaging remain design tasks (DEC-028/032); Manager must reject unsupported kinds until implemented. UP-03 follow-up (DEC-052): Publishing 0.9.0 supplies a narrow publishing.json install descriptor; Manager 0.2.0 accepts only this recognized shared kind, exact input/runtime contract and empty transitions. See publishing/INSTALLED.md and manager/README.md. Shared update and full recovery remain unsupported.

## 5. UPG-004 — Plan, approval and preflight

Read-only inspect must capture exact project root, desired/installed identities and actual payload hashes, recognized layout/config/contracts, selected domain roots, current pointers, affected paths and hashes, relevant disk permissions/capacity and existing operation markers. Resolve selected target from trusted source; enumerate changes (create/replace/move/remove), scope owner, impact class, before/after versions, migration ID, preservation checks, expected validation and recovery requirements. Inventory untracked/user-modified files too; block drift/collision/unknown paths unless separately approved resolution. No source secrets in logs.

Plan digest binds source/target release identities, exact path set, precondition snapshots, chosen profile/override, actions, checks and backup/rollback scope. Human approval normally binds exact digest and write scope. For an explicitly Owner-approved bounded Manager-only transition (MUP), the grant may instead bind the exact target Project, admitted release/transition family, component scope, preservation/backup/recovery rules, acceptance gates and permitted Git/release effects. The AI must verify and record the actual independently authenticated release and exact plan digest against that grant before apply; the CLI still requires the exact digest. The grant is not a waiver of validation or a claim that the Owner reviewed a future digest. A material change outside the grant requires replan/reapproval; changed exact plan inputs require replan and verified scope/digest reconciliation even within the grant. Installation approval is not approval for unrestricted Project migration, publication, script execution or other projects. Shared infrastructure impact does not authorize Domain-owned data edits. Use single-writer lock; reject overlapping active operation and unsafe paths including symlink/reparse, traversal and case collisions.

## 6. UPG-005 — Backup, stage and commit protocol

Logical phases (future Manager implementation, not an API):
1. inspected -> planned -> approved; no active changes yet.
2. backup-verified: store affected existing files, expected absences, exact prior payload/runtime selection, desired manifest/lock, source/config/migration inputs as needed, current pointers/portal and path inventory. Verify hashes and restore rehearsal in isolated area. Backup is not only Git: ignored/untracked data must be covered. Store outside paths to be replaced, in protected Project-authorized location; retention/access policy explicit.
3. staged: stage trusted target and candidate migrated data/settings, validate staged source/target compatibility and planned changes. Use a frozen source snapshot or recheck actual hashes before promotion. For Publishing, stage representative/required affected recipe outputs and verify data, style, diagrams, links and history against same inputs; no live current pointer changes during trial.
4. applying: recheck approval, input/target state, lock and scope. Record durable journal before each mutation and after verification; preserve before-state evidence. Each write atomic where supported. No false claim of atomicity over multiple directories/files; crash windows require journal reconciliation. Readers must be told recovery/activation in progress; single writer.
5. verified -> committed: required checks and actual final state pass; activate exact new selection and agreed current pointers/portal, reconcile desired manifest/lock, verify after-state and persist outcome. Commit boundary requires all affected required outputs if generation included in plan. If publication is deliberately separate, retain old intact outputs explicitly stale and do not claim regeneration done. Existing per-recipe publishing is not global transaction.
6. failure -> rolling-back -> rolled-back (verified) or recovery-required: block further mutation until resolved. Never declare success or restore verification from intent alone.

Journal requirements: operation ID, plan digest/approval evidence, before/after identities, affected path inventory and original/expected hashes, backup locator/hash, phase and step checkpoints, check outcomes, actual changes, recovery status. No credentials. Record observed UTC timestamps. Concrete on-disk journal and atomic activation protocol must be designed/tested before supported upgrade; do not rely on deleting marker files.

## 7. UPG-006 — Rollback and recovery

Distinguish failed transaction rollback (restore pre-operation state within approved scope) from later user-requested downgrade (new approved transition; not generally supported). Restore previous payload/runtime and manifest/lock, changed config/canonical files and pointers/portal when part of the transaction, including expected absent paths. Preserve unrelated changes and evidence. Do not overwrite concurrent human edits; compare actual hashes, block and report conflict. Preserve newly generated failed candidate as quarantined evidence when appropriate, not active output. Verify old version actually loads, source/config hashes match backup and pointers resolve to valid outputs. After crash, inspect durable journal/backup and observed state; resume or restore only when supported and explicitly authorized. Unknown state -> recovery-required, not automatic reset. Retry must be bounded, idempotent where safe and must not mask data loss. Version History is not backup and cannot reproduce old source/runtime; retain exact source snapshots/release artifacts if reproducibility is required.

## 8. UPG-007 — Publishing-specific preservation

- Default and Project override remain separate (DEC-047). On compatible update recompute effective profile, retain override bytes and record layer IDs/versions/hashes. If override no longer validates, block affected publication and show field/impact; migrate with explicit mapping/approval, never silently drop values.
- Keep canonical artifacts unchanged for presentation changes. Semantic migrations must preserve stable IDs, optional foreign reference values and evidence. If canonical bytes change, follow Core revision/timestamp rules; no revision regression or fictitious approval. ID change is exceptional and not a silent rewrite of foreign artifacts; separate owner-authorized reference repair or keep explicit unresolved reference.
- Record publisher, mapping, profile, source revisions/hashes, required outputs and verification in manifests. Current input stamp change -> stale, not corrupt. Maintain compatibility readers for supported old manifests or provide approved archive adapter; never alter old manifest/outputs just to fit new reader. Historical output hash check does not establish historical promotion, source freshness or release trust.
- Preserve current successful generation until new required formats validate. New generations separate; do not mix old/new format files within one current generation. Index/history uses relative paths; verify forward/back links and no out-of-scope targets. Archived files with old relative link depths may need preserved original directory context or read-only archive entry/redirect; do not change bytes of historical files or assume moving them keeps links valid.
- DEC-049 documents root is current default for new adoption, not a mandatory move of existing projects. Existing approved paths remain valid only under compatible reader/renderer or declared migration. Publisher 0.8.0 blocks old flat/nested layouts; optional legacy flat history reader is not a migration. Never delete real project data to emulate clean demo. For directory migration, stage copies and verify source identity, all files, manifest/pointer and links; retain old tree as read-only archive or explicitly approved backup, no destructive move by default.
- Draft verification remains distinct from approved/issued snapshots. Issued bytes, approval evidence and exact baseline references are immutable; issued publication/retention implementation still pending. Upgrade cannot manufacture approvals.

## 9. UPG-008 — Acceptance scenarios

Execution evidence: [UP-06 review](../planning/UPGRADE_ACCEPTANCE_REVIEW.md) (DEC-055), 10 pass / 6 unverified / 1 fail against e7015eb. UP-06.1 [remediation](../planning/UPGRADE_REMEDIATION_REVIEW.md) (DEC-056): 14 pass / 3 unverified / 0 fail, 43 checks passed. Last known good publication, runtime preflight and affected-state restore rehearsal implemented and tested; actual reviewed migration transitions T06–08 remain unverified. Original criteria below remain unchanged; UP-07 is gated.

| ID | Scenario | Required outcome |
|---|---|---|
| UPG-T01 | Two Projects pinned to different versions | No implicit upgrade or cross-project writes; both exact selections resolve. |
| UPG-T02 | Compatible Publishing update with override | Override/source bytes unchanged; new generated files verify; previous generation still readable. |
| UPG-T03 | PM-only, RE-only, both | Independent update; missing other Domain irrelevant; unrelated Domain byte hashes unchanged. |
| UPG-T04 | Incompatible Core/schema/runtime or unknown contract | Block before writes with diagnostic; no silent dependency install. |
| UPG-T05 | Missing, ambiguous transition or same version/different digest | Block; no guessed path; identical verified install no-op. |
| UPG-T06 | Renamed style key and unsupported override | Explicit migration preserves semantics or blocks with unresolved field; no reset. |
| UPG-T07 | Artifact schema upgrade with unknowns and evidence | Preserve IDs/references/evidence, correct revision, no invented facts; reject lossy transform. |
| UPG-T08 | Old docs/flat layout to documents | Preserve original tree/manifest/outputs; validate mapped paths, history and links; collision blocks. |
| UPG-T09 | Prior manifest format / invalid output hash | Supported reader/archive works; tampered artifact excluded/blocked; no fabricated history. |
| UPG-T10 | Source drift after approval or during staging | Block/replan; previous active state unchanged. |
| UPG-T11 | Missing/unrestorable backup or insufficient disk | Block before apply. |
| UPG-T12 | Failure during payload/config/pointer/lock commit | Restore exact prior transaction state or recovery-required with evidence; no partial success claim. |
| UPG-T13 | Kill/restart at each durable checkpoint | Detect incomplete operation, verify resume/restore; no auto-delete marker. |
| UPG-T14 | Human edit after failure, path traversal/symlink/collision | Preserve edits; block unsafe recovery; no unrelated file modification. |
| UPG-T15 | Target validation or Office/diagram required check fails | No activation of affected generation; prior intact state accessible, accurate pending status. |
| UPG-T16 | Later downgrade or irreversible migration request | Unsupported unless reviewed transition and recovery plan explicitly approved. |
| UPG-T17 | Missing issued/baseline support | No claim of approved/issued migration; block that scope. |

Use disposable fixture Projects with real previous and target package snapshots, not just modified version strings. Include ordinary failure injection and process termination, file hash comparisons, restored tool invocation, multi-root publication with approved staging and actual browser/Office checks as required. Record per-scenario pass/fail/not-run/unverified with evidence. Existing 35 local helper/publishing tests are regression evidence only, not these acceptance results.

## Implementation follow-up (DEC-054)

Manager 0.4.0 extends DEC-053 with Core 0.2.1 direct update checking every installed consumer, effective Publishing style validation and recognized artifact contract checks, a unified install/update transaction, pre-marker staging journal, explicit abort/rollback/finalize and missing-marker reconciliation. Built-in migration operations are limited to two style-key aliases, two PM/RE draft artifact-field aliases, and an owned record-root move from docs/markdown to documents/markdown; old generated archive remains at original paths. New transitions require approved descriptors, trusted transforms and checks. See [extended review](../planning/EXTENDED_UPGRADE_REVIEW.md) and [Manager guide](../../manager/README.md). Combined regression and actual Core upgrade evidence does not substitute for full UPG-T01–17 acceptance. Physical power loss not proven; retain independent backups. No real Project upgrade authorized.

## 10. Delivery sequence and gate

A. Adopt this policy direction and review detailed design. B. PM/RE AI instructions and independent package contracts. C. Package Publishing as separately selected shared infrastructure and pin exact release/runtime. D. Extend Manager incrementally: direct-update compatibility and scoped plan first; then reviewed config/layout/artifact migration, verified backup, durable journal and recovery/rollback. E. Execute relevant UPG scenarios on disposable Projects, including upgrade from actual prior snapshot. F. Owner approves pilot scope before dogfooding or real Project adoption. No unsupported migration or production-upgrade claim before gates pass. Public release/trust/registry decisions remain separate.

## 11. Conditional migration release gates (DEC-057)

UPG-T06, T07 and T08 remain unverified, not waived or passed. Review at UP-08 after scoped UP-07 dogfooding, or immediately whenever an affected transition is proposed (including during dogfooding). No invented incompatible release or arbitrary deadline.

| Gate | Trigger | Evidence required before releasing/supporting transition |
|---|---|---|
| UPG-T06 | Incompatible configuration/style profile contract or required override transform | Actual trusted prior and target package digests and configuration contract versions; effective value/semantic preservation, conflict/unknown handling, restore rehearsal, rollback and validation. |
| UPG-T07 | Incompatible canonical artifact/schema contract or required record transform | Actual prior/target schema and package digests; required fields/semantics, IDs, references, unknowns, evidence, revision, approval/baseline guards, owner isolation and recovery. |
| UPG-T08 | Incompatible directory/storage layout or required record/archive move | Actual old/new layout and package digests; collision checks, byte/hash inventory, exact path mapping, history/navigation preservation, rollback and verified regeneration as applicable. |

For each release classify contract impact before declaring directFrom or migrations; a direct update must not disguise a required migration. Multiple impacted gates all apply. Evidence must bind exact source/target identities and migration descriptor hash, validation scope, observed results, environment and authorized reviewer decision. Synthetic fixture success, generic plan approval, or other passing tests cannot substitute. If no applicable change, document not-applicable for that release (the outstanding historical scenario remains unverified). Changed payload/transition/criteria invalidate affected evidence. UP-09 rechecks applicable acceptance and combined regression; UP-10 reviews supported release scope, recovery and retention, trust, distribution and explicit Owner approval. Separate domain workflow, formal issued, visual QA and power-loss limitations remain.

Manager 0.5.1 enforces a conservative initial operator CLI gate: any declared migration selected by plan/apply is blocked with T06/T07/T08 diagnostic; no CLI waiver or unlock exists. This is intentionally fail-closed until UP-08 implements and reviews trusted exact-transition evidence admission. Imported engine functions are internal disposable-test machinery, not a supported operator API; never bypass the gate by invoking them on a real Project. Existing verified direct updates, fresh installs and recovery of interrupted operations remain available within approved scope. The current CLI does not infer all undeclared semantic changes or authenticate release evidence; release classification/review remains mandatory. No claim of generic migration acceptance or real Project authorization.

Deferred design details: exact shared infrastructure manifest schema, lock evolution, artifact schema-version representation, trusted catalog/authentication, concrete journal/backup location and retention, transaction mechanics, platform-specific recovery, issued workflow and supported transition matrix. No real Project writes, release, installation or executable migration authorized by this document alone.
