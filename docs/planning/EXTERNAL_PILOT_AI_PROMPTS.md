# External Pilot — AI starter prompts

DEC-058 | Copy the appropriate prompt into a tool-enabled AI session with access to the trusted checkout and explicitly authorized target. Replace bracketed placeholders; never supply secrets. If tool access is missing, ask for access or provide instructions only, do not claim installation.

## Prompt A — plan installation

```text
Use the AI-Assisted Software Development Framework local pilot from:
C:\Serena\Project\software-development-framework
Trusted runtime baseline commit: b1dad73
Target Project: [absolute path of new Project or disposable copy]
Requested components: [Core + PM / RE / both, optional Publishing]

Read bootstrap.md, docs/planning/EXTERNAL_PROJECT_PILOT.md and manager/README.md.
Verify actual source commit, exact package identities/digests and target access.
Inspect existing Project and managed state read-only. Propose backup/restore and
path/ownership checks. Explain whether this is a supported fresh install.
Do not write, install dependencies, adopt records, migrate, edit application
source, push or publish without separate approval.
Use the supported Manager CLI, not imported internal APIs.
Prepare a plan for Core first; show exact paths, version, digest, changes,
limitations and planDigest for my approval. Apply only that approved plan,
verify status, then plan each selected optional component independently.
Stop if there is drift, conflict, unknown state or required migration.
Report actual installed pins and verification, with evidence and limitations.
```

## Prompt B — start or resume an installed pilot

```text
Work on [absolute target Project path] using its installed Framework.
My goal for this session: [actual request]
Selected Domain: [PM or RE; separate work if both]
Authorized inputs and draft work scope: [describe or ask me to agree scope]

Verify target identity and managed state through the trusted compatible
Manager CLI before any writes. Read the installed Core README.md and
ARTIFACTS.md, then the selected installed Module AI.md, README.md, RULES.md,
ARTIFACT_SPECIFICATION.md, PROCESS_SPECIFICATION.md, VALIDATION.md and relevant
templates. Use only installed versions, not upstream latest.
If status fails or is unverified, restrict work to read-only analysis and
propose recovery; do not delete markers, update or migrate implicitly.
Inspect actual authorized Project records, IDs, revisions, context and evidence.
Agree draft scope, roles, authority and canonical paths before writing.
Use real information; leave unknowns explicit, never invent approval,
requirements, estimates or test results. Do not automatically change other
Domains, application code, project settings or installed files.
Show intended record changes and ask approval for consequential decisions.
If Publishing is selected, verify runtime and ask separate publication approval;
generate only supported draft recipes from actual records and preserve last
verified current generation on failure. Do not delete unsupported artifacts.
Report actual record IDs/revisions/paths, validation status, gaps, generated
output freshness, pilot feedback and next action. Keep evidence in Project
controlled records and do not disclose confidential data.
```

For each new session replace goal and authority scope; no blanket permission from previous installation approval. Report unsupported operations explicitly. See [pilot guide](EXTERNAL_PROJECT_PILOT.md).
