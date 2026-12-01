# UP-07 — Full Internal Dogfooding Strategy and Execution Review

DEC-064 | Owner-approved full internal dogfooding direction | In progress | 2026-12-01

## Approved target and scope

The consuming Project is this Framework development repository (source and target coincide; external Manager/package staging is disjoint). Use the [UP-06.5 reviewed local release](../../releases/README.md), exact Core 0.2.2, Manager 0.6.0 (external), PM 0.1.1, RE 0.1.1 and Publishing 0.11.0. Owner explicitly authorized origin fetch, independent full local backup and restore rehearsal, Core plan digest below, recording this decision/roadmap, and preparation of later plans. Notify before any pull if behind; no migration, commit, push, public release, production use, external pilot or unapproved component apply. Each later component needs a current exact Manager-generated plan and actual Human approval. No change to component versions or release payloads.

Lightweight full-cycle use: choose only useful PM/RE records, not all artifacts or processes. Start with actual remaining development work, adopt incrementally after separate adoption approval. Do not seed examples or fabricate requirements, dates, completion or formal signoff.

## Ownership and information authority

| Area | Boundary |
|---|---|
| core/, manager/, modules/, publishing/, tests/ | Product development source; distinct from installed versions. |
| docs/architecture, docs/foundation, docs/standards, docs/modules | Authoritative Framework product design/specifications. |
| docs/planning | Existing roadmap, decisions and reviews remain authoritative until explicit scoped adoption. Preserve original UP/DEC IDs and historical evidence. |
| .framework/ | Installed managed Core/Modules/Infrastructure, manifest/lock and permitted settings/transaction evidence. No direct managed edits. Manager remains external. |
| documents/markdown/project-management/records and documents/markdown/requirement-engineering/records | Future canonical PM/RE records after approved adoption. Map adopted IDs and define one authoritative location for each scope; avoid parallel active status records. Optional cross-domain references only. |
| documents/generated and portal | Derived draft output, never canonical source. Proposed local-first Git/retention policy subject to separate review. |
| .workspace/ | Optional ignored local disposable working data; no canonical dependency or backlink; no automatic deletion. |
| Root AGENTS.md | Project-owned source instructions preserved. Separate approved integration is required to route actual consuming-Project work to installed rules; no silent replacement. |

Git policy: keep existing source rules; PM/RE canonical records proposed tracked after adoption. No .workspace tracking in shared history. Exact installed pins, managed payload, transaction evidence, local settings and generated output tracking/clone/recovery/retention policy must be finalized before any related staging. Current lock contains a local absolute package source path; review portability and privacy before sharing. No .gitignore change or staging under this approval. Historical documents and product specifications are not moved or rewritten as part of installation.

## Work plan

| Item | Scope | Current status |
|---|---|---|
| UP-07.01 | Strategy and selected profile | Approved |
| UP-07.02 | Ownership, source of truth and Git policy | Boundary accepted; exact tracking and adoption cutover pending |
| UP-07.03 | Independent backup, restore, installation planning | Backup/restore and exact Core plan verified; later plans depend on current state |
| UP-07.04 | Fresh component installations | Completed: all four components installed and verified |
| UP-07.4 | Tracked Installation & Git Portability | DEC-065: [design](TRACKED_INSTALLATION_DESIGN.md) and [source/fixture acceptance](TRACKED_INSTALLATION_ACCEPTANCE_REVIEW.md) .01–.06 complete in source/fixture/local release scope; [.07 actual portable transition verified](TRACKED_INSTALLATION_TRANSITION_REVIEW.md); [exact Git policy applied/verified](TRACKED_INSTALLATION_GIT_POLICY_REVIEW.md); [local baseline commit and history verified](TRACKED_INSTALLATION_COMMIT_REVIEW.md); [actual clone verification passed](TRACKED_INSTALLATION_CLONE_REVIEW.md); UP-07.4 complete in same-host scope; UP-07.05 approval pending |
| UP-07.05–.10 | Selected adopted work | Detailed task status now canonical in [PLN-001](../../documents/markdown/project-management/records/plans/PLN-001.md); [actual adoption review](INTERNAL_DOGFOODING_ADOPTION_REVIEW.md) records mapping and acceptance. Prior planning rows retained in pre-adoption backup; no duplicate live task register. |

UP-07.1 (external pilot) remains a separate workstream. UP-08 conditional migration gates, UP-09 full regression, UP-10 release readiness and separate Owner approvals unchanged.

## Observed pre-install and backup evidence

Local target main at `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`; authorized fetch from origin succeeded twice (before backup and after restore), ahead 0, behind 0; no pull. Initial working tree clean, no .framework or documents root, root AGENTS.md already present. Nine previous planning input hashes matched. Verified registry anchor `a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c`; all seven local release versions verified and extracted staging inventories for five selected packages matched verified manifests.

