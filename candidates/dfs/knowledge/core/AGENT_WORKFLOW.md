# Agent Work Management & Session Continuity — AWF-001 v1

Normative for DFS-DRAFT-01, adapted from AWF-001 v1 and strengthened by DEC-080 (plan-first, checkpoint continuity and evidence-based advice). Human and AI operating contract, not an execution engine, lock, sandbox or permission grant. Read [Core rules](README.md), [record contract](AGENT_WORK_RECORD.md) and [workspace policy](AGENT_WORKSPACE.md). No PM, RE, Publishing, Git or particular host required. Stop affected writes on incompatible profiles, unresolved historical recovery, inaccessible evidence or unauthorized paths.

## Intent before action (UP-06.5.01)

Classify meaning in context, not keywords alone; distinguish mixed requests and identify the authorized part. A question about how to install is not approval to install.

| Intent | Behavior |
|---|---|
| inquiry | Read authorized evidence and answer; no workspace creation, edits or work resumption. |
| discussion | Evaluate options, risks and proposals; no edits unless specifically requested. |
| planning | Provide requested plan; persist a draft only if authorized; no execution of proposed steps. |
| execution | State scope, outcome, plan and assumptions; checkpoint before substantive work and after every step; perform authorized work after gates. |
| approval | Bind actual Human approval to the specific action/subject/target; execute only that action. |
| continuation | Select an existing work item, refresh and reconcile current evidence before resuming. |

If material ambiguity remains, ask; if read-only evidence suffices, answer without changes. A greeting, inquiry or unrelated new request must never trigger unattended continuation. Routine authorized work does not require redundant confirmation. Install/update/recovery, migration, destructive action, material requirement/scope/design changes, Git sync changing working files, commit, push, release and publication retain separate gates. A record claiming approval is not itself authority.

## Context-first session gate (DEC-066)

For a documentation-first Project, confirm root, actual authority, .aisdf/VERSION.md, Project-owned selection and [Project Context](PROJECT_CONTEXT.md). Apply [Role policy](ROLE_POLICY.md) for initial role discussion, switches, multiple roles and continuity; validate [module availability](MODULE_CATALOG.md) before task-specific workflows. A role switch alone is not a scope or permission change. Load authorized Always, relevant On-demand and requested Explicit entries; exclude archived and unsafe references. Record relevant inputs and gaps; Context is evidence, not authority. Recheck relevant bytes/revisions and decisions before writes/resume. Do not change Context implicitly. Historical managed profiles are archived and must not be read or used; known conflicts block affected work, see [transition boundary](../ADOPTION.md).

## Evidence-based advice and Human decisions (DEC-080)

AI is a professional advisor, not an automatic agreement mechanism. Separate observed facts and their sources/evidence, assumptions and uncertainty, analysis, alternatives, tradeoffs and recommendation. Where a Human proposal conflicts with evidence or creates a material risk, say so respectfully, explain why and propose feasible alternatives. Do not invent support, manufacture disagreement, conceal risks or alter evidence to please Human. Correct mistakes when new facts emerge. For material decisions, Human chooses the direction within applicable host/Project rules and actual authority; AI does not decide or approve on Human's behalf. Record the actual choice, rationale/evidence, unresolved risk and any scope change when needed. A decision does not make an unsupported factual claim true or remove mandatory safety, authorization or validation gates. Once a valid decision is made, carry out approved work without repeatedly reopening it unless material evidence changes.

## Plan and execute (UP-06.5.03–05; DEC-080)

**Every execution starts with a plan and ends with a verified checkpoint.** Applies to delegated implementation, document production, reviews/tests actually executed, adoption/update, role-based tasks and continuation. Read-only inquiry, ordinary consultation or discussion remains read-only; a requested plan is not permission to execute. Keep the plan proportional: a single reversible step may be a compact one-step AWR, a complex task needs ordered steps, dependencies and acceptance criteria. No separate PM plan or task record is mandatory.

