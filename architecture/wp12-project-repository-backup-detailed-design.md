# WP.12 Project Repository Backup — Detailed Design

- **WP ID:** WP.12
- **Name:** Project Repository Backup
- **Source process:** Project Management (PM)
- **Design status:** Proposed — pending User approval
- **Design level:** Logical detailed design
- **Standard baseline:** ISO/IEC 29110-5-1-2:2025, Software Basic Profile
- **Related Work Product:** WP.11 Project Repository

## 1. Purpose and approval boundary

This document defines the proposed logical design for WP.12 Project Repository Backup. It specifies how the Project Repository is backed up and how the backup is used, when necessary, to recover the information held by the Project Repository. It also defines the evidence needed to verify that the Work Products expected to be backed up can in fact be recovered.

This is a reusable AISDF logical design, not a configured backup service or a Project-specific backup plan. It does not create a backup, configure a repository/provider, set a schedule or retention period, or claim that a recovery test has passed.

Approval of this design, if granted, will approve only the logical design. It will not approve a particular Project's backup location, provider, credentials, schedule, retention, RPO/RTO, encryption or immutability settings, nor any actual backup or recovery result. Those are Project-specific decisions and evidence.

## 2. ISO source requirements and task context

### 2.1 Table 24 — Project Repository Backup

ISO/IEC 29110-5-1-2:2025, Table 24, identifies WP.12 Project Repository Backup under Project Management. Its description is: a repository used to back up the Project Repository and, if necessary, to recover the information. The only applicable WP.12 state is exactly `recovered`.

The standard's definition is concise. The detailed controls in this document are design elaborations to make the backup and recovery objective operable; they must not be represented as additional ISO-mandated Table 24 characteristics or states.

### 2.2 PM.02.06 — Add project management artefacts to the backup

PM.02.06 assigns the task to TL. Its inputs are Project Plan `[approved]` and Version Control Strategy; its output is Project Repository Backup `[established]`. The task is to add Project Management artefacts to the Project Repository Backup.

The task output label `[established]` is a task-flow output, not an additional applicable WP.12 state. Preserve the distinction: Table 24 defines WP.12's applicable state as `recovered`, while PM.02.06 describes establishment of the backup as a task output.

### 2.3 PM.02.07 — Verify Project Repository recovery

PM.02.07 assigns recovery verification to PJM and TL. Its input is Project Repository Backup `[established]`; its output is Project Repository `[recovered]`. The task note states that verification checks that the Work Products that should be backed up can be recovered.

Accordingly, the recovery exercise must be performed against an identified backup and an identified recovery target, and its evidence must show whether the required Work Products were actually recovered. A successful backup job, successful connection, or existence of a clone alone is not sufficient proof of successful recovery.

### 2.4 Relationship to Project Plan version-control strategy

The Project Plan (WP.10) defines the Project's version-control strategy, including repository mechanism/location/access, version identification and baselines, backup and recovery mechanisms, and storage/handling/delivery arrangements. WP.12 records and demonstrates the selected backup/recovery mechanism; it does not silently replace or redefine the approved Project Plan.

### 2.5 ISO source references

- ISO/IEC 29110-5-1-2:2025, Table 24, printed p.44 / PDF p.52 — WP.12 purpose and applicable state.
- ISO/IEC 29110-5-1-2:2025, Table 2, printed p.19 / PDF p.27 — PM.02.06 and PM.02.07 roles, inputs, outputs and recovery-verification note.
- ISO/IEC 29110-5-1-2:2025, Table 22, printed pp.43–44 / PDF pp.51–52 — WP.10 version-control strategy, including backup and recovery mechanisms.

## 3. Approved AISDF direction and design principles

This design preserves the previously approved WP.12 direction and the WP.11 detailed design:

1. Git repository and committed Git history are the accepted baseline mechanism for backup/restore of the Project Repository. No separate dedicated backup repository is mandated by the AISDF logical direction.
2. Working clones may provide additional copies, but their existence alone does not establish a controlled, current, complete or independently recoverable backup. Their role and currency must be evidenced if relied upon.
3. WP.11 is the controlled Project Repository and provides normal storage, version control, status, baseline and retrieval of archived versions. WP.12 provides backup and recovery assurance for the Project Repository when information must be recovered after loss, corruption or an equivalent recovery event. Retrieving an earlier commit from a functioning repository is a WP.11 operation, not by itself a WP.12 recovery demonstration.
4. A Git history or clone protects only the content and metadata actually captured by that mechanism. Uncommitted changes, untracked or ignored files, external assets, Git LFS objects, submodule contents, repository settings and hosted collaboration metadata must not be presumed covered.
5. GitHub/provider availability, internal redundancy or provider-managed disaster recovery is not treated as an AISDF-controlled backup unless the consuming Project has authoritative evidence of its scope, retention, recovery procedure and access.
6. Project-specific backup architecture and risk parameters remain decisions for the Project's authorized human decision-maker and must be recorded in WP.10/WP.05 or other applicable Project records.

