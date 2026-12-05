# Shared installation and personal activation architecture

| Field | Value |
|---|---|
| Decision | DEC-071 |
| Date | 2026-12-05 |
| Status | Owner-approved direction; detailed design baseline for implementation, not released |
| Related | [ARC-002](MODULE_ARCHITECTURE.md), [ARC-003](MODULE_CONTRACT.md), [Setup](SETUP_WORKFLOW.md), [Migration policy](UPGRADE_MIGRATION_POLICY.md) |

## 1. Approved direction and boundaries

One Project, one tracked installation baseline, multiple personal activations. The Project Owner chooses any compatible subset of Domain Modules (including all reviewed available releases); each clone at the same approved Git revision receives the same installed payload, portable lock and portable Manager release. Individuals choose zero or more installed Domain Modules in their local workspace. No Domain-to-Domain dependencies or automatic foreign writes. Domain capability groupings do not introduce additional release units.

Retain the six proposed main domains PM, RE, SA, SD, QE and DO (Software Development, Quality Engineering, Delivery & Operations) and specialized UX/UI Design (UXD), with further specialized domains assessed individually. PM/RE remain unchanged; UXD owns experience and interface design, SA technical architecture, SD implementation, QE verification. These are classification/design directions, not approval of future module releases or specific artifact IDs. Preserve the two setup modes of DEC-066. Core and Project Context are mandatory in Mode 02; Publishing is optional shared infrastructure, not a Domain Module.

## 2. Target layout (new installations after implementation)

```text
project/
  .framework/                     # tracked shared files, selective local exclusions
    project-config.json           # shared policy, exact Manager identity reference
    team-profiles.json            # optional shared role suggestions
    installed/
      manifest.json              # shared desired component selection and versions
      framework.lock.json        # shared exact installed release identities
      core/
      modules/<module-id>/
      infrastructure/document-publishing/
    manager/
      bin/<exact-version>/        # tracked portable verified Manager payload
      bin/release-verifier/<exact-version>/
      releases/                  # ignored trusted Git release store
      packages/                  # ignored, only if needed
      staging/                   # ignored
      recovery/                  # ignored, durable machine-local journals
      plans/                     # ignored
      verification/              # ignored machine-local results
  .workspace/                     # entirely ignored, local workspace
    config/framework.json         # personal activation / profile
    config/preferences.json       # optional personal preferences
    config/tools.json             # optional non-secret tool settings
    work/                         # disposable AWRs
    runtime/                      # optional local runtime
  project-context/                # tracked Project knowledge
    README.md
    context.json
    project.md
  documents/                      # tracked canonical and approved generated outputs
    markdown/
    generated/
    versions/
    index.html
    version.html
  AGENTS.md
  .gitignore
  .gitattributes
```

Names are the target design, subject to exact schema/path validation before implementation. No separate root .framework-local or .framework-manager in the new layout. Create directories on demand. Mode 01 has only Project Context and necessary verified Manager resources (no installed Core/Domain or new AGENTS); Mode 02 adds installed payload, shared configuration and personal setup. Documents are created on actual artifact/publishing work, not as empty placeholders. Existing instructions and data are preserved. Source repository directories are not consuming-install paths.

Do not add a duplicate component-lock.json: installed/framework.lock.json is authoritative for component release identities; project-config.json references the exact portable Manager/verifier trust identities, with independently reviewed anchors. Team profiles are suggestions, not access grants. Shared manifest/lock must not contain machine-local paths or activation. Manager bin is tracked only after verified portable release materialization, with no machine runtime or mutable state; tracking does not establish trust. Local resources remain disjoint, no filesystem links, nested Git object stores never tracked, journals must survive workspace deletion. Keep historical stores and original operators; no relocation of pending journals.

## 3. Personal activation contract (design)

Proposed strict JSON:
```json
{
  "schemaVersion": "0.1.0",
  "profile": "project-manager",
  "enabledModules": ["project-management"]
}
```

File: .workspace/config/framework.json. Explicit allowlist of unique installed Domain IDs. Profile is advisory; applying a profile explicitly resolves to an allowlist of installed IDs, never installs anything. Empty list is valid. Absent personal setup or malformed/unsupported configuration means no Domain execution until validated setup; explain the reason, do not silently enable all or discard unknown entries. Stale IDs after an approved shared transition require reconciliation; newly installed modules are not enabled automatically. Core/Context cannot be disabled in Mode 02. Publishing remains separate infrastructure with its own authorization/runtime checks. Existing projects without activation-aware Core retain historical semantics until an approved transition; do not pretend old agents enforce this gate.

