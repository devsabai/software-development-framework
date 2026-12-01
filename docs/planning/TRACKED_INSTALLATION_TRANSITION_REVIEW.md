# UP-07.4.07 — Actual Portable Transition and Exact Git Policy Proposal

DEC-065 | Metadata transition applied and verified; actual tracked Git policy not applied. UP-07.05 adoption still separately gated.

## Authorization, backup and restore

Owner approved exact plan `23524afece3d346e81647a3ee8c916b9edb4d3277c435104c86a3a5b27e41ce2`, origin fetch, the two named independent copy destinations and metadata-only transition. Fetch succeeded; main `5534d5f8cf729b6128f7c7d3e287c057563fb966`, origin/main `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`, ahead 1 behind 0; no pull. 29/29 checkpoint hashes, eight release identities, seven extracted packages and original 96 managed files verified before apply. Original backup retained and reverified.

Current full independent backup: `<approved-transition-backup>`; restore rehearsal: `<approved-transition-restore>`. Both verified against complete current pre-apply inventory: 14659 files, 1265 directories, 261921340 bytes, inventory SHA-256 `5b7fdc9bb25b1dd55a77d0bea4ce916b7e02806901ad0671a0e8dc668c13257f`. Restored Git HEAD/upstream/index/status and managed bytes verified. Both copies retained and reverified after apply. Same-volume copies are not off-site disaster recovery. Relocated legacy journals deliberately retain original target binding; no relocated recovery or full Manager status claim.

## Actual result

Released external Manager 0.7.0, registry `07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0`, approved exact plan reproduced before and after backup. Applied portable-transition only; no directory swap or declared migration. Manager result portable-state-verified; final status verified-managed-state, format 0.3.0, integrity verified, provenance verified-local-release; expected after state digest `1f9d35b579c25f4b6d209a11e840caef66436185759114435a2b4ded9e703aeb` matched. Before digest `cd49da8eecd224546f1ca7f8b1da4e8d6474e1a12e2182b62a0f62226713b43a`. Both metadata hashes match exact after hashes; old absolute source fields replaced by verified release identities. All four component versions and 68 payload file hashes unchanged. All existing project files outside the two metadata writes and disposable work preserved byte-for-byte; all old transaction evidence and backup copies retained. New journal `.framework/transactions/b16ebcda6a2846679220c4b19851acc2/journal.json` phase committed, restoreRehearsal pass; no active marker. Transaction commit is not Git commit. Domain criteria not-run. T06–T08 remain blocked.

## Exact Git policy (proposed only)

[Machine-readable proposal and all 70 shared paths/hashes](TRACKED_INSTALLATION_GIT_POLICY.json), proposal SHA-256 `16a75d152331bc2023a29da85304cdfd47531bf2d76c93476b87d8d32d8042f7` (canonical sorted compact JSON excluding proposalDigest). This is a Project planning digest, not a Manager apply plan. Current Git HEAD/policy hashes, portable state and trusted release identity bind the proposal. Preserve .gitattributes. No blanket /.framework/ ignore. Append only these lines to current .gitignore (existing contents preserved):

```gitignore
# Local Framework recovery state; preserve locally, never share in Git.
/.framework/transactions/
/.framework/.operation-in-progress

# Local derived document outputs and portal transaction state.
/documents/generated/
/documents/versions/
/documents/index.html
/documents/version.html
/documents/.portal-in-progress
```

Before ignore SHA-256: `bc55f55d00cfd9a0857500f2bf9da2ca026a4d0cdab270687c4aa6d94457d206`; proposed after SHA-256: `6e0bb0a2e719e094c9c042ff3d1a774fb101f94044a425c9d43caee1a47e464c`.

| Category | Policy |
|---|---|
| .framework/core/, modules/, infrastructure/ | Track exact 68 declared payload files only |
| .framework/manifest.json, framework.lock.json | Track both exact portable metadata files |
| .framework/transactions/, .operation-in-progress | Ignore locally, preserve for recovery |
| .workspace/, release storage, runtime dependencies | Existing ignores unchanged |
| documents/markdown/ | Track canonical records when adoption approved |
| documents/generated/, versions/, index.html, version.html, .portal-in-progress | Ignore derived/local publication state |
| Project source and reviewed planning/release metadata | Track only reviewed authorized scope |

Currently all 70 shared files exist, match exact hashes and are not ignored; zero installed files tracked/staged. Remaining 33 actual Framework files are all local transaction files, not eligible for staging. No history deletion, no broad git add, no local settings added. Do not expose local transaction files or ignore canonical records. Proposal requires separate Owner approval to edit .gitignore, verify exact append and actual ignore/attributes boundary without staging. Then separately approve a complete exact shared-state staging set (and policy/catalogue/closure documents as reviewed), run released Manager git-check against real index and verify every staged blob and exclusion; commit only after separately authorized review, with no push. Actual index acceptance cannot be claimed until those files are staged with approval. Source commit and tag remain unchanged. No external pilot, actual domain workflow, dependency provisioning or public release. UP-07.05 adoption remains pending.

## Limitations

Backup is byte/directory inventory and Git rehearsal on same volume, not system-image recovery or cross-host evidence. Local-release trust is anchored SHA-256, not signed provenance. Optional installed Mermaid runtime remains unavailable. No .gitignore change, staging, Git commit or push in this step.

## Subsequent Git policy application

The exact policy proposal above was separately approved and applied. See [policy review](TRACKED_INSTALLATION_GIT_POLICY_REVIEW.md) for actual checks and [staging scope](TRACKED_INSTALLATION_STAGING_SCOPE.json) for the next separately gated action. Historical transition evidence is retained. No staging or commit performed.
