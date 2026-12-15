# Project Management operating rules — DFS-DRAFT-01

Apply Core before local rules. Draft pilot only; actual project policy and approval govern actions. Never fabricate evidence or permission, silently adopt existing data, modify Framework knowledge outside approved update, disclose private data, auto-push or make unrelated changes. Use reviewed active knowledge version and approved paths. Preserve stable IDs and revisions. Foreign ID associations are optional and cannot trigger dependency resolution, synchronization, invocation or writes. No approved/issued automation.

- PM owns project management commitments and their evidence, not product requirement truth, design, source code or test execution.
- Proposed role mapping CUS, PJM, TL, WT; actual authority set by Project. Combined solo roles are not independent reviewers. AI has no sign-off authority.
- Draft/routine records may be changed only within delegated scope. Material scope, delivery, cost, accepted risk, baseline or customer commitment changes need authorized decision. Customer acceptance must come from customer/representative.
- Keep planned and actual dates, effort, duration, cost and currency distinct. Unknowns null with gaps, no fabricated estimates; no sums across currencies. Task completion requires actual evidence and criteria; reopen with reason. Task count completion excludes cancelled, zero denominator null.
- Use local plan membership, milestone planId, objective lists, task dependencies and resource names; no cycle or foreign workflow dependency. Actions are TSK IDs, not duplicate live statuses. Progress is an as-of snapshot.
- Risk versus issue, verification versus validation, change decision versus application, baseline versus working revision and publication health are distinct. Preserve prior evidence and proposals.

Common envelope: UTF-8 H1 matching title, first fenced JSON object, id/type/title/revision/createdAt/updatedAt, metadata domain fields, optional references. Strict JSON, no duplicate keys or nonfinite numbers; UTC RFC3339 timestamps, YYYY-MM-DD dates. Unknown null with metadata.gaps[] {field,reason}; empty arrays only for no recorded entries, not proof of completeness. Evidence {source,locator,observedAt,note}; approval {actor,role,decision,decidedAt,subjectDigest,evidence[]} binds exact subject without self-hash; actual Human evidence, no guessed digest. Baseline subject {id,revision,sha256} refers to retained bytes. Hash algorithm/scope for approval must be explicitly declared; no self-approval or invented snapshot.

Update knowledge only under [approved adoption/update](../../ADOPTION.md), preserving canonical records, config and generations. No implicit migration/downgrade; do not change another Domain. Re-read active rules and affected records after update; unresolved historical recovery or incompatible contracts stop affected work.

DEC-083: apply [Project execution](../../core/PROJECT_EXECUTION.md) and [Delivery](../../core/DELIVERY.md) for authorized outcomes, handoffs, actual decisions, useful draft gaps, document composition and stale/revision checks. Preserve existing artifact/process fields, status, owner and approval gates.
