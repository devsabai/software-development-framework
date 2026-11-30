# Module Contract Specification

| Document Information | Value |
|---|---|
| Document ID | ARC-003 |
| Framework | AI-Assisted Software Development Framework |
| Version | 0.1.0 |
| Status | Accepted — pilot design baseline (delegated DEC-036/037) |
| Phase | 02.2 — Module Contract |
| Priority | P0 |
| Parent | [ARC-002 v0.1.0 — Approved](MODULE_ARCHITECTURE.md) |
| Related | [ARC-001 v0.2.0 — Draft](ARCHITECTURE.md) |
| Decisions | [DEC-018, DEC-019, DEC-020, DEC-025, DEC-034, DEC-035](../planning/DECISIONS.md) |

## 0. Purpose and normative scope

Module Contract คือข้อตกลงเชิงข้อมูลและพฤติกรรมที่ Domain Module ใช้ประกาศตนเอง เพื่อให้ Framework Manager, Core, Human และ AI สามารถค้นหา ตรวจสอบ ติดตั้ง ปรับปรุง และใช้งาน Module โดยไม่จำเป็นต้องเข้าใจ implementation ภายใน Domain นั้น

Approved constraints inherited from ARC-002: independent release/version and operation, mandatory compatible Core, no dependencies between Domain Modules, optional artifact ID references only, explicit ownership, human approval and non-destructive management. ARC-003 is accepted as the delegated working contract baseline (DEC-037), not a production release or direct Owner review of every detail. MUST / ต้อง identifies the intended contract; the narrow local helper may explicitly reject unsupported features rather than silently ignore them. Follow-up production choices and operational verification remain open.

In scope: module.json field contract, catalog/installed state boundaries, lifecycle operation inputs/outputs, minimum validation, AI entry point and ownership. Out of scope: domain-specific workflow and artifact fields, exact common artifact ID/reference schema (02.3/02.5), configuration merge and common standards (02.4), production registry/trust and transaction implementation (03). ไม่เปลี่ยน DEC-026–033 ที่ยังเปิดอยู่โดยอัตโนมัติ

### Contract participants and data boundaries

| Object | Producer / authority | Consumer | Purpose |
|---|---|---|---|
| Catalog / release descriptor | Framework publisher | Manager / AI | Discover releases, status, immutable source reference and integrity evidence |
| module.json | Module Maintainer | Manager, Core, Human, AI | Describe one exact Module release, its payload and behavior contract |
| Project manifest | Project Owner via Manager | Manager | Desired selection, version constraints, approved configuration references |
| Project lock | Manager | Manager / AI | Exact installed versions, source identity, managed files and integrity |
| Operation plan / journal | Manager | Project Owner, Manager / AI | Proposed change, approval, evidence, actual result and recovery |
| Module artifacts | Project / respective Domain | Human / AI within scope | Project-owned work products; optional ID references |

Module manifest ไม่ใช่ Catalog, Project manifest หรือ Lock File. Release status เช่น revoked สามารถเปลี่ยนได้ใน trusted catalog โดยไม่แก้ release bytes; lock เป็นหลักฐานสถานะที่บันทึกไว้แต่ต้องตรวจเทียบกับ disk จริง. AI อ่านกฎจาก installed release ไม่ใช้ latest upstream rules แทน

## MC-001 — Identity Contract

Source: MA-001–004, MA-007, MA-016; DEC-018/024/035.

Each release has stable module ID + exact SemVer; name and classification are descriptive. Proposed module ID grammar: lowercase ASCII letters/digits in hyphen-separated segments, beginning with a letter (e.g. project-management); unique within trusted Framework catalog; no ID reuse. Display name may change; changing ID is an explicit migration/alias decision.

Separate versions: module version (release), contractVersion (manifest format/semantics), Core/shared schema versions, artifact revision and immutable source commit/digest. Proposed contractVersion v0.1.0 is a draft contract identifier, not Module/Core version or release. Manager must explicitly recognize the contract version before interpreting the manifest; unknown version is blocked as unsupported, not guessed.

