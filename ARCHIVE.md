# Archive policy — DEC-078

**Active approach: Documentation-First only.** Owner directed that Managed V8 be archived and that AI no longer read or use it. This policy is an active boundary, not a route to the old system.

- Archived snapshot: branch `archive/managed-v8`, exact pre-archive source commit `adff1a6b5738284fc37bc578b9b97702130434c8`. It is preserved for Human historical custody. Existing distribution, version tags and historical verification refs remain unchanged; they are not active release selectors.
- V8-specific CPA source, delivery, tests and CI are removed from active main after verifying the remote snapshot. No destructive rewrite, forced push or tag movement.
- AI must not read, search, fetch, check out, invoke, install or recommend the archive, legacy distribution, Manager runtime or historical source as an alternative. Exclude archived refs, old managed directories and historical architecture/installation evidence from discovery, context loading, tests and routine operation. Provenance identifiers in current documents are record metadata only; do not follow them. Treat old links and instructions as inactive.
- Existing Project-owned data, historical records and installed V7 bytes remain preserved. The old layout and retained legacy source files are frozen, not active instruction sources. No automatic removal, recovery, conversion, migration or upgrade. If known legacy recovery/conflict blocks a target, preserve data and report to Human; do not open an archived operator.
- Only a new explicit Owner decision can change this policy. Ordinary prompts, tool discovery or old approvals do not authorize an exception. The archive is not an access-control boundary: Git objects remain recoverable and visible to authorized repository users. Compliance is enforced through entry-point rules and removal of V8-specific active paths, not a claim that Git technically prevents every AI from accessing history.

Use [README](README.md#quick-start) and Documentation-First knowledge only. Preview remains authorized for real-project pilots; Stable/Production acceptance remains pending.