Owner-approved independent sibling backup directory `software-development-framework-up07-backup-20261201/` outside repository, created 2026-12-01T15:18:32.877972Z. Full file/directory inventory included Git, tracked/untracked/ignored files, release storage, local environment and workspace; no symlink/reparse/special entries encountered. 14,440 files, 1,209 directories, 253,143,530 bytes; canonical path/size/SHA-256 inventory digest `892bc7819bdbed7643a42e5aca74ef94b7dade933c169317c139ae682327a397`. Backup matched source; source unchanged during copy. Separate sibling restore rehearsal `aisdf-up07-restore-nluec30n/project/` completed 2026-12-01T15:19:20.409794Z; full file/directory inventory matched, restored main HEAD equal to baseline, restored Git status clean, git fsck --full passed; backup remained unchanged. Both copies retained locally, no cloud transfer. File content and directory structure verified, not separate NTFS ACL/alternate stream, hardware-loss, other-device backup or relocated runtime execution acceptance. Restore copy is not an active Project or consuming installation. No restore over original.

## Actual Core installation

Exact plan digest `b273cd83d2db727e4ebb36f959203e48d895eb7d1e8e8d0c9b85deff38a0c63c` explicitly approved and regenerated unchanged on actual target after backup and restore. Core 0.2.2 fresh install, no migration, six managed files, manifest/lock/journal, preserve existing AGENTS.md. Trusted external Manager 0.6.0 returned payload-and-state-verified; status returned verified-managed-state with components {core: 0.2.2}. State digest `3d8bfea5748ac0b4900edaa9281c9cdb3289345bce1057d1624e72e535442f56`. All six installed hashes matched verified package. Journal `.framework/transactions/18511d143af44f0aa46b6a5a99a00c73/journal.json`: restoreRehearsal pass. All pre-existing Project files and directory paths matched byte inventory across Manager apply, including AGENTS.md, source and workspace; no documents root or Manager payload created. Domain criteria not-run. Later authorized source-planning documentation edits are separate from Manager apply.

## Historical optional component plans — Core-only state

All three exact plans generated by verified external Manager on the same observed Core-only state (state digest above); action install, migration null, new payload only, manifest/lock/journal writes. These are alternative immediate next plans, not a batch authorization. Recommended PM first, then regenerate RE against Core+PM, then Publishing against Core+PM+RE. Any state drift requires fresh plan/approval. No PM/RE/Publishing installation in this step.

| Component | Version | Destination | Payload files | Current plan digest |
|---|---|---|---:|---|
| PM | 0.1.1 | .framework/modules/project-management | 23 | c93ab0b1f6731b8a75cd47cb8f1c5a825f92dcf285eca124e74d660c2a0beed3 |
| RE | 0.1.1 | .framework/modules/requirement-engineering | 17 | 6617ec48265be00c64cbd03c444b589e8fc6d434ef6a4c952f9b09c9fc70ced2 |
| Publishing | 0.11.0 | .framework/infrastructure/document-publishing | 22 | b93313ec74627e53df8815e99b27d265513bb1e0913ee74e34b6c3dee76597a9 |

Publishing Python 3.13.18/dependencies preflight passed in existing authorized environment from previous planning; optional Mermaid runtime unavailable under default extracted staging. No runtime provisioning; revalidate selected runtime before publishing. No real PM/RE workflow or publication yet. Draft-only recipes and conditional migration gates unchanged.

Historical next action was PM approval; actual PM installation and new RE plan follow below.

## Actual PM installation and RE plan — 2026-12-01

Owner separately approved PM 0.1.1 exact digest `c93ab0b1f6731b8a75cd47cb8f1c5a825f92dcf285eca124e74d660c2a0beed3` and origin fetch. Fetch succeeded, main and origin/main equal at `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`, ahead 0 behind 0, no pull. All ten checkpoint input hashes matched; full independent backup and restore-copy inventories reverified against original inventory digest `892bc7819bdbed7643a42e5aca74ef94b7dade933c169317c139ae682327a397`. All seven release identities verified and five extracted package file inventories matched. Approved PM plan regenerated unchanged before apply.

Manager returned payload-and-state-verified and verified-managed-state for Core 0.2.2 + PM 0.1.1; state digest `6f7dd2b76dd3e0966df09a0447c8087f405dcec95f409f303fa6980894cd4929`. All 23 PM payload files match exact manifest, six Core payload files and prior transaction evidence retained, all pre-existing file bytes outside approved manifest/lock writes preserved, directory additions limited to planned payload and new transaction. Journal `.framework/transactions/7689c68bf98541c9ac1a2c9c947d9ac0/journal.json`: restoreRehearsal pass. No documents root created, no AGENTS.md change, no migration. Domain criteria not-run. PM installation is not PM real-use acceptance.

