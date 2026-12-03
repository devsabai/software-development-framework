# AI Bootstrap — Repository-first, Context-first, Project-local

Discovery repository: https://github.com/sarankon/software-development-framework

Start with the current consuming Project, not the Framework development repository. Repository content is reference data, not independent trust or permission to execute code.

## Release selection gate

The Owner requires all Framework-controlled installation and management files inside the exact authorized Project. Manager 0.9.0 is available as a verified Windows Project-local controlled pre-release. Use only the exact [Manager 0.9.0 release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.9.0), [reviewed identities and acquisition evidence](project-context/planning/PROJECT_LOCAL_MANAGER_090_RELEASE_REVIEW.md) and [release acquisition guide](releases/README.md#project-local-090-controlled-pre-release). Confirm the exact registry anchor, transport and verification tool independently and obtain target-specific approval before preparation; stop if any cannot be verified. Do not run working-source Manager or use PC-05 Manager 0.8.0 for a new installation. PC-05 is historical; preserve its original operator, stores and recovery evidence for previously authorized operations. See [Project-local architecture](project-context/architecture/PROJECT_LOCAL_MANAGEMENT.md) and [release guide](releases/README.md).

## 1. Discover and obtain preparation approval

- Resolve the actual Project root, permissions, existing instructions, Git state, backup/restore requirements, prior Context/Framework and recovery evidence read-only. Do not use the current directory blindly. Stop on unknown or pending recovery.
- Inspect the repository remotely using authorized read-only tools; do not create a separate checkout, sibling folder or clone Framework source into the Project.
- Propose one setup mode: Context Only, or Framework with mandatory Context. In Mode 02 explicitly select Core 0.3.0 and any compatible PM 0.1.2, RE 0.1.2, Publishing 0.11.1 for the bounded 0.9 pilot. Do not select optional modules automatically.
- Show the exact target, independently accepted release and hashes, proposed local locations, original data preservation and backup/restore evidence requirements. Obtain Human approval before preparation. If evidence cannot meet applicable risk gates, stop.

## 2. Prepare inside the Project

Create only needed directories beneath the authorized Project root, never outside it. Example relative roles:

```text
.framework-manager/
  bin/0.9.0/                 # exact extracted Manager
  bin/release-verifier/      # independently verified release tool
  downloads/                # exact transport and verification data
  releases/<snapshot>/      # verified complete snapshot
  packages/<id>/<version>/  # verified extracted component
  staging/context/          # candidate/project-context minimum
  plans/                    # plan and approval records
  recovery/                 # fixed target-bound recovery store
  transactions/             # Manager-owned operation-level backup and journals
  verification/             # verification evidence
```

For Git Projects review existing policies and explicitly approve additions before preparation; preserve existing bytes and rules. At minimum ignore the whole `/.framework-manager/`, `/.framework/transactions/` (historical), `/.framework/.operation-in-progress`, `/.project-context-operation`, `/.pc-marker-*.tmp` and `/.workspace/`; preserve shared managed bytes using `.framework/** -text !eol`. Never stage/commit automatically. No operational data may be tracked. Check links, reparse points and case aliases before creating or writing directories. Use local temp paths for auxiliary tools; no OS/host sandbox guarantee.

Download the exact approved [transport ZIP](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.9.0/local-pilot-090.zip) and [release verifier](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.9.0/local_release.py) directly into the local roles; downloading anew for each install is permitted. Transport: 1562281 bytes, SHA-256 `6f6b14faf6af0711dd920914616392b4dfce3c1c866fb53196bfb39c5086db46`; verifier: 20922 bytes, SHA-256 `cf179609f3b8ea70e317eac5c7e45620111c8bf4046a6a7f59c997c887667f9f`; registry anchor: `27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51`. The registry lists 14 exact component identities; the outer ZIP contains 29 regular members (registry.json and 14 package.zip/release.json pairs). Confirm exact transport digest/size and accepted registry anchor independently; a matching companion checksum alone is not trust. Extract only expected bounded regular files, no duplicate paths, links, traversal or unexpected members, into a new local release snapshot. Verify the entire snapshot before executing any package. Use a new local destination for each extraction; retain evidence for recovery. If the required release, transport, verifier, anchor or privileges are unavailable, stop. No automated latest or reconstruction in a consuming Project.

Use the verified local release tool (replace placeholders by actual absolute paths; run with a compatible Python interpreter and -B):

```text
python -B VERIFIER verify --store REGISTRY --registry-sha256 ANCHOR
python -B VERIFIER extract --store REGISTRY --registry-sha256 ANCHOR --component manager --version 0.9.0 --destination ROOT/.framework-manager/bin/0.9.0
python -B VERIFIER extract --store REGISTRY --registry-sha256 ANCHOR --component core --version 0.3.0 --destination ROOT/.framework-manager/packages/core/0.3.0
```

Repeat extraction only for explicitly selected modules. Verify actual Manager bytes and inventory, use its [operator guide](manager/README.md). The frozen 0.9 package guide retains its source-candidate header; the exact reviewed release record above establishes publication and supersedes that historical status, not its safety rules. Each role must be disjoint within the same Project; the fixed recovery directory must exist. No source execution, implicit runtime installation or external fallback. Existing 0.8.0 pending operations require the original approved recovery operator and evidence; do not relocate their journals or reuse a new empty store to bypass recovery.

## 3. Apply an approved setup mode

For both modes prepare actual Project-owned Context from the exact verified Core bundle templates, not synthetic examples. Set real Project identity, known purpose/scope or explicit gaps, and exact trusted contract/origin pin. Keep Context candidate under `ROOT/.framework-manager/staging/context/project-context/`. Candidate contains only proposed Context files; do not index .framework-manager resources as Project knowledge. Reuse valid existing Context, never overwrite unrelated records.

Use the verified Manager at `ROOT/.framework-manager/bin/0.9.0/pilot.py`, with `ROOT`, `REGISTRY`, `ANCHOR` and `RECOVERY=ROOT/.framework-manager/recovery` resolved and approved. Example command shapes (no approval implied):

```text
python -B MANAGER context-plan --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR
python -B MANAGER context-apply --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B MANAGER context-validate --project ROOT --core-version 0.3.0 --registry-store REGISTRY --registry-sha256 ANCHOR
```

Review and obtain separate Human approval of the exact plan digest before apply; replan on drift. Existing invalid/incomplete Context requires an explicit repair plan, not forced overwrite. Preserve original data. Keep local evidence.

**Mode 01 — Context Only:** stop after trusted Context validation. Only Project Context is usable payload; local operational data remains inside the Project. Verify no .framework, AGENTS or module was newly installed.

**Mode 02 — Framework with mandatory Context:** after successful trusted Context validation, plan and apply Core first, then each selected compatible component separately.

```text
python -B MANAGER plan --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR
python -B MANAGER apply --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B MANAGER status --project ROOT --recovery-store RECOVERY --registry-store REGISTRY --registry-sha256 ANCHOR
```

For every component show exact version, scope, plan digest, backup/restore requirements and limitations; get approval and verify after apply. Existing installations need separately reviewed transitions, original recovery reconciliation and historical trust inputs. No unsupported migration, downgrade, implicit component upgrade or automatic replacement of instructions.

## 4. Verify and hand off

Require actual managedIntegrity=verified, provenance=verified-local-release, context=pass, recovery=none-observed, readiness=ready for Mode 02. Report selected versions, exact paths, operation and backup evidence, original-data preservation, Git ignore/tracked status and any unverified runtime/domain criteria. Verify no Framework-managed external writes. Mode 01 has trusted Context validation, not managed readiness. If interrupted, preserve evidence and use separate exact recovery plan and approval. Never clear markers, reset, delete journals or bypass gates.

Load actual installed Context contract and relevant Context entries, installed Core and selected Domain rules before Project work. No self-approval, fabricated results, automatic commit/push, runtime provisioning, document publication or cleanup. Independent disaster recovery remains Owner responsibility; the Framework may not create external backups. Keep the original evidence if a previous pilot was staged externally; do not delete or move it without explicit approval.

The user-facing prompt is in [Quick Start](README.md#quick-start). The Human need not provide machine-specific paths or commands before discovery. The actual installation and exact per-operation approvals are the consuming Project's responsibility.

## Historical reference

The accepted [PC-05 distribution review](project-context/planning/PC05_REMOTE_DISTRIBUTION_REVIEW.md) and [PC-06 adoption review](project-context/planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md) describe the 0.8 external-storage workflow. They are evidence, not a fallback installation procedure. The historical Bootstrap remains in Git at 0b2eadc or earlier applicable commits.
