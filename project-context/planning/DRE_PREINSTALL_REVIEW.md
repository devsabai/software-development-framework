# DEC-072 — versioned pre-install candidate review

2026-12-05. Owner directed completion of DEC-072 preparation up to the installation gate, retaining deferred Python engine development. The repository requires separate explicit Commit, Release, and actual Install authorization (AGENTS.md). Earlier DEC-071 commit/release authority does not silently extend to DEC-072. The work here is source and disposable acceptance; no actual source commit, release ref, install, runtime relocation or push.

## Versioned composition and historical identity

| Component | Current controlled V3 | V4 candidate | New payload files |
|---|---|---|---:|
| Manager | 0.12.0 | 0.12.1 | 22 |
| Core | 0.3.1 | unchanged | 0 |
| Project Management | 0.1.3 | unchanged | 0 |
| Requirement Engineering | 0.1.3 | unchanged | 0 |
| Document Publishing | 0.11.2 | 0.12.0 | 24 |

The new [versioned composer](../../candidates/dre/versioned.py) verifies exact prior V3 release before composing changed components. It checks that the historical source composition reproduces the admitted 0.12.0 Manager and 0.11.2 Publishing bytes, then applies DEC-072 overlays under new version identities. Publishing retains Core compatibility >=0.3.1 <0.3.2 and declares directFrom 0.11.1/0.11.2 with no artifact transform. Manager transition target admits the new Publishing and Manager versions. The independently authenticated launcher and Manager historical registry reader support V4. The new [V4 verifier](../../candidates/dre/distribution_v4_fragment.py) retains all 21 earlier release identities and the exact V3 catalogue/registry as historical bytes; it admits only the two new identities. Historical V2/V3 readers stay unchanged.

The builder requires the actual exact Git commit and independently reviewed composition inventory hash. Every required source input must match the committed regular Git blob, checked before and after composition. It refuses changed working input; it does not create a Git commit, source tag or distribution ref. The prepared candidate tree still needs a reviewed exact distribution commit with V3 as parent, independent anchors and exact-release acceptance.

Local ignored review snapshot: .workspace/work/dre-preinstall-review-r1/ (composed changed packages, inventory.json, verifier, launcher, review.json). 46 new payload files. Exact hashes:

- Inventory: 92289e765cd2a4f2527bbaf20a0bd32187892ce8f7e4f14d8dae7728e88f3f21
- V4 verifier: aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb
- Independent launcher: 7cc7d524a231bb68ad216a0a5f202b79494289c00225139e18176bb87e79eb50

These are reviewed source-candidate digests, not final source/distribution release pins. Source HEAD remains 6c79a0d51124d8d1ec3f05ea72e18eb89df9602d; local distribution e11ce044424d6eea8d373cb67d66b9caf6610b48; remote main observed ff4aebc80f1dff0f18c9763318903fc0b20c9f55. No existing tag changes.

## Acceptance

- `tests/test_dre_versioned.py`: 2/2 passed in 119.025s on Linux with exact historical V3 release and the previous verified protected AISDF backup. A disposable source commit and V4 distribution commit were created exclusively in temporary repositories. Dirty source input was rejected before output creation; V4 verified 23 identities, all 21 old payloads exactly preserved, new descriptor/compatibility checked. Fresh prepared V4 Manager was independently authenticated; migration plan, apply and rollback succeeded on an exact historical snapshot containing the original 12 Node executable symlinks. No runtime relocation: exact post-rollback whole-scope inventory equality including regular runtime hashes and link text.
- `tests/test_dre_candidate.py`: 9/9 passed (default Python with no Node probe/fallback, explicit Node adapter selection, PM non-diagram output, RE required diagram pending/non-promotion, provenance freshness, narrow Node link policy and backup equality, fail-closed outside allowed role).
- `tests/test_shared_output_review.py`: 5/5 passed (existing source regression). Total 16 distinct tests passed, no failures/skips in these runs. This is not full platform acceptance or the final committed release acceptance.
- Actual Project read-only inventory under the candidate policy accepts the same 12 npm links; the entire runtime subtree matches the previous external backup exactly. Actual legacy state digest remains 5092ce56c3f00996b0309e257563202dc0e1439fcdbf6887b848393df7dac4a2 (historical readiness ready). The released 0.12.0 Manager still rejects the links; do not run it to migrate the actual Project.

Python drawing implementation remains deferred. Required diagram recipes remain incomplete/not-promoted on Python default until a renderer is developed. Node explicit backend is retained; actual browser/Windows rendering acceptance remains deferred. Persistent shared/personal renderer config schema is not yet integrated; explicit CLI selection, Python default per invocation and generation provenance are supported. No automatic fallback/installation. The narrow POSIX ignored legacy npm .bin exception does not extend to other project or managed paths. Actual user-owned Node runtime stays unchanged.

## Remaining pre-install operations

1. Explicitly authorize DEC-072 local source commit and new controlled local release (no push, no actual install). Review/stage only the DEC-072 files, run staged diff check and compare recomposed inventory to the reviewed digest. The prior DEC-071 release authorization is not reused.
2. Use `candidates/dre/versioned.py` with `--old-verifier`, `--old-store`, exact `--source-commit`, a new protected external `--destination` and `--expected-inventory` digest above. Independently check the resulting tree and exact V4 distribution commit, preserving V3 parent and old tags. Create new tags only after bounded exact-release acceptance; record approved pins. Rerun exact final-release fresh setup, trusted launch, Python selection/pending, Node inventory, migration/recovery and post-install Git index review in disposable scope. Do not substitute test fixture commit IDs for actual release pins.
3. Reconcile source and actual installed state. Recreate and verify a fresh protected operator-compatible independent backup (including Git metadata, changed source, canonical records, Node links and targets, retained historical evidence; exclude volatile workspace but include personal config). Previous protected backup remains retained and restore-verified, but is stale for new source/ref changes. Same-filesystem rollback protection does not establish offsite resilience. Use the new authenticated Manager inventory and compare backup/live, perform isolated restore verification. No runtime relocation needed if new policy and fresh actual inventory pass.
4. Prepare independently verified external release and final target-specific handoff, preserving source-development AGENTS section and existing Git policy except approved changes. Bind exact V4 identities in proposed framework profile. Generate actual plan only against final release, unchanged actual target and fresh independent backup. Require no actual migration or shared Git staging until approved. Retain old and new evidence.
5. Stop before actual Install. Require separate exact plan digest approval. Windows/browser and new Python rendering features remain outside this controlled Linux adoption scope; no global T06/T07/T08 waiver, full cross-host or exhaustive crash acceptance claim.

See [DEC-072 architecture](../architecture/DIAGRAM_RENDERER_ARCHITECTURE.md) and [previous source review](DRE_SOURCE_PROGRESS.md). The pre-install technical candidate is advanced; actual install-ready is not yet claimed because final committed V4 release, current backup and actual plan are missing.