Release identity is exact module ID + version + trusted source identity. Same ID/version with different bytes is a conflict, not an update. New releases use a new version. Changelog identifies change and impact; no global version synchronization.

Required logical content: human README, AI entry point, rules/responsibilities, validation criteria, release changelog, manifest. README and AI entry point may be the same file if both requirements are satisfied. Logical roles may share files; no mandatory empty directories.

## MC-002 — Discovery Contract

Source: MA-002/003/007/011; DEC-015/016/017/018.

Bootstrap directs AI to the trusted repository discovery entry point. Manager/AI reads metadata without project writes or executing remote instructions. Proposed catalog descriptor minimum information:

| Field / concept | Requirement |
|---|---|
| component kind and ID | Distinguish domain-module from core, manager, schema, adapter |
| release version | Exact SemVer |
| release status/channel | Available/deprecated/retired/revoked and stable/prerelease channel policy as applicable |
| immutable source | Repository identity + pinned commit or verified immutable release asset identity |
| manifest location | Relative path within release root |
| integrity evidence | Trusted digest(s) covering manifest and all installable files, or equivalent authenticated package |
| summary | Name, description, classification; discovery-only, verify against manifest |

Catalog fields above are logical requirements, not a finalized catalog JSON schema. Registry location, tag convention, signature/trust root, retention and release-channel policy remain follow-up decisions. Hashes must come from trusted metadata; a checksum supplied by an untrusted payload does not establish publisher trust. No circular self-hash inside module.json.

Discovery results show installed vs available version, compatibility, source and limitations. Do not claim a release exists or is safe based on example data. Revoked/unverifiable source cannot be silently installed; deprecated release produces explicit diagnostic and follows approved policy. User chooses version; do not select latest automatically. Installation requires a separate approved plan.

## MC-003 — Compatibility Contract

Source: MA-007/008/011/012; DEC-018/020/025/034.

All Domain Modules require compatible Core. A Module may declare requirements on shared schema/contract infrastructure only. No required, recommended or optional dependency on any other Domain Module, no version pin of another Domain Module, no indirect mandatory provider via adapter, extension, Core, config or schema. Classification, capabilities, artifact references and profiles cannot trigger dependency resolution.

Proposed MVP manifest fields:
- compatibility.core: supported Core version constraint (mandatory).
- compatibility.schemas: optional list of required shared schemas, each with id and versionRange; empty or absent if none. Validate IDs against trusted catalog component kinds (schema/shared contract only); no module ID can masquerade as infrastructure.
- Manager separately validates supported contractVersion; no Module-specific Manager runtime dependency is needed for the documentation-first MVP.
- DEC-020 permits recommended/optional infrastructure relationships in principle; ARC-003 MVP defers their structured representation until justified, not a rejection of DEC-020.

Proposed MVP range grammar: one exact SemVer or a bounded interval written as >=A <B (single ASCII space between comparators; stable SemVer bounds; A strictly precedes B). Exact SemVer comparison uses full version identity for pinning; precedence for interval membership follows SemVer numeric/prerelease rules; prereleases are excluded from intervals, require explicit exact selection. Build metadata does not affect interval precedence; exact pin retains it. No caret, tilde, wildcard or OR ranges in v0.1.0 proposal. Validate with a deterministic parser; JSON Schema only checks representation/shape. Unsupported grammar blocks interpretation. Grammar accepted for pilot design under DEC-037; production range support and other DEC-032 details remain open.

Resolution: retain current compatible infrastructure where possible; if Core/schema change is necessary, evaluate all installed components and obtain explicit approval before changing it. Unsatisfied compatibility blocks only the affected operation; do not auto-update other Domain Modules. Reference target absence never enters resolution.

## MC-004 — Installation Contract

Source: MA-004/011/013/015; DEC-016/017/019/022/025.

Manifest must enumerate exact managed payload paths, entry point, required content and applicable metadata. Proposed installation mapping: each path relative to release root maps unchanged into a dedicated Manager-assigned module-owned payload directory (default candidate .framework/modules/{id}/; exact project root naming remains open). No arbitrary destination path, wildcard, post-install hook or write into application source. module.json itself is part of payload; digest provided outside it.

