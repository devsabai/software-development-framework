# UP-07.4 — Exact Git Policy Application and Staging Proposal

DEC-065 | Exact ignore policy applied and verified; real index acceptance and commit pending.

## Actual policy application

Owner approved [exact policy](TRACKED_INSTALLATION_GIT_POLICY.json), digest `16a75d152331bc2023a29da85304cdfd47531bf2d76c93476b87d8d32d8042f7`. Authorized origin fetch succeeded: HEAD `5534d5f8cf729b6128f7c7d3e287c057563fb966`, origin/main `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`, ahead 1 behind 0; no pull. All 32 checkpoint inputs, eight release entries, seven extracted packages, original and pre-transition backup/restore inventories, and trusted portable state reverified. Appended only exact approved .gitignore bytes using same-volume replacement. Before hash `bc55f55d00cfd9a0857500f2bf9da2ca026a4d0cdab270687c4aa6d94457d206`; after hash `6e0bb0a2e719e094c9c042ff3d1a774fb101f94044a425c9d43caee1a47e464c` matched approved value. .gitattributes hash unchanged `9525fc9119e724fc43c2b706a5516d8268619a38cc4032fa5fff233817d89b94`.

- All 70 shared files (68 declared payload files plus manifest/lock) retain their exact hashes and are unignored.
- All 33 existing local transaction files are ignored; 43/43 local ignore probes including marker, workspace, derived publication and local runtime/storage paths pass. Two representative canonical-record paths remain unignored; no records created.
- 350/350 working-tree Git attribute checks pass (five attributes per shared path). Actual index/blob verification has not been run; no staging authorized.
- Complete .framework inventory unchanged (103 files). Released Manager 0.7.0 still reports verified-managed-state, format 0.3.0, integrity verified, provenance verified-local-release, state digest `1f9d35b579c25f4b6d209a11e840caef66436185759114435a2b4ded9e703aeb`. Prior journals, backups, payload, metadata, AGENTS, source and release identities unchanged. Domain criteria not-run.

## Exact staging proposal (not authorized or applied)

The [staging scope](TRACKED_INSTALLATION_STAGING_SCOPE.json) binds current HEAD/upstream, state, Manager/registry identity, exact policy hashes, and per-path SHA-256. Proposed complete set: 70 shared Framework files, .gitignore, four new release catalogue/manifest files, and the 15 other UP-07 planning/guide/evidence files (including this review and the staging scope itself). Total 90 paths. The staging scope contains 89 explicit file hashes and identifies itself separately to avoid a recursive hash. The scope digest covers canonical JSON excluding proposalDigest; its own exact serialized file SHA-256 must be separately recorded in the approval/checkpoint and verified before any staging. No staging is authorized by this document.

Before any approved git add: fetch and reconcile, stop if behind/diverged or checkpoint/path/hash differs; check full Manager/trusted registry and backup, policy and exact allowlist, no active recovery or staged changes. Review source and evidence for private information before staging; historical planning evidence includes local machine paths, not portable lock fields. Never use broad add or force-add. Stage only approved exact file paths, verify index contains exactly them and each blob SHA-256 matches approved bytes (including the scope file hash), and run actual extracted Manager git-check with trusted registry. No local transaction, workspace, archive/runtime, generated outputs or canonical records to stage. On unexpected index state preserve evidence and stop; no automatic reset/cleanup. Present exact staged scope and result for separate Git commit approval; no push. Actual post-commit history and clone acceptance remain separate observations. UP-07.05 stays gated until shared-state checks and commit decision.

No managed state change, dependency install, T06–T08 migration or public release. Same-volume backups, unsigned local-release trust, optional installed Mermaid mismatch and cross-machine acceptance limits remain unchanged.
