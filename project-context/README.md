# Project Context

Read the [context index](context.json) and [project identity](project.md) first. Load relevant authorized context according to the contract. References remain owned by their authoritative sources. Context is information, not a permission grant. Add only necessary entries and explicit gaps.

## Knowledge catalogue

This is the central Project knowledge root. The former root docs/ categories are consolidated here, preserving ownership and historical evidence.

| Category | Entry point |
|---|---|
| Foundation | [Framework Foundation](foundation/FOUNDATION.md) |
| Architecture and contracts | [Architecture](architecture/ARCHITECTURE.md), [Project-local management](architecture/PROJECT_LOCAL_MANAGEMENT.md), [Git-native distribution](architecture/GIT_NATIVE_DISTRIBUTION.md), [One-selection setup](architecture/SETUP_WORKFLOW.md), [Shared installation and personal activation](architecture/SHARED_INSTALLATION_ACTIVATION.md) |
| Module specifications | [PM](modules/project-management/ARTIFACT_SPECIFICATION.md), [RE](modules/requirement-engineering/ARTIFACT_SPECIFICATION.md) |
| Planning and decisions | [Roadmap](planning/ROADMAP.md), [Decisions](planning/DECISIONS.md) |
| Standards | [Common standards](standards/README.md) |

Architecture examples and schemas are engineering inputs, not automatically loaded context. Read only relevant authorized entries. PM/RE canonical records remain under documents/ and are referenced by artifact ID. Historical evidence and release payloads retain original path strings and byte identities. For a historical reference to docs/architecture/, docs/foundation/, docs/modules/, docs/planning/ or docs/standards/, resolve the same suffix under project-context/ for the current location; for historical Git objects use the original path at the recorded commit. Legacy consumer docs/markdown and docs/generated migration paths are unrelated and remain unchanged. The old docs/project/CONTEXT.md and FRAMEWORK_PROFILE.md were retired earlier; use [project identity](project.md) and [Framework profile](framework-profile.md). For source publishing demo commands, the mapping is now `project-context/architecture/examples/publishing/compositions.json`; versioned publishing and module documentation retains original historical source paths.
