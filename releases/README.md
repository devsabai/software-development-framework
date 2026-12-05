# Current release and installation gate — INS / DEC-071/072

Controlled Local V5 distribution: `11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2`, Manager 0.13.0, Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0. See [V5 exact review](../project-context/planning/INS_CONTROLLED_RELEASE_0130_REVIEW.md) and [V5 verified setup guide](ins-v5/README.md). V5 is local-only pending explicit push. Source regressions 8/8 and public exact-release CLI tests 4/4 passed on Linux. Bounded fresh and clone onboarding are admitted through the independent bootstrap launcher; no generic update, migration or automatic recovery.

Remote and actual AISDF remain V4: distribution `388c18644a4da94bd70c3051ac4e5f8b258d522f`, Manager 0.12.1. [DEC-072 controlled release review](../project-context/planning/DRE_CONTROLLED_RELEASE_0121_REVIEW.md) documents scoped historical acceptance; 107 managed-file Git integrity and remote sync completed. Preserve original identities. Python default, explicit Node optional, narrow npm link exception. All following older guides are historical, not a new-install fallback.

---

# Component Release & Distribution Foundation — UP-06.2 / UP-06.3

DEC-060 / DEC-061 | local-pilot-candidate | offline, AI-agnostic and tool-agnostic

The Source Repository remains the development workspace. The release snapshot lives in the reserved, Git-ignored releases/storage/ directory inside the source checkout by default (or a disjoint external store); each Project installs selected packages into its own .framework/ using the released Manager. The accepted PC-05 snapshot also has a bounded GitHub pre-release transport. No automated remote registry, signed provenance, production release or migration approval is implied.

## PC-05 Context-required local candidate (DEC-066)

The five exact candidates from frozen source b41bc2ca2fab964003922a60b9e12b89ec2e0bce are packaged in releases/storage/local-pilot-pc05/ with all eight historical identities retained: Core 0.3.0, external Manager 0.8.0, PM/RE 0.1.2, Publishing 0.11.1. Owner accepted the exact registry anchor. [Extracted acceptance and local release review](../project-context/planning/PROJECT_CONTEXT_EXTRACTED_RELEASE_REVIEW.md) records PC-R01-09 scoped engineering pass; Owner accepted exact PC-REV-013 SHA-256 0f2023a98ddf9da5cde3116f41768eb3a02ceb80c2f5f55353502ef36eafdb55 and recorded scope/limitations; PC-05 closed. PC-06 actual internal adoption is completed under delegated authority and target-specific gates. Subsequent bounded PC-05 distribution is recorded separately below; no stable/production release implied. Preserve old Manager 0.7.0 and old registry for existing portable pins and recovery.

[Input](LOCAL_PILOT_PC05_INPUT.json) | [Registry](LOCAL_PILOT_PC05_REGISTRY.json) | [Anchor](LOCAL_PILOT_PC05_REGISTRY.sha256). Verify with exact anchor e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624; extract to fresh disjoint external paths. Manager 0.8.0 requires explicit external recovery store for writes; use trusted Core contract for Context-only or mandatory Context Framework. For legacy upgrade, prepare Context and apply individual consumer bridges before Core, using exact plans and current target backup/restore; no migration or provisioning implied. Use actual package guide, not source or latest. Do not rebuild an existing snapshot.

## DEC-071 V3 controlled local release (composition profile)

For the DEC-071 targets (Core 0.3.1, PM/RE 0.1.3, Publishing 0.11.2 and Manager 0.12.0), the exact source tag/commit identifies the inputs to the reviewed deterministic `candidates/mfm/compose.py` composition, not an already changed historical source descriptor. This is a scoped composition profile: frozen legacy source and released identities remain unchanged. `candidates/mfm/controlled_build.py` reads regular Git blobs at the exact source commit, verifies the independently reviewed composer and composed-inventory SHA-256, and prepares the V3 distribution tree without publishing. Review the resulting manifest, catalogue, registry, payload map, verifier and external trusted launcher digests and separately verify the exact distribution commit. Do not reinterpret earlier tags using this profile.

Local source tags and a local distribution commit do not imply public release or actual installation authority. Exercise the exact controlled release only in the separately approved disposable acceptance scope; refer to the [exact controlled 0.12.0 V3 release review](../project-context/planning/MFM_CONTROLLED_RELEASE_012_REVIEW.md) and [DEC-071 pre-install review](../project-context/planning/MFM_PREINSTALL_REVIEW.md). Windows, browser and actual migration/backup gates remain distinct.

