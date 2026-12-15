# Optional tooling guide — DEC-081

Status: documented guidance, not an installed integration or executable dependency. Read [Core tooling policy](../TOOLING.md) first. This guide applies to authorized work on any selected authorized module, including explicitly approved implemented-pending-pilot candidates; it does not change SD/UX or any other module's availability.

| Need | Minimum capability | Next reading |
|---|---|---|
| Read/write AISDF documents | Authorized Human/AI file access | Core; no tool install |
| Create diagram source | Markdown/plain text | [Diagram rendering](diagram-rendering/README.md) |
| View a diagram | Compatible authorized viewer | [Capability detection](CAPABILITY_DETECTION.md) |
| Export real SVG, PNG or PDF diagram | Authorized renderer, compatible fonts and file output | [Mermaid guide](diagram-rendering/MERMAID.md) |
| Prepare offline renderer | Reviewed matching packages, browser and OS prerequisites | [Offline guide](diagram-rendering/OFFLINE.md) |
| Diagnose failure | Local evidence and approved environment | [Troubleshooting](diagram-rendering/TROUBLESHOOTING.md) |
| Missing capability or failed render | Source or text/table view with explicit status | [Fallback](FALLBACK.md) |

No npm, Node.js, Python, Git, WSL, Docker, browser or Mermaid installation is needed to adopt/update AISDF. The application itself may have its own prerequisites. A host may provide rendering/export without any of those tools. Other optional document export, planning, validation and engineering integrations remain planned; the actual authorized host tools can assist without an AISDF integration claim. Do not install packages, start browsers, connect accounts or export data just because this guide exists. Choose the least invasive capability that meets the actual output requirement.

DEC-083: [Optional document export](document-export.md) describes actual host DOCX capability, shared composition and verification without required software. Missing output format must be reported as partial/blocked; source-only work continues.
