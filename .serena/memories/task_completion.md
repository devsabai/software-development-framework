# Task completion
- Verify scope against DECISIONS.md and relevant baseline; distinguish delegated design acceptance from Owner approval and operational test evidence. Stop before PM/RE domain definition until Owner input (DEC-036).
- Run python -B -m unittest discover -s tests -v for helper changes; 12 synthetic tests passed 2026-11-26. No PM/RE payload or real workflow test, no full schema engine or production remote trust. Don't claim production readiness. See docs/planning/PHASE_02_03_REVIEW.md.
- Validate links/IDs/statuses and git diff --check / staged diff check; for memory changes run serena memories check with UTF-8 console. Report failed/unavailable checks and limitations. No push or real project install without explicit approval.
- Before actual pilot, define and implement domain specs, validate independent installs/workflows/updates on disposable copies and get approved target-project plan. Public release gates separate.
