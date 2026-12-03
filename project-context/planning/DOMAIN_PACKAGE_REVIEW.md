# PM/RE local draft package review

2026-11-30 | UP-02 | DEC-051 | Working implementation evidence, not formal acceptance.

## Scope and evidence

Previous Publishing v0.8.0 and ARC-008 work committed as 9d318f1 before starting UP-02. No push. New packages remain uncommitted for review.

| Package | Version | Artifact types / skeletons | Declared payload files |
|---|---|---|---|
| [PM](../../modules/project-management/README.md) | 0.1.0 | 14 | 23 |
| [RE](../../modules/requirement-engineering/README.md) | 0.1.0 | 8 | 17 |

Self-contained installed README, AI entry point, rules, validation checklist, changelog, artifact v0.4.0 and process v0.1.0 snapshots, template skeletons. Authoring specifications remain authoritative for new releases; installed snapshots govern installed release. Parent links in packaged snapshots replaced with source provenance; historical statements about implementation availability qualified. No change to approved field semantics. BRL template includes approvals[] because RE artifact specification §3 requires approval evidence even though §2 catalog does not list that field; this discrepancy remains for later schema review. Template placeholder identity/timestamps/nulls are not records or validated draft values; fill from actual evidence and check schema manually. Folder group names are pilot defaults, existing paths require approval. No automatic initialization.

Both manifests use ARC-003 contractVersion 0.1.0, Core >=0.2.0 <0.3.0 only. No Publishing or foreign Domain dependency. First versions have empty directFrom/migrations; no upgrade promised. Manager 0.1.0, Core 0.2.0 and Publisher 0.8.0 payload/runtime unchanged. No new dependency. Actual Project role/delegation policy, full executable validator, approval/issued and advanced publishing support remain pending. No public release, real Project writes or ISO conformity claim.

## Test results

`tests/test_domain_packages.py`: 5 tests passed. Package manifests, actual complete payload file sets, catalog/type/template required keys, internal Markdown links; PM-only, RE-only, both in separate temporary Projects via actual Manager plan/apply/status; same-version no-op; Core mandatory. Existing Markdown/application bytes and Project style override preserved, no generated outputs or Publishing install. No real Project installation; no live AI workflow, actual prior version update or migration exercised.

Full suite: 40/40 passed, no skips, 93.808 s (12 Manager + 23 Publishing + 5 package tests). Previous publishing demo unchanged. These are package/regression checks, not PM-V01–10, RE-V01–10 or UPG-T01–17 acceptance. All remain not-run.

## Next

UP-03 separately selected Publishing package/descriptor and lock integration design, followed by UP-04–06 compatibility, migration/recovery and actual-version testing. Owner-approved real pilot only after relevant gates; process defaults remain draft and reviewable.