| Stage | Manager contract | Output |
|---|---|---|
| Inspect | Verify project root, installed state, permissions, local changes and selected release | Preflight report |
| Resolve | Validate identity, contract support, Core/schema compatibility, approved version selection | Exact component set |
| Plan | Compute creates/replaces/removals, drift/conflicts, project-owned paths, config/migration impacts, backup/recovery, validation and source identity | Explicit plan |
| Approve | User approves exact plan; recheck material changes before apply | Approval record tied to plan |
| Stage | Fetch pinned release, validate all declared file paths and trusted integrity; stage without modifying active install | Staged candidate |
| Apply | Only approved managed payload changes and separately approved project-owned initialization/migration | Applied changes |
| Verify / record | Validate installed payload and configuration; reconcile disk/lock, record outcome | Verified installed state or explicit failure |

Project data initialization (e.g. generating a document from template) is separate project-owned creation, never an unconditional payload copy. Adopt existing artifacts only with explicit mapping and approval. Repeated identical install should be a no-op if actual state verifies; drift is not silently repaired. Approval does not grant permissions beyond tool access. Core-only installation is valid; no Domain Module installed unless selected.

## MC-005 — Update Contract

Source: MA-007/012/013; DEC-017/018/019/022/023/034.

Manager compares current exact release, actual files, target release and effective project config. Target manifest declares update.directFrom (supported source version constraints requiring no Project data migration) and update.migrations (see MC-010). Fresh install does not require a source version. Empty lists mean no supported transitions declared, not "all versions supported". Direct update may change managed files only; any project-owned data change must be a separately approved migration or configuration operation. If a schema/config change requires migration, directFrom must not cover that source.

For selected target version:
1. Validate source/target identity, version, infrastructure and installed integrity.
2. Select exactly one declared supported direct transition or migration; unknown or ambiguous path blocks update. MVP supports one-hop update only; no automatic chaining or downgrade. Manager may present a separate approved multi-step plan in future.
3. Compute target payload diff against current lock; detect modified/extra/colliding files; preserve unrelated work.
4. Present approved plan with impact, migration, backup and validation; stage and apply only approved changes.
5. Verify target state before publishing new lock/desired selection; record outcome. If unsuccessful, restore transaction-owned changes within supported recovery scope or report incomplete state accurately.

No Domain Module version, configuration, artifact or status changes as a side effect of updating another Domain Module. If shared infrastructure requires a change, separate impact/approval applies. Uninstall/repair/downgrade policy remains Phase 03 detail; preserve project-owned data by default and never remove ID references merely because a module is absent.

## MC-006 — Configuration Contract

Source: MA-009/010/012/013.

Optional configuration object declares defaultsPath, schemaPath and optional overridableKeys (proposed top-level keys only for MVP). Both paths are manifest-managed payload; schema describes allowed effective configuration, defaults are shipped values, not actual project configuration. Absence means no declared configurable options. No mandatory configuration folder when unused.

Proposed precedence: defaults → approved project module config → permitted scoped overrides, constrained by non-overridable Core rules. All layers are validated; only declared override keys are allowed; no silent reset, ignored unknown key or arbitrary code evaluation. Exact merge semantics, nested values and project config path remain Phase 02.4. Secret values stay outside public defaults, manifest, lock and logs; use approved secret mechanisms when needed.

Project config/overrides are Project-owned; a release may propose migration but may not overwrite them automatically. Invalid config reports field, reason, impact and resolution; block only affected operation when required. Module config cannot require another Domain Module or change its settings.

## MC-007 — Information Contract

Source: MA-005/008/013; DEC-009/010/034.

Manifest artifacts array declares only artifact types logically owned by this Module (possibly empty), each with type, definitionPath and optional schemaPath. Proposed type identifier: module-id + dot + stable local kebab-case name (e.g. project-management.task), unique within module. It is a type identifier, not an artifact instance ID or module version. Definitions specify purpose, scope, local lifecycle, quality criteria and ownership. Actual fields, ID prefixes, namespace and revision/reference format remain Phase 02.3/02.5.

