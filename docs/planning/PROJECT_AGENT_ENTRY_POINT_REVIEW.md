# UP-06.4 — Project Agent Entry Point & Component Management Review

DEC-062 | Development and released-package CLI acceptance | Local release candidate verified

Owner authorized the proposed UP-06.4.01–07. Scope is a new independent Manager 0.6.0 development candidate. Core 0.2.1, PM/RE 0.1.1, Publishing 0.11.0 and all prior local release identities remain unchanged. No real Project installation, external host onboarding, public release, migration gate waiver or automatic adoption.

| Work item | Evidence/status |
|---|---|
| UP-06.4.01 | Owner-approved direction: root AGENTS.md, Project ownership, preserved collisions, separate reviewed adoption. DEC-062. |
| UP-06.4.02 | Portable template; embedded exact bytes in Manager pilot.py (project-agent-v1); no additional package payload file. |
| UP-06.4.03 | Fresh Core plan binds agentEntryPoint creation/absence/hash or existing paths/hashes, explicit metadataWrites; plan read-only. |
| UP-06.4.04 | Journaled candidate/absence, restore rehearsal, exclusive hard-link creation from independent staged inode, rollback and committed-finalize verification; conflict stops recovery. |
| UP-06.4.05 | Disposable fresh/existing/alias/drift/no-op/optional installation, interrupted transaction and recovery tests. |
| UP-06.4.06 | Verified historical packages with development and released Manager CLI status/plan/apply/recover; registry verification/extraction. No real LLM or automatic host discovery tested. |
| UP-06.4.07 | Completed local release: source commit, annotated tag, new verified ZIP/registry, historical identity comparison, extracted Manager tests and updated guide. |

## Contract and operational boundary

Root creation is a bounded new write on fresh Core install only; it is not a configuration/artifact/layout migration or a direct update of existing Project data. Existing root agent.md/agents.md case-insensitive names are preserved (regular files only; unsafe conflicting paths block). Existing instruction content is not interpreted by Manager. No merge or automatic adoption on no-op, update or optional installs. For previously installed Projects or existing entry points, use the separately reviewed manual Project-owned adoption procedure in [Agent design](PROJECT_AGENT_ENTRY_POINT_PROPOSAL.md). No automated adoption CLI. After creation the file is Project-owned, mutable and not part of managed Core lock hashes. Status is informational, not validation of instruction semantics.

The approved plan binds template ID, bytes hash, expected absence, Project and package identity. Before-slot absence and after-slot hash are verified, including during rehearsal. Exclusive create uses a separately staged inode; never overwrite an existing path. Recovery accepts only exact allowed before/after observations; changed contents or aliases block and preserve evidence. This is single-writer process-crash scope, not hostile concurrency or hardware power-loss assurance. Identical externally recreated bytes cannot be distinguished by hash alone. Keep the exact Manager used for any pending recovery; 0.5.1 cannot recover the expanded prepared journal scope. No state format change; tested legacy Manager status after successful install.

Agent instructions support natural-language status, registry listing, compatibility and installation/update/recovery planning, then approved application through existing CLI. They are not a natural-language command interpreter or automatic agent runtime. External trusted Manager, registry anchor, real permissions and explicit approvals remain necessary. Unsupported remove/downgrade/migrations remain blocked.

## Observed tests

Windows / isolated Python 3.13 environment:

- test_project_agent.py: 8/8 passed (final run 8.399s); actual historical snapshot verified/extracted, development Manager 0.6.0 CLI installed Core then RE/PM/Publishing in a disposable Project, exact Agent template bytes, manifest/status, journal and restore rehearsal verified, unrelated application bytes preserved, no records or Manager installed. Existing AGENTS.md, agent.md, Agents.MD preserved byte-for-byte; invalid directory conflict and stale approval blocked. Customized entry point preserved on no-op and optional installs. Old Manager installation with absent entry point stays absent. Real process exits after exclusive link and at prepared/committed checkpoints; rollback/finalize verified. Manual edit blocks recovery. Fixture approvals only.
- test_pilot.py: 12/12 passed (1.432s).
- test_upgrade_recovery.py: 7/7 passed (15.690s).
- test_conditional_release_gates.py: 2/2 passed (final run 3.764s); existing direct update/no-op works and T06/T07/T08 CLI gates remain closed. Earlier basic/recovery tests preceded the final status-only hardening. No full combined regression or new ARC-008 matrix.
### 2026-12-01 continuation verification

Reopened the existing uncommitted Manager 0.6.0 implementation at c7d62e7 and verified the actual UP-06.2 release store. Added `test_direct_upgrade_preserves_custom_agent` to the Agent suite: installs a historical PM 0.1.0 Git fixture, upgrades to verified PM 0.1.1 from the retained release ZIP, checks the plan has no Agent write and asserts customized AGENTS.md and application bytes are unchanged. Historical Git fixture is not a declared release. No Manager payload changes in this continuation.