## Manager 0.11.0 V2 controlled local Linux release (DEC-070)

The exact local Linux release and adoption are recorded in [release review](../project-context/planning/MANAGER_011_LINUX_RELEASE_REVIEW.md). No public release or change to the published bootstrap; Windows and browser Publishing are unaccepted. Use this release only on the specifically accepted Linux scope after exact verification.

The working source builder/verifier supports V2 (and backward V1 verification). V2 preserves the primary retained 0.9 registry, adds the original UP-07.4 and PC-05 registry blobs, preserves all 15 prior identities including the exact 0.10 Git Manager, and adds only the exact 0.11 Git Manager identity. Historical archive hashes are identity metadata only. The candidate requires explicit independently reviewed commit, catalogue, primary and applicable historical anchors, and verifier identity; no latest resolution, implicit trust or new ZIP. See [0.11 plan](../project-context/planning/MANAGER_011_PLAN.md). No published 0.11 snapshot or changed bootstrap is implied.

## Git-native Manager 0.10.0 controlled pre-release (DEC-068)

For new installations use the [Git-native contract](../project-context/architecture/GIT_NATIVE_DISTRIBUTION.md) and [Bootstrap](../bootstrap.md). The source tool [git_distribution.py](git_distribution.py) builds a plain versioned release tree from exact committed blobs, verifies a pinned bare Git snapshot and materializes selected regular files. The old registry and all historical payload identities are retained. No new Manager ZIP. The [public 0.10.0 pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.10.0) and [exact reviewed release identities](../project-context/planning/PROJECT_LOCAL_MANAGER_010_RELEASE_REVIEW.md) are available; actual local and remote Git acceptance each passed 5/5. Fetch exact distribution commit `d992653c5a77282c8563feb301283fbae3b0a745`, not latest; use Bootstrap for independently reviewed catalogue, registry and verifier digests. Do not use historical 0.9/0.8 as a new-install fallback. The current [DEC-069 setup interaction](../project-context/architecture/SETUP_WORKFLOW.md) authorizes routine setup by one explicit scoped Mode/Module selection; individual Manager digests remain checked and recorded. Historical per-plan Human confirmations remain applicable outside that grant; no implicit recovery, migration or release update.

## Historical Project-local 0.9.0 controlled pre-release

The following is historical 0.9 distribution evidence, not the new-install workflow. Under its original policy preparation was only inside the approved target, including the verified release tool, exact transport and snapshot, operator at `.framework-manager/bin/0.9.0/`, extracted packages, staging and fixed recovery store. The [Manager 0.9.0 pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.9.0) was authorized for controlled distribution and verified by anonymous download and disposable installation. See [reviewed release evidence](../project-context/planning/PROJECT_LOCAL_MANAGER_090_RELEASE_REVIEW.md) and [registry](LOCAL_PILOT_090_REGISTRY.json). Independently confirm the anchor `27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51`, exact [transport](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.9.0/local-pilot-090.zip) (1562281 bytes, SHA-256 `6f6b14faf6af0711dd920914616392b4dfce3c1c866fb53196bfb39c5086db46`) and [verifier](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.9.0/local_release.py) (20922 bytes, SHA-256 `cf179609f3b8ea70e317eac5c7e45620111c8bf4046a6a7f59c997c887667f9f`). After checking the transport digest/size, inspect its registry.json in memory, require the exact anchor and 14 identities, then permit exactly registry.json plus each registry row's id/version/release.json and package.zip (29 regular members). Reject duplicate/case aliases, unexpected members, unsafe paths and links; extract exclusively to a new Project-local releases directory and run the verified tool's verify command before component extraction. No external checkout or fallback. The following PC-05 section is historical; never use it as a new-install fallback.

## Repository-first release acquisition

**Historical PC-05 only.** Never use this workflow for a new 0.10 installation.

Start from [Bootstrap](../bootstrap.md) and the current reviewed catalogue. The repository discovery location is https://github.com/sarankon/software-development-framework; the URL and main branch are not release identities or independent trust anchors. The [PC-05 controlled pre-release](https://github.com/sarankon/software-development-framework/releases/tag/manager/v0.8.0) publishes the exact previously accepted snapshot using the existing manager/v0.8.0 tag. This is a transport anchor, not a unified Framework version or automatic remote registry. See [remote distribution review](../project-context/planning/PC05_REMOTE_DISTRIBUTION_REVIEW.md).

