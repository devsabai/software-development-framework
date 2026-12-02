# PC-04 implementation progress and evidence

PC-04 source development under approved DEC-066 / D1–D6. 2026-12-02. [Technical specification](PROJECT_CONTEXT_TECHNICAL_SPEC.md) and [implementation plan](PROJECT_CONTEXT_IMPLEMENTATION_PLAN.md) govern. This is checkpoint evidence, not a task register, release approval or actual adoption.

## Checkpoint

PC-04.01 engineering design freeze recorded in PC-SPEC-001; the eight P0 review findings have specified engineering resolutions, not verified runtime closure. PC-04.02 source assets and isolated structural validation implemented. Core descriptor and version remain 0.2.2 until mandatory Manager integration is coherent; Core candidate 0.3.0 is not packaged, installable or accepted. The new assets are deliberately not in the current Core payload list. Manager remains 0.7.0. No PM/RE/Publishing candidate changes yet. PC-04.02 remains in progress (descriptor, installed entry rules, shared Manager copy and trust integration not complete); PC-04.03–07 remain pending.

| Added source asset | Purpose |
|---|---|
| core/PROJECT_CONTEXT.md | Candidate operating contract |
| core/context/validator.py | Standard-library bounded read-only structural/semantic-shape validator; no trust or ready result |
| core/context/schemas/ | Byte-identical copies of both design schemas |
| core/context/templates/ | Three minimum files with deliberately invalid unresolved identity/pin placeholders |
| core/context/prompts/SETUP.md | Exactly two setup intent templates, no permission grant |
| core/context/bundle.json | Canonical non-self-hashing inventory of 8 source assets |
| tests/test_project_context.py | Isolated structural, filesystem and source-bundle tests |

Bundle manifest SHA-256: 93239d1bd4ffc55cdde980c93ec47a4e7c98c9e61349cf1e6d7223bf35cc5048. This is a working-source digest, not a trusted release identity.

## Actual checks

- First focused test run (20 cases): 2 failures, 1 error, 1 skipped; Windows lstat/fstat ctime discrepancy caused false PC-E07. Observed differing ctime with same dev/inode/size/mtime/link count in disposable temporary file. Corrected comparison: common identity across APIs and ctime within each API, with readback length and before/after metadata.
- Final focused suite: `python -B -m unittest discover -s tests -p test_project_context.py -v` — 23 run, 22 pass, 1 skip, exit 0. Covers structure, required identity/gaps, duplicate keys/IDs/paths, observed pairs, unsafe/protected paths, bounded read, Unicode content, bundle inventory, schema copy parity and template placeholders. Symlink creation not permitted on this Windows host; corresponding test skipped. Junction, hostile concurrency and exhaustive secret detection not verified.
- Existing Manager pilot regression: `python -B -m unittest discover -s tests -p test_pilot.py -q` — 12/12 pass, exit 0. No full regression claimed.
- Source validator returns structural=pass, trust=not-checked even for structurally valid synthetic fixture. No trust gate, standalone operation, context recovery, real agent use or actual released-package acceptance tested. PC-T01–15 remain not run as end-to-end acceptance; focused checks are partial PC-T09/11 evidence, not full passes.

- Documentation/source scope: 16 paths in this checkpoint, 12 newly created and 4 prior design files updated, 30 cumulative uncommitted paths. UTF-8/LF and git diff --check passed; 84/84 relative links resolve. Core descriptor byte hash unchanged; no staged paths or changed installed/release/PM/RE data.
- Repository-wide source text check: 224 files examined, 94 nonconforming, exit 1; same count as prior review, all current changed paths conform. No out-of-scope normalization. Review remediation separately before release.

## Handoff

Continue PC-04.02/03 using PC-SPEC-001: implement external Manager trusted bundle verification and exact shared validator copy, Context plan/apply/recover and common operation coordination in disposable fixtures. Integrate mandatory gate and descriptor/entry changes coherently in PC-04.04; then Bootstrap, compatibility bridges, historical packaging and regression. Do not bypass trust, approval, path or recovery gates to make tests pass. PC-05/06 and UP-07.06 remain gated. No commit, push, release, actual installation, Project Context adoption or installed payload/canonical records changed. Existing approval permits source continuation within exact scope after reconciliation; consequential design deviations require separate approval.
