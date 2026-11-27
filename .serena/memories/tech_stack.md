# Technology stack
- Documentation: Markdown, JSON manifests/metadata and draft JSON Schema, Mermaid source in architecture docs. Core 0.2.0 and Manager 0.1.0 local pilot candidates (DEC-044).
- Local helper manager/pilot.py uses Python 3 standard library; synthetic tests use unittest. This is management tooling only; no software project stack, package manager or external dependencies mandated. Python jsonschema absent at ARC-003 draft check; full Draft 2020-12 validation not run.
- Windows Serena workspace, UTF-8, configured markdown/html language servers. No provider-specific AI runtime or production installer. See manager/README.md for limitations.
