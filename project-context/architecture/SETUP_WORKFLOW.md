# Current setup contract — DEC-069 / DEC-071 / DEC-072 / INS

**Current released capability:** [V8 Manager 0.16.0](../../releases/cpa-v8/README.md) controlled native Windows/NTFS and Linux, fresh/clone, standard local LFS pointer observation, compatible policy/Context adoption, exact V4/V5/V6/V7 Manager upgrade and recognized rollback (DEC-076). Older release gates remain mandatory for those releases. Fresh/clone interruption recovery is inspection-only; arbitrary ACL, ADS and general migration unsupported.

Routine one-approval decision includes exact approved release, target, route, Mode 01/02, shared selection, explicit personal Domain allowlist (including empty), Git staging choice including exact stagePolicies/stageContext lists, required protected backup/control roles and planned effects. The plan/apply digest binds both shared and personal scope; personal transaction has its own exact verification. A verified clone reuses its shared baseline; its only routine selection is personal activation and necessary approved local store hydration. Exception gates remain independent. No implicit merge, repair, migration, runtime provisioning, commit or push. An INS pending marker blocks installed use until separately reviewed recovery; inspect only, never auto-clear.

---

# One-selection setup workflow (DEC-069)

Owner-directed AI interaction contract for routine setup and compatible direct update. The Manager remains the exact released operator; this is an orchestration policy, not a new Manager binary, migration mechanism or permission to install a particular Project. Source policy becomes available to consuming agents when reviewed and published. Earlier per-plan Human confirmation instructions remain historical/default outside this narrowly delegated setup session.

## 1. Read-only discovery and route

A request to install, set up or update Framework starts read-only discovery, not writes. Discover the exact current root, accessible instructions, Context, .framework/manifest.json and framework.lock.json, managed payload, prior operation evidence (including local or historical stores), Git state and policies, supported capabilities and available independent recovery evidence. Do not classify from directory presence alone. Inspect known installed releases and determine the exact compatible reviewed target snapshot; never choose an unreviewed latest. Missing tools or unavailable evidence is not a fresh install.

| Observed state | Route |
|---|---|
| No managed state or Context, no conflicting managed paths/evidence | Fresh setup |
| Valid compatible Context only, no managed Framework | Reuse Context; Mode 01 no-op, Mode 02 fresh managed install |
| Verified existing managed Framework, no pending operation | Update/extend selected components; verify same-version no-op; retain all other installed components |
| Managed files without coherent metadata, invalid Context, drift, unknown/legacy provenance, pending journal/marker or ambiguous root | Block affected action; inspect and propose explicit recovery, repair, migration or trust reconciliation separately |

A Manager-only operational directory is not an installed Framework; inspect it for pending evidence and unsafe/unowned paths first. In particular, a 0.9 staging journal is not a clean first install. Do not ignore it or use an empty replacement recovery store.

## 2. One selection and authorization

Present one compact question after discovery, with the actual absolute target, discovered route/state, exact reviewed source/distribution commit and release identities (link or concise identity table), compatible available versions and currently installed versions. Explain scope, expected file roots, required Git policy additions, affected-byte backup/rehearsal and independent backup evidence as applicable, and that no application data, existing Context or existing instruction files will be overwritten. Show any blocker before seeking routine authorization. Under the V7 GSM contract, classify Git changes and exact protected-path overlaps before requesting approval, preserve unrelated index and working state, and revalidate full protected backup/restore rehearsal and the exact plan before apply; do not bypass older release gates. The V7 public launcher uses git-discover, setup-backup, fresh-plan/fresh-apply and clone-plan/clone-apply; use the exact guide, not the historical examples below. If operator acquisition is needed to finish verification, label preliminary observations honestly; a user's selection can authorize local acquisition and conditional execution only if all later checks pass.

- Mode 01 — Project Context Only. Creates the three minimum files if absent, reuses valid Context, no new Core, Module or AGENTS.
- Mode 02 — Framework + Project Context. Core mandatory, choose any subset (including none) of compatible optional PM, RE and Document Publishing. Offer a clear multi-select or equivalent text choices; do not select optional components silently. Show already installed components as retained; selecting one also authorizes its supported direct update to the displayed exact version. For existing managed Framework, recommend Mode 02. Mode 01 never removes existing Framework; if explicitly selected, validate existing Context only and report existing Framework retained, not converted or updated.

Example user-facing selection (substitute observed values, not hardcoded Project facts):

> Target: <absolute root>. Route: Install / Update (observed). Reviewed snapshot: <exact distribution commit and review>. Local setup only, original Project data preserved; selected compatible versions may be installed or directly updated. Existing unselected components retained. By answering with a mode and the selected modules (if Mode 02), you authorize execution of all routine operations in this displayed scope and AI verification of each exact plan; separate approval only for exceptions below.
>
> Mode 1 — Context Only
>
> Mode 2 — Framework + Context (Core required)
>
> Optional components for Mode 2: PM, RE, Publishing; none is valid.
>
> Reply "Mode 2, PM and RE", "Mode 2, Core only", or "Mode 1". Your selection is the approval described above.

