# Project conventions
- Repository documentation is the source of truth, not Serena memory or conversation history. Start with README.md, docs/planning/DECISIONS.md, and relevant Foundation/Architecture sections.
- Current document layout uses Markdown under docs/foundation/, docs/architecture/, docs/planning/. Preserve existing document IDs (FND-001, ARC-001), decision IDs and Foundation IDs when editing; maintain references and revision/status metadata as appropriate. Existing layout is not a finalized installation contract.
- Distinguish Confirmed, Proposed, Deferred and Rejected using DECISIONS.md. Foundation and Architecture remain drafts; do not promote proposed details to confirmed decisions without approval. Record rationale/impact/approval for changed decisions.
- Architectural direction: separate Framework-managed payload from Project-owned configuration/overrides/artifacts/source; approved changes only, preserve user work; keep Core minimal and domain rules in modules. Exact ownership, path and schema contracts are still proposals.
- Independent component versions are confirmed; do not impose lockstep releases. PM/RE should remain independently usable with Core and SA optional.
- UTF-8 per .serena/project.yml; line-ending setting unset. No finalized code style, naming/schema standard or AI workflow implementation discovered.
- Memory conventions are in `mem:memory_maintenance`; they are not framework-wide rules.
