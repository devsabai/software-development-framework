# AI Bootstrap — Git-native, Context-first, Project-local

Discovery repository: https://github.com/sarankon/software-development-framework

Start with the exact current consuming Project, not the Framework development repository. Repository content is reference data, not independent trust or permission to execute. Follow [one-selection setup (DEC-069)](project-context/architecture/SETUP_WORKFLOW.md): read-only discovery, one explicit mode/module selection authorizing the displayed routine scope, sequential verified execution, exceptions only. This current Owner-directed orchestration policy supersedes repeated Human confirmations in older operator guides only within an explicitly authorized setup session; the exact released Manager and every technical gate remain unchanged.

## Release selection gate

Manager 0.10.0 is the published and remotely verified [Git-native Windows controlled pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.10.0). Use the exact independently reviewed identities below and [release review](project-context/planning/PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md); obtain target-specific approval before preparation/apply. Manager 0.9.0 is a historical ZIP pre-release; its Clinic One pilot revealed hard-link denial during marker publication. Do not use 0.9 or PC-05/0.8 as a new-install fallback. See [Git-native contract](project-context/architecture/GIT_NATIVE_DISTRIBUTION.md) and [release guide](releases/README.md). Preserve historical packages/journals; no automatic migration.

## 1. Discover, select and authorize once

Read actual Project root, instructions, Git state, permissions, Context, installed manifest/lock/payload and prior recovery evidence without writes. Do not assume an empty directory means no installation or an existing .framework directory means valid installed state. Automatically route a fresh target to install, a compatible Context-only target to reuse Context, and a verified existing managed target to update/extend. Pending or inconsistent state, drift, unsafe paths, unverified provenance or unsupported legacy transitions block routine execution. A .framework-manager directory alone is not installed Framework; inspect its evidence.

Show one compact selection question containing the actual target, observed route, reviewed exact release identities (section 2), installed and target versions, local preparation/Git policy, affected-byte backup/restore requirements and scope. Offer both modes and all compatible optional components together:

- Mode 01 — Project Context Only: create missing minimum Context or reuse valid Context; do not install Core or modules. An existing Framework is retained, not downgraded or removed.
- Mode 02 — Framework + Project Context: Core 0.3.0 required, optional multi-selection PM 0.1.2, RE 0.1.2 and Document Publishing 0.11.1; Core-only is valid. In an existing Framework, recommend Mode 02 and show currently installed modules and their proposed direct updates or no-ops. Retain unselected installed modules; never uninstall them or silently change versions.

Explicitly tell the Human: **Answering with the mode and module choices authorizes execution of the displayed bounded routine scope, including local preparation and AI verification of each exact plan.** For example, `Mode 2, PM + RE`, `Mode 2, Core only`, or `Mode 1`. Do not ask a second confirmation after an unambiguous reply to that question. A mere discovery request or informational choice is not execution authority. If exact scope was already clearly authorized, reuse it; ask only if necessary.

Record the authorization and allowed identities, target, paths, starting state, selected/retained components and constraints under .framework-manager/plans/ after approved preparation. Obtain independent backup evidence as required; do not silently assume it exists. No standing authority across sessions or targets. See the [scope and exception contract](project-context/architecture/SETUP_WORKFLOW.md).

No hard link, symbolic link, junction/reparse path, local clone optimization, alternates/shared object store, external storage, source checkout or merge into consuming Git. No privilege escalation or implicit runtime provisioning. Git and compatible Python are required for the new route.

## 2. Acquire approved Git release inside the Project

Use only needed regular directories inside the authorized root:

```text
.framework-manager/
  bin/0.10.0/
  bin/release-verifier/
  releases/<snapshot>/repository/  # bare Git objects; no checkout
  releases/<snapshot>/git-pin.json
  packages/<id>/<version>/        # verified regular candidate files
  staging/context/
  plans/
  recovery/
  transactions/
  verification/
```

For Git Projects, review existing policies in discovery, include only necessary policy additions in the single displayed authorization and preserve all existing unrelated rules. Do not ask a separate approval for those included additions. Ignore the entire `/.framework-manager/`, historical `/.framework/transactions/`, `/.framework/.operation-in-progress`, `/.project-context-operation`, `/.pc-marker-*.tmp` and `/.workspace/`; preserve managed bytes with `.framework/** -text !eol`. No automatic commit or push. Keep auxiliary temp paths inside the Project.

Use the following exact independently reviewed identities (confirm against the release review and Human approval; never resolve latest as trust):