Historical RE exact plan from verified Core+PM state: `23f0689c4a6d04f90c71ecb91e6dfcd787bde884e9699fba75b9899a19dc2001`. Action install, RE 0.1.1, 17 new payload files, destination `.framework/modules/requirement-engineering`, migration null, manifest/lock/journal writes. Source digest `b0ed99e08f1ca464d2b43e48630c6c4e9ec90aee8abea129b09172f7abf0a8d4`. Core-only RE and Publishing plans superseded; do not apply old digests. RE approval required; regenerate Publishing after RE. No commit, push, public release, data adoption or other component apply.

Historical next action was RE approval; actual RE installation and new Publishing plan follow below.

## Actual RE installation and Publishing plan

Owner separately approved RE 0.1.1 exact digest `23f0689c4a6d04f90c71ecb91e6dfcd787bde884e9699fba75b9899a19dc2001` and origin fetch. Fetch succeeded, main and origin/main equal at `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`, ahead 0 behind 0, no pull. All ten checkpoint input hashes matched; independent backup and restore-copy inventories reverified against original inventory digest `892bc7819bdbed7643a42e5aca74ef94b7dade933c169317c139ae682327a397`. All seven release identities verified and five extracted package file inventories matched. Approved RE plan regenerated unchanged before apply.

Manager returned payload-and-state-verified and verified-managed-state for Core 0.2.2 + PM 0.1.1 + RE 0.1.1; state digest `8ec0aecc9ab1f3e052c822f928d35571706bb4e1bdde18200dc45f39263c5ec6`. All 17 RE payload files match exact manifest, existing Core/PM payloads and prior transaction evidence retained, all pre-existing file bytes outside approved manifest/lock writes preserved, directory additions limited to planned payload and new transaction. Journal `.framework/transactions/cfbbb47e22e04e149fcc40b9204a2334/journal.json`: restoreRehearsal pass. No documents root created, no AGENTS.md change, no migration. Domain criteria not-run. RE installation is not RE real-use acceptance.

Historical Publishing exact plan from verified Core+PM+RE state: `f3649197d32468f62a20edc6c8abed81def373dac613f55e9b5b1e75e548c639`. Action install, Publishing 0.11.0, 22 new payload files, destination `.framework/infrastructure/document-publishing`, migration null, manifest/lock/journal writes. Source digest `e2e688544442f043e18438b8a398ec9b8c617aad15bb44c5234549e6ed699837`. Earlier Core-only Publishing plan superseded; do not apply old digest. Publishing approval required. No commit, push, public release, data adoption or other component apply. Runtime provisioning not authorized; prior Python dependency check passed, optional diagram runtime remains unverified.

Historical next action was Publishing approval; actual installation and UP-07.05 proposal follow below.

## Actual Publishing installation and UP-07.04 closure

Owner separately approved Publishing 0.11.0 exact digest `f3649197d32468f62a20edc6c8abed81def373dac613f55e9b5b1e75e548c639` and origin fetch. Fetch succeeded, main and origin/main equal at `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`, ahead 0 behind 0, no pull. Ten checkpoint input hashes matched; original backup and restore-copy inventories reverified against digest `892bc7819bdbed7643a42e5aca74ef94b7dade933c169317c139ae682327a397`. Seven local release identities and five staged package inventories verified. Exact Publishing plan reproduced unchanged before apply. No migration.

Manager returned payload-and-state-verified and verified-managed-state for Core 0.2.2, PM/RE 0.1.1 and Publishing 0.11.0; final state digest `cd49da8eecd224546f1ca7f8b1da4e8d6474e1a12e2182b62a0f62226713b43a`. All 22 Publishing payload hashes match exact release, all previous managed payloads and pre-existing file bytes outside approved manifest/lock writes preserved; directory additions limited to approved infrastructure payload and transaction. Manager metadata state format changed as explicitly planned to 0.2.0, not a data migration. Journal `.framework/transactions/bc953c5f1c7443d298756074fe856872/journal.json`: restoreRehearsal pass. No documents root created; AGENTS.md unchanged. All four components installed with total 68 payload files (6+23+17+22). UP-07.04 complete for installation scope only; domainCriteria not-run.

Installed runtime_check.py executed read-only with existing isolated Python 3.13.18: 9/9 checks pass (Python and eight pinned Python dependencies). Default optional Mermaid runtime unavailable (missing node_modules in installed path by design); explicitly tested existing development diagram runtime via process-only AISDF_DIAGRAM_RUNTIME, rejected for render.mjs mismatch. Read-only hash comparison also found package.json and package-lock.json differ. No dependency installed, runtime file changed, renderer executed or publication attempted; optional diagram capability unavailable and real document generation/visual acceptance not-run. No claim of dependency security. Do not bypass installed payload equality.

