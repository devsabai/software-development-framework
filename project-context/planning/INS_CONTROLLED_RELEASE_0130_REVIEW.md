# INS-07 — Controlled Local V5 release review

Owner authorized completion of INS-07 after source candidate and documentation alignment. Scope: local source commit, controlled V5 release composition, exact Linux fixture acceptance, new local distribution ref and annotated tag, delivery files and documentation. No push, actual AISDF update or real external Project installation.

## Exact identities

| Item | Value |
|---|---|
| Manager | 0.13.0 |
| Source commit | 189827e36f39269a1fdcec6e957bae817a708b5c |
| Distribution commit | 11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2 |
| Distribution tree | 05a7d48d063e465e4c6954ef6945570e9bd5a68d |
| Previous V4 | 388c18644a4da94bd70c3051ac4e5f8b258d522f |
| Local annotated tag object | d49ec5a06e216be820a5612948ee635b59495b0e |
| Registry SHA-256 (unchanged V4) | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| Catalogue SHA-256 | eb442fd89fafa81aaac9c23cca196a81f715e908f6892b784ad367067d7bde3d |
| Manager manifest SHA-256 | 80ba64d438d2c307bf4a6a7219ffc94bd57858a75693f1cc92e7c898cac1a225 |
| Manager payload digest | 4030cc98e03118981f3e8272cae7dd91fc85ef3c58dc57feab7fa3e45b6c16b8 |
| Independent trust JSON SHA-256 | a8af3cd857d55abd9182c828d6656acc8363b2e1b8756f45553ca40b4277c21c |
| Independent verifier SHA-256 | b893517b135ddd36bbc3328c02bdd5808edb7a0c18c2caf6e63d3885ebad3cd4 |
| Bootstrap launcher SHA-256 | 7b679b48ba3742eb52843c8cc491b123fa4c1f33be32da335e2d4c6e1c7553b9 |
| Installed launcher SHA-256 | cd5636797ebd7421ed6ff0b5ea5cff32593c2fd49a5fa5778ebd65dd22922c3e |

Distribution verifier authenticated 414 regular files, 24 release identities, and 25 Manager payload files. All 23 V4 payload identities compared byte-identical. Registry unchanged; historical catalog retained at history/v4/distribution.json. Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0 unchanged. Exact independent delivery files are in [releases/ins-v5](../../releases/ins-v5/README.md). These hashes are reviewed release evidence, not a signature or authority for an arbitrary consuming target.

## Exact Linux acceptance

| Suite | Result |
|---|---|
| test_install_session_candidate.py (V4 authenticated helper regression, new source) | 8 passed, 0 failed, 0 skipped (76.533s) |
| test_ins_versioned.py (exact V5 public CLI) | 4 passed, 0 failed, 0 skipped (123.389s) |

Source regression includes both modes, context reuse, clone, empty personal selection, stale/invalid digest and context, interruption injection and retained journal/blocked retry. Exact V5 CLI tests cover Mode 01 with staged exact bytes and Context status; Mode 02 with all shared Components, PM-only activation, Context/application preservation, shared index integrity and disabled RE session rejection; clean clone with independent RE activation; incorrect trust/approval and drift rejection; simulated pending marker blocking installed operator. These are 12 focused test methods, not a full product or platform regression.

The exact CLI shell wrapper returned exit 1 without output on a repeated execution attempt; exclusive log guard prevented re-running. Readback of the actual completed log and exit artifact established exit 0, 4/4 pass. Log SHA-256 97a7f53a10802f3b111c4083af184f9b8e8a21bad7b1d53f8ab117ef15178f03. Local protected evidence: /home/sarankon/serena/aisdf-ins-0130-20261206. Distribution and tag were advanced atomically only after successful readback and exact verifier rerun.

## Scope and limitations

One approved grant binds route, exact release, project, control, shared selection, personal allowlist, reviewed minimum Context, staging choice and planned effects. Separate internal shared/personal checks remain. Existing fresh root must have no Framework, conflicting AGENTS or workspace; Git roots must be clean committed repositories. Clone must have exact tracked shared baseline and no existing personal workspace. External owner-only same-filesystem control, independent trust, single-writer and approved affected-state evidence are required. Existing policy bytes and modes are retained in control before replacement; this is not a verified full independent disk backup. The journal inspection command is read-only, not an automated recovery apply. Pending marker blocks installed operator. No generic shared update, Manager self-upgrade, migration, recovery mutation or automatic commit/push. V5 is Linux-controlled only; Windows, browser rendering, hostile-writer, exhaustive crash/power-loss, cross-host and real external Project acceptance remain separate. Python renderer implementation deferred; Node link policy unchanged.

Local distribution 11cc07a and manager/v0.13.0 created; remote remains V4 and actual installed AISDF remains Manager 0.12.1. No release object on GitHub, push, actual external install, AISDF migration, or personal activation was performed.
