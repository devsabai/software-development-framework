# Project-local Framework Management

Status: Owner direction confirmed 2026-12-03; Manager 0.9.0 verified Windows controlled pre-release; see [release review](../planning/PROJECT_LOCAL_MANAGER_090_RELEASE_REVIEW.md). Supersedes external storage for new installations only. PC-05/0.8.0 releases and existing journals remain immutable historical evidence.

The 0.9 release subsequently encountered a restricted-host hard-link failure. DEC-068 directs the new [Git-native 0.10 architecture](GIT_NATIVE_DISTRIBUTION.md) with regular files only; the storage roles below describe the 0.9 baseline. New installations follow DEC-068, not the historical ZIP preparation.

## Storage and ownership

```text
<project>/
  .framework/                 # installed Core, selected components, manifest/lock
  .framework-manager/         # local operational data; never Git-track
    bin/<manager-version>/    # independently verified exact operator
    downloads/               # exact release transports, on demand
    releases/<snapshot>/     # verified registry, manifests and archives
    packages/<id>/<version>/ # verified extracted packages
    staging/<operation>/     # staged project-context candidate
    plans/                   # approved plan records
    backups/                 # optional separately approved Project-local backup
    transactions/            # managed-operation journal, before/after, backups
    recovery/                # fixed Context/common coordination evidence store
    verification/            # acquisition and validation evidence
    logs/                    # redacted local operator logs
  project-context/            # Project-owned Context
  documents/                  # Project-owned canonical and derived documents
  .workspace/                 # local work for Project tasks
  AGENTS.md                   # Project-owned entry point, Mode 02
```

Create directories only as needed. Retain exact Manager, registry and journal inputs while any transaction needs them. Never create a sibling folder, external checkout, shared cache or external staging. Framework-controlled temp files go under the approved local operation directory; set TEMP/TMP/TMPDIR for auxiliary tooling where supported, and stop if a tool requires an unauthorized write. OS and AI host internal writes are outside this application-level guarantee; no hostile-host sandbox claim.

Manager 0.9 CLI accepts only its own operator under bin, registry stores under releases, package source under packages, Context candidate under staging, and the fixed recovery directory. Existing paths must be safe directories; no symlink, reparse point or overlapping resource roots. Git repositories must ignore manager data before preparation; no tracked operational files. Keep approved shared byte-preserving attributes and local marker ignore rules. Verify exact registry anchors independently; no automatic latest or new release identities based on mutable source. Release transport acquisition/extraction remains an approved operator procedure, not an automated downloader in this candidate. Manager 0.9 applies an additional Context index policy rejecting references to .framework-manager without changing the frozen Core 0.3.0 validator or its bundle pin.

## Installation and recovery (historical 0.9 interaction)

For current routine 0.10 Git-native setup use [DEC-069 one-selection workflow](SETUP_WORKFLOW.md) and [Bootstrap](../../bootstrap.md). The steps below retain the historical 0.9 per-plan interaction; the current bounded setup authorization replaces repeated routine confirmations, not exact plan verification, recovery or backup gates.

1. Discover exact Project root read-only. Confirm mode, selected components and version, then approve local preparation, Git policy and backup scope.
2. Prepare verified operator and exact release within the local layout; download anew when needed. Do not execute an unverified operator. Validate target and trust.
3. Plan and separately approve Context create/repair, then apply and validate. Mode 01 creates only usable Project Context (and local management resources), not installed Core/AGENTS.
4. Mode 02 plans and applies each selected component with exact approved digest. Core first. Verify readiness, provenance, Context, and absence of pending recovery. Report actual state, not preparation success.
5. Retain evidence, clean only confirmed disposable downloads/staging under separate authorization. No automatic cleanup, migration, uninstall, commit/push or publish.

Existing operation-level backup and restore rehearsal semantics are retained. Managed transactions store original affected bytes in their local transaction folder; Context and coordination journals retain separate fixed recovery store. The optional backups directory may hold an explicitly scoped local snapshot; no automatic full Project snapshot and never recursively include its destination. Local backups are not independent disaster recovery: whole-root deletion and disk failure can destroy both copies. The Project Owner may independently supply backup evidence required by risk/release gates; Framework must not create external backup. If sufficient recovery evidence cannot be provided, stop.

Existing 0.8.0 pending operations must be recovered with the exact historical operator and original paths; never move or delete their evidence. No automated migration of external or legacy recovery journals is implemented. Historical terminal managed journals remain in .framework/transactions and are inspected alongside new journals. New installations may not use 0.8.0 to bypass the local policy.

## Acceptance and open gates

- Both setup modes and exact plan approvals, local paths and reject external/alias/link paths.
- Managed payload and Context ready in target, no sibling writes, Git operational-data exclusions.
- Recovery after interruption and lost marker, legacy journal visibility and retained byte identities.
- Verify source and extracted 0.9 release separately, real external pilot acceptance only under explicit target authorization.
- Release acquisition helper and full retention/cleanup policy are not new automated capabilities. No production acceptance, remote distribution, or real Project migration implied.