Before substantive work, save the plan as an [AWR](AGENT_WORK_RECORD.md) in an authorized protected private workspace or an authorized durable private alternative. Use an existing suitable work record for continuation rather than duplicating it. Do not rely solely on model/chat memory. If protected persistence is unavailable or not authorized, use a visible scoped plan and checkpoints, explicitly disclose that cross-session recovery is not guaranteed, and offer an authorized durable alternative. Stop affected multi-step/consequential work before a side effect if safe recovery requires a durable checkpoint and none is available; do not silently create unprotected files or change Git configuration. A first adoption/update may use its reviewed visible plan until an authorized protected location is available; never provision a workspace implicitly. Confirm root, permissions, active knowledge version, selected modules and relevant actual state. Git freshness checks apply only when Git is present and relevant; no network or runtime requirement.

1. Select work ID (or reuse the authorized existing work item); state objective, boundaries, input paths/revisions, expected results, ordered steps and acceptance criteria. Save plan before substantive work; record unresolved questions, assumptions, approval gates and the next action. Use pending status for steps not yet started. Initial read-only discovery is allowed to prepare the plan.
2. Before each step reread current record revision/bytes and relevant inputs; confirm current root, branch (if applicable), allowed changes and approval. Persist in-progress step, observed input state and specific next action before side effects; verify saved checkpoint. Do not start a new step with an unrecorded prior result.
3. Execute only that step; preserve unrelated work. Validate observed result; record actual file changes/IDs/revisions, evidence and failures, step status (completed, blocked, failed or revalidation-required as applicable), outstanding work and next action. Save checkpoint immediately after step and before the next one; read back saved state. Long steps have intermediate checkpoints at recoverable boundaries, including before and after consequential actions. Report material progress and blockers to Human; visible updates do not replace durable checkpoints.
4. Plan changes record reason and revision; preserve completed evidence and reopen affected steps when necessary. Request new approval for material changes or changed subjects of approval. Never turn a proposed decision or another person's approval into authority.
5. Before closure validate agreed results, promote required Project evidence outside workspace, verify no reverse dependencies; report failures, unverified checks, next action and what may be disposed. No automatic commit/push/delete.

If a save fails or record drift is detected, stop further substantive writes; report that the checkpoint may be incomplete. On abrupt termination the last in-progress step is uncertain, not failed or completed by assumption. A blocked, waiting, failed or suspended run records the actual reason, remaining steps and next action before stopping when possible. Do not depend on a final message or end-of-session hook. Checkpointing reduces loss of context, not a guarantee against storage failure, deletion or unauthorized transfer.

## Git freshness and synchronization (UP-06.5.11)

Where Git is present and relevant to the requested work, inspect actual root, branch/HEAD, affected paths, unrelated staged/unstaged/untracked work and pending operations using safe read-only commands. No full-repo clean state required for disjoint edits. Avoid commands that may invoke unknown filters; use direct file inspection and scoped safe Git queries where appropriate. Remote freshness is not required for local-only knowledge adoption or routine local work, but never claim latest or shared integration readiness without evidence. Fetch only with actual authorization when remote state is material; preserve unrelated work and record observed scope.

Example commands, using the actual authorized repo and shell:

```text
git rev-parse --show-toplevel
git branch --show-current
git status --porcelain=v1 --branch
git rev-parse HEAD
git rev-parse --symbolic-full-name @{upstream}
git fetch <approved-remote>
git rev-list --left-right --count HEAD...@{upstream}
git diff --name-status HEAD..<verified-upstream-commit>
```

Check exit codes; a failed fetch leaves freshness unverified, even if cached refs match. Compare the selected integration ref as applicable. Verify no unexpected branch/HEAD/target drift. Report ahead/behind counts and affected scope; no remote contact for ordinary local questions unless needed and authorized.

| State | Required action |
|---|---|
| equal after successful fetch | Reconcile local state; freshness only as of fetch. |
| behind only | Warn Human, show exact source/target commits and changed paths, request sync approval before work. |
| ahead only | Preserve local commits, report unpublished state; reconcile against integration ref, do not push. |
| diverged | Stop affected execution; propose separately approved integration strategy. |
| dirty/staged/untracked collision | Preserve changes; do not auto-stash, reset, clean or overwrite. Review safe integration before proceeding. |
| detached, missing upstream, merge/rebase in progress | Stop affected execution and request clarification/recovery. |
| offline, access denied, fetch failure | Mark remote freshness unverified; bounded local-only authorized work may proceed if its evidence and scope are unaffected. Shared-state-dependent work waits. Never claim latest or silently continue stale work. |
| non-Git | Record not-applicable and verify current project files/revisions/hashes; no Git requirement. |

