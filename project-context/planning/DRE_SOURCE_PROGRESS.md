# DEC-072 source candidate progress — 2026-12-05

Owner approved Python default, optional Node and Node-only symlink exception; subsequently deferred Python renderer implementation until actual use. [Architecture](../architecture/DIAGRAM_RENDERER_ARCHITECTURE.md) records exact scope.

Implemented in candidates/dre (source-only, not an admitted distribution):
- renderer_service.py: explicit scoped selection, no fallback, pending Python adapter and existing optional Node backend boundary.
- node_inventory.py: exact ignored/untracked legacy Node .bin link role; link target text and target file hash preserved independently; remaining path protections unchanged.
- compose.py: source overlay for Publishing 0.12.0 (selection, status freshness stamp, manifest provenance and runtime probe choice) and a non-release Manager inventory integration candidate without release descriptor. Frozen DEC-071 source and release identities unchanged. Persisted personal/shared configuration and new Manager/versioned distribution admission are not implemented.
- tests/test_dre_candidate.py: 9/9 passed on isolated Linux Python, zero final failure/skip. Tests include safe npm link backup equality, target drift, strict ordinary inventory, escape/absolute/dangling/chained/directory/embedded traversal, tracked/unignored link, config and hardlink rejection; default no Node call/probe, explicit Node selection/reset (mocked adapter, no actual browser claim), real PM document generation and freshness change, RE diagram pending/non-promotion and no new current pointer.

Actual Project read-only candidate inventory succeeded: 13,400 entries at time of scan before these documentation edits; Node runtime 12,498 entries with 12 admitted symbolic links; runtime inventory digest 471d9d1589f4f79ce063f0c86aac7212e3301eccbe83d56414f1017caeb6a3bd exactly matched the runtime subtree of the existing external backup. Not a full fresh backup match: newly added source changes require re-review. No actual runtime relocation, deletion, npm install or symlink changes. No Manager 0.12.0 migration policy change at runtime; no actual transition plan generated. The candidate removes the observed link blocker in read-only inventory, not in the already released operator.

Baseline main 6c79a0d, local distribution e11ce04, remote main ff4aebc. Actual installed Framework and historic release unchanged. Next: review new Manager/Publishing versioned package and distribution profile integration, exact new release acceptance, reverify/recreate actual operator-compatible backup and prepare actual plan, stop before separate Install approval. Python engine implementation remains deferred as requested; no complete diagram acceptance claim. No source commit/push/release authorized for new changes by inference.

## Subsequent versioned pre-install preparation

See [DRE_PREINSTALL_REVIEW.md](DRE_PREINSTALL_REVIEW.md): Manager 0.12.1 and Publishing 0.12.0 candidate, V4 verifier and exact-commit builder, 46 changed-component payload files, all 21 historical identities retained. Disposable exact source/distribution and actual historical snapshot migration/rollback with all Node links passed. 16 focused passes, no actual runtime move. Actual source commit/controlled release, final release acceptance, fresh backup and actual plan remain gated.
