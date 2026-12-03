# UP-07.05 — Project Context, Incremental Adoption, Agent Integration and Git Policy

Status: Exact scope separately Owner-approved and executed; [actual adoption review](INTERNAL_DOGFOODING_ADOPTION_REVIEW.md) records required scoped acceptance and authority cutover. Original proposed design below retained as historical reviewed plan; future actions require separate approval.

## 1. Objective and boundaries

Use the actual installed Core 0.2.2, PM 0.1.1, RE 0.1.1 and Publishing 0.11.0, with verified external Manager 0.7.0, to manage real Framework development. Source/target are the same repository but roles remain distinct. Keep product specifications, code, release identities, historical decisions, Roadmap and previous evidence; no move, deletion, bulk conversion, formal approval or baselining. Only selected draft records from real evidence. PM and RE remain independent and may reference optional IDs, never invoke/edit each other.

Before any approved adoption: complete UP-07.4, verify the portable shared installation and local transaction isolation, and obtain separate UP-07.05 scope approval. Until then preserve the verified tracked portable installation and local recovery files unchanged. Confirm exact repository, Git branch/HEAD and explicitly authorized fetch; stop for behind/divergence or unrecognized dirty changes; verify current Manager status, no pending recovery; recheck backup and current input hashes; inspect actual Project paths and existing/retired IDs across both domains (exclude managed templates, examples and disposable work). Save per-step work checkpoints. Do not replay prior apply. If any exact proposed write scope changes, review before applying. Use a single writer. Existing backups predate installation and portable transition respectively; retain both and create a separately approved independent pre-adoption backup of the current complete tree and verify restore outside the target before changing project authority or creating canonical records. No replacement of previous backups.

## 2. Shared Project context and portable installation profile

Propose new Project-owned docs/project/CONTEXT.md for purpose, constraints, roles and delegation, source/installed boundaries, selected scope, supported workflow and authority mapping. It should link actual product design/decision sources, not reproduce them. Owner determines scope and material changes; AI may draft and perform authorized routine work, never sign off. Role allocation for PM/RE is proposed (Owner as accountable decision maker, AI assistant as contributor); do not invent customer, team, estimates or approval records.

Propose docs/project/FRAMEWORK_PROFILE.md as portable operator guidance: approved tracked-installation mode, compatible Manager identity, relative release-guide/trust catalogue locations and verification/recovery instructions. The tracked Manager-owned manifest is the desired pin authority and portable lock the installed identity authority; do not duplicate mutable component pins or hashes in a second authoritative profile. No absolute staging paths, temporary folders, local identity, secrets or links to workspace. Current portable release anchor: 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 (UP-07.4); prior UP-06.5 anchor retained for historical legacy operations. Confirm actual state with Manager on every clone/host. Changing desired pins requires separately reviewed component operation, no automatic latest; profile links to manifest/lock instead of maintaining another pin list. Both documents remain proposed until approval.

## 3. Incremental PM adoption

Read installed PM AI.md, RULES.md, artifact/process specifications, VALIDATION.md and exact templates. First controlled scope: UP-07.05–.10, with the UP-07.01–.04 review retained as historical evidence, no duplicated completed tasks. Propose PLN-001 for current internal dogfooding, OBJ-001 for observable real-use acceptance, MLS-001 for UP-07 completion and one task per remaining work item. IDs below are candidates; inspect full Project ID namespace and retired/reserved IDs before creating; if conflict, report revised mapping. New records revision 1, actual UTC timestamps; use allowed statuses, actual evidence and explicit null/gap reasons. Unknown dates, estimates, owners, cost, resources or approvals must not be guessed. Do not mark an item completed until its criteria are met. Proposed mapping:

| Existing work item | Candidate PM ID | Completion evidence |
|---|---|---|
| UP-07.05 | TSK-001 | Owner-approved context, mapping, Agent entry and Git policy; validated new records |
| UP-07.06 | TSK-002 | Actual PM workflow and evidence, PM-V checks |
| UP-07.07 | TSK-003 | Actual RE workflow and evidence (PM tracks work only, no RE writes) |
| UP-07.08 | TSK-004 | Actual intent/checkpoint/resume and Git isolation evidence |
| UP-07.09 | TSK-005 | Selected supported draft publishing recipes validated and verified |
| UP-07.10 | TSK-006 | Reviewed evidence/gaps, Owner acceptance decision (no AI sign-off) |

Proposed initial 9 PM records (1 plan, 1 objective, 1 milestone, 6 tasks), under documents/markdown/project-management/records/{plans,objectives,milestones,tasks}/, filenames exact IDs plus approved convention. Use PM P01/P02/P04 and V-01–06, including required keys, membership, local acyclic dependencies, actual evidence, dates/effort gaps. Optional agreementId remains null with reason if no actual agreement artifact; no formal approval baseline. UP-07.1 and UP-08–10 remain high-level Roadmap items, not adopted into this first plan; no authorization to execute them. Later active phases may be scoped into separate approved plan updates.