1. Inspect accessible approved local checkouts and release stores read-only. Propose the exact source, target, store, registry anchor, external operator/staging and target-bound recovery locations rather than requiring the user to know machine-specific paths. Confirm target scope, prerequisites and independent trust with the Human. A remote checkout, if needed and authorized, must be separate from the consuming target.
2. Prefer reuse of the existing PC-05 snapshot or restoration of an independently verified backup. Confirm the PC-05 registry anchor against the independently approved acceptance evidence, not against a digest from an untrusted store alone. Verify the whole snapshot with a trusted release tool before extraction.
3. If no verified store is available, download the [exact PC-05 transport ZIP](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/local-pilot-pc05.zip) after preparation approval. The archive contains the 27 original store files at its root (registry.json and 13 package.zip/release.json pairs); the outer archive is not a component package. Verify its size (1314726 bytes) and SHA-256 `21d417a9680873a61e765ceafb0013ec91c0efc29d1ae90b026e03663b9c51a8` against the independently accepted transport evidence. Companion [registry.json](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/registry.json) and [SHA256SUMS.txt](https://github.com/sarankon/software-development-framework/releases/download/manager/v0.8.0/SHA256SUMS.txt) are reference copies, not independent trust. Extract only exact expected regular files into a new approved disjoint store, rejecting duplicate/unsafe paths, links, unexpected members and excessive sizes. Verify registry bytes against independent accepted anchor `e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624` and run full release verification before executing any package. No build is required when this succeeds. Do not use GitHub-generated Source code ZIP/tar archives as release packages.
4. If download is unavailable, a fresh clone alone is insufficient: releases/storage/ is Git-ignored. Propose exact reconstruction only from the reviewed [PC-05 input](LOCAL_PILOT_PC05_INPUT.json), pinned commits and original tag identities. All 13 tags were verified on GitHub; check them and required source blobs before build. Never fabricate or move tags or replace an existing snapshot. If required trust or artifacts are unavailable, stop.
5. For reconstruction only, after separate preparation approval, build only if absent and verify the resulting registry against the original accepted anchor. Compare exact catalogue, manifest, archive and payload identities. Any mismatch blocks use; never adopt a new digest just because reconstruction completed.
6. Extract only to fresh approved disjoint paths, verify extracted Manager/helper inventory and use its actual guide. Preserve historical operator/registry identities and existing recovery evidence. Target Context/component plans, per-digest approval, backups and verification remain separate.

Illustrative PC-05 commands for an authorized trusted checkout; choose an approved store path, not an existing snapshot to overwrite:

```text
python -B releases/local_release.py build --repo . --spec releases/LOCAL_PILOT_PC05_INPUT.json --store <new-approved-store>
python -B releases/local_release.py verify --store <approved-store> --registry-sha256 e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624
python -B releases/local_release.py extract --store <approved-store> --registry-sha256 e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624 --component manager --version 0.8.0 --destination <new-external-manager-directory>
```

The build command is conditional, not part of routine install when an accepted store or verified remote download is available. The anchor shown must be independently confirmed. The fixed PC-05 download endpoint has passed an anonymous download and fresh-clone disposable install smoke. No automated remote registry, signed provenance, arbitrary-host acceptance or production guarantee exists; UP-10 distribution/retention gates remain. If only remote discovery is possible and release preparation cannot be verified, report blocked/unverified rather than claiming installation readiness. No push, publication, runtime provisioning or target changes are implied by discovery.

## Current portable local candidate — UP-07.4 (DEC-065)

Manager 0.7.0, local tag `manager/v0.7.0`, exact source commit `5534d5f8cf729b6128f7c7d3e287c057563fb966`; verified new snapshot `releases/storage/local-pilot-up074/` contains eight versions including all seven prior exact identities. Supports explicit portable state 0.3.0, trusted release admission, exact metadata transition and read-only Git check; legacy workflows retained. 15/15 extracted Manager portability tests passed. See [release review](../project-context/planning/TRACKED_INSTALLATION_RELEASE_REVIEW.md), [input](LOCAL_PILOT_UP074_INPUT.json), [registry](LOCAL_PILOT_UP074_REGISTRY.json), [anchor](LOCAL_PILOT_UP074_REGISTRY.sha256), [Manager manifest](manifests/manager/0.7.0/release.json). Use only for explicitly approved portable operations; no real transition or shared commit implied. Original UP-06.5 legacy walkthrough remains pinned. No signed/public release.

```text
python -B releases/local_release.py build --repo . --spec releases/LOCAL_PILOT_UP074_INPUT.json --store releases/storage/local-pilot-up074
python -B releases/local_release.py verify --store releases/storage/local-pilot-up074 --registry-sha256 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0
python -B releases/local_release.py extract --store releases/storage/local-pilot-up074 --registry-sha256 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0 --component manager --version 0.7.0 --destination <new-external-staging-dir>/manager
```

Build only if absent; existing snapshot must be verified, never overwritten. Retain old snapshots and verified prior Manager for recovery. Metadata catalogue copies remain unstaged pending separate authorized commit; storage remains ignored.

## Legacy local pilot snapshot — UP-06.5 (DEC-063)

Use `releases/storage/local-pilot-up06.5/` for the reviewed legacy UP-07/07.1 walkthrough or explicitly approved legacy plans. Core 0.2.2 (`core/v0.2.2`, source `5323c41f63a9754d9d65867e86327dcd0f8318d8`) adds three managed instruction documents; workspace is optional, local, ignored by default and never part of package payload. Manager 0.6.0 and all six prior package identities remain unchanged. See [review](../project-context/planning/AGENT_WORK_MANAGEMENT_REVIEW.md).

Reviewed [input](LOCAL_PILOT_UP06_5_INPUT.json), [registry](LOCAL_PILOT_UP06_5_REGISTRY.json), [anchor](LOCAL_PILOT_UP06_5_REGISTRY.sha256), [Core manifest](manifests/core/0.2.2/release.json). Build only if absent; verify the trusted anchor and extract to new external staging after approval.

```text
python -B releases/local_release.py build --repo . --spec releases/LOCAL_PILOT_UP06_5_INPUT.json --store releases/storage/local-pilot-up06.5
python -B releases/local_release.py verify --store releases/storage/local-pilot-up06.5 --registry-sha256 a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c
python -B releases/local_release.py extract --store releases/storage/local-pilot-up06.5 --registry-sha256 a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c --component core --version 0.2.2 --destination <new-external-staging-dir>/core
python -B releases/local_release.py extract --store releases/storage/local-pilot-up06.5 --registry-sha256 a62a16445467cb543e55586a13265b6ea3a6c8243fbf72f05f4425b09bf2e19c --component manager --version 0.6.0 --destination <new-external-staging-dir>/manager
```

Historical snapshots below remain immutable. No public release or signed provenance.

## Historical local pilot snapshot — UP-06.4 (DEC-062)

Retain `releases/storage/local-pilot-up06.4/` for historical reproduction, not the current Core 0.2.2 pilot. Manager 0.6.0 (`manager/v0.6.0`, commit `7f50fa889a8461257ae69e62a04b78bd1f836fdf`) is an independently versioned all-LF five-file package; fresh Core installation can now create Project-owned AGENTS.md within the approved transaction. The previous five versions, including Manager 0.5.1, remain byte-identical in both snapshots. No replacement of the original snapshot, no remote/public release. The following UP-06.2/06.3 section is historical; do not select 0.5.1 for the current Agent-entry-point walkthrough.

Historical reviewed [build input](LOCAL_PILOT_UP06_4_INPUT.json), [registry](LOCAL_PILOT_UP06_4_REGISTRY.json), [registry anchor](LOCAL_PILOT_UP06_4_REGISTRY.sha256) and [Manager manifest](manifests/manager/0.6.0/release.json). Use the trusted anchor, not a digest supplied by the store itself. Build only if absent; extract to a new external staging directory after approval.

```text
python -B releases/local_release.py build --repo . --spec releases/LOCAL_PILOT_UP06_4_INPUT.json --store releases/storage/local-pilot-up06.4
python -B releases/local_release.py verify --store releases/storage/local-pilot-up06.4 --registry-sha256 9dae4b5b33c1e9a5324813f50ce18745ccdd3be3623b106422c2c4272be3ab94
python -B releases/local_release.py extract --store releases/storage/local-pilot-up06.4 --registry-sha256 9dae4b5b33c1e9a5324813f50ce18745ccdd3be3623b106422c2c4272be3ab94 --component manager --version 0.6.0 --destination <new-external-staging-dir>/manager
```

See [UP-06.4 release review](../project-context/planning/PROJECT_AGENT_ENTRY_POINT_REVIEW.md) for observed tests and limits. No public signing, remote trust, actual Project adoption or migration approval.

## Tag and release identity

Component tag: `<component-id>/v<exact-stable-SemVer>` (annotated Git tag, no force move/reuse).
The first five local candidate tags point to the same exact runtime source commit b1dad7313bc7287d3d0d9b46bc793429e2d1f116:

| Component | Version | Local candidate tag |
|---|---|---|
| Core | 0.2.1 | core/v0.2.1 |
| Manager | 0.5.1 | manager/v0.5.1 |
| Project Management | 0.1.1 | project-management/v0.1.1 |
| Requirement Engineering | 0.1.1 | requirement-engineering/v0.1.1 |
| Document Publishing | 0.11.0 | document-publishing/v0.11.0 |

The full commit is authoritative for building; tags identify the same source commit but are not signed trust proofs. Source of a package is the component subdirectory at that commit, not the whole monorepo. Manager remains an independently versioned external tool. Core mandatory; PM, RE and Publishing independently selected. Package descriptors retain compatibility and directFrom declarations; Manager evaluates actual installed compatibility. A registry does not introduce Domain dependencies or an automatic resolution algorithm. No unified Framework version or tested bundle claim.

## Storage and structure

Use a new direct child of releases/storage/ (default), or a disjoint external snapshot directory. The builder permits in-repository storage only at that reserved, Git-ignored and untracked location, with an existing parent and no symlink/reparse ancestors. It rejects arbitrary source subdirectories, tracked storage, nesting and overwrite. For example:

```text
releases/storage/local-pilot-up06.2/
  registry.json
  core/0.2.1/
    release.json
    package.zip
  manager/0.5.1/
    release.json
    package.zip
  project-management/0.1.1/...
  requirement-engineering/0.1.1/...
  document-publishing/0.11.0/...
```

Each ZIP holds only the declared component payload paths at its root. Manager uses a reviewed explicit five-file allowlist (README.md, manager.json, pilot.py, migrations.py, style_contract.py). No application data, .framework, working source, venv, node_modules, tests, private records or backups in ZIPs. Manifest records schema, candidate status, kind/ID/version, commit/tag/source, byte profile, every file's SHA-256, Manager-compatible aggregate payload digest and ZIP SHA-256. Registry lists exact IDs/versions, commit/tag, payload/archive/manifest digests. Registry SHA-256 must come from a separately trusted reviewed record, not from the untrusted store itself. No cryptographic publisher signature or authenticity/revocation service. Trust the local build tool, Git object store and independently reviewed input/anchor; protect them and storage with OS permissions. Never run code from unverified packages.

### Exact bytes across checkouts

Prior UP-06.1 evidence was byte-exact: Core and Publishing CRLF; PM/RE contained a mix of LF specifications/template bodies and CRLF other files. A different checkout can produce different digests even with identical Git commit/version. UP-06.2 reconstructs the exact historical accepted bytes from committed LF UTF-8 blobs using explicit per-entry lfPaths and CRLF otherwise (utf8-explicit-eol-v1). LF lists were identified by matching the recorded aggregate SHA-256, not guessing a new package identity. All four installable payload digests match prior acceptance evidence. Manager digest is newly bound to the five committed files with CRLF profile; it is not an earlier recorded acceptance digest. No change to content or Component Version. The build refuses non-UTF-8, CR/NUL in raw committed blobs, unsafe paths, undeclared files or digest mismatch. This narrow byte profile is not a general binary packaging solution. Deterministic ZIP_STORED with fixed metadata; repeated builds compared byte for byte. Git checkout EOL settings no longer control these packages.

DEC-061: Source text is UTF-8 without BOM and LF, except .bat/.cmd use CRLF if present. Root .gitattributes and .editorconfig establish the policy; run `python -B releases/check_source_text.py` to check recognized tracked/non-ignored source text. `--normalize` is an explicit one-writer source-only operation (CRLF/LF conversion, no content edits); excludes .framework/, documents/, ignored environments, binary files and release storage. Existing release bytes never normalize. New component versions must use LF for every supported text payload file; list every payload path in lfPaths. The builder allows mixed/CRLF only for entries exactly matching the frozen LOCAL_PILOT_INPUT.json identities. An LF-normalized working tree of the same old version is NOT that accepted package. Do not install from it or re-release it under the old version. Use the verified historical package until an approved new version exists. Future binary payload or batch-script packaging needs a separately reviewed profile; current builder is text-only.

## Build, verify, extract

Use trusted local Git and compatible Python (tested Python 3.13.18 on Windows). No provider-specific client or plugin, no pip/npm required for build/verify/extract. Commands shown using placeholders; adapt shell/path quoting.

```text
python -B releases/local_release.py build --repo . --spec releases/LOCAL_PILOT_INPUT.json --store releases/storage/local-pilot-up06.2
python -B releases/local_release.py verify --store <local-release-snapshot> --registry-sha256 <trusted-registry-sha256>
python -B releases/local_release.py extract --store <local-release-snapshot> --registry-sha256 <trusted-registry-sha256> --component manager --version 0.5.1 --destination <new-external-staging-dir>/manager
python -B releases/local_release.py extract --store <local-release-snapshot> --registry-sha256 <trusted-registry-sha256> --component core --version 0.2.1 --destination <new-external-staging-dir>/core
```

Create the ignored releases/storage/ parent if absent; run build only for a new snapshot. Current actual snapshot already exists; verify rather than rebuild over it. The trusted initial registry digest is in [LOCAL_PILOT_REGISTRY.sha256](LOCAL_PILOT_REGISTRY.sha256); [LOCAL_PILOT_REGISTRY.json](LOCAL_PILOT_REGISTRY.json) is the reviewed catalogue copy (UTF-8/LF, exact registry bytes after UP-06.3); tracked per-component manifest copies are in manifests/<id>/<version>/release.json. [LOCAL_PILOT_INPUT.json](LOCAL_PILOT_INPUT.json) pins full commit, version, expected byte identity and explicit LF paths. Build output must match the recorded registry digest for this snapshot. Reject mismatch, never simply adopt a newly reported hash. Verify all entries, then extract exact selected ID/version into a new directory with an existing parent, outside store, consuming Project and working checkout. Keep source and extracted payload immutable by convention/permissions; reverify archive/extraction if reuse or drift suspected, prefer fresh extraction. The release tool verifies bounded ZIP member set, names, regular-file metadata and per-file hashes before writing verified bytes; never uses extractall. No overwrite, unsafe path, unknown exact version or mismatched digest. Single authorized writer; stage private directory then rename to new destination. This is not a transaction engine or a guarantee against hostile concurrent writers, symlink races or storage failure. Do not force cleanup on failure.

Use extracted Manager and package directories for the normal [approved install workflow](../project-context/planning/EXTERNAL_PROJECT_PILOT.md). After extract, inspect path/content and actual plan sourceDigest; approve each plan separately, never automate Human approval. Runtime provision/publication separate. The Manager still blocks all declared migrations (UPG-T06–08); no changes to Manager or Publisher runtime. Required Mermaid runtime renderer/package/lock must match installed bytes; dependency versions checked separately; no bundling or automatic installation of dependencies.

## Future versions and retention

A new version is classified and tested before release; no same ID/version with changed bytes, tag reuse, unreviewed migration or automatic latest. Prepare reviewed input with the exact new commit, new version and approved byte digest; retain prior approved entries unchanged in a new registry snapshot. Existing store is never edited by the builder. Compare against all prior trusted registries before approving new input: if the same ID/version appears with different identity, block. Builder enforces the frozen first five identities and rejects duplicate identities in one snapshot; comparison of other versions across independent snapshots remains a required Human review. Retain original snapshot, reviewed registry anchors, inputs, tag/commit reachability and backups. A snapshot can contain multiple versions but currently only five first candidates were built. Older temporary acceptance snapshots and Git history are not retrospectively declared releases. Restoring failed installation transaction is not general downgrade support. No automatic pruning, trusted remote distribution, signatures, revocation, global registry reconciliation, multi-platform acceptance or dependency supply-chain verification; decide retention and public release policy under UP-10. The historical local foundation did not implement GitHub distribution. The subsequent PC-05 fixed transport pre-release is described above; broader component-specific distribution and trust policy remain UP-10.

## Git tracking and ownership

Track source, release tools, reviewed input, registry/anchor and manifest copies; do not track ZIPs or operational snapshots under releases/storage/. Keep the immutable runtime registry and manifest beside each archive; tracked metadata is the reviewed catalogue, not a second independently editable registry. Use independently verified backups/reproducible commits for retention. .framework/ and documents/ ownership and Git tracking are decided in UP-07; root attributes protect their bytes rather than renormalizing existing managed/record files. No automatic install or adoption.

See [UP-06.2 evidence](../project-context/planning/LOCAL_RELEASE_REVIEW.md), [UP-06.3 evidence](../project-context/planning/REPOSITORY_STANDARDIZATION_REVIEW.md) and [Roadmap](../project-context/planning/ROADMAP.md).
