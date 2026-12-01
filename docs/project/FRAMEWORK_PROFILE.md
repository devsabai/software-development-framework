# Framework Profile

Tracked installation mode approved under DEC-065; see [actual clone acceptance](../planning/TRACKED_INSTALLATION_CLONE_REVIEW.md). This operator guide is not a duplicate pin catalogue. [Manifest](../../.framework/manifest.json) is desired component selection authority and [portable lock](../../.framework/framework.lock.json) records exact installed identities. Actual Manager verification is required before Project writes.

## Verified operator

Use independently verified external Manager 0.7.0 from the [release catalogue](../../releases/LOCAL_PILOT_UP074_REGISTRY.json), [trusted registry anchor](../../releases/LOCAL_PILOT_UP074_REGISTRY.sha256) and [release guide](../../releases/README.md). Verify the package against the reviewed anchor, extract externally, then run status with explicit registry options. Offline integrity alone does not verify provenance. Run git-check for shared state, and review the applicable history range before integration. Do not derive trust solely from the lock. No automatic update or reinstallation on clone.

## Session and recovery

Read [installed Core](../../.framework/core/README.md) and selected Module entry points, [PM](../../.framework/modules/project-management/AI.md) or [RE](../../.framework/modules/requirement-engineering/AI.md). Stop writes if Manager reports drift, active operation or pending recovery; preserve journals and request exact authorized recovery. Local transaction/marker, workspace, release storage, runtime and derived outputs are ignored; shared payload and manifest/lock are tracked. Keep independent verified backups and do not copy local journals to another target. Source and installed bytes are separate. No dependency installation or publication without separate approval.
