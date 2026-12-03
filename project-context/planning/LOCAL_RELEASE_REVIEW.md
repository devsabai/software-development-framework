# UP-06.2 — Component Release & Distribution Foundation

DEC-060 | 2026-12-01 | Local candidate foundation

Owner authorized UP-06.2.01–07 before Internal Dogfooding. Runtime source commit b1dad7313bc7287d3d0d9b46bc793429e2d1f116; documentation/tool changes are separate. No runtime/component version changes, no real consuming Project installation, no public release. See [release guide](../../releases/README.md).

| Work | Outcome |
|---|---|
| UP-06.2.01 | Component tag convention, five actual annotated local candidate tags at exact source commit |
| UP-06.2.02 | ZIP root payload, release.json per component/version, bounded verified extraction |
| UP-06.2.03 | Five actual deterministic ZIPs built from Git blobs, explicit historical byte profile |
| UP-06.2.04 | Manifest SHA-256, file hashes, aggregate payload digest, archive hash and registry anchor |
| UP-06.2.05 | Separate local immutable-by-convention snapshot, no overwrite through supported builder |
| UP-06.2.06 | Basic exact-version offline registry, tracked input, catalogue and trusted anchor; Manager compatibility remains authoritative |
| UP-06.2.07 | Real release ZIP extraction, released Manager CLI plan/apply/status and installed draft publishing in disposable Project |

Actual local store at time of review: D:/Serena/Project/software-development-framework-releases-up06.2 (outside repository; machine-specific evidence only, not a required path). Registry SHA-256 ff7802532bbd3729c2a7b75f202a76f13711cffdb21b09d7ece8c56b7a9565f4. 11 files (five package.zip, five release.json, registry.json). [Input](../../releases/LOCAL_PILOT_INPUT.json), [registry](../../releases/LOCAL_PILOT_REGISTRY.json), [anchor](../../releases/LOCAL_PILOT_REGISTRY.sha256) retained in repository; ZIPs stored separately and reproducible from committed bytes. Tags are local unsigned annotated tags, not public releases.

## Identity issue resolved

Current checkout CRLF digests initially matched Core/Publishing, but PM/RE mismatched earlier accepted payload digests. The committed blobs were LF. Reconstructed explicit LF subset by matching exact SHA-256 of the sorted file hash map (remaining text files CRLF); matched both historical digests. The approved input explicitly records this profile and rejects any mismatch. No fabricated version or release/identity substitution. Manager digest newly recorded from committed five-file payload. All 4 installable package identities match UP-06.1 evidence; previous acceptance still scoped, not a new comprehensive upgrade run.

## Test evidence

Windows, Python 3.13.18, actual local pinned Python dependencies pass. Commands:
- `python -B -m unittest discover -s tests -p test_local_release.py -v` — 4/4 pass in 31.267s: deterministic repeat snapshots and all hashes equal, registry matches tracked reference, existing store refusal/unchanged bytes, expected digest mismatch and duplicate build fail before publish, wrong registry anchor, altered manifest/archive, unknown exact version, existing destination refusal and path/member negative cases.
- `AISDF_TEST_LOCAL_RELEASE_STORE=<actual local store>` with `python -B -m unittest discover -s tests -p test_external_pilot_guide.py -v` — 1/1 pass in 5.368s: verify and extract all five ZIPs into independent temporary staging, run Manager 0.5.1 from extracted Manager package, install Core/PM/RE/Publishing through actual CLI, check exact accepted payload digests, four restore rehearsal journals, source/docs/.gitignore/local settings preserved, no source records/exports auto-created, verify installed state. Explicit test fixture PM Project Plan validate/publish/status, three formats, portal/history, original bytes preserved, managed state remains verified. Test harness approval only for fixture, no real Human approval/workflow, no live Project. Publishing dependencies supplied by existing environment, no runtime installation or actual Office visual inspection.

Additional reruns after tag creation and guide integration: default test_external_pilot_guide.py (builds its own verified snapshot) 1/1 pass in 13.172s; test_conditional_release_gates.py 2/2 pass in 4.196s with unchanged Manager source, actual PM direct update/no-op and all declared migration gates blocked. Not a new ARC-008 acceptance matrix.

The release tests are registered in the combined runner; earlier working-checkout installation smoke test now consumes the immutable snapshot (or builds reproducible temporary snapshot). Full combined regression not rerun. No new migration evidence, no general remote security, global version uniqueness or multi-platform acceptance. Future snapshot governance must compare prior trusted registries; single-writer local store only. Retention/backups, public distribution trust, signatures/revocation and automation remain UP-10 work.

## Follow-up

UP-07 dogfooding and UP-07.1 external controlled pilot may consume this exact local candidate snapshot, each after its own target/scope/backup approval. UP-08 conditional gates, UP-09 full regression and UP-10 release readiness remain mandatory as applicable. No production or real Project adoption claim.
