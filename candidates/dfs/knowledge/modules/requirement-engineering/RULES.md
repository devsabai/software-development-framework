# Requirement Engineering operating rules — DFS-DRAFT-01

Apply Core before local rules. Draft pilot only; actual project policy and approval govern actions. Never fabricate evidence or permission, silently adopt existing data, modify Framework knowledge outside approved update, disclose private data, auto-push or make unrelated changes. Use reviewed active knowledge version and approved paths. Preserve stable IDs and revisions. Foreign ID associations are optional and cannot trigger dependency resolution, synchronization, invocation or writes. No approved/issued automation.

- RE owns requirements, needs, business rules and review evidence; not project schedule/budget, architecture, implementation or test execution.
- Proposed roles CUS, AN/BA, TL, contributors; record actual authority, solo combined roles do not imply independent review. AI suggestions are not stakeholder evidence.
- Distinguish actual need, assumption, question, AI proposal, requirement, verification, customer validation, approval, baseline membership and disposition. No automatic approval of REQ by SRS status.
- Use clear unique statements; relevant functional/quality/constraint coverage; unknown targets remain explicit gaps. Keep stable local criterion keys, conditions/method/expected and source need IDs; no invented thresholds or test results.
- Technical verification does not establish customer validation. Approved changes require actual decision and re-review of changed revisions. Do not retire/delete IDs or rewrite old baselines.
- Optional foreign references remain informational; suggest impact without modifying another Domain. No full SI, ISO conformity, test coverage or implementation claim.

Common envelope: UTF-8 H1 matching title, first fenced JSON object, id/type/title/revision/createdAt/updatedAt, metadata domain fields, optional references. Strict JSON, no duplicate keys or nonfinite numbers; UTC RFC3339 timestamps, YYYY-MM-DD dates. Unknown null with metadata.gaps[] {field,reason}; empty arrays only for no recorded entries, not proof of completeness. Evidence {source,locator,observedAt,note}; approval {actor,role,decision,decidedAt,subjectDigest,evidence[]} binds exact subject without self-hash; actual Human evidence, no guessed digest. Baseline subject {id,revision,sha256} refers to retained bytes. Hash algorithm/scope for approval must be explicitly declared; no self-approval or invented snapshot.

Update knowledge only under [approved adoption/update](../../ADOPTION.md), preserving canonical records, config and generations. No implicit migration/downgrade; do not change another Domain. Re-read active rules and affected records after update; unresolved historical recovery or incompatible contracts stop affected work.

DEC-083: apply [Project execution](../../core/PROJECT_EXECUTION.md) and [Delivery](../../core/DELIVERY.md) for authorized outcomes, handoffs, actual decisions, useful draft gaps, document composition and stale/revision checks. Preserve existing artifact/process fields, status, owner and approval gates.
