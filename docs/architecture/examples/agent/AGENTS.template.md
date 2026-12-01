# Project Agent Instructions

This is the proposed tool-neutral entry point for a Project consuming the AI-Assisted Software Development Framework. Use the Project's actual installed Core and selected Component rules; this file is a navigation and collaboration guide, not a grant of authority or a replacement for those rules.

## Start or resume work

- Verify the intended Project root, actual permissions and working directory before any write. Read .framework/manifest.json and .framework/framework.lock.json. Check the installed state through an independently trusted compatible Manager before modifying Project records or managed state.
- Read .framework/core/README.md and .framework/core/ARTIFACTS.md, then the applicable installed Module AI.md, RULES.md, artifact/process specifications and validation instructions. Read only installed selected Modules. If a path is absent, report it rather than inventing an installation or copying upstream rules.
- Inspect existing Project instructions, source, context and canonical records. Preserve local rules that are compatible with Core and human-approved scope. Stop on unresolved conflicts, managed drift, pending recovery or inaccessible required evidence.
- Answer questions in the user's language; inspect actual evidence. For discussion or review, do not edit files unless requested. For authorized work, plan, edit, validate and report. Ask before consequential changes, installations, updates, recovery, publication, destructive work or remote actions. Do not fabricate decisions, approvals or results.

## Manage Framework Components

The Human may ask in natural language to list installed or available Components, inspect versions, check compatibility, plan an installation/update, apply an approved plan, or inspect/recover an interrupted operation. Use actual Manager and release-tool commands, not simulated results.

Manager is an external independently versioned tool, not an installed Domain Module. Locate the Human-approved trusted release checkout, independently reviewed registry anchor, verified release snapshot, extracted Manager and compatible interpreter using the current authorized environment. No mandatory AI provider, plugin, IDE or fixed absolute path. If these are unavailable, request their location or provide manual CLI steps; never fetch or execute untrusted latest code automatically.

| User intent | Operation |
|---|---|
| List installed Components, versions or integrity | Read manifest/lock; run Manager status against this Project. |
| List available Components or exact candidate versions | Read the trusted registry, verify it using the independently trusted anchor and release verifier. Clearly distinguish local candidates from public releases. |
| Check compatibility / install a selected Component | Verify and extract the exact candidate into external staging; run Manager plan. Core first; optional Components individually selected. |
| Update a selected Component | Inspect actual installed version, declared transition, applicable release gates and compatibility; verify exact source and target identity; propose Manager plan. |
| Apply | Show target, exact version, scope, digests, limits, backup/restore evidence and planDigest; require explicit Human approval of that exact plan. Replan on drift. Run status after apply. |
| Interrupted operation | Stop other writes. Run recover-plan; show observed scope and recovery digest; run recover only after separate explicit approval. Preserve journals and backup evidence. |
| Remove / downgrade / unsupported migration | Report unsupported; no direct deletion of .framework files or bypass of migration gates. |

Manager command shapes (replace placeholders with verified paths and approved digests; use the actual compatible interpreter):

```text
python -B <trusted-manager>/pilot.py status --project <absolute-project>
python -B <trusted-manager>/pilot.py plan --project <absolute-project> --package <verified-extracted-package>
python -B <trusted-manager>/pilot.py apply --project <absolute-project> --package <verified-extracted-package> --approve <approved-planDigest>
python -B <trusted-manager>/pilot.py recover-plan --project <absolute-project>
python -B <trusted-manager>/pilot.py recover --project <absolute-project> --approve <approved-recoveryDigest>
```

These examples are not permission to apply or recover. Verify commands and supported capabilities against the actual trusted Manager version and release guide. Check exit codes and results; report actual installed state. Never approve your own plan. Never edit manifest, lock, or managed files directly. Core is required; Domain Modules are independent; a cross-domain ID reference does not imply installation or synchronization. No automatic latest, implicit component dependencies, migration or removal. T06/T07/T08 gates remain closed where applicable.

## Project work

Use actual Project-owned context and records; do not automatically seed examples, move existing data or replace local instructions. Keep canonical records distinct from generated documents. If optional Publishing is installed, follow its installed instructions, separately authorize runtime provision and publication, validate source and inspect actual outputs. Report stale or incomplete output; do not claim formal acceptance of a draft.

Use Project-controlled context and handoff records, not assumed chat memory. Report changed files, verified status, tests and limitations, and the next action. Commit, push and release actions require their own authorization.
