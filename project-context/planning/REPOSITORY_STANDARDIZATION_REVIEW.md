# UP-06.3 — Repository & Release Storage Standardization

DEC-061 | Owner-authorized local implementation | Supersedes UP-06.2's default external storage location, not its release identities or evidence.

| Work item | Implemented outcome |
|---|---|
| UP-06.3.01 | UTF-8 without BOM / LF for source text; CRLF exception for .bat/.cmd |
| UP-06.3.02 | Root .gitattributes, .editorconfig and ignored storage path |
| UP-06.3.03 | Source-only line-ending normalization and reusable check_source_text.py |
| UP-06.3.04 | Relocated the existing complete snapshot into releases/storage/local-pilot-up06.2; exact registry and package bytes preserved |
| UP-06.3.05 | Builder permits only a new direct child of reserved ignored, untracked storage or a disjoint external store; extraction remains external to source/target/store |
| UP-06.3.06 | Track release tools, reviewed input, catalogue/anchor and five per-component manifest copies; ignore ZIPs/snapshots; freeze historical identities and require all-LF new supported text payloads |
| UP-06.3.07 | Repeat deterministic build, verify, extract, exact released-package installation/publication and conditional-gate tests |

## Source and release identity

Preflight found 150 recognized source files, 149 required line-ending conversion. After normalization, no Git content change in core/, manager/, modules/ or publishing/ relative to HEAD. Subsequent new/edited files were also normalized. The checker only visits recognized text types among tracked and non-ignored source paths, rejects symlinks/reparse points, invalid UTF-8, BOM, bare CR or NUL, preserves all other bytes, does not automatically process .framework/, documents/, ignored storage/environments or binary/unknown file types. It does not enforce every possible source file type or editor behavior. Normalization is a deliberate local source-only operation, not a managed-package migration. Git attributes protect immutable and Project-owned bytes; future dogfood Git tracking policy is separate.

Previous snapshot moved from D:/Serena/Project/software-development-framework-releases-up06.2 to releases/storage/local-pilot-up06.2 under the actual source checkout. Verified original registry anchor and all five entries before move; compared SHA-256 inventory of all 11 expected files before and after same-volume rename, then verified all five entries again. Old sibling folder no longer exists. Original registry SHA-256 remains ff7802532bbd3729c2a7b75f202a76f13711cffdb21b09d7ece8c56b7a9565f4. All five ZIPs, five manifests and registry preserved byte-for-byte; existing five tags unchanged. Copies of release.json in releases/manifests/<id>/<version>/ are intended for Git tracking and match each trusted manifest hash. Catalogue and anchor stay at existing tracked-metadata paths to avoid duplicate authorities. The operational store is Git-ignored, not recoverable merely by checking out Git; exact rebuild from reviewed input and source commit or independent backup is required. No change to existing component version or runtime code.

The trusted LOCAL_PILOT_INPUT.json freezes exact first-five identities including mixed historical EOL profiles. Builder rejects re-encoding a historical version even when the replacement digest is internally correct; only new supported text versions may use all-LF. Other future cross-snapshot conflicts require review against prior trusted registries. Historical versions must install from verified ZIPs, not now-LF working checkout. Publisher diagram renderer/package/lock hashes must match installed bytes; use released staging files, provision dependencies separately. This is not new universal binary or batch-file package support. Source LF policy does not imply acceptance of new component versions.

## Observed test evidence

Windows, Python 3.13.18:
- test_local_release.py, final run 7/7 passed in 32.052s. Includes deterministic historical reconstruction, no overwrite, malformed paths/members, altered registry/manifest/archive and duplicate/digest rejection, tracked manifest and registry exact hashes, recognized source text check, isolated Git fixture for reserved in-repo path/ignored-untracked constraints, fresh external extraction, all-LF new fixture version and rejection of correctly hashed CRLF new fixture, historical version re-encoding rejection. No real new Component version or tag created by tests.
- test_external_pilot_guide.py with AISDF_TEST_LOCAL_RELEASE_STORE=releases/storage/local-pilot-up06.2, 1/1 passed in 6.926s. Actual relocated snapshot, released Manager, four exact digest installs and restore rehearsal journals, existing application/docs/settings preserved, draft PM recipe and portal from installed Publisher. Working-tree diagram runtime no longer used. Existing Python dependencies; no required Mermaid rendering or actual Office visual QA in this fixture.
- test_conditional_release_gates.py, 2/2 passed in 4.633s. Actual PM direct update/no-op and T06–08 declared migrations remain blocked through supported Manager CLI.
- Final release-tool tests include added BOM guard and historical identity rejection. Actual relocated-snapshot installation rerun after these guards also passed 1/1 in 4.861s.

Full combined regression, live project dogfooding, migration acceptance, signed/public distribution, OS-enforced immutability, multi-platform runtime acceptance and retention are not claimed. Single authorized writer; no hostile-concurrency protection. In-repo store allowed only in reserved path; external extraction staging retained to satisfy Manager package/project separation during future dogfooding. README, bootstrap, install guide, AI prompts, roadmap and readiness updated. See [Release Guide](../../releases/README.md), [UP-06.2 review](LOCAL_RELEASE_REVIEW.md) and [Roadmap](ROADMAP.md).

Next: UP-07/07.1 after explicit target/scope and backup approval. UP-08 conditional migrations, UP-09 final regression and UP-10 public release readiness unchanged. No real installation, commit, push or release publication authorized by this implementation.