All actual artifact records are Project-owned. No consumedArtifactTypes/requiredProvider fields linking Domain Modules. Inputs needed for a task can come directly from User or authorized project/external sources without installing another Domain Module; if substantive input is absent, report missing facts rather than inventing them.

Reference contract boundary: optional informational association to artifact ID; never pin target module version, invoke workflow, require target resolution, synchronize, cascade update/delete or trigger install. Local syntax checks are allowed; missing/unavailable valid target is diagnostic (unresolved/unverified when inspected). Explicit authorized read for analysis is allowed; modifying target requires a separate operation under its owner. Example: TSK-001 references REQ-015 even if RE is not installed. Exact reference data shape remains in Phase 02.5.

## MC-008 — Ownership Contract

Source: MA-004/012/013; DEC-010/022/034.

| Class | Owner | Allowed Manager behavior |
|---|---|---|
| Declared payload | Framework Module | Create/replace/remove approved files within module root, after integrity/drift check |
| Project config/overrides | Project | Preserve; explicit approved writes only |
| Work products / generated artifacts | Project (logical Domain owner) | Preserve; explicit approved initialization/migration only |
| Install manifest/lock/journal | Project-managed metadata via Manager | Approved transaction changes |
| Application source/tests / other modules | Project / other owner | No modification as side effect of Module management |

Payload paths must be normalized relative POSIX-style paths with no absolute roots, drive/UNC paths, backslash, empty/dot/dot-dot segments, control chars or unsafe filesystem names. Manager must additionally enforce platform-specific reserved names, case/Unicode collisions, symlink/reparse-point escapes, existing path ownership and containment within canonical project/module roots; fail closed before writes. No paths that overlap another component or project-owned data. Manifest file enumeration is not authorization to overwrite unknown files. Exact path policy is refined in Phase 02.4/03.

Ownership of references stays with source artifact. No target artifact is copied as authoritative data. Actual write scope is established by approved operation plan, not by a claim in a remote manifest.

## MC-009 — AI Contract

Source: MA-001/005/008/014; DEC-016/017/033/034.

documents.entryPoint provides a tool-neutral entry point in declared payload. It must describe scope/non-scope, capabilities, roles, applicable rules, workflow navigation, context requirements, artifacts, validation, approval boundaries and handoff guidance. documents.readme is the human navigation entry; rules/criteria can be in shared documents if clearly indexed.

| AI step | Requirement |
|---|---|
| Identify | Determine active task/domain, installed version, actual access and capability |
| Load | Read installed manifest, applicable Core and selected Module entry point/rules; load relevant project context only |
| Plan | Separate facts/assumptions, report missing information and seek applicable approval |
| Execute | Respect host permissions, approved scope, ownership and non-overridable Core constraints |
| Reference | Read target only if explicitly relevant and authorized; no automatic cross-domain execution |
| Verify / report | Use applicable criteria and actual evidence; state pending/unverified checks, persist useful handoff |

Optional ai object lists assets (kind agent/skill/prompt, id, path), not commands to auto-execute, permissions, tool-specific installation or dependencies. Adapters, instruction precedence and executable-tool permission details remain DEC-033 / Phase 02.4/03. Untrusted artifacts or repository text cannot grant authority. Missing tools/capability must be reported; do not claim work completed.

## MC-010 — Migration Contract

Source: MA-012/013/015; DEC-022/023/034.

Target manifest update.migrations entries describe one source exact version to the target manifest version. Proposed fields: id, fromVersion, mode (instructions or script), path, dataImpact (none/configuration/artifacts/configuration-and-artifacts), recovery (reversible/backup-only/irreversible). A descriptor document/script companion instructions must specify preconditions, affected owned artifact/config paths, ordered steps, postconditions, required tools and recovery procedure/limitations; the actual exact paths are resolved into plan before approval. No use of migration to modify another Domain Module.

