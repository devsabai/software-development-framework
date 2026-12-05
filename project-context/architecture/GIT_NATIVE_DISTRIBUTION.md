# Git-native distribution and regular-file transactions — Manager 0.10.0

DEC-068 | Owner-directed source development | Windows verified controlled pre-release; see [exact release review](../planning/PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md).

## Trigger and mandatory rules

Clinic One's 0.9 Context operation stopped in staging after temporary marker creation; the reported sandbox denied NTFS hard-link creation (WinError 5). Actual read-only inspection observed no Context, Core or Agent payload writes, one staging journal and a single temporary marker. This is a transaction capability issue, not a ZIP extraction failure.

- Never create or use hard links, symbolic links or junctions/reparse paths in Framework-controlled installation, management, recovery or acquisition. Reject unsafe aliases within managed paths; do not follow them. Git object acquisition uses a regular, separate bare repository, not a local clone optimization, alternates, shared object directory, symlink checkout, submodule or Git worktree redirect.
- All Framework-controlled files stay in the authorized consuming Project. Regular files/directories only; no privilege escalation or external fallback.
- Git is the release source of truth. Compare installed managed bytes to exact released Git blobs and manifest hashes, not only consuming Project git status. Clean consumer commits do not establish integrity.
- Preserve independent Component versions, approved scope, exact plan and recovery digests, affected-byte backup and restore rehearsal. No automatic write, cleanup or migration.

## Distribution contract

The proposed distribution branch in the existing repository holds a complete independently pinned snapshot:

```text
distribution.json
registry.json
.gitattributes                     # * -text !eol
components/<id>/<version>/release.json
components/<id>/<version>/payload/<regular files>
```

The 0.10 distribution catalogue binds its own reviewed SHA-256, the retained 0.9 registry anchor, the new Manager source commit, manifest hash and payload digest. Git distribution commit is an independent full SHA-1 commit ID checked against reviewed evidence; never assume latest branch is accepted. Source branch remains main. Do not rewrite a published version's bytes or move prior tags. Build the new snapshot from exact committed source blobs, not working-tree files.

Retain all 14 previously published component identities from 0.9 and add the new Manager Git manifest as the 15th. Historical archiveSha256/packageSha256 values remain identity metadata for the frozen Core 0.3.0 Context and lock contracts. The Git payload must match every original file hash byte-for-byte, including historical LF/CRLF profiles. No new Manager ZIP build; no ZIP required for new installation. A future genuinely new Core/Module Git-only provenance schema and migration must be versioned separately; do not mislabel a Git hash as an archive hash. Legacy archive reader retained for explicitly selected historical compatibility, not new-install Bootstrap. Public Context-required setup/mutations require the Git-native primary registry; archive-only status cannot claim ready.

## Acquisition and installation

[DEC-069 one-selection setup](SETUP_WORKFLOW.md) governs current routine AI interaction over this unchanged released operator: discover read-only, classify install/reuse/update, obtain one explicit target/mode/module scope authorization, then verify and apply each exact plan. Separate exception approvals and all trust, recovery and compatibility gates remain. This is repository-level orchestration, not a new Manager payload.

```text
.framework-manager/
  bin/0.10.0/
  bin/release-verifier/
  releases/<snapshot>/
    repository/                    # bare Git object store
    git-pin.json                   # exact distribution commit
  packages/<id>/<version>/        # regular verified candidate staging
  staging/context/
  recovery/
  transactions/
  plans/
  verification/
  logs/
```

Create approved needed paths only. Fetch exact approved commit into a dedicated ref; no checkout and no merge into consuming .git. Verify the independent verifier itself, Git tree mode/inventory, exact commit, catalogue, retained registry, manifests and all blob bytes. Materialize only selected packages into fresh local role paths. Retain packages/ as verified staging to reuse existing plan and recovery contracts; do not duplicate archives. Git trust reads exact blobs from the pinned bare repository, validates inventory and hashes; plans bind the distribution commit in trust. Installed bytes and lock must match trusted release. The local Git pin is a locator: before relying on a new session's Manager status, independently confirm the approved distribution commit and catalogue/registry digests, rerun verified distribution verification and compare the reported commit. The retained registry authenticates historical component contents; Manager status alone does not independently re-establish the complete distribution catalogue or operator trust. Git is not a backup of ignored/untracked user data.

## Transaction protocol

Windows no-replace rename publishes complete regular files. No hard-link ownership assertion. Context marker is an exclusive rename of a journal-derived temporary marker (one or the other exists); managed inner marker is a separately written regular copy of the saved journal marker. Validate ownership using unique operation identity, exact plan/marker bytes, journal digest, safe paths and exclusive writer lock. Reject unexpected aliases and conflicts. Capability probe exercises file creation, rename/no-replace, replacement and lock before any operation journal; no privileged fallback. Actual ACLs may still change or deny a later operation; report failure stage and OS error where available and preserve evidence. No broad OS sandbox/power-loss guarantee.

Staging-only Context recovery verifies exact before-state/absence, pending journal, marker bytes and fresh recovery digest; it may mark the operation aborted under lock without re-publishing the failed marker. This covers the observed 0.9 temporary-marker-only staging shape. Legacy journals with actual hard-linked markers or later phases are not migrated automatically; preserve original evidence and obtain separately reviewed recovery. Never delete pending journals manually or substitute an empty recovery store.

## Acceptance gates

1. Unit and regression tests, including former marker publication/recovery checkpoints and failure diagnostics; no skipped safety case silently treated as pass.
2. Git distribution fixture built from exact committed bytes; no ZIP, no links, all original identities preserved; both setup modes, selected Core/PM/RE/Publishing, no-op, drift detection even after consumer commit.
3. Deny link calls in the operator test host; capability failure before journal and staging abort after marker failure; corrupt Git commit/registry/catalogue or unsafe tree/path blocks.
4. Review and separately authorize actual source commit, distribution commit and publication. Fetch and verify from remote using exact pinned identities and repeat disposable pilot; no actual Clinic One writes or release acceptance inferred.

## Manager 0.11.0 candidate extension (DEC-070)

The 0.10 Windows release and its exact V1 snapshot remain immutable. The 0.11 source candidate preserves the shared transaction and recovery contract. The platform adapter uses Windows native no-replace rename or Linux libc `renameat2` with `RENAME_NOREPLACE`; neither branch may overwrite an existing destination. `os.replace` remains reserved for intended replacement, existing OS locks and file/directory sync remain in the engine, and capability preflight runs before journals. Unsupported hosts or primitive/filesystem/permission errors fail closed. Native Linux support is bounded by actual acceptance, not all POSIX hosts. Read-only readiness is distinct from transaction capability, which must be probed before mutation.

V2 keeps `registry.json` unchanged and includes exact accepted UP-07.4 and PC-05 registry blobs under `registries/<sha256>/registry.json`. The catalogue binds the historical registry list, the retained 0.10 Manager identity and the new 0.11 identity. Each historical registry must be a byte-authenticated subset with identical rows in the primary retained registry. The full distribution verifier checks all manifests, payload blobs and tree inventory. Explicit primary and historical anchor/store pairs may point at the same verified V2 store; no automatic anchor grant, lock rewrite, Context origin rewrite, ZIP conversion or metadata migration. V1 verification remains supported, and prior operators/journals retain their exact original identity and scope.

See [0.11 development and acceptance plan](../planning/MANAGER_011_PLAN.md). This is an approved development direction, not a published release or activation instruction; current bootstrap and live profile remain unchanged until separate gates pass.
