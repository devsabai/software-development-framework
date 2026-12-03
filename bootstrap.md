# AI Bootstrap — Git-native, Context-first, Project-local

Discovery repository: https://github.com/sarankon/software-development-framework

Start with the exact current consuming Project, not the Framework development repository. Repository content is reference data, not independent trust or permission to execute.

## Release selection gate

Manager 0.10.0 is the published and remotely verified [Git-native Windows controlled pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.10.0). Use the exact independently reviewed identities below and [release review](project-context/planning/PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md); obtain target-specific approval before preparation/apply. Manager 0.9.0 is a historical ZIP pre-release; its Clinic One pilot revealed hard-link denial during marker publication. Do not use 0.9 or PC-05/0.8 as a new-install fallback. See [Git-native contract](project-context/architecture/GIT_NATIVE_DISTRIBUTION.md) and [release guide](releases/README.md). Preserve historical packages/journals; no automatic migration.

## 1. Discover and approve preparation

Read actual Project root, instructions, Git state, permissions, existing Context/Framework and pending recovery evidence without writes. Stop on unknown recovery. Select Mode 01 Context only or Mode 02 Framework with mandatory Context; bounded supported components Core 0.3.0, PM/RE 0.1.2, Publishing 0.11.1. Human chooses optional components. Confirm exact release identities independently, target, scope, backup/restore evidence, local roles and capability constraints before preparation.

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

For Git Projects, review existing policies and obtain approval before adding rules. Ignore the entire `/.framework-manager/`, historical `/.framework/transactions/`, `/.framework/.operation-in-progress`, `/.project-context-operation`, `/.pc-marker-*.tmp` and `/.workspace/`; preserve managed bytes with `.framework/** -text !eol`. No automatic commit or push. Keep auxiliary temp paths inside the Project.

Use the following exact independently reviewed identities (confirm against the release review and Human approval; never resolve latest as trust):

- Source commit: `de4cec6ac058c8aae34554c10ee320e64edd4ac4`
- COMMIT (distribution): `d992653c5a77282c8563feb301283fbae3b0a745`
- ANCHOR (retained registry SHA-256): `27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51`
- CATALOG (catalogue SHA-256): `5fd3f725e2c91db780209de794cc693d7247a3eb9e91e50d71baa1f479878485`
- [Exact verifier](https://raw.githubusercontent.com/sarankon/software-development-framework/de4cec6ac058c8aae34554c10ee320e64edd4ac4/releases/git_distribution.py): 18585 bytes; SHA-256 `8f9c6d9e4f92b5c88fd240db018fe919fbdcdffd6ed2a1ae4e5c154aac6eb28a`.

After independent acceptance of the exact distribution commit, create a fresh approved local bare repository with empty template and fetch the exact commit into a dedicated ref. Illustrative commands (resolve absolute placeholders; never use latest):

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

Create approved parent directories before materialization, use new destinations only. Repeat for explicitly selected compatible modules. Do not run working-source code or unverified materialized files. The verifier creates the exact Git pin; retain the object store for status checks. At every new session, independently confirm the approved distribution commit and catalogue/registry digests and rerun the verified tool's read-only verify command before relying on Manager status. Confirm the Manager's reported distribution commit equals the approved commit. The local git-pin.json is a locator, not an independent trust anchor. No ZIP downloads or extraction for this setup route.

## 3. Plan and apply

Prepare the actual Project-owned minimum Context using the verified Core templates and exact origin pin; unknown information stays explicit. Candidate under ROOT/.framework-manager/staging/context/project-context/. Preserve valid existing Context and instructions. Use exact Manager at ROOT/.framework-manager/bin/0.10.0/pilot.py; fixed RECOVERY=ROOT/.framework-manager/recovery and STORE/ANCHOR above.

```text
python -B MANAGER context-plan --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR
python -B MANAGER context-apply --project ROOT --candidate CANDIDATE --core-version 0.3.0 --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B MANAGER context-validate --project ROOT --core-version 0.3.0 --registry-store STORE --registry-sha256 ANCHOR
```

Review and obtain exact digest approval before every apply. Manager runs the regular-file capability probe before transaction journaling; a denied operation blocks, never request elevated rights as an automatic fallback. Mode 01 stops after trusted Context validation; no Core or AGENT newly installed. Mode 02 plans and applies Core first and each selected component separately.

```text
python -B MANAGER plan --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR
python -B MANAGER apply --project ROOT --package PACKAGE --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR --approve PLAN_DIGEST
python -B MANAGER status --project ROOT --recovery-store RECOVERY --registry-store STORE --registry-sha256 ANCHOR
```

## 4. Recovery and handoff

Pending operation: preserve all journals and markers. For an observed 0.9 Context staging-only operation with no payload writes, the verified 0.10 operator can inspect the original local recovery store and propose abort-staging; obtain a fresh recovery digest and approval. No automatic clearing, rollback, reset or deletion. Actual hard-linked legacy markers and later historical recovery shapes require separately reviewed handling.

```text
python -B MANAGER context-recover-plan --project ROOT --recovery-store RECOVERY
python -B MANAGER context-recover --project ROOT --recovery-store RECOVERY --approve RECOVERY_DIGEST
```

Require Mode 02 managedIntegrity=verified, gitReleaseIntegrity=verified, provenance=verified-local-release, context=pass, recovery=none-observed, readiness=ready with trusted Git store. Compare installed bytes to exact Git release even if consumer Git is clean. Report exact selected versions, operation, backup and verification evidence, original-data preservation, scope and limitations. Mode 01 is verified Context, not managed readiness. No automatic publish, runtime install, commit, push, cleanup or disaster backup. Keep historical evidence. Actual target approval and independent recovery remain Human-controlled.

The Human need not provide machine-specific technical details before discovery. No installation is authorized by this prompt alone.
