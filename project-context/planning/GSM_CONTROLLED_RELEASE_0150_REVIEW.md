# GSM-09 — Controlled Local V7 release review

DEC-074 Owner-approved bounded scope: Manager-only independent version 0.15.0;
verified unrelated Git changes for fresh/clone and exact V4/V5/V6 upgrade,
full protected same-host backup/restore rehearsal, recognized upgrade recovery,
Linux acceptance, actual AISDF adoption preserving personal configuration,
source/adoption commits and exact distribution/tag publication. The user
reported V5 Serena Tunnel untracked configuration issue; real Project was
not inspected or modified. Disposable reproduction used the same two paths.
Actual adoption and remote readback are separate gates.

## Exact identities

| Item | Value |
|---|---|
| Manager | 0.15.0 |
| Source commit | 439fb07af561e3e4c2a128285c08a68201a8c4a1 |
| Distribution commit | 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| Distribution tree | 5153c6c0996ab034ada95a76620562f70ec67f8c |
| Previous V6 distribution | fb4a20b4546fce76c0308a20a076749e772a2d92 |
| Annotated tag object | d254a2e5f0abc368433b08f2670f62ad40605390 |
| Registry SHA-256 | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| Catalogue SHA-256 | 26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c |
| Manager manifest SHA-256 | 4c1ca7a3910677ba34f9684b37afe559a2afbc96b4faf120cb32e4037ebfaad7 |
| Manager payload digest | 9521971555ff691ed039f181f54b5550583a4e3740cf0f18dc2a72300d0f80d0 |
| Independent trust SHA-256 | b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59 |
| Verifier SHA-256 | 8b3f1445f33ff58ba94b7ad5c761c126c425fadacce337c5b8e7b2c91c86eeb4 |
| Bootstrap launcher SHA-256 | 0b65a62a3c56b71c0b1a841bf0bfe4aafeafe2654b8a0f5fa143f33be475aa91 |
| Installed launcher SHA-256 | 06064a7950e8a0cd26e2a336af96a33dece264a6944ccaa70acf2642e5dcfb9c |

The independent verifier authenticated 476 distribution files, 26 component
release identities, and 30 Manager payload files. Exact V6 predecessor and
all retained V4/V5/V6 identities are byte-identical; V6 catalogue preserved
under history/v6/distribution.json. Registry unchanged. Core 0.3.1, PM/RE
0.1.3, Publishing 0.12.0 unchanged. No general data/schema migration or
historical T06–08 waiver. [Exact delivery](../../releases/gsm-v7/README.md).

## Linux focused acceptance

| Suite or method | Observed outcome |
|---|---|
| test_gsm_candidate.py | 8 passed (classification, partial staging, drift, collision/flags, pending/intent-to-add, backup and policy rehearsal) |
| Dirty fresh plus clone, disposable Serena scenario | 1 passed (103.032 s); PM/RE enabled, Publishing omitted in fresh; original staged and unstaged files preserved; clone exact index bytes unchanged |
| Dirty exact V4 upgrade | 1 passed (79.609 s) |
| Dirty exact V5 upgrade | 1 passed (123.831 s) |
| Dirty exact V6 upgrade | 1 passed (133.057 s) |
| Dirty V6 interruption/verified rollback | 1 passed (126.214 s); config retirement injection, raw index and unrelated data unchanged |
| Clean fresh and dirty Context-only without staging | 2 passed (80.374 s) |
| test_mup_candidate.py historical regression | 6 passed (0.778 s) |
| test_install_session_candidate.py historical regression | 8 passed (75.173 s) |

Total 29 focused methods; zero final failures/skips. Supplemental exact V7
checks independently rejected invalid trust, dirty root .gitignore and pending
Merge before target/control/backup writes; non-Git Context-only setup passed
without Git initialization. Fresh/clone test used invalid digest and source
drift rejection; each dirty upgrade verified unrelated partial/staged/
unstaged/untracked state before/after, shared staging and no-op after
disposable scoped commit. Not a full combined test suite or production proof.
The V5 wrapper replay hit exclusive log creation; readback of original log and
exit 0 established success. No result inferred from wrapper error.

Protected evidence root: /home/sarankon/serena/aisdf-gsm-0150-20261207.
Protected logs (exit 0 verified):
- fresh-regression-r1.log: 731f668248b287e069847169a8290c4a9438b54cb947027b1dbee15446e3588b
- ins-regression.log: 350fc58edd119caaabf2ddfbf5f3ce48469a83196118d2a4df1776329745f1ed
- mup-contract-regression.log: 03a9db5db03b8e5cfc1d9aae34983a042f9af91f21977c7e45af11cca1582c31
- recovery-r1.log: 2ae710c48ab2f9f35329b8d7593232dee0fe0b5c13d4d71b5ce5cc991a1ef4a0
- v4-r1.log: 873ab16bf1a2714dce2851fd04abe30a3f5408583f2b2d842625941e0a6f2e44
- v5-r1.log: 02932c823f9075cf45a414ff33421b9bff90e4f0a9c246fffe51dac5ccfad910
- v6-r1.log: 16537090ec0fed393e70370eabfc3965794bd1319775912d59effdb9696bda8e

## Admitted scope and limits

Git inspection is not a global lock. Admitted clean/verified-safe committed
standalone Git roots, regular files, stage-zero ordinary index and unrelated
changes; unsupported flags/config/metadata, conflicts and overlap block.
Unrelated tool configuration is preserved, not automatically ignored/staged.
Reserved paths include all project-context, root Git policy and managed/
operational roots, even if an individual route does not edit them. Git
preservation binds exact index entries, raw index hash, status, bytes and
modes; if staging is approved raw index changes are expected, unrelated entries
and status must match. No unrelated automatic commit/stash/reset/clean/push.
Full same-host backup and restore rehearsal include Git metadata; upgrade
excludes volatile workspace except config. Fresh/clone existing personal
workspace remains separately reviewed. Recognized upgrade interruption
recovery only; fresh/clone recovery remains inspect-only with preserved
backup/journal. Not exhaustive crash/power-loss or hostile-writer acceptance.
Windows, browser, cross-host, generic component migrations, real external
adoption, Stable/Production and Python drawing engine remain unaccepted/deferred.
Actual AISDF upgrade and GitHub readback pending at this local release gate.