- `test_project_agent.py`: 9/9 passed (10.495s), using the actual retained release snapshot and development Manager.
- `test_pilot.py`: 12/12 passed (1.984s).
- `test_conditional_release_gates.py`: 2/2 passed (4.413s).
- `test_upgrade_recovery.py`: 7/7 passed (16.875s).
- Total: 30/30 targeted tests, no skips. Full combined regression, extracted Manager 0.6.0, real AI workflow and immutable candidate remain pending.

- Initial Agent test run failed before invoking Manager because the editing script reused its own path variable and deleted pilot.py. Original was restored from Git and changes reapplied with an isolated script namespace; subsequent tests passed. No prior user edits lost.

## Historical pre-release preparation (UP-06.4.07)

Provisional all-LF Manager 0.6.0 aggregate payload SHA-256 from the reviewed development files:
`3f1cceacffb691afbf62890c1c57c7fd3c72ac36c2a72c5a731257b407151254`.
Template SHA-256:
`6f5ecb0995cb3cd0a884a77a6de5f69db0f123870d4e80d8889b7867917ccf51`.

These are development-byte digests, NOT committed-source or released-package evidence. Before build, explicitly authorize and create a source commit, verify these digests against its exact LF blobs, review independent Manager 0.6.0 transition and tag manager/v0.6.0. Retain the five exact original input entries unchanged; add a sixth Manager entry with that full commit, source manager, descriptor manager.json, all five Manager paths in lfPaths (README.md, manager.json, migrations.py, pilot.py, style_contract.py), expected digest above, and tag. Use a new reviewed input file and new reserved snapshot path (e.g. releases/storage/local-pilot-up06.4); never overwrite existing input/registry or release store. Build with the trusted release tool; compare against prior trusted registry identities, record new independently reviewed registry anchor, manifest and catalogue, verify/extract the new Manager, rerun test_project_agent.py with AISDF_TEST_AGENT_MANAGER pointing at its extracted pilot.py and verified historical Component packages. Retain exact output evidence. Create annotated local tag only for the exact approved source commit; no public push/release. Update install guide, prompts, bootstrap and README to the new verified candidate only after release validation.

## Local release closure — 2026-12-01

Owner explicitly authorized the UP-06.4 source commit and local release, with no push or actual Project installation. Source commit `7f50fa889a8461257ae69e62a04b78bd1f836fdf` contains 14 scoped files. Annotated, unsigned `manager/v0.6.0` resolves to that commit. All five Manager Git blobs are LF and match the approved development aggregate digest; template commit bytes match the recorded hash. The new snapshot has six exact versions, retaining the original five registry entries, ZIPs and manifests byte-for-byte. Original registry anchor remains unchanged. The new anchor was derived after verifying committed source identity and comparing all prior entries; it is a reviewed local integrity anchor, not an independent publisher signature.

- Store: `releases/storage/local-pilot-up06.4/` (ignored, untracked). New input, registry and anchor: [input](../../releases/LOCAL_PILOT_UP06_4_INPUT.json), [registry](../../releases/LOCAL_PILOT_UP06_4_REGISTRY.json), [anchor](../../releases/LOCAL_PILOT_UP06_4_REGISTRY.sha256). [Manager release manifest](../../releases/manifests/manager/0.6.0/release.json).
- Registry SHA-256: `9dae4b5b33c1e9a5324813f50ce18745ccdd3be3623b106422c2c4272be3ab94`.
- Manager ZIP SHA-256: `ec26128d532f5d31733b7b067d5b0a73a2e0dfb50c027be84c88f60129f0e48a`.
- Manager release manifest SHA-256: `e7c0be768b7b3a4629e100e3fa897be8404f441d6e5cfd62bea7dd7b5efd67f1`.
- Extracted Manager 0.6.0 Agent suite: 9/9 passed (10.361s, no skips), verified original Component packages. Raw log retained under `%TEMP%/aisdf-up064-release-cg0q64bc/agent-tests.log`.
- Updated external pilot guide test: 1/1 passed (5.345s), using the actual new snapshot; independent temporary rebuild from reviewed input reproduced the same registry SHA-256 and passed the walkthrough again (1/1, 12.901s); four selected installs, exact AGENTS.md bytes and four restore rehearsals, one PM draft recipe in HTML/XLSX/DOCX, portal/history, original application/docs/settings unchanged.
- README, bootstrap, installation guide, starter prompts, release guide, Decision Register, Roadmap and readiness now point to the new candidate. Prior release records and source-repository AGENTS.md preserved. Manager payload is not edited after tag creation.

UP-06.4.01–07 complete in bounded local release scope. UP-07/07.1 remain pending separate target/scope/backup and exact-plan approval. UP-08–10 remain applicable; no full combined regression, live AI workflow, manual PowerShell validation, public release/signatures, hardware power-loss or concurrent writer assurance. Actual Project adoption and public push remain unauthorized.
