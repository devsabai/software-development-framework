# Module activation — DEC-071 source candidate

This is future Core design/source guidance, not an installed Core 0.3.0 rule.
See the [approved direction](../../project-context/architecture/SHARED_INSTALLATION_ACTIVATION.md).
Verify actual root, exact trusted installed baseline, Context, recovery and
Human authority before execution. In an activation-aware release, the
Project-wide manifest/lock is independent from personal selection. Read
`.workspace/config/framework.json` with strict validation, then load only
the relevant enabled Domain instructions. Missing or invalid configuration
requires explicit setup; empty selection is valid and disables every Domain.
New shared installation changes never enable new domains automatically.
Disabled domains remain installed, verified and referenceable; do not run
their workflows or edit their artifacts under those workflows.

An activation allowlist is not access control. A team profile is a suggestion,
not authorization. Core/Context are not Domain switches; Publishing has separate
runtime and output approval. Workspace deletion resets personal choices only;
no retained evidence, trust store or recovery may depend on workspace.
Revalidate after Git or config changes and before writes/resume.

The source-only pure policy implementation is `module_activation.py`.
It does not authenticate callers, verify releases, write preferences, or
intercept arbitrary AI/tool execution. The final operator and agent entry point
must integrate those checks before any release or actual adoption.