Authority cutover proposal: docs/planning/ROADMAP.md remains authoritative for phase sequence, scope and conditional gates; after validated adoption it points to the PM plan/tasks for detailed adopted task status. Existing historical review remains evidence; do not maintain a second active task status table. Update high-level UP-07 status only when appropriate from verified PM evidence, no automatic sync. Record exact old-to-new mapping and cutover decision outside workspace.

## 4. Incremental RE adoption

Read installed RE AI.md, RULES.md, artifact/process specifications, VALIDATION.md and exact templates. Create a draft CTX-001 product context and SRS-001 draft specification; capture actual Owner needs from approved DEC-018/035/042/050/063 and source design evidence. Candidate NED-001 (independently selectable/versioned components), NED-002 (safe exact install and local agent continuation), NED-003 (canonical Markdown and derived document delivery). Proposed initial requirements:

| Candidate ID | Subject | Durable source |
|---|---|---|
| REQ-001 | Independent component versioning | DEC-018 |
| REQ-002 | Independent Module architecture / optional references | DEC-035, ARC-002 |
| REQ-003 | Exact install/update authorization, preserved records, recovery | DEC-050, ARC-008 |
| REQ-004 | Optional disposable workspace, no canonical reverse dependency | DEC-063 |
| REQ-005 | Authorized Git freshness, approval before behind sync, actual-state reconciliation and checkpoints | DEC-063 |
| REQ-006 | Canonical Markdown and consistent derived draft formats | DEC-042 |

Proposed initial 11 RE records (1 context, 3 needs, 6 requirements, 1 specification) under documents/markdown/requirement-engineering/records/{contexts,needs,requirements,specifications}/. Use draft status, explicit source evidence locators in durable source docs, stable local criterion keys with condition/method/expected, real needIds, no invented stakeholder quotes, test results, thresholds or approval. V-01–06, trace membership, status/disposition/category and gap validation before any publish. Requirements are working draft records for the selected scope, not retroactive RE-approved artifacts: existing approved product decisions/specifications remain normative; change authority only by separate explicit review. No automatic change to code or architecture based on a draft requirement. Later RE adoption or expansion separately approved as needed.

## 5. Agent integration (Project-owned AGENTS.md)

Propose a narrow additive section, retaining all existing root rules: for source implementation, use source-repository guidance and exact product specifications; for consuming-Project PM/RE/Publishing tasks, verify current installed Manager state and read installed Core README/ARTIFACTS/AGENT_WORKFLOW/AGENT_WORK_RECORD/AGENT_WORKSPACE and selected Module entry/instructions. Classify intent before writes, distinguish the two roles in mixed requests, require approval for consequential actions, no automatic cross-domain writes. Read docs/project/CONTEXT.md and desired profile only after created; actual manifest/lock and Manager status govern installed state, never use Development Source to replace installed packages. Missing local install or failed integrity -> read-only Project work and request approved plan; source development remains bounded by existing source rules. No required provider or local path. Preserve root AGENTS.md prior bytes as backup; modify only reviewed section, validate links, no managed payload edits.

## 6. Git policy — revised tracked installation direction

Owner approved the same tracked installation model for this repository as general software Projects (DEC-065). Portable implementation, local release and actual metadata transition passed within scope under [UP-07.4](TRACKED_INSTALLATION_DESIGN.md). [Exact Git policy proposal](TRACKED_INSTALLATION_GIT_POLICY.json) was separately approved, applied and verified; [exact staging scope](TRACKED_INSTALLATION_STAGING_SCOPE.json) was separately approved, staged and committed locally; actual index and history verified. No wholesale /.framework/ ignore; future staging/commit requires separate authorization.

| Data | Proposed shared Git policy |
|---|---|
| Product source, tests, design/decisions, review, release metadata | Track as before |
| docs/project/CONTEXT.md, FRAMEWORK_PROFILE.md and approved adoption mapping | Track after separate commit approval |
| Canonical draft PM/RE Markdown under documents/markdown/ | Track after separate commit approval; review privacy and ID conflicts |
| .framework/core/, modules/, infrastructure/, manifest.json, framework.lock.json | Already tracked as complete exact managed state; preserve bytes and existing .gitattributes |
| .framework/transactions/ and .framework/.operation-in-progress | Ignore local recovery state; preserve, never delete to pass verification |
| .framework/history/ if encountered; Project settings/overrides | Review exact policy separately; no implicit move, tracking or deletion |
| documents/generated/, documents/versions/, documents/index.html, documents/version.html and local portal transaction marker | Ignore derived outputs; retain history locally |
| .workspace/, release storage, local runtime | Existing ignore rules unchanged; no shared workspace history |