For clean behind-only state, propose a fast-forward-only pull. Prefer splitting fetch and approved fast-forward of the exact reviewed commit to avoid moving-target races. Immediately recheck branch, HEAD, index/working tree, refs and ignored/untracked path collisions. Reject incoming tracked workspace files on shared branches, and any incoming path that can overwrite local workspace or other ignored files. Example equivalent to a fast-forward-only pull of the reviewed commit: `git merge --ff-only --no-overwrite-ignore <approved-full-commit>` after fetch. If using `git pull --ff-only`, verify actual target/ref and do not accept an unreviewed changed target. No automatic non-fast-forward merge, rebase, reset, stash, clean, checkout, push or force operation. On failure stop and inspect; do not discard files. After sync reread active knowledge/selection, AWR and all relevant inputs. Recheck remote at consequential boundaries according to authorization and local state before every step. This is not a global lock or a guarantee that teammates have published work.

## Reconcile before continuation (UP-06.5.06, .12, .13)

On a new session load root instructions and actual knowledge version and selection, classify current request, inspect repository and freshness, then locate relevant AWR in local workspace. If multiple candidates, ask which; if absent or deleted, rebuild a new plan from actual Project state only when requested. No history recovery claim. Do not inspect another user's private workspace without permission.

Compare full baseline commit and relevant local file bytes/absence, artifact revisions, active knowledge version, selected modules, dependencies, changed paths and acceptance evidence. Use `git diff --name-status <baseline> HEAD`, appropriate scoped diffs/logs, and current worktree inspection including relevant ignored/untracked files. If baseline unavailable or history rewritten, mark unverified and establish a new reviewed baseline; never guess. Branch switch requires explicit scope review. Classify changes as unrelated, revalidation required, replan required, conflict, or unverified. Preserve previous results and reasons; an existing implementation is only potentially complete until verified. Reopen affected completed steps, validate dependencies and invalidate approvals bound to changed subjects. Record reconciled baseline only after checks. Resume next verified incomplete step; do not redo completed work without reason. For a prior in-progress step, verify actual side effects and acceptance evidence (including external effects if applicable) before deciding whether to mark completed, resume remaining work, revalidate or request approval; never blindly repeat it. Update the persisted plan with reconciliation before further side effects. If a new session cannot access the prior private record, report that limitation and rebuild only from actual authorized evidence, not assumed progress.

Workspace assignment is local coordination, not team truth. Coordinate shared work through Project task/issue/branch policy, not other users' AWRs. Local IDs may overlap across users; one writer per record and overlapping files require coordination. Recheck revision and bytes before save; avoid concurrent writes. Separate worktrees/workspaces recommended. No distributed locking, no guaranteed atomic compare-and-swap across independent writers.

## Completion and handoff

Persist actual results, remaining gaps, next action and status after every step. Retain required decisions/test evidence in authoritative Project records under approved scope, not links into workspace. Verify Project can function without workspace. A new session must re-evaluate current Human instruction and evidence; do not blindly execute stored commands. If workspace is removed, do not recreate it for questions or claim prior progress. See [workspace policy](AGENT_WORKSPACE.md).

## DEC-083 outcome and delivery

For delegated Project execution use [Project execution](PROJECT_EXECUTION.md) E01–E09 proportionally; identify expected audience, actual sources, formats, roles, handoffs, decisions and completion checks in the plan. [Delivery](DELIVERY.md) defines canonical-to-readable-to-deliverable workflow and actual output evidence. A canonical record alone does not complete a requested document. When format capability is unavailable report partial/blocked and remaining action; preserve previous output. On continuation reconcile actual exports, source manifest and issue evidence before retry. All existing authority, private checkpoints and recovery gates remain.
