# Manager 0.11.0 — Cross-platform and historical Git trust

DEC-070 | Controlled local Linux Manager release and actual adoption accepted; no public or Windows release.

## Scope and sequence

| Step | Scope | Gate |
|---|---|---|
| M11-01 | Design: Windows/Linux native publication, V2 exact historical trust | Owner approved direction |
| M11-02–03 | Platform adapter and transaction integration | Native conflict, concurrency, capability denial, process interruption and recovery |
| M11-04–05 | Historical registry resolution and V2 builder/verifier | Exact old rows, old 0.10 identity, no rebinding, V1 verification, tamper rejection |
| M11-06 | Source and disposable exact-Git acceptance | Actual Linux tests; actual Windows regression before a dual-platform claim |
| M11-07 | Freeze exact source and release candidate | Separate reviewed source commit, catalogue, verifier and payload identities |
| M11-08 | Controlled distribution | Separate distribution and remote publication approval if applicable |
| M11-09–10 | Actual target adoption and handoff | Target-specific backup/exception, recovery scope, trusted status, Context, Git policy and preserved bytes |

Linux clone 0.10 evidence: local AWR-001 and verification log; 214 Git files, 15 identities, 11 operator files and 77 installed payload files verified. PC-E08 Windows-only no-replace and PC-E03 missing historical PC-05 trust prevented adoption. Do not alter historical evidence. Keep Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1, portable format 0.3.0 and Context contract 0.1.0 unchanged. See [architecture](../architecture/GIT_NATIVE_DISTRIBUTION.md). Preserve affected-byte backup/restore rehearsal, exact plan/digest, no links, root scope, existing journal policy and migration release gates. Unsupported host/capability stops before new operation journals. No automatic activation, runtime provisioning, commit or push. Independent backup waiver for the previous 0.10 attempt does not waive this operation's technical gates.

## Linux engineering acceptance (2026-12-05)

Observed source and disposable exact-Git tests on Linux/ext4 with Python 3.14.4; current candidate, not an actual installed release. Native probe on the actual host passed; platform tests, Context trust/transactions, managed coordination and public CLI, Git-native full setup/drift, historical PC-05 pin verification, capability denial/staging abort, unsafe Git tree and tamper rejection passed. Candidate inventory/bridges: one Publishing Python 3.13 environment skip, not a pass. Further exact candidate and regression evidence is required; Windows has not been rerun. Do not promote bootstrap or Framework Profile/AGENTS until approved release/adoption. Canonical PM/RE records and TSK states remain unchanged.

### Exact Linux clone engineering evidence

A disposable clone of the actual AISDF baseline `2b056a9a2107efb11e745a1df72219b5dceb022c` with its historical PC-05 lock and Context was verified using a separately built and materialized V2 Git fixture (not the real source branch or released operator). First attempt verified status/Context/Git but exposed same-version no-op anchor mismatch. The candidate now independently admits the exact candidate against primary and original historical pins, checks all remaining identity fields are equal, and retains the original portable entry. All four same-version no-ops passed in the historical fixture. Second exact clone run passed: 16 identities, 229 distribution files; managedIntegrity and gitReleaseIntegrity verified, provenance verified-local-release, context pass, recovery none-observed, readiness ready, git-check 79 shared paths, Core plan/apply no-op, 379 tracked file hashes unchanged. Read-only status does not assess write capability; actual native Linux setup, conflict, concurrency, capability denial and recovery tests separately passed. State digest 5092ce56c3f00996b0309e257563202dc0e1439fcdbf6887b848393df7dac4a2.

Local disposable evidence: AWR-002 and `.workspace/work/m11-exact-candidate-r2/` (candidate source 542e15ce46cee5e6d528e11afa16be522fcedea8, distribution e0aa46955be3393aa539b0135b582f3deb23a3e4, catalogue SHA-256 ade740f70acc637b096a451f8a70d19c210f3ad668fcdf7bb01042041f0e8db6). These are fixture-only identities, not release pins. The source working tree is uncommitted; current bootstrap, live Framework Profile and AGENTS remain at their original released guidance. No actual target upgrade or release publication.

### Regression residuals

Focused runs (across engineering checkpoints): 4 native tests, 13 Context trust, 25 Context transaction, 17 managed coordination, 9 public Context CLI, 7 Git-native cases including historical no-op (rerun after fix), 16 Context operations, 14 Context gate, 2 conditional migration gates and 9 Agent tests passed in observed scopes. Candidate inventory/bridge suite 11 pass and 1 skipped for Publishing Python 3.13. Extended upgrade 10 pass and 1 error (Publishing rejects Python 3.14.4); Git portability 14 pass and 1 failure (installed draft publishing workflow lacks openpyxl). These are actual environment blockers, not waived acceptance or a final combined frozen regression. Windows regression not run. Separate authorization for isolated Publishing runtime provisioning, source commit/release and actual Linux target adoption; no remote push or live install performed. Linux-controlled local release may be considered separately from dual-platform/public acceptance, subject to Owner decision and applicable backup/recovery gates.

### Controlled Linux release scope and source acceptance (2026-12-05)

Owner separately authorized isolated Publishing runtime provisioning, local source commit and controlled local Manager 0.11.0 release, and adoption on this AISDF Linux clone. Independent backup waived only for this Manager change. No push/publication/migration; no Windows claim.

Python 3.13.15 isolated environment, all eight exact pinned Python dependencies, Node 24.20.0 isolated distribution (official SHA-256 matched), and 141 locked npm packages installed without scripts. Existing Chromium 145.0.7632.6 reports no usable browser sandbox; no security-policy change or sandbox bypass. Manager/release/Context and non-browser integration regression: 23 suites, 238 pass and 2 skips, followed by the previously skipped external runtime metadata case passing, leaving Windows junction coverage not run. Git-native suite 7/7, PC05 pilot 3/3, Git portability 15/15, extended upgrade 11/11, candidate compatibility 12/12. Full Publishing suite initially had 19 passes, 2 errors, 2 browser skips; real-browser follow-up failed due to host sandbox restrictions, including RE diagram-dependent publication. Browser Publishing acceptance and Windows regression remain open; no full Framework or dual-platform release claim. The current Owner-approved controlled local release is bounded to Manager on Linux, not browser-based Publishing. No new Publishing version or changed dependency contract.

Manager payload SHA-256 aggregate `0d18d385e7f0baad3438f658312fe493dac1be46ce826727b80c7f4086abb695` matches the passed r2 exact candidate. Source acceptance within the scoped Linux Manager gate permits freeze; exact committed source/distribution verification and real target adoption remain separate steps. Full regression and browser security exceptions are not marked passed.

### Controlled local Linux closure

M11-07–10 completed within the Owner-approved local Linux Manager scope; actual verified target ready, exact local source tag/distribution retained, profile and Agent routing handed off. See [release and adoption evidence](MANAGER_011_LINUX_RELEASE_REVIEW.md). No public bootstrap promotion. Windows and browser Publishing acceptance remain open.
