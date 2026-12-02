# PC-05 Release Readiness Plan

PC-PLN-002 | v0.1.0 | 2026-12-02 | Draft for Owner review — not execution authorization

## 1. Purpose and authority

PC-04 source development and scoped acceptance are closed by the Owner's explicit acceptance of [PC-REV-004](PROJECT_CONTEXT_FINAL_ACCEPTANCE.md), including the PC-T09, PC-T13 and cross-platform limitations. The engineering evidence remains conditional in its original scope (245 pass, 1 environmental skip, zero failures of 246 methods). Closing source acceptance does not certify the skipped test, an independent AI session, other operating systems, or hostile-host/power-loss guarantees.

PC-05 prepares and, only under subsequent explicit approvals, produces a verified local candidate release of five independently versioned components. It uses [PC-PLN-001](PROJECT_CONTEXT_IMPLEMENTATION_PLAN.md), [PC-SPEC-001](PROJECT_CONTEXT_TECHNICAL_SPEC.md), [DEC-061/066](DECISIONS.md), the [release guide](../../releases/README.md), [release builder](../../releases/local_release.py) and [upgrade policy](../architecture/UPGRADE_MIGRATION_POLICY.md). No actual installation, public release, external push, dependency provisioning, data migration, installed Framework edits or canonical Project-record changes. PC-06 remains a separate target-specific adoption decision.

## 2. Observed baseline and proposed release set

Planning observation: main HEAD and read-only observed origin/main both 8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8. The pre-closure checkpoint has 54 actual changed paths, zero staged; source text 241/241; full source regression and exact checkpoint verified. Source code is not an installed or released package. No new tag exists among the eight observed local candidate tags. The tracked UP074 registry catalogue SHA-256 equals its recorded anchor 07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0. Default releases/storage/local-pilot-up074 directory was absent at planning time; other stores have not been discovered or assumed absent. Existing eight historical identities are documented in [UP074 input](../../releases/LOCAL_PILOT_UP074_INPUT.json) and [registry](../../releases/LOCAL_PILOT_UP074_REGISTRY.json). Historical archive availability remains unverified.

| Component | Current verified historical version | Proposed new candidate | Proposed local annotated tag | Payload files |
|---|---|---|---|---:|
| Core | 0.2.2 | 0.3.0 | core/v0.3.0 | 15 |
| External Manager | 0.7.0 | 0.8.0 | manager/v0.8.0 | 11 |
| Project Management | 0.1.1 | 0.1.2 | project-management/v0.1.2 | 23 |
| Requirement Engineering | 0.1.1 | 0.1.2 | requirement-engineering/v0.1.2 | 17 |
| Document Publishing | 0.11.0 | 0.11.1 | document-publishing/v0.11.1 | 22 |

Core advertises mandatory core.project-context contract/schema 0.1.0 and directFrom 0.2.2; PM/RE bridge directFrom 0.1.1, Publishing directFrom 0.11.0, all three compatibility ranges >=0.2.2 <0.3.1. Supported endpoint acceptance is limited to 0.2.2 and 0.3.0. No general migration or downgrade. Manager is external, not a Domain Module. The exact future release source commit, payload/archive/manifest hashes, registry anchor, store and external staging paths are not yet assigned or approved. Do not use a placeholder as a valid build input.

Propose one new immutable local registry snapshot with the eight unchanged UP074 identities plus five new versions (13 rows). Suggested name local-pilot-pc05 under the reserved ignored releases/storage/ or a separately approved disjoint external store. Confirm location, permissions, capacity, absence and retention first. Proposed metadata names LOCAL_PILOT_PC05_INPUT.json, LOCAL_PILOT_PC05_REGISTRY.json, LOCAL_PILOT_PC05_REGISTRY.sha256, manifests/<id>/<version>/release.json. No catalogue or tag created by this plan.

## 3. Phases and approval gates