## 4. Intended users and responsibilities

| Role | Responsibility in the WP.12 lifecycle |
|---|---|
| TL | Establish and maintain the backup mechanism; ensure the Project Management artefacts required by PM.02.06 are included; coordinate recovery verification; retain technical evidence. |
| PJM | Participate in PM.02.07 recovery verification; confirm that the recovered repository and required Work Products meet Project needs; record outcome and unresolved limitations. |
| Work Team / designated operators | Follow the approved backup and recovery procedure; identify required repository content and external dependencies; report failures or gaps. |
| User / authorized Project authority | Approve Project-specific risk, coverage, provider, retention and recovery objectives where those decisions are reserved to the human authority. |

AI may help prepare procedures, inventories and evidence summaries, but may not declare a backup established or recovery successful without observed evidence and authorized human confirmation where required.

## 5. Backup information model and coverage

### 5.1 Backup identity and control record

Each backup instance or backup set should be identifiable through a controlled record containing, as applicable:

- Project and WP.11 repository identity, canonical remote/location and repository identifier;
- backup-set identifier and backup method/type (for example, Git mirror, clone, bundle, or another approved Git-preserving mechanism);
- source repository reference and source snapshot/commit/ref information, where applicable;
- capture date/time and time zone, operator or service identity, and execution result;
- backup destination/location and access-control reference (never credentials or secret values);
- coverage profile and explicit exclusions, including external dependencies;
- integrity/checksum or equivalent validation evidence where supported;
- retention/rotation reference and disposal authority, if defined by the Project;
- related Project Plan/version-control strategy and recovery procedure references;
- verification/recovery exercise references, results, exceptions and corrective actions.

This record may be maintained in WP.12 or a controlled companion register, but must be retrievable and linked to the relevant backup set. Do not store passwords, tokens, private keys, recovery codes or other secrets in WP.12.

### 5.2 Minimum Git repository content to assess

The Project must identify the content required to reconstruct the WP.11 repository. The coverage assessment should consider:

- committed Git objects and reachable commit history;
- branches, tags and other refs required to restore the intended repository state;
- repository files, including controlled Work Products and their versioned indexes/catalogues;
- Git LFS objects, where used, because Git pointers alone do not contain the corresponding binary payloads;
- submodule repositories and pinned revisions, where used;
- repository configuration and hosted metadata required for Project operation, where those items are in scope and can be exported or separately reconstructed;
- release/baseline references and evidence required to identify approved snapshots.

A Git-native copy is acceptable only for the scope it actually captures. For example, a mirror or bundle may preserve Git objects and refs, but does not automatically capture Git LFS payloads, submodule repositories, access configuration, issues, pull requests, branch-protection settings, hosted audit records or other provider-side metadata. The Project's coverage record must state which items are covered, separately protected, reconstructable, or excluded.

### 5.3 Project Management artefacts

Consistent with PM.02.06, the backup coverage must include the Project Management artefacts held in WP.11 that are required by the approved Project Plan and Version Control Strategy. The initial coverage check should explicitly consider at least the approved Project Plan, Agreement and applicable Project Management Work Products, then confirm the complete Project-specific list against the WP.11 catalogue and release/baseline requirements.

### 5.4 Exclusions and changeable content

The following are not automatically included merely because the Git repository is copied:

- uncommitted working-tree changes and staged-but-uncommitted changes;
- untracked and ignored files;
- local-only branches/refs not present in the copied source;
- Git LFS payloads not separately captured;
- submodule contents not separately captured;
- files/assets stored outside the repository, including external Formora assets or linked artefacts;
- repository-hosting configuration, permissions, secrets, integrations, issues, pull requests, comments, audit events and other provider-side data;
- external services or dependencies referenced by Work Products.

Each Project must classify these items as separately backed up, intentionally excluded, reproducible/reconstructable, or a documented residual risk. If an item is required for recovery, an explicit backup/reconstruction method must be identified and verified.

## 6. Backup and recovery design

### 6.1 Establishment

Before relying on WP.12, the Project must identify the approved WP.11 source repository, select a backup mechanism consistent with WP.10, define the coverage and exclusions, designate responsible operators, and identify the destination and access method. The Project must ensure that the mechanism can retrieve the backed-up data without relying solely on the potentially unavailable source repository.

