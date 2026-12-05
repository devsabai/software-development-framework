# Agent Work Record — AWR v1

Local working data, not a canonical Project artifact or PM task. UTF-8 Markdown with H1, first fenced JSON object, then concise narrative/evidence. Use `.workspace/work/AWR-001.md` by convention. Allocate AWR-NNN locally, inspect existing IDs and never overwrite an existing record. IDs are local, not the Project-wide artifact namespace; no inbound references from Project records. No required index, provider-specific memory or transcript.

## Required metadata

Use strict JSON (no duplicates/nonfinite values), UTC RFC3339 timestamps, revision positive integer, retain createdAt and increment revision with meaningful change. Required fields: id, type (`core.agent-work-record`), title, revision, createdAt, updatedAt, metadata. metadata contains:

| Field | Meaning |
|---|---|
| intent | execution, continuation or authorized planning |
| status | planned, waiting-for-approval, in-progress, blocked, suspended, validating, completed, failed, cancelled |
| request, objective, scope, outOfScope, expectedResults | concise original intent and bounded outcomes |
| steps | ordered objects with stable id, title, status, acceptanceCriteria, result, evidence, changedPaths |
| approvals | actual actor, action, scope, subject/target/digest as applicable, evidence, validity; empty if none |
| repositoryBaseline | branch/upstream/integration ref, initialCommit, lastVerifiedCommit, observedUpstreamCommit, freshness, workingTreeState, lastVerifiedAt; full Git IDs or null with reason |
| inputs | relevant relative path, SHA-256 or observed absence, artifact ID/revision where applicable; no secret values |
| reconciliation | current, stale, under-review, revalidation-required, replan-required, conflict, unverified; reason and evidence |
| blockers, decisions, changedPaths, validation | observed facts and relevant rationale |
| nextAction | specific next operation or null for terminal state |
| assignment | optional local owner/agent label; no provider account ID |
| handoff | latest checkpoint, remaining work and limits |

Unknown values null with reason; empty list means no recorded entries. No fake timestamps, tests, approval or authority. Optional local references to canonical artifacts allowed; no backlinks. Avoid full sensitive command output. AWR snapshots are advisory working context; real current Project evidence is authoritative.

## Status and persistence

planned -> waiting-for-approval or in-progress; in-progress -> blocked/suspended/validating/failed; validating -> completed only after acceptance and promotion, or back to in-progress/blocked/failed. Blocked/suspended/waiting may resume after gate resolution and reconciliation. Cancelled/failed/completed are terminal for that run; reopening requires explicit reason and new validation, no automatic continuation. Step status: pending, in-progress, completed, blocked, failed, skipped (reason required), revalidation-required. A completed step may reopen when inputs or evidence change. Do not mark dependent steps current if prerequisite invalidated. Distinguish test pass/fail/not-run/unverified/not-applicable.

Before save compare actual record revision and exact bytes with observed copy. Single writer; if mismatch, stop and reconcile; do not blind overwrite. Use exclusive initial create and same-directory temporary file followed by atomic replacement if supported, flush, read back and verify. This limits partial writes, not a distributed CAS or hardware-loss guarantee; no unsafe path traversal, symlink/reparse point or concurrent writer. On save failure preserve last readable record and report. Before side effect save in-progress; after each result save evidence and next action. If abrupt interruption occurs between action and save, inspect actual changed paths and results before retry.

## Minimal illustrative plan

```json
{
  "id": "AWR-001",
  "type": "core.agent-work-record",
  "title": "Review selected feature",
  "revision": 1,
  "createdAt": "2026-12-01T00:00:00Z",
  "updatedAt": "2026-12-01T00:00:00Z",
  "metadata": {
    "intent": "execution",
    "status": "planned",
    "request": "Implement selected feature",
    "objective": "Meet agreed criteria",
    "scope": ["selected feature"],
    "outOfScope": ["deployment"],
    "expectedResults": ["verified feature"],
    "steps": [{"id":"S1","title":"Inspect requirements","status":"pending","acceptanceCriteria":["inputs verified"],"result":null,"evidence":[],"changedPaths":[]}],
    "approvals": [],
    "repositoryBaseline": {"branch":null,"upstream":null,"integrationRef":null,"initialCommit":null,"lastVerifiedCommit":null,"observedUpstreamCommit":null,"freshness":"not-applicable","workingTreeState":null,"lastVerifiedAt":null,"reason":"non-Git example, verify actual files"},
    "inputs": [],
    "reconciliation":{"status":"unverified","reason":"not yet inspected","evidence":[]},
    "blockers": [],
    "decisions": [],
    "changedPaths": [],
    "validation": [],
    "nextAction": "Inspect requirements",
    "handoff": "No work executed"
  }
}
```

Illustrative only, not a real request, record or approval. Never seed it automatically.
