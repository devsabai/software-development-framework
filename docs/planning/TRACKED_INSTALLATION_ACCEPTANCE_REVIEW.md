# UP-07.4 — Tracked Installation Candidate Acceptance Review

DEC-065 | 2026-12-01 | UP-07.4.01–.05 implemented and tested in approved source/disposable fixture scope. UP-07.4.06 local release and .07 actual target transition remain separately gated.

## Authorization and baseline

Owner approved the [tracked installation design](TRACKED_INSTALLATION_DESIGN.md), Manager candidate 0.7.0, portable format 0.3.0, GIT-T01–16, combined regression and local Git commits only in disposable fixtures. Origin fetch equal, ahead/behind 0/0, baseline main `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`, 14/14 prior checkpoint inputs matched; all seven existing local release versions verified. Original independent backup and restore-copy inventories unchanged. No real target mutation, dependency installation, commit, push, migration or public release.

## Implemented source scope

- manager/pilot.py: portable manifest/lock with strict canonical serialization, independently supplied trusted registry/manifest/archive/member and byte-profile checks; provenance vs offline integrity; exact identity and path/Manager/Git-bound plans; existing install/update transaction engine extended; explicit metadata-only portable-plan/portable-apply, exact journal/rehearsal/recovery; read-only Git preflight and git-check with bounded batch blob/index/history inspection, local-path exclusion and exact attributes/ignore rules.
- manager/manager.json: candidate 0.7.0, no Component payload changes. manager/README.md: actual supported candidate commands, compatibility, operator safety and local/shared policy. Existing release 0.6.0 remains the verified operator.
- tests/test_git_portability.py: 15 test groups using actual UP-06.5 extracted packages on disposable Windows targets; fixture local commits only. tests/test_project_agent.py: version expectation follows the selected Manager descriptor (historical release tests still use exact extracted versions). tests/run_tests.py: registered new suite.
- No actual .gitignore/.gitattributes/AGENTS.md/managed state changes. Proposed ignore policy is documented and tested in fixtures only.

Technical choices within approved design: retain legacy install/update behavior when no registry options are supplied; portable mode is explicit opt-in for fresh install or update, no implicit conversion. Multiple independently supplied stores supported, first selects new release; an existing portable lock binds its own anchor; legacy admission rejects conflicting identities. Current registry schema uses known component catalogue and 40-hex Git SHA-1 commit IDs. Shared format uniform regardless of Publishing. Git preflight checks current local index, working managed bytes, branch and cached upstream but never fetches; actual remote freshness remains operator gate. Git-check requires a complete staged/tracked shared set, root policies and explicit optional history range; no automatic Git hook, secret scanner, distributed coordination or arbitrary Git interception. Reviewed local style override remains untracked, not admitted to shared allowlist.

## Compatibility and migration classification

Current actual installed Manager 0.6.0 state format 0.2.0. Candidate reads legacy 0.1.0/0.2.0 and preserves supported legacy direct operations and recovery; old Manager rejects new 0.3.0. Portable writes require trusted registry, legacy-to-portable requires explicit dedicated metadata transition plan/apply. Metadata-only transition changes exact Manager-owned manifest/lock schema and identity representation, not payload version, configuration/style semantics, canonical record schema, directory layout or storage paths. Therefore no T06/T07/T08 transform is proposed in this scope; these gates remain unverified and enforced. This is an incompatible Manager-state transition, not a direct component update or generic migration admission. Metadata-specific reviewed release/transition evidence, independent full backup/restore, exact target plan and separate Owner authorization remain mandatory before real apply. Candidate fixture CLI does not authenticate those human decisions or independently verify whole-project backup approval. Retain prior Manager for prior transaction recovery; no downgrade.

## GIT-T01–16 acceptance

All rows pass in the stated Windows fixture scope; limitations are part of the accepted evidence, not a claim of general production or real-use acceptance.

