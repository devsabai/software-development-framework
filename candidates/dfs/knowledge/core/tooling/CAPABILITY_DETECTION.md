# Capability detection workflow

Use on demand when a requested output depends on a tool; not a setup gate. Read [policy](../TOOLING.md) and [fallback](FALLBACK.md). Capability status and Module availability are separate. An available renderer does not authorize use of an unselected, unauthorized or unimplemented module, production access, external transmission or publication.

1. Determine actual requirement: source only, preview, rendered file, export or check; identify acceptable alternatives and audience. If a tool is unnecessary, mark not-required and continue.
2. Identify the actual execution host (local desktop, remote agent, cloud/sandbox or approved host service), OS/architecture, file access, output location and restrictions. A tool installed on the user's desktop is not necessarily accessible on the AI host. Do not probe unrelated hosts or sensitive environment variables.
3. Inspect existing tools using approved read-only discovery and versions, without installing anything or invoking an auto-installing launcher. Host-native renderers are acceptable. For CLI discovery, use Get-Command or command -v as appropriate; inspect local packages only in the authorized location. A version command proves discovery, not successful rendering.
4. For execution that is needed and authorized, create a minimal synthetic smoke input in an approved disposable location, render with the same settings/format/fonts/security constraints, verify actual output and note limits. Use the [Mermaid guide](diagram-rendering/MERMAID.md). No network probe or customer data upload by default. Plan/checkpoint before and after execution under DEC-080.
5. Record result, actual versions, evidence, scope, time, and next action. Recheck after host, tool, configuration, package, permission or relevant source changes; do not infer readiness from a stale check. If unavailable or uncertain, offer alternatives or a separate scoped installation proposal.

| Status | Meaning and next action |
|---|---|
| available | Actual required capability verified on this host within the checked scope; use only with operation authority |
| not-installed | Required tool or dependency is confirmed absent; propose supported alternatives or separately approved install |
| unverified | Unknown, discovery only, access denied, stale or no smoke evidence; do not claim readiness |
| failed | Actual authorized check or operation failed; retain sanitized evidence, diagnose or fall back |
| not-required | Task needs no tool; continue without installing |

Optional private AWR/checkpoint note (not a new canonical artifact or persistent registry): task/output; host/OS/architecture; capability; tool path or host capability; version(s); scope/config and source revision; discovery/check performed; status; observed evidence/limitations; checked time; approved next action. Do not store secrets or unnecessary machine identities. A later session reconciles actual state; do not assume a prior machine's capability carries over.

Installation proposal, if required: exact tool/version/source, target host/location, dependencies and disk/network/permission implications, script/browser/security implications, alternative, rollback/uninstall plan, and how to verify. Obtain explicit approval before any installation or system change. Use separately managed tooling where possible; do not modify application dependencies or lockfiles as a side effect.