Workspace remains disposable as a whole. config/ is persistent by convention across sessions, but deletion loses preferences; re-create only with User selection. No canonical, build, recovery or trust evidence depends on workspace. User-specific preference changes require no shared Git change. Separate clones/workspaces are the isolation unit; shared OS checkout users need separate workspaces or a later reviewed per-user namespace. Activation is workflow policy, not filesystem ACL or identity authentication.

Before Domain execution: verify root, trusted installed state, compatible Core and valid Context, no pending recovery, then read effective personal activation and select only relevant enabled modules. Recheck before consequential writes/resume, especially after Git or config changes. Disabled modules remain installed and integrity-checked; their records remain readable/referenceable per existing permissions. Do not run their workflow or mutate their artifacts under that workflow. Do not auto-enable or bypass Human authorization. On explicit request to enable a valid installed module, change personal config only; report missing module as shared installation request. Session loading is a subset of enabled domains; no automatic cross-domain action. Agent instructions are policy enforcement for cooperating hosts, not a security sandbox.

## 4. Git and shared publication policy

Track shared configuration, complete installed payload/manifest/lock, exact portable Manager/verifier payload, Project Context, canonical records and reviewed generated documents including retained versions and portal indexes. Ignore only local Manager operational roots, workspace, actual transaction/temporary markers and other machine-specific files; validate exact ignore and attributes against implementation. Do not broadly unignore caches, journals or secrets. Keep byte-preserving attributes for tracked release payload; verify tracked Manager and payload against independently trusted Git release blobs.

Generated outputs remain derived, never canonical. Track only validated complete output generations with canonical revision/source hashes, renderer/style identity, freshness and issuance status; draft is not approved or issued. Preserve immutable issued history and original provenance. If output is stale or browser generation blocked, report explicitly, never promote incomplete output. Review sensitivity, size, conflicts and publication authority before commit/push. Temporary generation paths and in-progress markers are not tracked. No automatic Git operations. Current Publishing contract/paths must be inspected before changing ignore policy.

## 5. Staged engineering work and acceptance

| ID | Work | Acceptance / gate |
|---|---|---|
| MFM-01 | Record direction, layout and plan | Decision and discoverable source design; no installed changes |
| MFM-02 | Detailed impact/contract review | Enumerate current path consumers, shared schema and compatibility, workspace semantics, publication paths, exact Manager trust and cross-platform rules; freeze source/test scope |
| MFM-03 | Activation-aware Core and setup source | Strict validation, explicit profile/allowlist setup, fail closed, on-demand loading; old behavior retained only for historical releases |
| MFM-04 | Manager/shared installation source | Portable tracked operator and layout, local disjoint resources; exact source/lock trust, transaction/recovery, separate mode detection, no implicit migration |
| MFM-05 | Generated document Git policy and validation | Complete verified output only, no temp/privacy leaks, stale/failed publication handling, shared Git policy |
| MFM-06 | Disposable tests and release acceptance | Linux and Windows; two clones with same tracked byte identities but independent activations; zero/all/invalid/missing/stale activation; disabled workflow blocked; references preserved; workspace deletion safe; no-op, drift, update and recovery tests; generated-output Git/freshness checks |
| MFM-07 | Exact controlled release and transition design | Independent version proposals after impact, immutable old releases, exact supported transitions and applicable T06–08 gates, verified backup/restore, rollback and historical recovery plan |
| MFM-08 | Actual adoption and real-use | Separately authorized exact target migration/adoption, validate real state and cross-host evidence; resume UP-07.06–.10 with canonical PM task IDs unchanged; external pilot and public release remain separate |

### Initial impact inventory (MFM-02, not yet complete)

A read-only source path scan at baseline ff4aebc found existing installation paths in manager/pilot.py, manager/context_operations.py, manager/managed_coordination.py, manager/migrations.py, releases/git_distribution.py, bootstrap.md, Core and Domain entry points, Publishing installed guidance and release guides, plus portability, Context, workspace, project-local, distribution and upgrade test fixtures. The existing Core workspace contract explicitly forbids required reverse dependencies and automatic creation on install; the new optional personal preference setup must preserve workspace disposability while making Domain execution fail closed. Current source .gitignore excludes documents/generated, documents/versions, index.html and version.html; publishing/publish.py and publishing/portal.py own generation and portal transaction boundaries. No policy has been changed yet. Complete exact path/ownership and compatibility assessment before choosing new version identities or implementing migration.

Recommended sequencing: design and source/disposable acceptance before SA/UXD expansion. Review whether the bounded existing PM/RE dogfooding can run in parallel; no implicit change to UP-07.06 authorization/status. No version bumps, source payload edits, migration, release, actual installation, commit or push by this design record. Pending Owner approval later is for concrete transition scope, backup/recovery, release/publication and Git actions, not re-deciding the agreed architecture.