The AISDF baseline does not mandate a specific product, hosting provider, backup cadence, retention duration, geographic location, encryption mode, immutable-storage feature, or RPO/RTO. These must be selected by the Project according to its risks and requirements, documented in the appropriate Project records, and evidenced in WP.05 where they concern the implementation environment.

### 6.2 Capture and currency

A backup procedure should define when a backup is taken, what event triggers it, how completion/failure is detected, how the captured source revision is identified, and how gaps between the source repository and the backup are handled. The backup record must not imply that the latest source state is protected unless the captured refs/content and timestamp support that claim.

If Git commits are the principal captured content, the procedure must state how newly created commits and refs become part of the recoverable backup set. A developer's ordinary clone must not be described as current unless its fetch/synchronization state is evidenced.

### 6.3 Integrity and protection

The Project should define appropriate integrity checks and protection measures for its risk profile. Depending on the selected mechanism, these may include checksums, Git object validation, access restriction, encryption in transit/at rest, separation from the source failure domain, immutable or protected retention, monitoring and restore-point identification. These are design options, not universal ISO Table 24 requirements. The Project must not claim a measure is active without configuration or test evidence.

### 6.4 Recovery procedure

The recovery procedure should identify:

1. the event/authority that permits recovery and the person coordinating it;
2. the affected WP.11 repository and required recovery point;
3. the selected backup set and its verified integrity;
4. a clean recovery destination that does not overwrite the only surviving source or backup;
5. the steps to restore Git content and refs, then restore separately protected LFS/submodule/external assets and required repository metadata;
6. the validation steps and comparison criteria;
7. the method to reinstate access and operational controls without exposing secrets;
8. the process for recording exceptions, missing content, corrective action and return to service.

Recovery should first be performed in an isolated or otherwise controlled target where practicable. Any replacement of a live repository must follow the Project's authorization and change controls. Preserve the original source and backup until recovery has been validated and the authorized Project authority permits cutover or disposal.

## 7. Recovery verification and evidence

### 7.1 Verification objective

The PM.02.07 objective is to check that the Work Products that should be backed up can be recovered. The verification must therefore compare the recovered content against an approved coverage list and a known source snapshot or other reliable reference. A successful command or green backup status without content-level validation is insufficient.

### 7.2 Verification activities

The verification should, as applicable:

- identify the backup set, source repository, capture point and recovery target;
- restore the backup to a clean destination using the documented procedure;
- verify repository integrity and availability of required refs, commits, tags and files;
- compare the recovered Work Product catalogue and required files with the expected list and source snapshot;
- verify selected baseline/release references and approval records can be identified and retrieved;
- verify separately protected LFS, submodule and external assets, and any required repository metadata;
- record missing, corrupt, stale, inaccessible or inconsistent items;
- confirm whether the recovered repository is usable for its intended Project purpose;
- record the verification outcome, evidence, limitations and corrective actions.

The scope and frequency of recovery verification are Project-specific and must be defined in the Project Plan/version-control strategy. This logical design does not prescribe a numeric cadence.

### 7.3 Evidence set

The WP.12 evidence package should contain or reference:

- approved backup/coverage procedure and applicable Project Plan/version-control strategy;
- backup-set identifier, source snapshot, destination and capture timestamp;
- execution and integrity-check results;
- recovery exercise date, operator, target and backup set used;
- expected coverage checklist and recovered-item results;
- comparison/validation results for repository content, refs, Work Products and applicable dependencies;
- exceptions, limitations, corrective actions and retest evidence;
- PJM/TL verification record or other controlled evidence showing the PM.02.07 outcome;
- reference to the recovered WP.11 repository and its recovery point.

Evidence may be stored in the Project Repository with appropriate access controls. If the repository is unavailable during recovery, evidence may first be captured in a controlled recovery location and incorporated after service restoration.

### 7.4 State handling

Preserve the exact ISO WP.12 applicable state `recovered`. Do not invent additional WP.12 states such as `established`, `verified`, `failed` or `baselined`. PM.02.06's output `Project Repository Backup [established]` and PM.02.07's output `Project Repository [recovered]` remain task-flow labels. Backup execution status and recovery-test outcome may be represented as supporting operational indicators, clearly distinguished from the ISO Work Product state.

A failed or partial recovery attempt must be recorded as an exception and must not be represented as a successful `recovered` outcome. The Project must define how a successful recovery result is authorized and recorded; this design does not invent a new ISO approval role or state transition.