| ID | Scenario | Observed evidence |
|---|---|---|
| GIT-T01 | Fresh portable installs | Core-only and four-component exact released packages; 68 payload hashes; state 0.3.0. |
| GIT-T02 | Deterministic shared metadata | Two paths, different package staging and consumer order; identical shared bytes/state; foreign approval rejected. |
| GIT-T03 | Exact tracked bytes | Local fixture commit, 70 shared files (68 payload + manifest/lock), autocrlf true; index/tree exact, local journals/workspace absent. |
| GIT-T04 | Clone without reinstallation | Original fixture stage removed before clone, no transaction root; offline integrity/provenance unverified vs trusted provenance verified; no writes. |
| GIT-T05 | Update after clone | Actual Core 0.2.1 to 0.2.2, unchanged PM/RE/Publishing payloads, records, AGENTS and local override. No portable Publishing version update in this snapshot; existing legacy regression covers runtime preflight. |
| GIT-T06 | Shared Git integration | Local fixture fetch/fast-forward to coherent new Core commit; original terminal journals unchanged; history and state verified. |
| GIT-T07 | Pending and foreign journals | Marker, missing-marker pending journal, malformed and foreign journal block; exact recovery preserves evidence. |
| GIT-T08 | Process interruption | 13 subcases: 7 component update (prepared/displacing/installing/committing/first metadata write/verified/committed), 6 metadata transition (marker published/prepared/committing/first metadata write/verified/committed). Approved rollback or finalize, retry; no physical power-cut claim. |
| GIT-T09 | Legacy compatibility | 0.1.0/0.2.0 status and direct legacy workflow retained; explicit transition; 0.6.0 rejects 0.3.0, portable write without trust blocked. |
| GIT-T10 | Metadata-only transition | Actual-shaped four-component legacy fixture, independent complete copy/restore inventory and Git HEAD; exact before/after hashes, all 68 payload files and prior journals retained; no record/layout/config transform. |
| GIT-T11 | Trust and tamper | Unknown release, package drift before/after approval, wrong registry anchor, modified archive, lock provenance, manifest/payload drift rejected; offline integrity distinction. |
| GIT-T12 | Git and local writer safety | Staged/managed drift, stale branch approval, divergent cached upstream, actual OS lock contention and partial index rejected. No distributed lock or automatic conflict resolution. |
| GIT-T13 | Paths/filters/EOL | Unsafe filter, alias path, unexpected managed directory/staging file, symlink or junction rejected; exact Git blobs preserved. |
| GIT-T14 | History isolation | Synthetic bad intermediate workspace commit (fixture only) detected despite clean tip; clone contains no local journal/workspace. |
| GIT-T15 | Installed draft workflow after clone | PM validate/publish/status succeeds in three formats; RE validate succeeds, required Mermaid example correctly blocked (incomplete-diagram, no promotion), original records unchanged. No real-use or required-diagram acceptance. |
| GIT-T16 | Combined regression and gate review | 107/107 unittest tests (including 15 portability groups), no skips/failures/errors, exit 0; conditional migration CLI gates unchanged. |

Combined test runner: `python -B tests/run_tests.py --combined --logs <new-local-log-directory>` with existing isolated Python 3.13.18 and AISDF_TEST_UP065_RELEASE_STORE pointing to the verified local store. Start 2026-12-01T16:34:30.737291+00:00, finish 2026-12-01T16:41:18.597711+00:00. 107 tests, 407.072 seconds, OK, exit 0, 0 failed, 0 skipped. Final combined run includes the hardened byte-profile, history compatibility, branch binding and unknown-release tests. Earlier focused runs passed, not added to the 107 count. A tool replay/return encountered existing log directory and FileExistsError while the original foreground runner was still active; inspected process and preserved the original log, did not overwrite or restart it, observed completed summary/EXIT 0. No test failure from this tooling issue. Structured evidence: [TRACKED_INSTALLATION_ACCEPTANCE_EVIDENCE.json](TRACKED_INSTALLATION_ACCEPTANCE_EVIDENCE.json). Raw local log retained in disposable work area; durable evidence does not require workspace.

Source candidate aggregate payload digest (same canonical file-map algorithm as release identity): `5ca869c5ac602330cce46cd41ea5e6f0ae77608893f503271279db118a2a2713`. Not a release archive digest or signed release. Candidate file hashes in evidence. No source commit, tag, archive, registry or prior release changed.

## Actual Project preservation and remaining gates

Real installed state verified by the extracted Manager 0.6.0: `cd49da8eecd224546f1ca7f8b1da4e8d6474e1a12e2182b62a0f62226713b43a`; all 96 existing .framework files and directory paths preserved byte-for-byte, including 68 payload files, manifest, lock and transaction evidence. Source baseline outside authorized changes, original backup/restore and release store unchanged. No documents root or adoption created. Existing installed Publishing runtime's optional Mermaid mismatch remains; development-source Mermaid/browser tests passed separately, not proof of installed runtime capability.

One Windows host only; path relocation proven, second-machine/OS acceptance not run. No real distributed concurrency, power-cut/storage failure, general secret scanning, signed release trust, real domain workflow or complete visual QA claim. Portable Publishing update with another actual released version not available in current UP-06.5 snapshot; existing legacy runtime-preflight and component regression remain passing, exact future portable Publishing transition requires applicable review. No real Git sharing until compatible portable state and approved local-data policy are applied and checked.

UP-07.4.06 next: seek explicit authorization to commit only reviewed source/planning changes, create immutable Manager 0.7.0 local candidate tag and new verified local release snapshot retaining all seven historical identities; verify exact package and released-Manager smoke/regression before any target proposal. UP-07.4.07 separate: plan actual legacy->portable metadata transition only using verified new Manager, approve independent pre-transition backup/restore and exact transition digest; no implicit apply or commit of installed files. UP-07.05 remains blocked until portability and adoption approvals. UP-07.1 and UP-08–10 unchanged.

## Subsequent local release

UP-07.4.06 completed with verified Manager 0.7.0 and 15/15 extracted-package portability tests. See [release review and exact transition proposal](TRACKED_INSTALLATION_RELEASE_REVIEW.md); source regression evidence above remains historical. No real transition or installed staging authorized.
