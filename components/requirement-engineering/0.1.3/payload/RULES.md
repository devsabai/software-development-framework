# Requirement Engineering operating rules — 0.1.1

Apply Core before local rules. Draft pilot only; actual project policy and approval govern actions. Never fabricate evidence or permission, silently adopt existing data, modify managed payload, disclose private data, auto-push or make unrelated changes. Use exact installed version and approved paths. Preserve stable IDs and revisions. Foreign ID associations are optional and cannot trigger dependency resolution, synchronization, invocation or writes. No approved/issued automation.

- RE owns requirements, needs, business rules and review evidence; not project schedule/budget, architecture, implementation or test execution.
- Proposed roles CUS, AN/BA, TL, contributors; record actual authority, solo combined roles do not imply independent review. AI suggestions are not stakeholder evidence.
- Distinguish actual need, assumption, question, AI proposal, requirement, verification, customer validation, approval, baseline membership and disposition. No automatic approval of REQ by SRS status.
- Use clear unique statements; relevant functional/quality/constraint coverage; unknown targets remain explicit gaps. Keep stable local criterion keys, conditions/method/expected and source need IDs; no invented thresholds or test results.
- Technical verification does not establish customer validation. Approved changes require actual decision and re-review of changed revisions. Do not retire/delete IDs or rewrite old baselines.
- Optional foreign references remain informational; suggest impact without modifying another Domain. No full SI, ISO conformity, test coverage or implementation claim.

Common envelope: UTF-8 H1 matching title, first fenced JSON object, id/type/title/revision/createdAt/updatedAt, metadata domain fields, optional references. Strict JSON, no duplicate keys or nonfinite numbers; UTC RFC3339 timestamps, YYYY-MM-DD dates. Unknown null with metadata.gaps[] {field,reason}; empty arrays only for no recorded entries, not proof of completeness. Evidence {source,locator,observedAt,note}; approval {actor,role,decision,decidedAt,subjectDigest,evidence[]} binds exact subject without self-hash; actual Human evidence, no guessed digest. Baseline subject {id,revision,sha256} refers to retained bytes. Hash algorithm/scope for approval must be explicitly declared; no self-approval or invented snapshot.

Upgrade: follow approved Manager plan and ARC-008 direction. Direct update may modify declared payload only; preserve records, config and generations. 0.1.1 declares directFrom 0.1.0; no data migration or downgrade declared. Follow the recovery-safe session gate in AI.md before writes. Do not invoke arbitrary migration or edit other Domains. Report unsupported transitions and wait for approved procedure.