| Step | Proposed execution and deliverable | Gate / stop condition |
|---|---|---|
| PC-05.01 | Readiness preflight: reconcile AWR-004 final hashes and source scope, approved decisions, actual Git/remote state, prior tags and all tracked trusted catalogue copies; verify existing historical store if supplied or propose exact reconstruction if absent. Inspect source changes, secrets/private records, ignored workspace/recovery data, package inventories and line endings. Identify explicit paths and backups. | Separate approval to start PC-05 readiness execution. Read-only discovery first. Do not fetch, reconstruct, provision or mutate without applicable scope. Stop on drift, ambiguous ownership, identity conflicts or missing trusted evidence. |
| PC-05.02 | Review and freeze exact source commit scope; compare candidate payload bytes and all test inputs against PC-REV-004. Prepare exact staged-path and proposed commit review. Preserve historical bytes and unrelated work. | Separate authorization for staging and source commit (no push). If implementation/test inputs changed, repeat relevant/full regression before freeze. No release yet. |
| PC-05.03 | From the actual frozen Git commit, derive each declared inventory, raw LF file hashes, aggregate SHA-256 with builder canonicalization, expected byte profile, immutable ID/version/tag relation, and reviewed input. Verify prior eight rows against all available trusted snapshots and manifests. Prepare exact local tag/build/store proposal. | Owner approves exact commit, five tags, input bytes/digest, expected payload identities, new store and historical reconstruction scope. No tag move/reuse; existing identity mismatch stops work. |
| PC-05.04 | Create only authorized local annotated tags at exact frozen commit; build new snapshot from committed Git blobs with the approved input; compare all retained prior row/manifest/archive identities and preserve existing snapshots; verify all 13 archives, deterministic repeat in separately approved scratch store if needed, compare Core/Manager shared validator. Review resulting registry anchor independently. | Separate explicit local tag/build approval; no actual Project install. Candidate registry is provisional until Owner approves independently reviewed exact registry SHA-256; self-reported build hash is not authority. |
| PC-05.05 | Extract all five exact new versions plus required prior versions into new disjoint disposable roots, using approved anchor(s). Run extracted Manager and payloads in disposable Projects, both modes, compatibility and recovery matrix in section 4; record actual tests, exact paths/identities and failures/skips. | Separate approval for extracted-package acceptance, disposable mutation/local Git fixtures and runtime use. No real target adoption. Stop on unverified provenance, missing runtime, unexpected changes or failed required gates. |
| PC-05.06 | Prepare retained release review, verified catalogue/input/anchor/manifest copies, release-guide and roadmap updates. Review final identity, evidence, limitations and exact metadata commit scope. | Owner accepts verified local release; separate metadata commit approval if requested. No external push/public release or PC-06 adoption. |

One approval does not silently authorize a later gate. A source freeze or package build does not approve installation. New source edits after freeze invalidate affected inputs; do not modify a released version in place. Failed builds do not justify deleting or replacing an existing store/tag, rewriting history, downgrading or changing an approved anchor. Preserve evidence and request specific remediation approval. Maintain separate AWR for PC-05 execution; this plan does not start it.

## 4. Extracted-release acceptance matrix (proposed, not run)

| ID | Required evidence |
|---|---|
| PC-R01 | All 13 rows verify against independently approved registry SHA-256, exact manifests and archive/payload SHA-256; eight historical rows equal prior catalogue; five new tag/commit/descriptor identities exact. All candidate text payload LF, UTF-8 without BOM. Source .bat/.cmd CRLF exception remains; current text-only release payload has no batch script exception. No ignored workspace, private data, recovery data, runtime binaries or installed state packaged. |
| PC-R02 | Verified extraction of each candidate to fresh disjoint path, exact files/hash parity; Manager 11-file profile, Core 15-file profile and exact shared validator/bundle inventory. Reject tampered archive, registry/manifest, origin pin, unsafe paths and untrusted helper. Old Manager safely rejects Core 0.3.0 descriptor. |
| PC-R03 | Mode 01 using extracted Manager and actual trusted Core contract creates/validates only Project Context on new and existing disposable Projects; no .framework or AGENTS. Existing compatible Context no-op, exact reuse, explicit invalid minimum repair; provenance and contract origin verified. |
| PC-R04 | Mode 02 fresh Core-only, PM-only, RE-only, Publishing-only and all-selected fixtures, each independent selection and approval. Missing/invalid/untrusted Context and incompatible consumers block; later Component operations still gated. Verify actual loaded Context instructions and preserve unrelated/canonical fixture bytes. |
| PC-R05 | Legacy trusted Core 0.2.2 and all three prior consumers; new extracted Manager, explicit portable metadata transition only if needed, approved Context preparation and individually applied PM/RE/Publishing bridges before Core 0.3.0. Check old consumer rejection, bounded exact EOL-only three-file transition, raw/normalized evidence, actual runtime preflight, final trusted readiness and unchanged Project-owned data. No T06–08 real migration or implicit dependency install. |
| PC-R06 | Recovery and drift: separate Context/managed transaction, common marker, stale approval, required Context drift, interruption at representative checkpoints, rollback preserves Context, committed state finalizes even if Context invalid, missing/corrupt evidence blocks; old Manager recovery evidence retained. |
| PC-R07 | Real local Git tracked clone using extracted candidates, exact managed/Context bytes, excluded journals/marker/workspace, separate recovery store, offline unverified vs trusted ready, invalid Context blocks, Git index/history marker guards. Only approved temporary local bare transport, no external remote. |
| PC-R08 | Existing authorized Python 3.13 environment and exact pinned dependencies; Publishing recipes, output/readback and browser controls. External diagram runtime copy matches actual extracted LF renderer/package/lock bytes; reject CRLF or modified bytes. If optional runtime unavailable, report unverified; no provisioning/actual external runtime edits. PC-06 real target-specific copy still separate. |
| PC-R09 | Re-run relevant extracted-package acceptance and approved source regression against frozen commit as needed; retain actual logs, result codes, hashes and scope. Record PC-T09/13 limitations; independent AI session, symlink-enabled host, Linux/macOS if separately available/authorized; do not convert accepted source residuals into executed release evidence. |

