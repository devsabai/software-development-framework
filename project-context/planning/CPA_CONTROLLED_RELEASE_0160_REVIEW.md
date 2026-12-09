# CPA controlled Manager 0.16.0 / V8 release review — DEC-076

Owner approved CPA-01–10 and conditional release after native Windows/Linux gates. Exact source `e74748c85f8626fb502317d0492165968476ee94`; exact tested distribution `227117d96e62d41a3092bd676ccf96e53ca288c0`; tree `be267f57fa29eefca8d65677583c59885d58b184`. Parent is immutable V7 distribution `750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d`. Promote the tested deterministic candidate Git commit unchanged, including its original disposable-composition message; this review and annotated Manager tag establish controlled release disposition, not a recomposition.

## Exact release anchors

Independent reviewed SHA-256 anchors for delivery and trust:

| Identity | SHA-256 |
|---|---|
| Registry | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| Catalog | 8444c17fccf1e0743a39d6cbec82cd120b61e55ae1324411b82c0d3bfdd2ccb1 |
| Manager manifest | 7e6ba1cc2d5a6d2690f179adf3277f5d70e7674450df3820ac9ccf7cdd1f78de |
| Manager payload digest | df77d741b618fa8faca5870c0646b8df371cbf32da0eb6e8ca142746cc7120 |
| trust.json | ba04214a9e2b0600a8eab925e370da4650d5c1526b1b9ceae285823916b8ff77 |
| git_distribution.py | 995000f6558e7ade4a9e9c6464e711d0c40f156b78cebcf410d9b0d35a7c913f |
| bootstrap_launch.py | ac49b7b8f6bd4a95a63d103c1457f219b45bb8ef9acebc98c0253798499f3647 |
| trusted_launch.py | efa067c0147911acbd7f428e0d4f43a0c8a59ca7d058981e392ca5f3aae17f30 |

Protected local evidence: aisdf-cpa-0160-20261209/candidate-r3. Independently verify the reviewed anchors; do not infer trust from adjacent checksum files or a mutable target installation. Exact local verifier CLI readback passed 514 distribution files and 27 release identities, all 26 predecessor payload maps unchanged. The new Manager contains 36 files; Core 0.3.1, PM/RE 0.1.3 and Publishing 0.12.0 unchanged. V7 catalog retained under history/v7/distribution.json. Exact composition from committed source reproduced the new Manager bytes. Actual AISDF installed Manager remains V7 with verified Context, 476 distribution files, 115 shared Git files, PM/RE disabled/setup-required, lock and manifest unchanged. No actual AISDF V8 adoption or external target access in this workstream.

## Native acceptance evidence