Applied root ignore rules (preserve): /.framework/transactions/, /.framework/.operation-in-progress, /documents/generated/, /documents/versions/, /documents/index.html, /documents/version.html, /documents/.portal-in-progress. Check exact paths, existing tracked entries, index and shared history; preserve .gitattributes byte rules. No canonical records ignored. No partial managed commits, runtime or local journals in shared history. Check Manager state and pending recovery before Git integration; no automatic pull/merge or checkout during an operation. Clone should receive exact shared payload and portable pins; verify with compatible external Manager and trusted release identity before use. No reinstall by default, no copying local journals, no automatic dependency provisioning. Actual lock is now portable 0.3.0 and trusted-release verified; exact policy and index/history checks passed for local baseline; actual clone verified; any future push requires separate review. Do not edit managed metadata manually. UP-07.4 covers candidate Manager, exact metadata transition, recovery, fixture clone and verified local baseline; actual same-host clone verification passed; UP-07.08 exercises real-use continuation under the accepted model. Preserve portal marker and recovery evidence. No staging/commit/push under this proposal.

## 7. Execution sequence and acceptance

1. Actual clone verification is complete; approve revised exact adoption scope and pre-adoption backup and restore destinations; verify freshness, current status, current bytes, complete independent backup/restore.
2. Review and add shared context/profile, narrow AGENTS integration and verify existing Git policy (no additional ignore change proposed); verify no ignored canonical records or installed state drift.
3. Create candidate PM drafts according to installed contracts and validate; then independently create RE drafts and validate. No approval/issued/baseline automation; report gaps and failures. No automatically generated records from templates before scope approval.
4. Record actual IDs, revisions, source mappings, authority cutover and validation in durable Project docs; update Roadmap references without duplicate detailed task states. Reverify Manager, source preservation and Git scope. Do not mark UP-07.05 done if any required validation is unresolved.
5. After separate real-use authorization, UP-07.06–.08 exercise actual PM/RE and continuation. UP-07.09 explicitly approve selected supported draft publishing: pm-project-plan/pm-roadmap/pm-task-register, re-specification/re-requirement-register as appropriate, validate then publish then status with actual PLN/SRS roots. Select no required Mermaid rendering until compatible existing runtime verified; do not remove diagrams or lower criteria just to pass. UP-07.10 review evidence and Owner acceptance.
6. No migration, component changes, dependency installation, commit, push, external pilot or public release. UP-08 conditional gates, UP-09 regression and UP-10 remain unchanged.

Backup proposal: <approved-adoption-backup> and <approved-adoption-restore> (two new disjoint sibling directories; actual local locations approved separately; both must be absent; full local byte/directory-inventory copy and separate restore rehearsal; verify space and path safety first). Same-disk copy is not disaster recovery. If new target already exists, do not overwrite; request revised destination. Preserve previous backup/restore copies.

## 8. Revised gate following local baseline commit

Local baseline 1ca6a9603bd94488407aef1627a5338eab6bf3df and Manager history checks passed. [Actual clone verification](TRACKED_INSTALLATION_CLONE_REVIEW.md) passed; UP-07.4 is complete in same-host scope. UP-07.05 remains unexecuted. Existing Project source and historical records remain authoritative until a separately approved cutover. The proposed initial 9 PM and 11 RE draft records, two context/profile documents and narrow additive AGENTS integration remain candidates, not actual artifacts. Inspect installed contracts, namespace and actual sources before exact draft creation; report gaps and request approval if scope changes. Approve a fresh complete pre-adoption backup and separate restore rehearsal independently; no new Git staging or commit in adoption without explicit approval. Historical local path reference in the parent source commit requires separate review before any future push; do not rewrite history or move tags.

## 9. Exact adoption scope

The [machine-readable scope](INTERNAL_DOGFOODING_ADOPTION_SCOPE.json) binds the observed baseline, current input hashes, 20 candidate record paths, two context/profile paths, additive AGENTS edit and explicit closure-document paths. Preserve .gitignore and .gitattributes exactly; no remaining ignore additions. The scope is proposed, not record creation or execution authorization. Recheck ID reservations and actual sources/contracts before creating any record; stop for conflicts or scope drift. Validate PM/RE independently (V-01–04 and V-06); V-05 optional read-only validate of supported recipes only if available, no publish, output generation or dependency installation; report not-run where appropriate. PM-V01–10 and RE-V01–10 real-use acceptance remain later gates. Do not claim formal artifact approvals or actual customer validation. Only after required checks pass record mapping/cutover and close UP-07.05.

## 10. Actual disposition

UP-07.05 completed within draft adoption scope. See [actual mapping, revision evidence, required validation, optional Publisher gaps and proposed UP-07.06](INTERNAL_DOGFOODING_ADOPTION_REVIEW.md). The scope file remains immutable proposal evidence. No publication or Git staging/commit.
