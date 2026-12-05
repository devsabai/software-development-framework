# INS — Installation readiness and documentation alignment

Owner requested one approval for routine installation, including shared selection and personal activation, and completion of INS-06/07. Source work does not authorize a particular consuming Project or bypass exact release admission. Baseline main d8f71bc6167ecf78059c934d698506f5eb321e91; distribution 388c18644a4da94bd70c3051ac4e5f8b258d522f.

## Evidence and scope

The [controlled V4 review](DRE_CONTROLLED_RELEASE_0121_REVIEW.md) remains the authority for Manager 0.12.1 / Publishing 0.12.0, with Core 0.3.1 and PM/RE 0.1.3. AISDF actual Linux migration and shared Git verification were completed; main and distribution were pushed. This is not generic fresh/upgrade production acceptance.

- INS-01–03: source candidate [install_session.py](../../candidates/ins/install_session.py) plans and binds target, exact V4 pins, Context, shared selection, personal allowlist, Git staging choice, inventory and digest. Mode 01 creates only Context and Manager resources; Mode 02 adds Core, selected shared Components and explicit personal selection, including empty list.
- INS-04: [clone_session.py](../../candidates/ins/clone_session.py) authenticates clean committed clone shared payload and index, hydrates exact ignored local store if absent, writes personal configuration only. It rejects an existing personal workspace; context reuse requires the three supplied reviewed minimum documents to match existing bytes.
- INS-05: [test_install_session_candidate.py](../../tests/test_install_session_candidate.py) passed 8/8 on Linux with independently pinned exact V4 helper bytes. Includes both modes, Context reuse, clone, invalid personal choice/Context, wrong digest, stale input, retained application, and injected interruption with retained journal and blocked retry. Two staging checks initially failed due to incorrect NUL parsing, fixed and rerun passed. This is source candidate testing, not final release acceptance.
- INS-06: README, bootstrap, release guide and setup workflow aligned to current V4 and explicitly distinguish source candidate from released capability. Historical component source README/package bytes remain untouched so exact released compositions remain reproducible.
- INS-07: [Controlled Local V5 Release](INS_CONTROLLED_RELEASE_0130_REVIEW.md), Manager 0.13.0, exact public CLI 4/4 plus source regression 8/8. Local distribution and tag created; remote and actual AISDF remain V4. General update/migration/recovery apply not admitted; no internal fixture bypass.

## Explicit one-approval contract

Read-only discovery first. One human decision binds the actual target, compatible reviewed release, route, Mode, shared selection, personal allowlist, backup/control roles, explicit Git staging choice and exact planned effects. The operator verifies the resulting digest, revalidates input and completes the authorized routine operations. No automatic fallback, commit, push or runtime provisioning. Shared and personal operations remain distinct internally. A clone does not install shared components again. A Context-only request does not uninstall existing Framework. Stop on drift, invalid/unknown state, unexpected path, recovery, privilege escalation, incompatible migration or instruction merge requiring review.

## Remaining acceptance gates

Candidate controls are external, disjoint same-filesystem directories; retained journal supports interruption inspection, not a general approved automatic recovery/rollback implementation. More crash-window, recovery admission, mode transition/update, actual external-target and platform tests are needed. Controlled V5 supports a bounded fresh existing root with no Framework/AGENTS/workspace conflicts or a clean committed clone without personal workspace through its independent launcher. No actual external or AISDF V5 installation claim. Python engine development remains deferred; Node-only link exception unchanged.

Run the focused suite with an independently authenticated V4 release directory:
```sh
AISDF_INS_V4_RELEASE=/path/to/verified-v4-release python -B -m unittest discover -s tests -p test_install_session_candidate.py -v
```
Do not treat an absent environment variable and skipped suite as acceptance. Source commit and controlled local tag made in INS-07. No remote push or installed Framework change.