- [Exact CI matrix 48285548016](https://github.com/devsabai/software-development-framework/actions/runs/48285548016), source e74748c, native Windows Server 2022 (Python 3.12.10, Git 2.56.1.windows.1) and Ubuntu 24.04. Every required exact scenario succeeded except the Windows autocrlf case initially failed at backup admission because the elevated fixture's git config rewrite changed owner; the companion dirty explicit-stage test passed.
- [Pinned adoption retest 48287177123](https://github.com/devsabai/software-development-framework/actions/runs/48287177123), test-only commit f8cf49c, corrected owner of the newly rewritten fixture .git/config, not live target ACL. Both adoption methods passed on both platforms against the *same* exact candidate distribution/trust.
- [Pinned safety verification 48288115719](https://github.com/devsabai/software-development-framework/actions/runs/48288115719), test-only commit 84a5241, six additional exact methods passed on both platforms. No release source changes between primary and supplemental tests. Local source and CI composition identities matched (distribution, tree, trust and launcher hashes). Retain original failed run history; do not describe the initial matrix as 14/14 first-attempt passes.

| Scenario / test group | Ubuntu | Native Windows |
|---|---:|---:|
| CPA primitives, platform-specific skips excluded | 19 passed (2 Windows skips) | 20 passed (1 Linux skip) |
| Mode 01 active LFS/partial Context, Mode 02 staging + clone, protected conflict | 3 | 3 |
| Dirty Mode 02 explicit staging + active LFS and autocrlf/no-stage adoption (final retest) | 2 | 2 |
| Exact Manager-only V4, V5, V6, V7 to V8 | 4 | 4 |
| Interrupted V7-to-V8 config retirement, recognized rollback | 1 | 1 |
| Additional exact safety/non-Git Context-only | 6 | 6 |
| Unique passed methods per environment | **35** | **36** |

Linux historical focused regression: GSM 8/8 with exact V6 source, MUP 6/6 with exact V5 source, INS 8/8 with exact V4 source. 22 passes. No full combined Domain/Publishing or exhaustive crash suite claimed. CI checkout action is pinned; controlled hosted disposable repositories only. Windows predecessor tests synthesize exact verified shared checkout fixtures and independently pinned historical stores; they do not claim historical V4–V7 native Windows installation acceptance.

Native exact safety tests explicitly reject reparse/junction (Linux symlink), managed LFS transformations, stale plans, unknown external filters, unapproved staged policy; non-Git Mode 01 preserved application. Wrong approval digest rejected before writes in fresh fixtures. Native ACL/alternate stream, backup/rehearsal, path identity, file flush, pointer/index and unsupported metadata checks covered by primitives. Earlier Windows failures for root alias identity, readonly handle fsync and staging ACL were fixed in source. Staging/retired children now inherit verified explicit SID ACLs instead of Python Windows mkdir(0700) OWNER RIGHTS behavior; no broadening of allowed ACL principals. The fixture owner correction and additional test commits do not alter e74748c payload.

## CPA disposition and limitations

CPA-01 audited V7. CPA-02 platform primitives and CPA-03 native exact setup/clone/upgrade integrated. CPA-04 standard local Git LFS observed via canonical pointer/content/object evidence and filter-free status; exact staging excludes transforms on managed paths. No external LFS filter execution authorized, no LFS configuration changes. CPA-05 policy reuse/append-only CRLF/LF and explicit staging, CPA-06 exact reviewed minimum Context reuse and missing-file addition, extra file preservation, conflict gates. CPA-07 protected backup/rehearsal and recognized upgrade rollback; CPA-08 final observed acceptance above. CPA-09 consumer entry point alignment and CPA-10 exact promotion recorded with this review and remote readback. [V8 delivery](../../releases/cpa-v8/README.md) specifies the actual supported route. [Feedback Register](FRAMEWORK_FEEDBACK_REGISTER.md): FB-002–004 technical fix verified, actual external retest still pending.

Windows scope: local fixed NTFS, supported current-user-owned regular tree and DACLs (current user, SYSTEM, Administrators), supported attributes, disjoint protected roles, quiescent repository. No arbitrary ACL/SACL restore, named ADS, reparse points, network drives, unsupported flags/metadata, external LFS storage/transport/extensions, arbitrary filter or managed transformations. Canonical LFS subset tested; no claims about every Git LFS workload. Policy and compatible minimum Context acceptance is exact byte review, not arbitrary semantic migration. Explicit handoff staging that would normalize bytes blocks; do not change live Git config to force it. Linux legacy volatile workspace exclusion applies to upgrade; Windows upgrade backs up full admitted tree. Both use same-host protected backup/rehearsal, not independent physical media. Fresh/clone interruptions inspection-only; recognized exact upgrade recovery tested at one injected retirement point. No broad power-loss/concurrent-writer, browser, general component migration or Stable/Production acceptance. User must still obtain target-specific approval and verify actual Windows Project admission. No automatic installation or activation.

## Publication

Tag manager/v0.16.0 points to exact source e74748c; source main includes later test-only evidence and delivery documentation. Distribution must be pushed as a non-force fast-forward from exact V7 parent. Local review authorizes controlled promotion after observed gates; remote readback is recorded separately after atomic publication. No GitHub Release asset/object required; branch/tag and exact independent trust are the delivery.

## Remote publication readback

Atomic non-force publication succeeded: main 4f822119b9400b3f590378c32520c50d8a282faf, distribution 227117d96e62d41a3092bd676ccf96e53ca288c0, annotated tag manager/v0.16.0 object 1f6bb6545ef6d2fb42d0d49774840ca53cd22421 peeled to e74748c85f8626fb502317d0492165968476ee94. V7 tag unchanged. Independent bare fetch from GitHub verified the exact distribution tree, all 514 files / 27 identities and the four delivery anchors; all distribution blobs byte-identical to the tested local composition. The remote verification report is retained in protected remote-v8-readback/verification.json. This evidence-only follow-up does not alter source identity, distribution or tag. Controlled V8 now available for authorized eligible Native Windows and Linux consumer pilots; FB-002–004 actual external retest pending.
