# CPA source checkpoint — DEC-076 (historical, not a release)

This historical primitive checkpoint precedes the [controlled V8 exact acceptance review](CPA_CONTROLLED_RELEASE_0160_REVIEW.md). Retained results below describe only the earlier checkpoint.

Baseline: exact V7 Manager 0.15.0 (distribution 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d). Approved plan and reported FB-002–004 published in f4d355e42b96937af17fc9d297c6f511928abe92. No access to the reported Windows Project, and no change to installed V7 or historical release bytes.

## Audit and implementation checkpoint

V7 public bootstrap hard-requires Linux and mode 0700 via os.getuid; setup_backup.private and manager_upgrade.private repeat POSIX role admission; manager_upgrade.roles is Linux-only. V7 platform_operations already has os.rename no-replace on Windows and Linux renameat2; pilot has Windows locking support but Windows directory flush is a no-op. Existing byte/mode backup is not a verified NTFS ACL/ADS/recovery implementation. V7 Git admission rejects all filter.* configuration and all dirty protected paths; fresh inputs admit only byte-identical complete existing minimum Context; policy code rejects CRLF, and stageShared includes policy files. These are source-observed causes, not inspection of the external target.

New source-only primitives under candidates/cpa:
- platform_profile.py: portable names, alias/role and regular-node checks, native Win32 NTFS volume/current token SID/DACL inspection and narrow protected role validation; no POSIX ACL substitution. Native Windows path identity canonicalization verifies lexical/canonical chains and actual directory identity. Full transaction integration remains pending.
- filter_admission.py: strict standard LFS config and indexed/HEAD/planned attribute audit; blocks arbitrary filters before status; no target LFS program execution. Dormant LFS can be identified safely; active LFS remains a blocker for installation.
- lfs_evidence.py: canonical SHA-256 pointer, working content and local-object evidence without invoking filters, preserving original index. Canonical pointer subset only; external LFS storage/transport and extensions remain blocked.
- adoption_review.py: exact reviewed policy byte additions including CRLF, exact compatible/partial minimum Context review and explicit staging choices, preserved extra inventory and plan digest; no writes, no staging and no implicit Context repair. Authenticated validator and actual Git state must be supplied by future operator integration. Policy semantics need disposable rehearsal before apply.
- safe_git_state.py: filter-free staged/worktree and untracked observation using exact HEAD/index, canonical LFS pointer evidence and built-in Git normalization on non-filter paths; rejects intent-to-add/pending state. Not yet integrated into the authenticated installer.
- windows_backup.py: narrow current-user-owned NTFS tree, owner/group and ordered DACL semantics, supported attributes and bytes verified in separate backup/restore rehearsal; denies named streams and unsupported node types. Not a general ACL/SACL/ADS or interrupted installation recovery implementation.

## Observed verification

| Exact source | Environment | Result |
|---|---|---|
| 5d9eadabe4b99db427d3e9e0d021ec180838cffa | [Run 48258296330](https://github.com/devsabai/software-development-framework/actions/runs/48258296330) | Linux pass; Windows 3 exact Git root identity errors, native ACL check passed |
| d88f5e7d41a45a2486aca685eff4b9b8072478ae | [Run 48258511937](https://github.com/devsabai/software-development-framework/actions/runs/48258511937) | Linux and Windows primitive suites passed after canonical path fix |
| 0be36614930ab8d761749dcb1072418f6ef560a5 | [Run 48259466510](https://github.com/devsabai/software-development-framework/actions/runs/48259466510) | Linux passed; Windows LFS and status checks passed; backup default-owner mismatch |
| a997e3ad29da17abb764ab208520620f5df88121 | [Run 48259680888](https://github.com/devsabai/software-development-framework/actions/runs/48259680888) | Native Windows Server 2022 Python 3.12.10: 19 passed, 1 Linux-only skip; Ubuntu 24.04 Python 3.12.3: 18 passed, 2 Windows-only skips |

Both last jobs completed successfully; native Windows ACL and backup/stream gate explicitly passed. Local Linux 18 passed / 2 Windows skips; exact V6-backed V7 GSM source regression 8/8 passed. Test fixtures include synthetic records, pointer bytes and disposable Git repositories; the NTFS backup test contains a synthetic index file, not a complete install/recovery. Local Linux has no git-lfs binary. The LFS comparison to actual porcelain in the fixture is conditional on git-lfs executable availability; runner logs do not separately establish that conditional branch. No full V8 composition or release acceptance. CI verification branch is cpa/primitive-verification, not distribution.

Final V7 installed independent status/git-check: Manager 0.15.0, Context pass, exact managed bytes, 476 distribution files, 115 shared Git files, no recovery observed, personal setup-required and PM/RE disabled; lock/manifest unchanged. Remote V7 distribution/tag unchanged.

## Remaining gates

Full integration into a newly composed exact V8 Manager/independent bootstrap, V4/V5/V6/V7 compatibility, integration of admitted NTFS backup/rehearsal and actual transaction/recovery, active LFS installation and preservation including approved staging, approved adoption apply/staging and policy rehearsal, exact release integration tests on native Windows and Linux, old-release regression, delivery docs and independently verified distribution/tag. V7 remains the current published release. FB-002–004 remain open; no fixed release or actual external retest. Do not remove V7 Linux guard or advise bypassing it.