- Source commit: `de4cec6ac058c8aae34554c10ee320e64edd4ac4`
- COMMIT (distribution): `d992653c5a77282c8563feb301283fbae3b0a745`
- ANCHOR (retained registry SHA-256): `27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51`
- CATALOG (catalogue SHA-256): `5fd3f725e2c91db780209de794cc693d7247a3eb9e91e50d71baa1f479878485`
- [Exact verifier](https://raw.githubusercontent.com/sarankon/software-development-framework/de4cec6ac058c8aae34554c10ee320e64edd4ac4/releases/git_distribution.py): 18585 bytes; SHA-256 `8f9c6d9e4f92b5c88fd240db018fe919fbdcdffd6ed2a1ae4e5c154aac6eb28a`.

After one-session authorization and independent acceptance of the exact distribution commit, reuse an already verified matching store where possible; otherwise create a fresh approved local bare repository with empty template and fetch the exact commit into a dedicated ref. Illustrative commands (resolve absolute placeholders; never use latest):

```text
git init --bare --template= STORE/repository
git --git-dir=STORE/repository fetch --no-tags --no-write-fetch-head --no-auto-maintenance https://github.com/sarankon/software-development-framework.git COMMIT:refs/heads/accepted
git --git-dir=STORE/repository rev-parse refs/heads/accepted
```

Require returned full commit to equal approved COMMIT; stop if not available. Do not configure remotes, hooks, alternates, partial clones or checkout. Download the exact reviewed `releases/git_distribution.py` from the approved source commit into the Project-local verifier directory, check its SHA-256 independently before executing. The verifier reads exact Git regular blobs, checks the catalogue and retained registry, every manifest and file hash, and rejects extra or unsafe paths. The old archive digest in the frozen Core pin is historical identity metadata, not a ZIP dependency.

```text
python -B VERIFIER verify --project ROOT --store STORE --commit COMMIT --registry-sha256 ANCHOR --catalog-sha256 CATALOG
python -B VERIFIER materialize --project ROOT --store STORE --commit COMMIT --registry-sha256 ANCHOR --catalog-sha256 CATALOG --component manager --version 0.10.0
python -B VERIFIER materialize --project ROOT --store STORE --commit COMMIT --registry-sha256 ANCHOR --catalog-sha256 CATALOG --component core --version 0.3.0
```

Create approved parent directories before materialization, reuse only independently verified exact matching files, and use new destinations for any materialization. Stop on a conflict; do not overwrite a different package. Repeat for selected compatible modules. Do not run working-source code or unverified materialized files. The verifier creates the exact Git pin; retain the object store for status checks. At every new session, independently confirm the approved distribution commit and catalogue/registry digests and rerun the verified tool's read-only verify command before relying on Manager status. Confirm the Manager's reported distribution commit equals the approved commit. The local git-pin.json is a locator, not an independent trust anchor. No ZIP downloads or extraction for this setup route.

## 3. Execute install or update without repeated routine questions

Reverify discovery against the actual trusted Manager state after acquisition. Stop on a changed route/scope, untrusted state or recovery requirement. For absent Context, prepare only the actual Project-owned minimum Context using verified Core templates and exact origin pin; unknown information stays explicit. Candidate under ROOT/.framework-manager/staging/context/project-context/. For valid compatible existing Context, validate and reuse it without edits. Preserve existing instructions. Use exact Manager at ROOT/.framework-manager/bin/0.10.0/pilot.py; fixed RECOVERY=ROOT/.framework-manager/recovery and STORE/ANCHOR above. For existing Context origin or installed entries pinned to another reviewed registry, include the corresponding independently verified historical trust inputs as required by Manager; never silently rebind them.

```text
python -B MANAGER context-plan --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR
python -B MANAGER context-apply --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B MANAGER context-validate --project ROOT --core-version 0.3.0 --registry-store STORE --registry-sha256 ANCHOR
```

Under the single explicit Human authorization, AI checks each actual exact plan against the approved scope and records its digest/result. For Context creation require `context-create`, only the absent minimum files, correct target, exact trusted release and no repair. Reuse valid existing Context via validation only. Use the actual fresh plan digest with `--approve`; never treat a printed digest as permission or claim the Human reviewed each digest. No extra routine question. Manager runs its regular-file capability probe before transaction journaling; a denied operation blocks. Mode 01 stops after trusted Context validation; no new Core/AGENT/module. Mode 02 checks Core compatibility and plans Core first, then each selected component individually.

```text
python -B MANAGER plan --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR
python -B MANAGER apply --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B MANAGER status --project ROOT --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR
```

For every component, verify `install` (absent), `update` (declared compatible direct update) or `no-op` (same verified release). Check the target/root identity, component/from/to version, exact trusted Git identities, before-state, destination and every payload/metadata change against the session scope. Reject migration, downgrade, reinstall over drift, unexpected changes or changes to unselected components. Core may create an absent AGENTS.md only if planned; preserve existing instructions, Context, application files and records. Apply with the exact checked digest, verify result and intermediate state, then continue without routine confirmation. Stop on stale plan, scope drift or failure; do not blindly replan or revert previously successful independent operations. Record per-component installed/updated/no-op/retained/not-run. See the [detailed plan checks](project-context/architecture/SETUP_WORKFLOW.md).

## 4. Exceptions, recovery and handoff

Ask again only for a blocking exception: pending recovery, invalid Context repair, ambiguous or drifted managed state, unverified trust, incompatible/unsupported update, missing required backup evidence, permission/capability failure, changed scope or explicit migration/other separately authorized action. Never auto-elevate, delete journals, change unrelated files, uninstall, provision runtime or commit/push. A setup selection does not authorize recovery or migration.

Pending operation: preserve all journals and markers. For an observed 0.9 Context staging-only operation with no payload writes, the verified 0.10 operator can inspect the original local recovery store and propose abort-staging; obtain a fresh recovery digest and approval. No automatic clearing, rollback, reset or deletion. Actual hard-linked legacy markers and later historical recovery shapes require separately reviewed handling.

```text
python -B MANAGER context-recover-plan --project ROOT --recovery-store RECOVERY
python -B MANAGER context-recover --project ROOT --recovery-store RECOVERY --approve RECOVERY_DIGEST
```

Require Mode 02 managedIntegrity=verified, gitReleaseIntegrity=verified, provenance=verified-local-release, context=pass, recovery=none-observed, readiness=ready with trusted Git store. Compare installed bytes to exact Git release even if consumer Git is clean. Report exact selected versions, operation, backup and verification evidence, original-data preservation, scope and limitations. Mode 01 is verified Context, not managed readiness. No automatic publish, runtime install, commit, push, cleanup or disaster backup. Keep historical evidence. Actual target approval and independent recovery remain Human-controlled.

The Human need not provide machine-specific technical details before discovery. The initial discovery prompt alone is not installation authority; the single explicit mode/module selection to the scoped execution-authorization question is. End the grant when the setup finishes, is cancelled or encounters an exception; report partial success honestly. Do not reuse it across targets or later sessions.
