# Project Management validation checklist — 0.1.0

AI/Human checklist, not executable validator or proof of process acceptance. Report check ID, status pass/fail/not-run/unverified/not-applicable, actual evidence and reason. Required failed/unavailable checks prevent verified claims. Draft gaps explicit; not all draft records publishable.

V-01 Active knowledge identity, selection, authority, path and ownership: actual local files/version and selected domain, approved scope, no cross-domain writes. No Manager pin or activation required.
DEC-083 delivery supplement: apply [Delivery](../../core/DELIVERY.md) actual content, source provenance, format and layout checks for requested documents using verified host capabilities, whether or not a Publisher is present. V-05 below is Publisher-specific; absent Publisher is not a blocker when another authorized exporter is actually verified. Record V-05 applicability honestly and separate delivery check evidence. Full view, actual file and missing format/approval must be reported; no fabricated pass.

DEC-084 schedule supplement (no new validation ID): check [Schedule](SCHEDULE.md) source mapping and dates, inclusive range convention, invalid/TBD rows, actual vs planned, dependency/capacity gaps, full table coverage, rendered Gantt dates/labels and provenance, actual format/layout and issue gates. Missing renderer is partial/blocked for requested visualization. Preserve inherited checks below.

V-02 Canonical envelope, H1, unique/reserved Project IDs, local type/prefix, timestamps, revisions and strict JSON. Check prior hashes; preserve actual history.
V-03 Required metadata keys, meaningful null/gaps, optional reference syntax. Inspect authorized local records; unavailable foreign target is diagnostic only.
V-04 Domain semantic checks:
- PM-V01–10 in process snapshot remain not-run; use them for later real-use acceptance.
- Check local membership and type/prefix, milestone/plan relation, objective subset, resource names, unique task IDs, acyclic local dependency graph.
- Check planned/actual date ordering, nonnegative finite effort/duration/cost, currency and unknowns; no assumed actuals or invalid mixed-currency aggregates.
- Check task state, criteria/evidence, blockers and reopen/cancel rationale. Review risk/issue distinction, correction follow-up, task-count metric formula/as-of.
- For significant change, agreement, baseline and delivery, inspect actual authorized actor and exact scope/evidence; preserve old snapshots. If proof or mechanism absent, report pending; do not approve/issue.
V-05 Output health: optional Publisher validates supported recipe, same canonical snapshot, output hashes and style; if unavailable/unsupported report not-run/stale. Data-verified-draft is not approval or visual QA.
V-06 Handoff: record actual writes/IDs/revisions, authority, gaps, check evidence, output status and next step. No test claims without execution.