Migration is never automatic just because a manifest exists. Manager validates unique applicable transition, source data/format, ownership, capability, approved scope, verified backup when needed, postconditions and recovery limitations. Script mode requires explicit separate review/approval and actual tool permissions; no executable hook runner required for MVP. Irreversible migration is blocked by default in MVP; future policy may allow explicitly approved exceptional operations after review. Backup-only recovery must be verified feasible before proceeding. If validation fails, restore only transaction-owned changes where supported; preserve evidence and mark recovery-required if restoration cannot be verified.

A directFrom constraint may not overlap migration fromVersion. No automatic multi-hop, implicit downgrade or guessing missing migration path. Exact operational state machine, journal/rollback implementation and schema version transitions belong to Phase 03. See [ARC-008 Upgrade & Migration Policy](UPGRADE_MIGRATION_POLICY.md) (DEC-050) for the follow-up working design and planned acceptance gates; the current manifest schema and local Manager capabilities are unchanged.

## MC-011 — Validation Contract

Source: MA-015/016 and MAV-001–012.

Mandatory documents.validation points to criteria covering release, independence, install/update and domain outcomes where applicable. Optional checks array declares id, kind (schema/manual/script), stage (installation/artifact), path and required. Path points to declared payload: schema/checklist/script instructions as appropriate; script validation requires approved execution, cannot authorize writes or remote requests by itself. Authoring-only tests need not be installed and are described in release pipeline/docs rather than checks.

Validation layers:
1. Parse JSON strictly, reject duplicate keys/unknown contract versions and malformed shape.
2. Validate against recognized structural schema; validate exact SemVer/ranges, unique identifiers/paths, referenced paths in payload, module-type prefixes, catalog component kinds and independence semantics.
3. Verify trusted release identity and file integrity, path containment, ownership, configuration and exact approved operation scope.
4. Verify installed state/disk, effective config, migration postconditions, local artifact schema/quality and relevant approval/AI evidence.
5. Report outcome with check ID, status (pass/fail/not-run/unverified/not-applicable), severity, evidence, explanation. Required check unavailable or failed blocks claiming verified operation; optional unresolved valid references are warnings/unverified, not install/normal-work blockers.

JSON Schema cannot prove workflow independence, safe scripts, version comparison, filesystem containment, ownership, trust or completed domain work. Use deterministic checks wherever possible and human review for semantic requirements. No actual runtime tests are claimed by this draft.

## MC-012 — Extension Contract

Source: MA-010/016.

Optional extensions array declares id, kind (template/rule/workflow/validator), definitionPath; all paths in managed payload. Definition documents allowed scope, expected inputs, output/ownership, constraints, compatibility and validation; extension may not weaken common rules or force another Domain Module. Project extensions/overrides are Project-owned, enabled only by approved config and checked independently. Extension declaration is not executable registration or permission.

MVP does not require plugin loader, event bus or cross-module hooks. If an extension is independently released in future, define a separate component identity/version and applicable shared infrastructure contract before adoption; no new Domain Module dependency. Exact extension API/packaging deferred.

## 13. Proposed module.json schema and field inventory

Machine-readable structural draft: [module-manifest.schema.json](schemas/module-manifest.schema.json). Illustrative, non-release fixtures: [PM](examples/project-management.module.json), [RE](examples/requirement-engineering.module.json). These files are under docs/architecture, not installable payloads. Schema uses JSON Schema Draft 2020-12; no production validator selected yet. Schema version proposal matches contractVersion 0.1.0; independently versioned contract release policy still requires approval.

