# Manager 0.9.0 — Project-local pilot readiness review

Owner-authorized development for Clinic One retry. Baseline 0b2eadc8055d4f83a372307020ff913512b2e534; working source changes not yet committed. Scope: Windows controlled pilot, no production acceptance or real Clinic One writes.

## Implementation

- Exact Project-local versioned operator and role paths; validate every path component and reject case aliases, symlinks/reparse points.
- Require explicit root Git ignore policy and entire operational directory ignored; reject tracked management files. Retain original release and Context bundle identities.
- Additional Manager-only Context index policy prevents management data references without altering Core 0.3.0 validator bytes or pins. Preserve separate exact approvals, affected-byte backups, restore rehearsal, journals and recovery.
- README and Bootstrap route new installations solely to local preparation and exact approved 0.9 release. Historical 0.8 external instructions are not a new-install fallback.
- Adapt disposable legacy CLI fixture resource paths and add direct Project-local pilot tests with actual accepted PC-05 component packages. Test operator is source-only, not a released Manager.

## Observed focused verification

| Suite | Methods | Result |
|---|---:|---|
| Agent entry point | 9 | Pass |
| Conditional migration gates | 2 | Pass |
| Context acceptance | 12 | Pass |
| Context candidates (Publishing interpreter) | 12 | Pass |
| Context CLI | 9 | Pass |
| Context gate | 14 | Pass |
| Context operations | 16 | Pass |
| Context transaction | 25 | Pass |
| Managed coordination | 17 | Pass |
| New Project-local pilot | 3 | Pass |
| Git Portability T10 and T11 (focused) | 2 | Pass |
| Total distinct methods | 121 | Focused pass, not full regression |

Persistent suite logs in ignored .workspace/work/090-*; no test success inferred from an incomplete log. Some legacy-focused suites preceded the final additional Context-index checks; the final Context and local pilot suites ran after those changes. All three local pilot methods used the verified original PC-05 component bytes, not a released 0.9 operator. Mode 01 validates Context without newly installing Core/AGENTS. Mode 02 independently installs all four selected components into a disposable Git Project, ready status, local transaction restore rehearsals, no sibling writes observed, original application bytes preserved, shared Git check and repeat no-op. Process interruption at prepared plus missing common/inner markers detected; exact recovery digest restored preinstall state and retry passed. Local role/case/ignore policy rejection tested. No general filesystem sandbox or physical power-loss guarantee.

## Remaining release gates

1. Full regression across all suites, including remaining Git Portability and Publishing tests; review any failures/skip. Confirm source and diff checks.
2. Separate Owner authorization for exact source freeze/commit and candidate package build; never package modified bytes under historical release identities. Prepare new Manager 0.9.0 input from the exact approved commit using all-LF payload and existing PC-05 historical entries. Reuse exact existing Core 0.3.0, PM/RE 0.1.2 and Publishing 0.11.1; preserve old registry/manifest/archive identities and trust for prior installations.
3. Verify complete candidate snapshot and extract exact 0.9 operator and selected packages. Run both modes, recovery and Git policy from the extracted operator, not source. Record registry anchor, verifier digest, transport bytes/size/SHA-256 and exact scope; independent Owner acceptance of these identities required.
4. Separate approval for tag, push and controlled GitHub pre-release distribution. Verify actual anonymous remote download and exact hashes. Update Bootstrap/README release gate only when verified release available; do not invent URL or approved digest.
5. Clinic One pilot performed by Owner with AI in Clinic One session, separate target/backup/scope and exact plans. Preserve external pilot evidence; no migration or deletion of old journals. Internal dogfooding operator adoption remains separate.

Historical checkpoint state: improved source candidate with focused evidence; not installation-ready for a real target at that checkpoint. Superseded for release readiness by [Manager 0.9.0 controlled pre-release review](PROJECT_LOCAL_MANAGER_090_RELEASE_REVIEW.md); this earlier evidence does not itself authorize installation.
