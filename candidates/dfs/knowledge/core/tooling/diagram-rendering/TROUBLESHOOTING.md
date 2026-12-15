# Mermaid troubleshooting

Diagnose only the affected optional capability; record sanitized error and exact host/version. Do not run repairs or install software automatically. Consult the reviewed version's [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) and [Puppeteer troubleshooting](https://pptr.dev/troubleshooting).

| Symptom | Check and safe next action |
|---|---|
| node/npm/mmdc not found | Check execution host, PATH, dedicated local CLI and authorized permissions. If absent, use an approved existing renderer or propose installation. |
| ENOTCACHED / offline dependency missing | Check exact lockfile, approved cache completeness and actual offline install flags; prepare missing content on approved connected staging machine. Do not clear shared cache or switch online automatically. |
| Browser not found | Check version-compatible browser provisioning/cache and allowed executable; a successful npm install does not establish browser availability. |
| Browser sandbox or launch failure | Check platform support, dependencies, user permissions and official sandbox setup. Ask for a supported environment; do not disable security controls or run as root as a routine fix. |
| Windows command blocked | Use the local approved .cmd launcher if appropriate; follow organization policy, do not weaken execution policy. |
| Diagram parse or ID failure | Check canonical mapping, mm_ aliases, escaped labels, syntax and actual renderer version. Preserve canonical record; correct derived source only when appropriate. |
| Thai characters missing or boxes | Check approved installed font coverage and rendering configuration on actual host; verify rendered glyphs. |
| Blank output, clipping, overly wide diagram | Check exit status, file content, page errors, dimensions, font and actual output; split by scenario or adjust approved layout and re-render. |
| Network/proxy or certificate error | Use approved registry/proxy/certificates or offline route; no TLS bypass. |
| Export not supported | Offer source/preview or alternate supported format with explicit limitations. |

Record status using [Capability detection](../CAPABILITY_DETECTION.md) and [Fallback](../FALLBACK.md). Never report render success when output is absent or uninspected. Prior DEC-081 authoring test encountered incomplete offline npm cache and unavailable browser sandbox; the isolated trusted-input workaround is not an installation recipe or default consumer policy. No need to reproduce that workaround on user machines.