## 8. Cross-Work Product boundaries

| Work Product | Boundary with WP.12 |
|---|---|
| WP.10 Project Plan | Defines the Project's version-control, backup and recovery strategy, including Project-specific choices and delivery/recovery requirements. WP.12 implements and evidences the backup/recovery mechanism. |
| WP.11 Project Repository | Source repository and controlled content to be backed up; historical version retrieval while the repository is operational remains WP.11. |
| WP.05 Implementation Environment | Records actual backup/recovery tools, versions, platforms, dependencies and relevant environment constraints where applicable; it does not replace WP.12 evidence. |
| WP.09 Progress Status Record | May report backup/recovery risks, issues, progress or deviations; it is not the backup itself. |
| WP.04 Correction Register | Tracks corrective actions for backup/recovery problems when the Project's correction process requires it. |
| WP.03 Change Request | Controls approved changes to Project commitments or baselined arrangements; a repository restore does not itself approve a change. |
| WP.01 Acceptance Record | Customer acceptance of delivered Work Products; recovery testing is not customer acceptance. |

## 9. Risks and controls

| Risk | Design control / evidence expectation |
|---|---|
| Backup copy is stale or incomplete | Record capture point and refs; define currency checks; verify against required Work Product list. |
| Source and backup share one failure domain | Project risk assessment considers independent failure domains; record the actual arrangement without assuming independence. |
| Git clone omits LFS/submodule/external payloads | Maintain dependency inventory and separate capture/recovery evidence. |
| Uncommitted or ignored files are lost | Define commit discipline and explicit exclusions; separately protect required non-Git content. |
| Provider-managed redundancy is mistaken for backup | Require authoritative scope/recovery evidence before relying on provider service. |
| Restore overwrites surviving data | Use isolated recovery target and controlled cutover; preserve source and backup pending validation. |
| Backup is accessible to unauthorized parties | Apply Project-approved access and protection controls; never place credentials/secrets in the WP. |
| Recovery is declared successful without content validation | Require coverage checklist, comparison results and PJM/TL verification evidence. |

## 10. Project-specific decisions and readiness gates

Before operational use in a Project, the consuming Project must decide and document, as applicable:

- canonical WP.11 repository identity and backup scope;
- backup mechanism and destination, including whether a separate failure domain is required;
- backup frequency/triggers, retention and disposal rules;
- recovery objectives (including RPO/RTO where required by the Project);
- encryption, access, integrity and immutability requirements;
- handling of LFS, submodules, external assets, provider metadata and other dependencies;
- recovery authority, operators, communication and cutover procedure;
- recovery verification scope/frequency and acceptance criteria;
- location and retention of backup and recovery evidence.

Readiness gates:

1. Approved Project Plan/version-control strategy identifies backup and recovery arrangements.
2. Required Work Products and dependencies are inventoried; coverage and exclusions are explicit.
3. Backup destination, access and operational responsibility are established and evidenced.
4. Backup capture can be identified and its integrity checked.
5. A documented recovery procedure and clean recovery target are available.
6. PM.02.07 recovery verification demonstrates that required Work Products can be recovered; gaps are recorded and addressed.
7. The Project Repository recovery outcome and evidence are recorded without confusing WP.11 archive retrieval with WP.12 recovery.

These gates are proposed AISDF design controls; they do not assert that a Project has passed them.

## 11. Formora and file-format constraints

WP.12 is primarily a backup/recovery repository and operational evidence set, not a Formora document-format feature. Formora `.fdocument` / `.fspreadsheet` may be used for a controlled procedure, coverage inventory or recovery report only if their actual supported features are validated. They do not replace the Git repository, backup copy, binary asset capture, provider metadata export or restore mechanism.

Formora Working Baseline remains revision `0faf93b2399b5705e21fbabd488e5371fdce557f`, with Core, Document, Spreadsheet and Collaboration Extension still Draft. No native backup, repository synchronization, access-control, signature, audit, approval, scheduling or recovery capability is assumed.

## 12. Open design constraints and approval scope

This proposal does not select a backup product or provider, prescribe a Project-specific architecture, configure or run a backup, execute a recovery exercise, or approve numeric recovery/retention targets. It does not claim that any current repository or clone constitutes a tested backup. Such claims require Project-specific configuration and evidence.

User approval is requested for the logical WP.12 detailed design in this document, including the stated boundaries, coverage model, recovery-verification approach, evidence expectations, risks and readiness gates. Approval would not constitute approval of a Project-specific backup deployment or evidence of successful recovery, nor ISO conformity/certification.
