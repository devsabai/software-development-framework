# Manager 0.11.0 — Controlled local Linux release and actual adoption

DEC-070 | 2026-12-05 | Owner-authorized local scope; no public release or Windows claim.

## Exact release identities

| Item | Verified identity |
|---|---|
| Manager source commit / local tag manager/v0.11.0 | `881666e43bfd627de2f7bf3164b96b503d616df5` |
| Local distribution branch commit | `e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2` |
| Previous distribution parent (retained) | `d992653c5a77282c8563feb301283fbae3b0a745` |
| V2 catalogue SHA-256 | `1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600` |
| Primary registry SHA-256 | `27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51` |
| PC-05 registry SHA-256 | `e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624` |
| UP-07.4 registry SHA-256 | `07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0` |
| Manager manifest SHA-256 | `ed8a1c6864192b70b9d1f08c7710706ee3dd69a6227eea6578fa043232490dbd` |
| Manager payload digest | `0d18d385e7f0baad3438f658312fe493dac1be46ce826727b80c7f4086abb695` |
| Exact verifier SHA-256 | `f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12` |

The source commit freezes the tested Manager payload. Distribution is a local Git commit retaining all prior identities, with 229 regular-file entries and 16 identities; V1 remains verified. Local source tag and distribution branch created; no push, public release, new component migration, or bootstrap promotion. Local author was `AISDF Local Automation <aisdf-local-agent@localhost>` for command scope only because this clone had no configured Git identity. No global Git configuration changed.

## Linux acceptance and scope

- Scoped Linux Manager regression: 23 suites, 238 passed and 2 skipped, followed by the previously skipped external-runtime metadata case passing (239 passed across those scopes; Windows junction case not run). All seven Git-native cases, three PC-05 pilot cases and fifteen Git portability cases passed. No Windows regression or full Framework release acceptance claimed.
- Source and exact release verification: 12 Manager files match the release blobs; disposable clone status ready, Context validated, Git check 79 shared paths and all four component no-ops verified. All 382 tracked files preserved in disposable clone.
- Actual approved Linux clone `/home/sarankon/serena/project/software-development-framework`: verified `managedIntegrity`, `gitReleaseIntegrity`, `provenance=verified-local-release`, `context=pass`, `recovery=none-observed`, `readiness=ready`; public Context validation passed, `git-check` verified 79 shared paths. Native no-replace, replace, lock, sync and cleanup capability probe passed on the real host separately. Actual tracked-file SHA-256 inventory 382/382 unchanged before the authorized profile/governance handoff edits. Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1, Context origin, portable lock, canonical records and installed payload remain unchanged. No component apply or migration on actual target.
- Independent backup waived specifically for this Manager change by Owner. No local pending markers/journals observed. New `.framework-manager/recovery/` is a distinct Linux clone-local recovery scope, not a replacement or copy of the original Windows PC-06 recovery store. Prior 0.10 operator and store retained. Historical recovery on other hosts remains tied to original evidence; do not infer global recovery clearance.
- Python 3.13.15 and eight exact pinned dependencies isolated under `.workspace/runtime/m11-publishing/`; Node 24.20.0 isolated under `.workspace/runtime/m11-node/`; 141 locked npm packages with install scripts disabled. System Python 3.14.4 and Node 22.23.2 unchanged. Publishing style and draft workflow regressions passed. Existing Chromium 145.0.7632.6 fails to launch due to no usable sandbox; full browser publishing/RE diagram generation acceptance blocked, no sandbox or OS policy bypass. Do not equate Manager readiness with browser publication readiness.

## Evidence and handoff

Local `AWR-002`, `.framework-manager/verification/011/` (exact identity, status, Context, Git check, preservation), `.framework-manager/plans/linux-011-adoption.txt`, and `.workspace/work/m11-controlled-release/acceptance/` retain observed evidence. Reverify exact local store and operator before work; see [Framework Profile](../framework-profile.md). The approved actual Linux Manager readiness prerequisite for UP-07.06 is satisfied; canonical PM tasks remain unchanged and domain work still requires its own authorized scope. Windows regression, browser Publishing, public release and external pilot gates remain open.