Use existing tests only where they actually execute the extracted operator and verified payload; synthetic source fixtures alone do not satisfy new-release acceptance. Design a separate bounded extracted-package harness or adapt tests under explicit PC-05 execution scope where necessary. Historical fixture results remain valid within their scope, not substitutes. Existing runner uses a compatible Publishing interpreter; record actual environment and test counts, not assumed 246 for a future changed suite.

## 5. Build and trust procedure (illustrative, not commands authorized now)

After approved commit and reviewed input, use existing trusted release tool:

```text
python -B releases/local_release.py build --repo . --spec <approved-input> --store <new-approved-store>
python -B releases/local_release.py verify --store <approved-store> --registry-sha256 <independently-approved-anchor>
python -B releases/local_release.py extract --store <approved-store> --registry-sha256 <independently-approved-anchor> --component <id> --version <exact-version> --destination <fresh-disjoint-directory>
```

Builder reads committed blobs, requires exact input fields (id, version, source, descriptor, payloadDigest, commit, tag, lfPaths), explicit all-LF new payload, and checks Core/Manager shared validator. It does not replace independent tag-target and cross-snapshot identity review. Use actual commit/tag lookup and compare retained rows, not just version names. Do not edit existing trusted catalogue/anchor to match a new build. If default historical store absent, first locate a supplied verified store or obtain approval to reconstruct exact historical entries from pinned commits and reviewed input, compare to existing UP074 anchor, and preserve separately. Proposed new snapshot retains those exact identities; no regeneration under changed old version.

## 6. Exit criteria, residuals and next decision

PC-05 may close only after exact local candidate release identities, trusted registry, verified extraction and required scoped acceptance are reviewed with no unresolved required gate failure. Record any residual environmental skip/unverified result and obtain explicit Owner disposition if required. PC-REV-004 source acceptance does not grant release-level acceptance. No claims of signed publisher provenance, public readiness, universal AI compliance or multi-platform certification. Release evidence should be durable in tracked catalogue/review; disposable workspace logs supporting only.

PC-06 remains separately gated: actual target/root, trusted external Manager and registry anchors, independent current backup and restore rehearsal, actual installed managed state and recovery readiness, approved Context and individual Component plans, external diagram runtime preparation if requested, preserved AGENTS/legacy Context/canonical records. Actual PM/RE use and PC-T15 are PC-06 evidence. UP-07.06 remains deferred until PC-06 completion and its own task gate. Existing optional publishing priority gaps and T06–08 migration gates not resolved by PC-05.

Proposed next decision: approve PC-PLN-002 and authorize PC-05.01 readiness preflight only, with read-only checks and a concrete scope proposal; no commit, tag, build, release, push or installation until separately approved. All proposed names/sequence in this draft are reviewable engineering choices, not Owner-approved execution.
