# CPA source checkpoint — DEC-076 (not a release)

Baseline: exact V7 Manager 0.15.0 (distribution 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d). Approved plan and reported FB-002–004 published in f4d355e42b96937af17fc9d297c6f511928abe92. No access to the reported Windows Project, and no change to installed V7 or historical release bytes.

## Audit and implementation checkpoint

V7 public bootstrap hard-requires Linux and mode 0700 via os.getuid; setup_backup.private and manager_upgrade.private repeat POSIX role admission; manager_upgrade.roles is Linux-only. V7 platform_operations already has os.rename no-replace on Windows and Linux renameat2; pilot has Windows locking support but Windows directory flush is a no-op. Existing byte/mode backup is not a verified NTFS ACL/ADS/recovery implementation. V7 Git admission rejects all filter.* configuration and all dirty protected paths; fresh inputs admit only byte-identical complete existing minimum Context; policy code rejects CRLF, and stageShared includes policy files. These are source-observed causes, not inspection of the external target.

New source-only primitives under candidates/cpa:
- platform_profile.py: portable names, alias/role and regular-node checks, native Win32 NTFS volume/current token SID/DACL inspection and narrow protected role validation; no POSIX ACL substitution. Native NTFS ACL backup, ADS, transaction and recovery integration are not done.
- filter_admission.py: strict standard LFS config and indexed/HEAD/planned attribute audit; blocks arbitrary filters before status; no target LFS program execution. Dormant LFS can be identified safely; active LFS remains a blocker for installation.
- lfs_evidence.py: canonical SHA-256 pointer, working content and local-object evidence without invoking filters, preserving original index. Not full porcelain status or executable LFS route.
- adoption_review.py: exact reviewed policy byte additions including CRLF, exact compatible/partial minimum Context review and explicit staging choices, preserved extra inventory and plan digest; no writes, no staging and no implicit Context repair. Authenticated validator and actual Git state must be supplied by future operator integration. Policy semantics need disposable rehearsal before apply.

Focused Linux primitive tests: 15 methods, 14 pass, 1 native Windows skipped. Test fixtures use synthetic records and disposable Git repositories only; no real LFS executable installed on current Linux host. Native Windows primitive CI workflow is scoped to a separate verification branch; it is not a V8 installer test or release gate. The workflow must pass on actual Windows before claiming native primitive verification.

## Remaining gates

Full integration into a newly composed exact V8 Manager/independent bootstrap, V4/V5/V6/V7 compatibility, actual NTFS ACL and stream-aware protected backup/rehearsal/transaction/recovery, active verified LFS transaction and preservation, approved adoption apply/staging and policy rehearsal, exact release integration tests on native Windows and Linux, old-release regression, delivery docs and independently verified distribution/tag. V7 remains the current published release. FB-002–004 remain open; no fixed release or actual external retest. Do not remove V7 Linux guard or advise bypassing it.
