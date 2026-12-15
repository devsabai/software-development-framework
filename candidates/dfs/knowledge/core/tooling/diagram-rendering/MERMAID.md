# Mermaid installation and rendering (optional)

No installation is part of AISDF. Choose an already supported host renderer or viewer first. The following is an example for a Human or an explicitly authorized agent who needs local file export. It does not mandate Mermaid CLI, npm or a browser; no commands are to run automatically during adoption/update.

## Prepare the target machine

Check actual OS and CPU architecture. For the CLI route choose a supported Node.js LTS version compatible with the reviewed Mermaid CLI package's engines, npm, the reviewed CLI version and its compatible Puppeteer/browser installation, writable approved tool/output folders, sufficient disk space, and fonts covering actual text (including Thai if relevant). Check the upstream supported OS/browser requirements at installation time. Browser packages and required shared libraries may differ across versions and platforms.

| OS | Preparation |
|---|---|
| Windows | Use a compatible Node.js installer and approved user/tool directory. Verify PATH in a new terminal; use the local .cmd launcher in PowerShell or cmd. Ensure permitted browser installation/launch and installed fonts; consult upstream Windows sandbox guidance on launch errors. No WSL required. |
| Linux | Use a compatible Node.js installation for the actual distro/architecture. Check Chrome/Puppeteer required shared libraries, sandbox/user permissions and fonts using upstream instructions; request approval for OS packages. No blanket sudo or no-sandbox. |
| macOS | Choose compatible Node.js and browser builds for Apple Silicon or Intel and a user-owned tool directory. Check OS security restrictions and fonts; use the local POSIX launcher. Do not bypass Gatekeeper or security policy. |

Official references (review compatibility before installing): [Node.js](https://nodejs.org/en/download), [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli), [Puppeteer installation](https://pptr.dev/guides/installation), [Puppeteer troubleshooting](https://pptr.dev/troubleshooting).

## Optional install in a dedicated tool folder

After Human approves exact version, install location, network access, install-time scripts/browser download and implications, create a new dedicated empty folder outside the Application and AISDF knowledge, enter it and use the selected reviewed version. Replace REVIEWED_VERSION in the example with the approved actual version; do not paste that placeholder literally. Do not run npm init in an existing application project.

```sh
npm init -y
npm install --save-exact @mermaid-js/mermaid-cli@REVIEWED_VERSION
```

Keep the resulting package.json and package-lock.json as tool-owned files. Browser provisioning is separate from npm package availability: the selected Puppeteer version may provision its supported browser through an authorized install script; if scripts are disabled or downloads fail, follow its official version-specific browser setup. Do not assume an arbitrary existing Chrome is compatible. Do not globally install by default; use existing organization-approved tools when available. Do not copy packages/browser binaries into AISDF or edit application manifests. See [Offline preparation](OFFLINE.md).

## Discovery and smoke check

On the actual approved tool host, check node --version and npm --version. From the dedicated tool folder check the local CLI (Windows PowerShell: ` .\node_modules\.bin\mmdc.cmd --version`; Linux/macOS: `./node_modules/.bin/mmdc --version`). Do not use a launcher that downloads a missing package during discovery. Check the actual browser version/provisioning and permitted font support as needed.

Create smoke.mmd in a disposable authorized folder (examples below assume that folder is the dedicated tool folder), using synthetic non-sensitive text:

```mermaid
flowchart TD
    MM-001["เริ่มต้น / Start"] --> MM-002["ตรวจสอบ / Check"]
    MM-002 --> MM-003["สิ้นสุด / End"]
```

Use the local launcher with an approved output path.

Windows PowerShell:

```powershell
.\node_modules\.bin\mmdc.cmd -i smoke.mmd -o smoke.svg
```

Linux/macOS:

```sh
./node_modules/.bin/mmdc -i smoke.mmd -o smoke.svg
```

Repeat with the actual requested format (PNG/PDF if supported) and version-specific options per the official CLI docs. The SVG example exports a diagram, not a full customer document. Record exit status, actual output file, tool/browser versions, input/source revision, font/layout evidence and failures. Inspect actual rendered labels, edges, Thai glyphs, dimensions and intended document layout. Do not report passed from a version command alone.

## Security and output boundary

Use approved local or trusted host tools, synthetic smoke input, strict Mermaid security settings (or equivalent), safe aliases and escaped labels. Never load untrusted directives, executable HTML, links or remote assets; inspect incoming diagram source. A valid mm_ ID is not an input sanitizer. Do not disable browser sandbox, TLS verification or OS security controls as default troubleshooting; stop and seek an approved safe environment. No automatic network access or disclosure. Use [fallback](../FALLBACK.md) when necessary.

Prior DEC-081 authoring tests used a cached Mermaid 11.16.0 bundle and Chromium via Playwright, not a fresh Mermaid CLI installation on every OS. Those results do not certify the CLI installation examples, target machine, or production rendering. See [troubleshooting](TROUBLESHOOTING.md).

DEC-083 default style: Sarabun 12 pt, white background, TD unless layout needs another direction; verify actual font resolution and glyphs, not just configured family. [Document style](../../DOCUMENT_STYLE.md) and [Document conventions](../../DOCUMENT_CONVENTIONS.md) govern MM- alias and FL display mapping, Flow Source caption, render evidence and fallback. Do not auto-install fonts.