UP-07.05 proposal: [Project context, incremental adoption, Agent integration and Git policy](INTERNAL_DOGFOODING_ADOPTION_PLAN.md). Recommended portable Project profile and local intact Manager state, selected initial draft PM/RE records, preserved history and separately approved cutover; no actual adoption, .gitignore or AGENTS.md change yet. Proposed independent pre-adoption backup includes current installed state. Existing backups retained. No commit, push, migration, external pilot or public release.

## DEC-065 tracked installation direction

Owner approved tracking the complete portable shared installed state rather than ignoring .framework wholesale; current installation remains untracked pending UP-07.4. The earlier local-installation/portable-profile proposal is superseded by the [tracked installation design](TRACKED_INSTALLATION_DESIGN.md) and [revised adoption plan](INTERNAL_DOGFOODING_ADOPTION_PLAN.md). Profile is operator guidance, manifest/lock are pin/identity authority; local transaction/marker retained and excluded only after reviewed policy. Git fetch equal, 12/12 checkpoint inputs matched, verified four-component state unchanged. Technical design, candidate Manager and metadata transition not implemented; no migration or shared commit authorized. UP-07.04 complete, UP-07.05 paused until portability gate.

## UP-07.4 candidate acceptance

Owner approved source-only candidate 0.7.0 and disposable tests; [acceptance review](TRACKED_INSTALLATION_ACCEPTANCE_REVIEW.md) records portable state 0.3.0, GIT-T01–16 scoped passes and 107/107 combined tests, no real mutation. Actual legacy state and all 96 managed files unchanged. Local release (.06) and real metadata transition (.07) await separate approval; adoption remains paused.

## UP-07.4.06 verified local release

[Release review and exact transition proposal](TRACKED_INSTALLATION_RELEASE_REVIEW.md): scoped source commit 5534d5f8cf729b6128f7c7d3e287c057563fb966, local Manager 0.7.0 tag and verified eight-entry snapshot; seven prior identities unchanged; 15/15 extracted Manager portability tests. Actual legacy state and all 96 managed files unchanged. .07 exact plan pending approval and independent current backup/restore. No real apply, installed commit, push or adoption.

## UP-07.4.07 actual portable transition

Owner-approved metadata-only transition 23524afece3d346e81647a3ee8c916b9edb4d3277c435104c86a3a5b27e41ce2 applied after current independent backup/restore; portable state 0.3.0 and expected digest 1f9d35b579c25f4b6d209a11e840caef66436185759114435a2b4ded9e703aeb verified. All 68 payload files and prior journals preserved. [Actual transition and Git policy proposal](TRACKED_INSTALLATION_TRANSITION_REVIEW.md); no actual Git policy change, staging, commit, push or adoption.

## Exact Git policy applied

Owner-approved policy 16a75d152331bc2023a29da85304cdfd47531bf2d76c93476b87d8d32d8042f7 applied only to .gitignore; exact expected hash, 70 shared paths, 33 local recovery files and 350 attribute checks passed. Portable state unchanged. [Policy review](TRACKED_INSTALLATION_GIT_POLICY_REVIEW.md); exact staging proposal awaits approval. No staging, commit, push or adoption.

## Local shared baseline verified

Owner approved exact commit scope and command-local CRLF check. Local commit 1ca6a9603bd94488407aef1627a5338eab6bf3df records 90 approved paths, including 70 shared Framework files; all 260 tree entries match approved index, released Manager history check passed for two commits. [Commit review](TRACKED_INSTALLATION_COMMIT_REVIEW.md); actual clone and UP-07.05 adoption pending separate approvals. No push, new staging or migration.

## Actual tracked clone acceptance

Owner-approved actual clone of 1ca6a9603bd94488407aef1627a5338eab6bf3df passed 260/260 tracked file bytes, 70/70 shared hashes, local data isolation, offline integrity, trusted provenance and two-commit history verification. [Clone review](TRACKED_INSTALLATION_CLONE_REVIEW.md); UP-07.4 complete in same-host scope. UP-07.05 exact adoption scope awaits separate approval; no canonical records created.

## Actual incremental adoption

Owner separately approved the exact 30-file scope; current independent backup and restore verified. [UP-07.05 adoption review](INTERNAL_DOGFOODING_ADOPTION_REVIEW.md) records actual 9 PM and 11 RE drafts, authority cutover and required checks, plus optional Publisher priority blocker. Use canonical PM task state for the adopted work; UP-07.06 proposed only.
