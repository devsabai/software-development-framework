# CPA — Cross-platform & Project Adoption (DEC-076)

Status: Owner-approved development, P0 under UP-07 feedback. Target proposed Manager 0.16.0 / V8, independent Manager-only if contracts permit. V7 remains the current immutable controlled Linux release until a separately verified successor passes all gates. User reported Windows setup blocked before authenticated discovery; Git LFS configuration and untracked root Git policy and project-context paths were also reported. No direct inspection or writes to the external project authorized.

## Scope and gates

| Work item | Deliverable |
|---|---|
| CPA-01 | Audit exact V7 Linux-specific assumptions, Git/LFS and existing-file admission. |
| CPA-02 | Platform abstraction for file identity, protected role ownership/ACLs, reparse/case/path rules, locks, no-replace transactions, durability. |
| CPA-03 | Native Windows fresh Mode 01/02, clone and exact Manager upgrade; preserve Linux behavior. |
| CPA-04 | Standard verified Git LFS configuration only; no arbitrary executable filters, global config changes or managed-path filtering; preserve pointers/objects. |
| CPA-05 | Exact policy adoption/reuse or approved append-only changes; protect prior bytes and staged versions, explicit policy staging selection. |
| CPA-06 | Existing Context discovery and compatible reuse; partial additions only by reviewed plan; incompatible/migration/unknown state blocks. |
| CPA-07 | Protected backup/rehearsal and recognized recovery, Windows/NTFS and Linux; no blind overwrite. |
| CPA-08 | Native Windows and Linux focused and regression acceptance using disposable Projects; no WSL substitution. |
| CPA-09 | Current entry points, release review and limitations aligned to observed results. |
| CPA-10 | Controlled V8 composition preserving all exact historical identities, independent trust, release/tag/push only after required gates. |

## Acceptance contract

Both native Windows and Linux: Mode 01 and 02, fresh and clone, exact V4/V5/V6/V7 Manager-only transitions as applicable to verified compatible predecessor installations, unrelated staged/unstaged/untracked/ignored preservation, standard Git LFS, existing untracked policy and compatible Context reuse, backup/rehearsal, recognized interrupted upgrade recovery, application and personal configuration preservation. Negative gates cover unknown filter executables, filters affecting managed paths, partial/staged conflicting policy, path aliases/reparse points, unsafe ACL or role, drift, and unsupported operations. Do not run an external filter during read-only discovery before trust checks; do not silently change global configuration or disable filters for normal Git operations. Any admitted LFS execution must use independently verified executable/configuration and scope. No generic component migration or automatic merge of incompatible Context. Fresh/clone recovery remains explicitly inspect-only unless separately implemented and accepted. Verify exact distribution bytes and historical maps. No Stable/Production or actual external retest claim from fixtures.

Native Windows test environment required (local authorized runner or controlled hosted runner); do not remove platform gates in V7. Linux-only tests and mocked Win32 APIs do not prove Windows acceptance. If runner or actual evidence unavailable, stop release gate, report exact remaining work. Do not touch the reported external Project or its configuration. No dependency provisioning or actual AISDF installation unless separately authorized. Owner approved plan publication and development through controlled V8 subject to gates; no implicit release if incomplete.
