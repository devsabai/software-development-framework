# DEC-071 integration and candidate version plan

Date: 2026-12-05. Approved MFM-02–06 source/disposable scope only. No release, real migration, commit or push.

## Proposed component versions and compatibility

The following are engineering targets, not built or released identities. Keep all historical source/registry/tag identities immutable.

| Component | Current admitted release | Next source target | Reason / compatibility |
|---|---|---|---|
| Core | 0.3.0 | 0.3.1 | Add mandatory personal activation/session contract; retain exact 0.1.0 Context bundle if unchanged |
| PM | 0.1.2 | 0.1.3 | Review compatibility with Core 0.3.1, add no Domain dependency; retain artifact contracts if unchanged |
| RE | 0.1.2 | 0.1.3 | Same compatibility review independently |
| Publishing | 0.11.1 | 0.11.2 | Add shared-output review contract, review compatibility and path instructions |
| Manager | 0.11.0 | 0.12.0 | New explicit layout/profile, activation/transaction operator, trusted distribution support |

The existing PM/RE/Publishing declarations exclude Core 0.3.1. Proposed next declarations for independently tested compatible releases are >=0.3.0 <0.3.2; if implementation changes incompatible contracts, narrow to the demonstrated set instead. Do not alter a historical release descriptor, or publish a changed payload under an old version. Core version changes require explicit Context trust profile admission and package validation. A future distribution catalogue must preserve V1/V2 historical registry identities and independently admit the new Manager and verifier; the existing 0.11 verifier cannot authenticate a new release identity. Candidate source composition/descriptor packaging and new catalogue verification remain open; no new version is claimed by this document.

Shared manifest/lock metadata retains portable format 0.3.0 for the tested candidate because only its owning path changes. The new shared policy is explicit project-config schema 0.1.0, with layout .framework/installed and .framework/manager. A legacy layout cannot be adopted by inference. Future versioned profile must preserve old journal locations and bind exact new root roles. Actual legacy-to-new transition requires separate plan, exact recovery reconciliation and independent backup/restore; no migration gate waived.

## Source-only command flow

For a designated disposable fixture with externally supplied trusted release pins and an already validated Context:
1. Prepare tracked exact portable operator and local release store, independently verify their bytes; do not execute a tracked operator merely because Git tracked it.
2. Plan explicit shared component selection (Core required, optional PM/RE/Publishing); apply only exact approved digest.
3. Inspect trusted Context, release integrity and local recovery. New clone has no personal selection.
4. Plan a personal profile or explicit allowlist; apply only the personal configuration and verify readback.
5. For Domain tasks call the readiness/session gate before loading selected AI instructions. Revalidate before writes/resume; the gate is workflow policy, not access control.
6. For interrupted layout operation, stop ordinary work; independently verify release identities and inspect the recovery plan. Apply only separately approved recovery digest, preserve observed backup/aborted trees.
7. Validate current outputs, retained history hashes, portal links/markers and exact Git index bytes against canonical source and profile; Human review of privacy, approval and history retention remains separate.

The source-only CLI is [mfm_operator.py](../../candidates/mfm/mfm_operator.py). It requires explicit fixture designation and independent trust-file digest; it refuses the source Project and ancestor/descendant paths. It is not a supported 0.11 operator or installed agent. Full versioned Bootstrap Mode 01 creation, Mode 02 operator/Context provisioning from an empty Project, new release package composition and historical distribution support remain required before MFM-03/04 acceptance. Current tested setup begins after trusted operator and Context preparation. No implicit use of an old Manager in the new layout.

## Acceptance limits

Candidate layout transactions use directory no-replace, exact journal and explicit rollback/abort; no auto-uninstall, migration, downgrade or same-version identity substitution. Only known exact 0.11-era component releases can be admitted by the reused legacy helpers. Journal-write interruption that leaves unknown evidence fails closed for review. No hardware-loss, distributed locking, arbitrary external writer or complete Windows safety claim. Full source regression, Windows native operation/clone acceptance, live independent AI entry point use, browser Publishing and additional recovery boundaries remain unverified.

## Subsequent source integration — 2026-12-05

Version targets unchanged. Actual composed Core compatibility is deliberately narrower (>=0.3.1 <0.3.2) for the three consumers. See [latest pre-install evidence](MFM_PREINSTALL_REVIEW.md) for exact-commit builder, independent launcher, V3 fixture, personal/session/Git gate and exact migration/backup candidate. The previous source-only fixture statements describe the earlier checkpoint; installed-project status/Git/session/personal setup and explicit migration operations are now composed and tested on disposable targets. Generic shared mutation/recovery, actual production bootstrap/adoption and cross-host/full acceptance remain gated.
