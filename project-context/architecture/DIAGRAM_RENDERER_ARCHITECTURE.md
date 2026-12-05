# DEC-072 — Python-first pluggable diagram rendering and bounded Node runtime links

Owner-approved direction, 2026-12-05. Source/disposable preparation, not a new released identity or actual installation approval.

## Decisions and scope

Python remains the default execution backend regardless of Node availability. Node.js/Mermaid/Puppeteer is an optional, explicitly selected backend; do not automatically install, probe, select or fall back to it during default Publishing. Canonical Markdown/JSON and the currently admitted Mermaid flowchart subset remain unchanged. No change to PM/RE artifact contracts.

Owner explicitly deferred development of the Python parser, layout, shapes and image exporters to real use. The initial Python adapter is an extension point, not a claim of rendering capability. When a required diagram is encountered, report pending and retain the existing incomplete-diagram / not-promoted gate. Do not generate placeholder PNGs, falsely verify diagrams or publish incomplete generations. Non-diagram document recipes remain usable. Develop Python capabilities incrementally from real use cases with semantic, visual, font (including Thai) and output readback tests. No need to reproduce every Mermaid type.

## Renderer contract

- A Publisher-owned registry admits only python and nodejs. Default python, automatic fallback false. Selection is explicit operator input, not instructions embedded in Markdown.
- The adapter boundary receives normalized narrative input and approved style; returns blocks, diagram statuses and source/image digests, validated PNG bytes and renderer identity. Keep existing image validation and output readback. Future SVG/export types require explicit contract and tests.
- Record renderer selection, contract/engine identity and style/input provenance in generation manifest and freshness stamp. Existing current/history identities remain immutable; a selection or engine change requires revalidation. Node availability alone never changes selection.
- The candidate exposes `--diagram-renderer python|nodejs` on publish/status/validate/batch/index and runtime check; default Python performs no Node probe. Future shared policy and persisted personal choice may use the agreed .framework/project-config.json and .workspace/config/preferences.json only after reviewing their exact schema and Manager trust contract. The existing strict shared config must not silently accept new fields. Explicit invocation is the initial candidate selection mechanism.
- Optional Node package metadata/render script may be shared verified payload; install additional runtime only under explicit authorized local scope (prefer .workspace/runtime/). No Node dependencies under tracked managed payload. The previously installed Node runtime is retained, not deleted or relocated.

## Node-only symlink exception

The current actual source repository has an ignored legacy dependency directory `publishing/diagram-runtime/node_modules/` with npm executable links. The transition inventory may admit **only** direct POSIX file links under its exact `.bin/` directory when the runtime is ignored and untracked in the exact Project Git repository. Relative targets must be of the form ../package/path, remain inside that runtime, traverse no symlink/reparse point, and end at a single-link regular file independently hashed in the same inventory. Reject dangling, absolute, external, chained, directory, malformed, traversal and tracked links; do not follow a link while hashing. Store the exact link target text as a typed inventory value, compare across backup, live and recovery inventories. No change to ordinary safe_chain rules, managed components, Context, Git metadata, handoff, recovery or personal config. Existing volatile workspace exclusion stays unchanged; this is not blanket permission for arbitrary node_modules directories or Windows reparse points. Additional explicit Node runtime roots require a reviewed role contract rather than pattern-based trust.

## Workstream and release gates

DRE-01 renderer contract/policy: approved and initial candidate implemented.
DRE-02 Python renderer implementation: deferred to actual use (Owner decision).
DRE-03 optional Node adapter: existing backend exposed via explicit selection in source candidate; real browser acceptance deferred.
DRE-04 Publishing integration: source-only composed selection, freshness and provenance tested; persisted config/trust schema and versioned package admission remain open.
DRE-05 focused acceptance: test default without Node, non-diagram output, pending diagram non-promotion, explicit selection, strict path policy and actual runtime inventory. Future engine/Windows/browser acceptance remains separate.
DRE-06 new controlled release and install preparation: pending exact version/compatibility/distribution integration and separate review/authorization. Proposed Publishing 0.12.0; Manager needs a new version because its transition inventory changes. Core/PM/RE may stay unchanged if compatibility is proven. Never overwrite existing Manager 0.12.0 or Publishing 0.11.2 release identities. A release with an unimplemented Python renderer is not full diagram acceptance.
DRE-07 incremental Python features: real-use backlog, not a pre-install expansion gate.

See [candidate evidence](../planning/DRE_SOURCE_PROGRESS.md). Actual MFM install is still blocked on the current released Manager, new admitted release and a fresh operator-compatible backup/exact plan. No actual migration, install, commit, push or runtime relocation under this change.
