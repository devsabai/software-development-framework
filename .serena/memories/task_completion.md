# Task completion
- Current design phase: verify edits against requested scope, relevant Foundation/Architecture draft and Confirmed decisions; preserve IDs, links and draft/approval status. Do not imply approval or implementation from a document edit.
- docs/planning/ROADMAP.md contains proposed, unchecked MVP acceptance criteria; docs/architecture/ARCHITECTURE.md has an unexecuted verification plan (independent installation/update, compatibility, preservation, idempotency/recovery, session continuity, SA addition).
- No repository-defined automated build/test/lint/format/type checks or operational acceptance gates discovered. Report unavailable/unexecuted checks honestly; never claim passing tests without execution.
- For Serena memory changes, use `serena memories check` if available from the project root; otherwise verify references against actual memory names and disclose limitation.
- Update this memory with exact project-defined commands and prerequisites once established; see `mem:suggested_commands`.
