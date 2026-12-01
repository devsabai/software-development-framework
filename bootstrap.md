# AI Bootstrap — local pilot

Use this entry point from the trusted AI-Assisted Software Development Framework repository. Public GitHub distribution is planned; no public release endpoint or authenticated catalog is established by this file.

For a controlled external Project pilot under DEC-058, read [the installation guide](docs/planning/EXTERNAL_PROJECT_PILOT.md) and [AI starter prompts](docs/planning/EXTERNAL_PILOT_AI_PROMPTS.md) (AI/tool-independent Thai installation examples and English installation/session prompts). Initial scope is fresh install on an explicitly approved new non-production Project or disposable copy, no migrations, actual target approval required. Manager remains external to installed Project payload. DEC-060: use [verified local release snapshot](releases/README.md) and exact extracted Manager/component packages, not mutable working source, for this pilot. DEC-061: default local store is releases/storage/local-pilot-up06.5 under the trusted checkout; source LF normalization never alters released bytes.

AI/tool independence (DEC-059): no particular model, provider, application, agent, IDE, MCP server or plugin is required. Use actual authorized filesystem access and command execution on the target host. If unavailable, provide manual CLI steps or read-only assistance and verify actual results; do not claim inspection, installation or validation that did not occur. Human approval and installed rules apply regardless of host.

UP-06.5 (DEC-063): Verified local Core 0.2.2 adds intent, execution checkpoints, disposable local .workspace/ and Git reconciliation. Use exact extracted release bytes; do not install development source. Workspace is not created by Manager. See [review](docs/planning/AGENT_WORK_MANAGEMENT_REVIEW.md).

UP-06.4 (DEC-062): verified local Manager 0.6.0 creates Project-owned AGENTS.md on approved fresh Core installation, with collision preservation and recovery. Use the current reviewed UP-06.5 snapshot and exact registry anchor; 0.5.1 remains historical and lacks this feature. See [Agent review](docs/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md).

Human prompt template:

"Use the AI-Assisted Software Development Framework from this trusted repository or local checkout: [repository/checkout]. Read bootstrap.md and manager/README.md. Inspect my target project [path], discover available verified components and versions, and ask me which exact components to install or update. Explain limitations and provide an exact change plan. Do not write until I explicitly approve. Preserve my source, data and local settings. Verify changes and report installed versions and evidence."

AI procedure:
- Check source identity, actual access, tool permissions and Python availability if using pilot helper; no untrusted command execution. Inspect project before changes. Do not claim remote availability or treat example manifests as releases.
- Read manager/README.md, relevant contract and Core entry point. For local pilot enumerate only actual candidate packages from a user-trusted checkout. Core required; Domain Modules independent. Ask for exact selection; do not install referenced Modules.
- Review the package's actual content, scope, release/integrity evidence and independence; plan with deterministic helper; disclose pilot limitations. Human approves plan digest and writes; replan if changed.
- Apply one selected package at a time and verify status. No automatic update, migration, unsupported operations or application modification. Persist outcome and use installed Core and Module rules for subsequent work.

Do not treat the prompt as a blanket authorization for all future writes. When public publication is ready, update discovery/trust mechanism without requiring a different domain workflow.
