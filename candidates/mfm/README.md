# DEC-071 integrated source candidates

Development repository only. Not a consuming-project directory, a supported Manager, or a released Component. Existing Core 0.3.0, Manager 0.11.0 and Publishing 0.11.1 source inventories stay unchanged. See [design](../../project-context/architecture/SHARED_INSTALLATION_ACTIVATION.md), [source progress](../../project-context/planning/MFM_SOURCE_PROGRESS.md) and [version/integration plan](../../project-context/planning/MFM_CANDIDATE_VERSION_PLAN.md).

- module_activation.py / MODULE_ACTIVATION.md: strict allowlist and session policy.
- shared_installation.py: exact portable metadata, verified operator/Component inventory, personal selection plan and persistence primitive.
- layout_transaction.py: exact fresh/additive/direct-update plans, local journals, directory publication, explicitly approved rollback/abort. Reject legacy layout and unsupported transition.
- shared_workflow.py: trusted Context/recovery checks, optional strict team profiles, exact personal plans and enabled Domain entry point selection.
- mfm_operator.py: source-only CLI guarded by designated disposable root and externally supplied trust file digest. Never use on actual Project.
- shared_installation_gitignore.txt: prospective consuming Git policy, not applied to the real Project.
- shared_output_review.py: current, history, portal and Git index byte checks, no publication/approval/Git writes.

## Disposable operator example

Prepare a disposable fixture with reviewed exact tracked operator, local release store and valid Project Context first. A parent fixture marker `mfm-disposable.json` contains `{"scope":"source-disposable-only","project":"<child-name>"}`. Supply a reviewed independent trust JSON file outside the child and its SHA-256. Example shape (not an approval):

```text
python -B candidates/mfm/mfm_operator.py --fixture-root <temp-root> --project <temp-root/child> --trust-file <approved-external-json> --trust-sha256 <sha256> --store <child/.framework/manager/releases/fixture> status
```

Other commands: install-plan --selection FILE; install-apply --plan FILE --approve DIGEST; personal-plan --enable [DOMAIN ...] or --profile ID; personal-apply --plan FILE --approve DIGEST; session --domain DOMAIN [DOMAIN ...] --authorized; recover-plan; recover --plan FILE --approve DIGEST. Plans are JSON stdout, not implicit authority. No CLI auto-release, migration, commit, push or real installation.

Run the disposable tests with the existing isolated Python: `-B -m unittest discover -s tests -p 'test_shared*.py'` and `-B -m unittest discover -s tests -p test_mfm_integrated.py`. Set AISDF_MFM_RELEASE_STORE to the independently reviewed existing 0.11 local store for exact and integrated tests. Tests copy data only into temporary fixtures; one clone test commits only to its disposable Git repository, never the source Project. No release creation or network fetch.

Current scope: integrated source candidate over exact historical releases. Future versioned component packaging, empty-Project Bootstrap/Context setup, full regression, Windows/browser and actual adoption remain separate.

## Latest pre-install integration

See [pre-install review](../../project-context/planning/MFM_PREINSTALL_REVIEW.md). The exact-commit controlled_build.py creates reviewed distribution bytes only, not release commits/tags. Independently reviewed trusted_launch.py authenticates Manager before code execution. The composed operator permits installed-project status, git-check, session and approved personal setup, and separately approved transition-plan/transition-apply/transition-recover-plan/transition-recover from an authenticated prepared Manager. Migration requires disjoint independent backup/control/handoff roots and an explicit exact backup policy. The actual target review is read-only via adoption_review.py. Do not run real migration, publish, commit or push until separately approved. Current Linux fixture evidence does not claim Windows, browser or exhaustive recovery acceptance.
