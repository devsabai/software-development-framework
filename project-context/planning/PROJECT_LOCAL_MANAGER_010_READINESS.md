# Manager 0.10.0 — Git-native source readiness review

Owner approved development after Clinic One's 0.9 staging incident. See [DEC-068 architecture](../architecture/GIT_NATIVE_DISTRIBUTION.md). Baseline main 47599de7500c63f1a71e6df74dd9906f307dcabb. Source candidate, not a published release. No Clinic One recovery/apply, installed Framework modifications or changes to previously released identities.

## Implementation

- Manager 0.10.0 uses regular files and Windows no-replace rename, independent journal/marker files, exclusive lock and scoped recovery. No production Manager link creation calls. Reject hard-linked regular files, symlink/reparse paths and unsafe Git tree entries. Capability probe before transaction journal, safe diagnostic category/failed step and available OS error, staging abort distinct from rollback.
- Git-native release tooling builds versioned regular file inventories from exact committed Git blobs, verifies full commit/catalogue/retained registry/manifests/payload bytes and materializes selected files. Bare Git repository is local to the consuming Project; no checkout/merge, external object store, alternate or link-based acquisition. No new Manager ZIP distribution. Historical archive identities remain frozen metadata for existing Core Context and lock compatibility.
- Manager uses the pinned Git object store and independent retained registry anchor for managed byte verification; consumer Git cleanliness alone cannot establish release integrity. Independent complete catalogue verification and operator/commit confirmation at session entry remain required.
- Git-native primary trust required for new Context-required setup; no fallback to a historical ZIP. Read-only historical archive admission remains for compatible legacy verification and fixtures. Legacy 0.9 staging-only journal with unchanged before-state and temporary marker can be explicitly aborted by the new operator; no blanket migration or manual deletion of other legacy evidence.
- Updated README, Bootstrap, Manager guide, release guide, Context registry, Decision Register and Roadmap; previous release assets and canonical installed payload unchanged.

## Observed regression and fixture acceptance

23/23 unittest suites completed with exit 0 (primary and reconciled split logs). 257 tests run: 256 passed, zero failures, one environmental skip: test_symlink_refused_if_supported could not create a symlink on the Windows host. Junction rejection and Git symlink mode rejection passed. All 157 recorded source/test/release/implementation hashes unchanged across this run. Primary/reconciled aggregate summaries had not yet completed at checkpoint; each of the 23 selected suite logs has a complete Ran/OK/EXIT 0 footer. See ignored .workspace/work/010-regression and 010-regression-reconciled. No results inferred from unfinished individual logs.

Git-native acceptance, 5/5 passed, using a disposable exact-commit source and distribution fixture (not a published release):

1. Both setup modes; Context, Core, PM, RE and Publishing; no new ZIP or sibling operational folder; regular files only; denied link functions; no-op, Git sharing, original application preserved; modified managed bytes detected even after a clean consumer Git commit.
2. Denied rename capability blocks before journaling; actual marker-publication failure reports the OS error, staging-only abort with fresh recovery digest and retry.
3. Exact historical 0.9 operator reproduced the reported hard-link denial; 0.10 verified abort-staging without creating links; journal preserved. Archive-only new primary trust rejected.
4. Wrong catalogue or pin rejected.
5. Git tree symlink mode rejected without creating a filesystem symlink.

Other suites cover existing Context, managed coordination, upgrade/recovery, Git portability, domain packages and Publishing. Source text validation and Git diff checks passed. This is Windows fixture evidence, not an independent live AI sandbox or production guarantee.

## Remaining distinct operations

- Obtain explicit authorization for source commit, Git distribution branch and tag creation/push/publication under AGENTS.md. Freeze exact source bytes; build distribution from actual committed source, not disposable fixture or modified working tree. Preserve all 14 previous identities and add 0.10 Manager as the 15th.
- Verify actual distribution commit, catalogue hash, retained registry anchor, verifier digest, exact 0.10 payload, and repeat acceptance with actual pinned distribution. Publish only verified regular Git files, not a new ZIP. Verify anonymous remote acquisition and repeat disposable smoke; enable new Bootstrap only after success.
- Clinic One target recovery and installation require separate fresh exact plan/digest approvals in its session. Preserve the original 0.9 journal and other evidence. No real target mutation or live restricted sandbox acceptance in this development step.

Historical source checkpoint: full suite regression verified. Superseded for distribution readiness by [0.10.0 release review](PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md); actual target acceptance remains separate.
