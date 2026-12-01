# UP-07.4.06 — Verified Local Manager Release and Transition Proposal

DEC-065 | 2026-12-01 | UP-07.4.06 complete in local release scope; UP-07.4.07 actual metadata transition and Git tracking remain separately gated.

## Authorized source and verified release

Owner authorized origin fetch, scoped source/tests/planning commit, local tag, new snapshot preserving all seven identities, extracted Manager tests and read-only exact plan. Fetch succeeded, main and origin/main equal at `1a8230cf8c25e76dffe9f1a9600b397abe21af6d` before commit (0/0). All 22 prior checkpoint hashes and approved candidate digest matched; original independent backup/restore and prior combined test log digest verified. Exact 15-path staging/commit checked against working SHA-256 and committed Git blob bytes. Commit `5534d5f8cf729b6128f7c7d3e287c057563fb966`, annotated unsigned local tag `manager/v0.7.0` at that commit. Ahead 1/behind 0 against fetched origin; no pull/push.

New snapshot `releases/storage/local-pilot-up074/`; eight entries verified. Seven prior registry rows and 14 prior ZIP/manifest files are byte-identical to UP-06.5. Manager 0.7.0 payload digest `5ca869c5ac602330cce46cd41ea5e6f0ae77608893f503271279db118a2a2713`, archive SHA-256 `baa5ecf3c0872df3bca8057db4939d5b9c0da5e7a70f8d50c40bc724035f7846`, manifest SHA-256 `e484975b3f27a100cc9f5ef28f9b17be0eab7a8f753822a112380cdec40c225b`, registry SHA-256 `07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0`. Exact [build input](../../releases/LOCAL_PILOT_UP074_INPUT.json), [registry](../../releases/LOCAL_PILOT_UP074_REGISTRY.json), [anchor](../../releases/LOCAL_PILOT_UP074_REGISTRY.sha256), [Manager manifest](../../releases/manifests/manager/0.7.0/release.json). Seven selected package directories extracted and verified in disjoint external staging, including Manager 0.7.0 and legacy 0.6.0. Retain original package/staging and current backup; no changes to historical release bytes. The historical UP-06.5 guide remains pinned to Manager 0.6.0; new portable workflow uses 0.7.0, not an automatic update to all consuming Projects. Frozen packaged Manager README describes its pre-release development context; this reviewed release evidence establishes actual release status without modifying the package.

## Released-package acceptance

GIT-T01–T15 executed using the actual extracted Manager 0.7.0, eight-entry trusted registry, verified immutable extracted packages, and original committed test methods. Four groups: 4+3+3+5, 15/15 pass, 0 failures/errors/skips. Initial historical test setup asserted exactly seven entries and stopped before any test; adjusted only the local harness setup to verify eight entries, without editing committed tests, criteria or package bytes. GIT-T08 includes 13 interruption/recovery subcases. PM draft publication after clone passes; RE required Mermaid example safely blocks with no promotion. Prior GIT-T16 combined 107/107 development/source test execution remains separate, not a second full combined run of the extracted Manager. No cross-machine, cross-platform or real domain acceptance. Structured [release evidence](TRACKED_INSTALLATION_RELEASE_EVIDENCE.json) contains log hashes, exact source/file hashes and identities; no canonical dependency on workspace.

## Actual target and exact portable transition proposal (NOT APPLIED)

Actual Framework Project root: `${PROJECT_ROOT}`. Released Manager 0.7.0 status confirms same four legacy installed components and state digest. All 96 existing managed files and directory paths unchanged; all 68 payload files remain unchanged. Existing .gitignore/.gitattributes, AGENTS.md, backup and journals preserved. No documents root, no real migration.

Use verified extracted external Manager at `<verified-external-stage>/manager-0.7.0/pilot.py` with the new snapshot and independently reviewed registry anchor. Exact portable-plan generated twice identically. Action portable-transition, Manager-owned incompatible metadata only; 0.2.0 -> 0.3.0; no component update, directory swap or declared migration. Two metadata writes plus new local transaction evidence. T06/T07/T08 remain blocked. Plan binds full Git HEAD, cached upstream, policy hashes, before/after metadata, release identities and Manager bytes. Current Git ahead 1/behind 0; actual fetch required again before apply. No changes to HEAD, index, policy bytes, Manager or trust anchor before exact apply; if any bound field changes, stop and regenerate for fresh approval.

| Exact field | SHA-256 |
|---|---|
| Plan | 23524afece3d346e81647a3ee8c916b9edb4d3277c435104c86a3a5b27e41ce2 |
| Before state | cd49da8eecd224546f1ca7f8b1da4e8d6474e1a12e2182b62a0f62226713b43a |
| Expected after state | 1f9d35b579c25f4b6d209a11e840caef66436185759114435a2b4ded9e703aeb |
| Before manifest | b8c156991fc701ebf4fbcc93ce918a6745316121b08c778154376a7743239813 |
| After manifest | 711fe163afa6696d6b819ceb8692f04470a0cd5f7dbd6a139f8a1d758cab9c9d |
| Before lock | 0bc4ddff752ad7f06f4683318c8e088b5088bb83948870a0ec3c93539a147d14 |
| After lock | 5434f94ec76ca1c0205b5a22f582eed011c2fc25ce8ca3639fc871e1a7c887fa |

Proposed next step (requires separate Owner authorization): fetch from origin, stop for behind/divergence, reverify full release/extracted Manager, actual state, pending transactions and all checkpoint inputs, independently copy the current complete tree to `<approved-transition-backup>` and rehearse restore into `<approved-transition-restore>`. Both paths confirmed absent at plan time; never overwrite, preserve original backups. Check disk space and path disjointness, compare full file/directory inventories, verify restored Git identity and exact managed metadata/payload bytes. Restored legacy journals remain bound to original target; do not invoke recovery on relocated copies or claim relocated full journal status. Same-disk backup is not disaster recovery. Reproduce exact plan after backup/fetch; apply only if approved digest unchanged. Verify 0.3.0, expected after digest, trusted provenance, all 68 payload bytes and existing transaction evidence unchanged; preserve Project files and record new journal/rehearsal. If failure or interruption, preserve evidence and request exact recovery approval. No automatic conversion, declared migration, rollback of Git history or commit/push.

After portable transition, separately approve actual .gitignore/local-output policy, verify complete shared state and planned Git index/history scope. No .gitignore change or staging before transition because it binds policy hashes. UP-07.05 and real-use acceptance remain gated. User authorized one scoped source commit; release metadata and closure planning changes created after that commit remain unstaged, including reviewed catalogue files intended for later tracking. Do not commit them before exact transition without generating a new plan (HEAD is bound). No public release or remote push.

## Subsequent actual transition

The previously proposed exact plan was separately authorized and applied successfully. See [actual transition review](TRACKED_INSTALLATION_TRANSITION_REVIEW.md) for current state, backup, journal and unapplied Git policy; historical plan evidence above is retained.
