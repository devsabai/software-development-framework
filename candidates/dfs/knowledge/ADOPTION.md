# Adopt or update AISDF documentation

This guide governs the DFS-DRAFT-01 candidate only. Owner-approved for bounded real-project pilots as well as disposable tests; each target requires its own authorization. Prefer reversible document changes and preserve existing Project-owned data. Not Stable or Production acceptance. It requires only a capable Human/AI with authorized file access. No Manager, Python, Git, release store, package installation or OS-specific command is required.

## Discover and agree

Identify the exact Project root and intended task. Read existing AGENTS.md, equivalent/nested instructions, Project Context and relevant files. Confirm which profile is active (none, documentation-first, or historical managed). Check permissions, path spelling, file type, collisions and links before writing; do not follow a junction/symlink outside the approved root. Use normal file tools; inspect Git only if useful and authorized. Avoid status operations that execute unknown external filters. Unrelated dirty, staged, ignored or untracked files and standard LFS are not a reason to block disjoint document copying. No config, ACL, LFS, Git index or application change to force admission.

Show one concise proposal: source version, destination, Core and selected optional modules, existing files to reuse/create/merge, conflicts, project context facts or gaps, and validation. Human approves this bounded scope (a clear existing instruction can supply approval). Ask again only if a material conflict or scope change appears. Do not infer permission to publish or commit.

## Adopt

Copy VERSION.md, ADOPTION.md, SOURCE_MAP.json and core/ from the selected trusted knowledge directory into .aisdf/. Copy only selected modules/<module>/ directories. Do not copy source tests, historical runtime, release stores or filled example records. A copy tool is optional; ordinary text files suffice. Use the same candidate/source version for the selected knowledge; do not mix mutable upstream instructions during a session. Confirm bytes match the reviewed source for copied files. If an existing file differs, never silently replace it: review and agree its ownership and proposed action. Existing compatible files may be reused. No need to hash the entire Project.

Root AGENTS.md remains Project-owned. If absent, use core/templates/AGENTS.md as the basis; if present, propose a minimal link or agreed entry-point section without replacing existing guidance. Alternative host entry points may explicitly direct AI to the same Core. Never change nested instruction precedence silently. If the host does not auto-load AGENTS.md, explicitly read it.

Use the [Context guidance](core/PROJECT_CONTEXT.md). Create only missing reviewed Context files if approved; preserve an existing compatible context index and identity. Project-owned project-context/aisdf-selection.md declares profile, knowledge version and selected domains; use the template in core/templates/. Module files being present does not authorize a workflow. Explicitly record approval of selected domains in Project context or visible Human instruction. No personal runtime activation. A selection can be revised independently without reinstalling knowledge.

Check all selected entry points and local links (unselected optional domains need not exist), required Context and selection, and original unrelated files. Confirm no implicit records, runtime, staging, commit, push or publishing. Report changed paths and validation evidence; start requested work under Core.

## Update or change selection

Compare current version/source and relevant files with the chosen next version; review contract changes, customization, additions and removals. Approve a bounded list of Framework-owned changes; preserve Project-owned files. For each changed file, verify current bytes have not drifted from review, retain a scoped old copy or use existing version history if authorized, then edit only the reviewed path. New files must be absent or exact reusable. Do not recursively overwrite/delete a folder; removals require explicit approval and ownership check. Update VERSION/source map and Project-owned selection only as approved. If a template/contract change needs existing record migration, propose separate work; no automatic migration. No version ladder. After update reload Core and selected rules, reconcile existing work and relevant records. If interrupted, inspect actual files against the reviewed old/new list; stop affected work, report partial state, and propose scoped completion or restoration. Do not blindly rerun or delete old data.

## Existing managed installations

Keep .framework/, its release store, managed files and personal config intact. Review actual old profile, recovery markers/journals, source and data ownership using its applicable authorized historical route where needed; do not use this guide to bypass pending recovery or known integrity conflicts. Propose explicit transition of entry point and profile before use of .aisdf/. Preserve historical Context and canonical records; no automatic conversion, deletion or downgrade. Existing 0.1.0 Context is read using its existing structure and provenance; never invent new trust evidence. If ownership or active profile is ambiguous, stop affected writes. Once transition is explicitly approved and safe, select only the documentation-first operating rules and keep legacy rules as history. Do not operate two competing profiles at once. Removing old installation or changing record schemas is separate authorized work.

## Working and feedback

Read [Core](core/README.md), actual Project context and selected module entry points for each task; consult only relevant process/template/validation. Human directs and approves important decisions; AI performs delegated work. Report actual results and evidence, not fabricated approvals. Record unresolved questions and sanitized authorized feedback. Document exports are optional and never replace canonical records.
