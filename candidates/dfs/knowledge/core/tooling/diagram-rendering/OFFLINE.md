# Offline Mermaid preparation

Optional, only when actual rendered files are needed offline and no verified host exporter is available. Never treat npm cache availability as equivalent to a working renderer. A single Mermaid tarball does not supply the CLI dependency graph, browser, OS libraries or fonts.

## Prepare on an approved connected staging machine

1. Match target OS, architecture, compatible Node.js/npm and CLI/Puppeteer/browser versions; review license/security policy and required disk space. Use a separate tool folder, approved registry and install scope. Review package versions and install scripts. Do not include secrets, personal configuration or customer data.
2. Install the approved pinned CLI and resolve its full dependency tree per [Mermaid guide](MERMAID.md). Retain the package manifest, lockfile and install flags. Populate a dedicated npm cache (use the same explicit --cache folder for approved staging install/reinstall) or use an organization-approved pre-provisioned tool environment. Record package integrity and approved distribution sources. Lockfile alone does not contain package contents; npm cache is best-effort and not a durable artifact store.
3. Provision the compatible browser using the selected Puppeteer version's documented process. Set/record its cache location (e.g. PUPPETEER_CACHE_DIR where supported) and verify executable availability. Prepare applicable OS packages/libraries, permissions and fonts using trusted platform packages. Browser binaries and caches may not be portable across OS/architecture/version.
4. On a clean matching staging environment with network disabled, verify dependency recreation and actual browser launch/render. If using npm ci, it removes node_modules in that dedicated tooling folder; never run it in the application just to prepare AISDF. Transfer only reviewed files/caches or a trusted pre-provisioned image, with manifest and checksums, through an approved channel.

## Offline target

Verify package/binary integrity and matching platform; install approved OS prerequisites if necessary. In the dedicated tool folder, a candidate offline npm route is:

```sh
npm ci --offline --cache ./npm-cache --no-audit --no-fund
```

Use only if the reviewed lockfile and every required package are present. Install scripts may perform network operations independently of npm's offline flag: enforce actual network restrictions and follow the reviewed Puppeteer/browser provisioning instructions. For a pre-provisioned browser, configure the compatible browser/cache explicitly and use the version-supported skip-download setting only after verifying it is available; do not skip provisioning blindly. Do not use --prefer-offline as a network isolation guarantee. An npm cache verification can be useful but does not prove dependency or browser completeness and may maintain the cache; run only in the approved tool cache. If a package or browser is absent, stop rather than silently enable network access. Use a verified pre-provisioned local renderer or source-only fallback.

Run the same synthetic smoke check from [Mermaid guide](MERMAID.md) on the actual target, with the requested format/fonts and restrictions. Record actual versions, output and evidence; do not declare available from the staging result alone. No automatic installation, no sandbox bypass, and no consumer runtime dependency.

References: [npm ci](https://docs.npmjs.com/cli/commands/npm-ci/), [npm cache](https://docs.npmjs.com/cli/commands/npm-cache/), [npm config](https://docs.npmjs.com/using-npm/config/), [Puppeteer installation](https://pptr.dev/guides/installation).
