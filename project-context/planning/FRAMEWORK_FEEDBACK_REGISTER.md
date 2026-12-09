# Framework Feedback Register

Independent source-Project planning record; no dependency on PM, RE, Publishing or personal module activation. Originally recorded as planning documentation; following DEC-075 continuation approval, intake is active. Not a running feedback service or an automatic authorization to fix/release. See [UP-07 external dogfooding plan](UP07_EXTERNAL_DOGFOODING_PLAN.md) and [Usage & Evidence Guide](UP07_EXTERNAL_USAGE_GUIDE.md).

## Register convention

Assign stable FB-NNN IDs after inspecting existing entries. Record only authorized, sanitized facts; reference evidence rather than retaining private raw content. Keep original reported release separate from the fix release and distinguish user report, reproduced fixture, actual external retest, Owner acceptance and outstanding gaps. Track open/triaged/planned/fix-verified/awaiting-external-retest/closed dispositions without fabricating evidence. New fixes require their own authorized scope and release gates.

For every entry record: ID, source Project (or authorized alias), exact affected Framework/Component version and distribution where known, scenario, expected behavior, observed behavior, evidence/provenance, classification, resolution or proposed action, target/fixed release, technical verification, external retest, disposition, and remaining limitations.

## FB-001 — Serena Tunnel installation blocked by unrelated untracked configuration

| Field | Recorded value |
|---|---|
| Feedback ID | FB-001 |
| Source Project | serena-tunnel (user-reported) |
| Affected release | V5, Manager 0.13.0 |
| Affected distribution | 11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2 |
| Affected Component | Manager; Git setup gate |
| Scenario | Fresh Setup, Mode 02; unrelated untracked .serena/.gitignore and .serena/project.yml |
| Expected behavior | Allow a verified-safe setup while preserving unrelated files and Git state |
| Actual behavior | V5 Clean Git Working Tree gate blocked setup before apply |
| Evidence | Owner-reported V5 setup response in discussion; no direct external Project inspection. Technical reproduction and acceptance documented in [GSM release review](GSM_CONTROLLED_RELEASE_0150_REVIEW.md) and [actual AISDF adoption review](GSM_ACTUAL_ADOPTION_REVIEW.md) |
| Classification | Installation usability / Git policy limitation |
| Resolution | DEC-074 Verified Safe Git State; generic path conflict classification, Git preservation, backup/rehearsal and exact plan gates |
| Fixed release | V7, Manager 0.15.0, distribution 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| Technical verification | Passed within controlled Linux disposable Serena scenario (fresh/clone) and recorded GSM focused acceptance; exact remote V7 verified |
| Actual external retest | Not yet confirmed; no actual Serena Tunnel writes or inspection |
| Disposition | Fix verified; awaiting external retest |
| Remaining limits | Controlled Linux, not Stable/Production; existing unsupported or conflicting Git states still block. Fresh/clone interrupted recovery inspection-only. |

Future feedback may be added when supplied by Owner under authorized recording scope. Do not treat this register as a permission grant or automatically schedule development.

## FB-002 — Native Windows installation unsupported

| Field | Recorded value |
|---|---|
| Source | Owner-reported Windows Project (alias not provided) |
| Affected release | V7 Manager 0.15.0 / 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| Component | Manager |
| Actual | Authenticated git-discover blocked on Windows before approval; both modes affected |
| Expected | Native Windows verified setup without WSL dependency |
| Evidence | Supplied AI response only; no direct target inspection; no reported installation or edits |
| Classification / priority | Installation compatibility / P0 |
| Resolution plan | [CPA](CPA_CROSS_PLATFORM_ADOPTION_PLAN.md) CPA-01–03,07–10 |
| Fixed release | Controlled V8 Manager 0.16.0 / 227117d96e62d41a3092bd676ccf96e53ca288c0 |
| Technical verification | [Exact CPA release review](CPA_CONTROLLED_RELEASE_0160_REVIEW.md) verified Native Windows/Linux disposable setup, adoption, exact upgrade/recovery; real target uninspected |
| External retest | Pending |
| Disposition | Technical fix verified — awaiting actual external retest |

## FB-003 — Git LFS configuration blocked

| Field | Recorded value |
|---|---|
| Source | Owner-reported Windows Project (alias not provided) |
| Affected release | V7 Manager 0.15.0 / 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| Component | Manager |
| Actual | Reported filter.lfs.* flagged by V7 preflight; standard status not independently verified |
| Expected | Conditionally admit independently verified standard LFS without arbitrary filters or managed-path transforms |
| Evidence | Supplied AI response only; no direct target inspection; no reported installation or edits |
| Classification / priority | Installation compatibility / P0 |
| Resolution plan | [CPA](CPA_CROSS_PLATFORM_ADOPTION_PLAN.md) CPA-04,08 |
| Fixed release | Controlled V8 Manager 0.16.0 / 227117d96e62d41a3092bd676ccf96e53ca288c0 |
| Technical verification | [Exact CPA release review](CPA_CONTROLLED_RELEASE_0160_REVIEW.md) verified Native Windows/Linux disposable setup, adoption, exact upgrade/recovery; real target uninspected |
| External retest | Pending |
| Disposition | Technical fix verified — awaiting actual external retest |

## FB-004 — Existing untracked policy and Context adoption

| Field | Recorded value |
|---|---|
| Source | Owner-reported Windows Project (alias not provided) |
| Affected release | V7 Manager 0.15.0 / 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d |
| Component | Manager |
| Actual | Reported untracked .gitignore, .gitattributes and project-context overlap V7 reserved scope |
| Expected | Review exact compatible existing data, preserve and reuse or approve safe additions |
| Evidence | Supplied AI response only; no direct target inspection; no reported installation or edits |
| Classification / priority | Installation compatibility / P0 |
| Resolution plan | [CPA](CPA_CROSS_PLATFORM_ADOPTION_PLAN.md) CPA-05–06,08 |
| Fixed release | Controlled V8 Manager 0.16.0 / 227117d96e62d41a3092bd676ccf96e53ca288c0 |
| Technical verification | [Exact CPA release review](CPA_CONTROLLED_RELEASE_0160_REVIEW.md) verified Native Windows/Linux disposable setup, adoption, exact upgrade/recovery; real target uninspected |
| External retest | Pending |
| Disposition | Technical fix verified — awaiting actual external retest |