| Field | Type | Required? | Contract |
|---|---|---|---|
| contractVersion | string (literal 0.1.0 in draft schema) | Yes | MC-001 |
| id | string | Yes | MC-001 |
| name | string | Yes | MC-001 |
| version | string | Yes | MC-001 |
| description | string | Yes | MC-001 |
| classification | string (kebab-case descriptive category) | Yes | MC-001/002 |
| capabilities | array of unique capability IDs | Yes, nonempty | MC-001/009 |
| documents | object (readme, entryPoint, changelog, rules, validation) | Yes | MC-001/009/011 |
| compatibility | object (core, optional schemas) | Yes | MC-003 |
| payload | unique array of explicit paths incl. module.json | Yes | MC-004/008 |
| artifacts | array (type, definitionPath, optional schemaPath) | Yes; may be empty | MC-007 |
| update | object (directFrom, migrations) | Yes; arrays may be empty | MC-005/010 |
| configuration | object (defaultsPath, schemaPath, optional overridableKeys) | Conditional when configurable | MC-006 |
| ai | object (assets) | Optional | MC-009 |
| checks | array (id, kind, stage, path, required) | Optional; required when relevant per MA-015 | MC-011 |
| extensions | array (id, kind, definitionPath) | Optional | MC-012 |

Unknown fields rejected in this contract version; evolving fields requires a reviewed schema/contract revision, not silently ignoring safety-relevant metadata. All referenced document/definition/config/migration/check/asset paths must be members of payload. Logical path roles can share a file. File existence and contents are checked against actual release, not just this manifest. No file checksum in manifest itself; release descriptor/lock provide integrity evidence as specified in MC-002/004.

### 13.1 Example comparison (illustrative versions only)

| Manifest | version | compatibility.core | artifacts |
|---|---|---|---|
| project-management | 0.1.0 | >=0.1.0 <0.2.0 | project-management.task |
| requirement-engineering | 0.2.0 | >=0.1.0 <0.2.0 | requirement-engineering.requirement |

Neither manifest declares a dependency, version range, consumed artifact or workflow of the other. Both can be selected separately. These illustrative manifest ranges describe the original Core 0.1.0 design example, not the current Core 0.2.0 candidate (DEC-044). Actual PM/RE packages must declare compatibility with Core 0.2.0 or another verified compatible version. Example ranges do not establish a real Core release or guarantee actual compatibility. Fixture payload files are illustrative names and not shipped. No schema check implies installability.

### 13.2 Structural vs semantic checks

| Structural schema | Additional deterministic/semantic review |
|---|---|
| Required fields, types, allowed fields/enums, ID pattern | Trusted catalog uniqueness; stable identity; module kind |
| Version/range strings | SemVer grammar, ordering, prerelease/build semantics, compatibility |
| Unique literal payload entries and relative path shape | Canonical path collision/containment, filesystem safety, existence, integrity, ownership |
| Artifact descriptors and type format | Prefix matches owner ID, unique type ID, no foreign ownership |
| Transition descriptor shapes | No overlaps/ambiguity, target differs and supported upgrade, executable review/recovery |
| Config/check/AI/extension descriptor shape | All paths listed, file semantics, no hidden domain dependency or unauthorized execution |

## 14. Operation interface (logical, not executable API)

| Input | Output |
|---|---|
| Project root + desired selection + release identity + actual installed state | Preflight and exact resolved selection |
| Resolved selection + effective config + owned paths + migrations | Plan with changes, risks, backups, validation |
| Approved plan + unchanged preconditions + verified staged payload | Applied transaction and evidence |
| Applied transaction + validation results | Verified state and manifest/lock update, or failure/recovery-required report |

Approval bound to exact plan/source/target/preconditions; if inputs change, replan and reapprove. Journal should record operation ID, before/after versions, plan/approval reference, affected paths, checks and recovery outcome without secrets. Atomicity and durable crash recovery mechanics deferred to Manager specification; don't claim transaction success until required validation and state recording succeed.

## 15. Proposed contract acceptance scenarios (not executed)