A clear response selecting the mode/modules to the explicit execution-authorization question above is one Human authorization for the session; no additional word such as proceed is required. If the question was merely informational or the reply is ambiguous, clarify once rather than assume execution authority. Do not ask for a second routine confirmation, a separate download/folder/Git-policy approval, or separate Human digest approvals. If the initial request already unambiguously supplies the exact displayed scope and authorization, reuse it; do not infer authorization from mere interest or an ambiguous selection. User may change/cancel before writes. Platform permission prompts still apply.

Record the original selection/authority, target root and identity, observed starting state, allowed exact snapshot and operator identities, selected target versions/actions, retained components, permitted paths and Git policy changes, recovery evidence requirements, and no-go conditions in a local setup session record (under .framework-manager/plans/ after approved preparation). Record actual exact plan digests/results as execution proceeds. Do not fabricate a signature or claim the Human saw an individual digest they did not see. No perpetual delegation; end on completion, cancellation, exception or session/target change. Resume requires renewed review of drift and authority; never replay stale plans.

## 3. Execute sequentially within delegated scope

AI is the execution coordinator; the released Manager 0.10.0 still accepts individual commands and verifies every exact plan digest. This policy replaces repeated manual Human digest confirmation only for routine plans within the explicit one-session grant; it does not alter Manager checks, old payload or historical records. Human authorizes a bounded class of operations, AI checks each concrete plan against it and passes that plan's exact digest. Never treat a printed digest as authority by itself.

1. Prepare only the approved local roles and Git policy additions, preserving existing rules/bytes. Verify exact Git release, verifier and operator, actual target, prior state, backup prerequisites and capability. No ZIP, links, external storage or merge into target Git. Reuse matching verified local materialization; do not overwrite conflicting operational files. If verification changes the preliminary route, snapshot, scope or risk, stop.
2. For absent Context, stage only the three minimum files with observed facts/explicit gaps; context-plan must be context-create, with all before hashes absent and only approved paths. Apply the exact digest, validate. For existing valid compatible Context, validate and reuse without editing. Mode 01 stops here.
3. Mode 02: determine the exact approved Core target and installed consumers' compatibility; then selected optional components. Existing same-version verified components are no-op, absent selected components install, older selected components take only a supported declared direct update. Use actual Manager plan action, not guessed status. No automatic intermediate versions, downgrades, metadata conversions, schema migrations or uninstall. Preserve unselected installed components and their data. If the Core transition is blocked by an installed consumer, stop; do not update additional unselected modules or change order by guess.
4. For each new plan, verify target/root identity, approved exact component and from/to version, trusted Git commit/registry/payload, action, before-state, safe managed destination, payload changes and metadata writes, no migration, valid Context gate, Git/capability/backup preconditions. Context creation only in missing minimum files; Core may create AGENTS.md only when absent and included, otherwise preserve it. Managed update may replace/remove only prior verified released payload under that component's root as declared in its exact plan; no Project data, settings, canonical records, other components or unrelated instructions. Local transaction/recovery writes and expected manifest/lock changes are included. Check expected state after every operation; do not copy or edit installed payload directly. Apply the fresh exact plan digest through public CLI; retain digest, result, affected paths and recovery evidence. On stale plan/drift, stop rather than blindly replan and approve.
5. Stop on nonzero/unexpected result; no implicit rollback of previously successful independent component transactions. Verify actual final state against the grant: Mode 01 trusted Context; Mode 02 verified managed/Git integrity, provenance, Context pass, recovery none-observed and readiness ready; report installed/updated/no-op/retained/not-run per component and any runtime/domain checks not run.

## 4. Exceptions: ask only when necessary

Require separate specific Human review/approval for recovery (including abort-staging), repair/adoption of invalid Context, existing instructions merge, missing or inadequate independent backup evidence, ambiguous/unverified or drifted existing state, incompatible or unsupported update/legacy metadata migration, downgrade/uninstall, changes outside the selected scope (including new version, optional component, file/root, external resource or destructive Project change), privilege escalation, runtime provisioning, and commit/push/publication. Stop on a permission denial or failed capability probe; do not retry with higher privileges automatically. A single setup selection cannot bypass a release gate or grant authority over a different root. No automatic cleanup or deletion of journals. If a blocking exception is resolved with its own authority, include any renewed authorization to resume the original bounded setup in that exception decision, then revalidate before resuming. Do not ask again for routine steps once resumption is authorized.

## 5. Acceptance scenarios

Routine fresh Mode 01: one selection, only Context and local operations, no installed payload. Fresh Mode 02 Core-only/selected subset: one selection, Context then Core then selected modules, no extra question. Existing Context: reuse exactly. Existing verified Framework: compatible direct update or no-op, selected missing module install, unselected installed components retained. Existing same-version payload or altered committed consumer payload: no-op only if verified, drift blocks. Existing Framework + Mode 01: preserve existing installation. Recovery pending, conflicting path, unknown identity, unsupported migration, stale plan, or changed scope: stop and present exception rather than ask for unrelated routine confirmations. Partial success is reported per operation.

Verification of this interaction contract in a real independent AI host remains a separate acceptance step. It is not a general composite atomic transaction or a new automatic update command.
