# GSM — Verified Safe Git State (Owner-approved V7 direction)

Historical GSM V7 contract; current CPA V8 extension is described in [DEC-076 delivery](../../releases/cpa-v8/README.md).

Scope: Manager 0.15.0 only; exact V4/V5/V6 to V7; Linux controlled acceptance.
Feedback: V5 fresh setup of Serena Tunnel was blocked by unrelated untracked
.serena/.gitignore and .serena/project.yml. This is user-reported evidence,
not a readback of that Project. Only disposable reproduction is authorized.

## Admission and preservation

Before approval discover exact root, HEAD, index entries, tracked and untracked
changes, ignored files and expected operation write roots. A dirty path is
admissible only if disjoint from reserved/shared paths and policy files
(case-folded ancestor/descendant comparison); no tool-name allowlist.
Existing clean policy bytes may receive approved append-only changes. A dirty
policy file, shared payload/Context, instructions or pending-operation path
blocks rather than merging or automatically ignoring it. Reject unmerged,
ongoing Git operations, unsupported index flags/types, external Git directory,
unsafe paths, configured external filters and unverifiable state. Preserve
staged and worktree bytes separately, including partial staging and deletions.
Use NUL-delimited Git output; do not expose file content in discovery.
No automatic stash, reset, clean, commit, push or edits outside scope.

Plan binds Git HEAD, exact index entries, porcelain path/status, raw index
hash and full before-image inventory including modes. Revalidate at apply.
A change in Git or Project state invalidates the plan. When staging is allowed,
stage only explicit handoff files and verify all other index entries and
unrelated status entries remain equal. Managed integrity remains mandatory.
Check ignore-policy impact on unrelated untracked paths before apply in
disposable rehearsal; a dirty path must not disappear due to new rules.
Quiescent target required; not a lock against arbitrary concurrent Git writers.

## Backup, recovery and authorization

Full protected external backup and restore rehearsal, including Git object
database and index; fresh/clone have no prior personal workspace (existing
workspace remains separately reviewed); upgrade preserves existing personal
config and excludes volatile workspace per DEC-073. Rehearsal must match exact
working bytes, modes, index and Git state. Same host, not independent physical
disk. Do not perform destructive restore over unknown state. Existing MUP
recognized-state rollback remains the upgrade recovery basis; fresh/clone
interrupted operations must retain markers and evidence, and must not be
blindly retried. No generic recovery claim until separately tested.

Use existing bounded grant and independently pinned release; record actual
plan digest and preservation scope before applying. Discovery precedes human
selection and includes observed exceptions. Recheck on apply; no repeated
routine approval. No release/adoption until required tests pass. Do not edit
historical package bytes or install source candidates into live Projects.