| ID | Scenario | Expected outcome |
|---|---|---|
| MCV-001 | PM and RE manifests independently valid | Each uses same contract, independent exact version, compatible Core |
| MCV-002 | Unknown contractVersion or missing required field | Block parsing/installation, explicit diagnostic |
| MCV-003 | Domain dependency as unknown field or schema ID | Reject shape or catalog-kind semantic check |
| MCV-004 | Core version outside supported constraint | Block target operation; no auto-upgrade |
| MCV-005 | Same ID/version but different trusted digest | Reject conflict |
| MCV-006 | Relative traversal, symlink escape or case collision | Block before writes |
| MCV-007 | Entry point not declared in payload / file missing | Reject semantic/release validation |
| MCV-008 | RE-only installation or update; PM absent | No PM requirement or side effects |
| MCV-009 | PM reference to unavailable RE artifact | Local operation still valid; diagnostic only when checked |
| MCV-010 | Unsupported or overlapping update transitions | Block rather than infer a migration |
| MCV-011 | Local modified managed file or existing project artifact | Report conflict and preserve unless explicitly approved |
| MCV-012 | Migration/validation script without approval or required tool | Do not run; report blocked/unverified |
| MCV-013 | Required validation fails or rollback cannot be verified | No success claim; record real recovery state |
| MCV-014 | Repeated same install with verified actual state | No unnecessary writes |
| MCV-015 | AI reads installed entry point; reference to another Module | No mandatory foreign context load or workflow |
| MCV-016 | User updates RE; PM installed and unaffected | PM version and owned files unchanged |

These are review targets and future test cases, not executed implementation verification.

### Draft fixture verification (2026-11-26)

- Parsed schema and both illustrative manifests as JSON; a limited structural checker covering the schema keywords used in this draft returned no errors for the two fixtures. Checked referenced paths against payload and owned artifact type prefixes for both.
- Six in-memory negative examples were rejected: foreign dependency field, unknown contract version, missing Core constraint, path traversal, missing module.json and duplicate payload path.
- The Active Project Python environment lacked jsonschema; a full Draft 2020-12 schema-engine check was not run and no dependency was installed. These checks do not establish schema conformance, real file existence, source trust, compatibility, runtime independence or installation/update success. MCV-001–016 remain unexecuted as implementation scenarios.

## 16. Review decisions and traceability

| Review ID | Proposed decision | Source | Status |
|---|---|---|---|
| MC-R01 | Versioned strict module.json with stable ID and logical document roles | MA-003/004/007 | Accepted for pilot (delegated) |
| MC-R02 | Separate catalog trust/release descriptor, manifest, project manifest and lock | MA-007/011; DEC-019 | Accepted for pilot (delegated) |
| MC-R03 | Mandatory Core constraint; optional list of required shared schema constraints; no domain dependency; limited exact/bounded ranges | MA-007/008 | Accepted for pilot (delegated) |
| MC-R04 | Explicit relative payload enumeration and dedicated module root; no arbitrary destination or implicit hooks | MA-004/011/013 | Accepted for pilot (delegated) |
| MC-R05 | Explicit directFrom or one-hop migration; block unknown/ambiguous transitions and irreversible migration in MVP | MA-012 | Accepted for pilot (delegated) |
| MC-R06 | Optional config defaults/schema + permitted override keys; project data preserved | MA-009/013 | Accepted for pilot (delegated) |
| MC-R07 | Owned artifact types only; type namespace; optional references not dependencies | MA-005/008/013 | Accepted for pilot (delegated) |
| MC-R08 | Tool-neutral entry point and optional AI assets; no automatic execution | MA-014 | Accepted for pilot (delegated) |
| MC-R09 | Structural JSON Schema plus semantic/ownership/trust checks; required checks must be evidenced | MA-015 | Accepted for pilot (delegated) |
| MC-R10 | Declarative extension points without plugin runtime | MA-010/016 | Accepted for pilot (delegated) |

All MC-001–MC-012 trace to ARC-002 design topics noted in each section. DEC-034 is non-negotiable without a new Owner decision. Phase 02.3 follows with minimum common metadata, artifact type/instance identity and ownership; 02.4 defines standards; 02.5 refines reference representation; 02.6 reviews consistency and Phase 03 implements Manager/Core. Do not treat draft fixture or schema as approved release.

## 17. Revision History

| Version | Description | Status |
|---|---|---|
| 0.1.0 | Initial Module Contract draft MC-001–MC-012, structural schema, examples and proposed validation scenarios | Draft (initial) |
| 0.1.0 | Accepted working baseline under delegated DEC-036/037, no contract version change; production verification pending | Accepted (delegated) |
