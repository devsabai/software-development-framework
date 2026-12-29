# WP.11 Project Repository — Controlled Detailed Design

**Status:** Proposed — pending User approval
**Date:** 2026-12-29
**Governing logical design baseline:** `architecture/work-product-template-design-specification.md` revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`
**Approved repository direction:** Native GitHub Project Repository as primary controlled storage and version history; WP.12 Git-based backup/restore approach remains separate and individually approved
**Formora reference baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Draft specifications)

## 1. Purpose and approval boundary

This document proposes the logical detailed design for AISDF Work Product WP.11, Project Repository. WP.11 is the native GitHub repository that acts as the controlled electronic container for Project Work Products and deliverables. The repository itself—not a document describing it—is the Work Product. A companion `.fdocument` may be used for a repository guide or index where useful, but it cannot substitute for repository content, access controls, version history, storage/retrieval or recovery capabilities.

If approved, this proposal authorizes the logical detailed design direction for WP.11 only. It does not provision or configure a GitHub repository, select a Project-specific organization/account, establish actual users/permissions/branch rules, approve a particular repository URL, populate a Project repository, create generated Formora artifacts, or claim operational recovery or ISO conformity/certification. Such operational facts require Project-specific configuration and evidence.

## 2. ISO source requirements and task context

### 2.1 Table 23 — Project Repository

ISO/IEC 29110-5-1-2:2025 Table 23 (printed p.44; PDF p.52) identifies WP.11 as a Project Management Work Product. It describes an electronic container for storing Project Work Products and deliverables. It may have the following characteristics:

1. Stores Project Work Products.
2. Stores released Work Products.
3. Provides storage and retrieval capabilities.
4. Provides ability to browse content.
5. Lists contents with descriptions of attributes.
6. Supports sharing and transfer of Work Products between affected groups.
7. Provides effective controls over access.
8. Maintains Work Product descriptions.
9. Supports recovery of archived versions of Work Products.
10. Can report Work Product status.
11. Tracks changes to Work Products to Change Requests.

The applicable WP.11 states are exactly `recovered` and `updated`. Table 23 says the characteristics “may” apply; the design therefore treats the list as the ISO characteristic set to address, while applicability and implementation evidence are assessed for the Project rather than asserting every optional characteristic is universally mandatory.

### 2.2 PM.01 — Repository establishment and initial incorporation

- **PM.01.15:** PJM/TL establish the Project Repository using the version control strategy; the PM task table identifies Project Repository `[established]` as output. This task-table output is distinct from the Table 23 applicable states.
- **PM.01.16:** PJM adds the approved Agreement and Project Plan to the Project Repository. They are stored as baselined Agreement and Project Plan. Changes to these baselined Work Products are made by approving Change Requests. The task table identifies Project Repository `[updated]` as output.

### 2.3 PM.02 — Execution, repository artefacts and recovery interface

- **PM.02.06:** TL adds Project Management artefacts to the Project Repository. Its task-table output is Project Repository Backup `[established]`; the task is a backup interface and does not redefine WP.11 as WP.12.
- **PM.02.07:** PJM/TL verify Project Repository recovery using the Project Repository Backup. Verification checks that Work Products that should be backed up can be recovered; Project Repository `[recovered]` is the task-table output.

The PM.02 activity description includes backup of the Project Repository and recovery if necessary. Preserve the separation between repository content/version control (WP.11) and backup/recovery assurance (WP.12).

### 2.4 PM.04 and SI repository incorporation

- **PM.04.02:** PJM stores the approved Acceptance Record (WP.01) in the Project Repository; Project Repository `[updated]` is the task-table output.
- **SI.06.05:** TL identifies final Work Product versions to store in the product baseline and updates the Project Repository/traceability.
- **SI.06.06:** TL assembles Work Products according to Delivery Instructions and hands the assembled set internally to PJM. The ISO task note says a Work Product is baselined when it should be approved and uploaded in the Project Repository. Formal Customer delivery and acceptance remain in PM.04; internal assembly is not a substitute for PM.04 or WP.01.
- The PM incorporation section lists Project Plan, Change Request, Acceptance Record, Meeting Record, Correction Register, Progress Status Record and Validation Record for storage. SI activities add the applicable software implementation Work Products and final product baseline content.

Preserve the exact task outputs and do not infer that every repository update is a baseline approval, product release or Customer acceptance.

### 2.5 ISO source references

- Table 23 — Project Repository: printed p.44; PDF p.52.
- Table 1 — PM.01.15/PM.01.16: printed p.18; PDF p.26.
- Table 2 — PM.02.06/PM.02.07: printed p.19; PDF p.27.
- Table 4 — PM.04.02 and PM incorporation list: printed pp.21–22; PDF pp.29–30.
- Table 10 — SI.06.05/SI.06.06 and SI incorporation: printed pp.34–35; PDF pp.42–43.

## 3. Approved GitHub-based repository direction

The approved AISDF direction is:

- Use the **native GitHub Project Repository** as the primary controlled storage and version-history mechanism for WP.11.
- The Git repository and its committed history are the controlled content/version history; GitHub provides the hosted repository, collaboration and access-control surface subject to actual configuration.
- Work Products and deliverables are stored as repository content or as controlled references to authoritative external artifacts where the Project's approved storage policy requires it. The repository index must make such references discoverable and version-specific.
- Released/baselined content is identifiable by controlled immutable commit references and, where adopted by the Project, protected tags/releases. A tag/release is a locator and release marker; it is not by itself evidence of Customer approval, signature or ISO state.
- Repository collaboration may use branches and Pull Requests (PRs) for proposed changes and review where configured. A PR review/merge is not automatically the same as formal WP approval, Customer approval or signed acceptance.
- A companion `.fdocument` is optional and descriptive only. It does not replace the native repository as WP.11.
- WP.12 remains the separately approved Git-based backup/restore mechanism. No dedicated second backup repository is mandated by the approved direction. Recovery evidence must address synchronization/copy currency, uncommitted/untracked exclusions, recoverability and restore result; a single inaccessible copy without recovery evidence is an assurance gap.

This detailed design does not silently select an organization, repository naming convention, branch strategy, branch protection rules, PR reviewer count, GitHub plan, GitHub Actions workflow, or third-party integration. These are Project-specific configuration decisions under WP.05/WP.10 and repository governance.

## 4. Intended users, authority and repository boundary

### 4.1 Users and responsibilities

- **PJM:** accountable for establishing and governing the repository in accordance with the approved Project Plan/version control strategy; ensures required PM Work Products are incorporated and Customer/contractual constraints are respected.
- **TL:** technical repository setup/maintenance contributor as assigned; coordinates repository structure, version-control conventions, technical access and SI incorporation.
- **Work Product owners/authors:** prepare and update their assigned Work Products, provide descriptions/status/traceability and submit changes through the approved Project workflow.
- **Reviewers/approvers:** perform only the review/approval authority explicitly assigned by Project governance and the relevant Work Product process.
- **Customer:** receives access or delivered copies only as agreed; Customer approval/signature is captured through the applicable Work Product process, not inferred from repository access or PR activity.
- **Repository administrator/organization owner:** configures hosting, identity, access and platform settings as authorized; administration does not confer authority to approve Work Product content.

The actual human identities, roles, access grants and approval authorities are Project-specific and must be recorded in WP.05/WP.10 or the governing access register. GitHub account membership or a commit author string alone is not sufficient proof of business identity or approval authority.

### 4.2 In-scope content

The repository stores controlled Project Work Products, deliverables and supporting project records required by the approved Project Plan and Delivery Instructions, including applicable PM and SI Work Products. It also stores repository-level descriptions, indexes, change/traceability metadata and controlled project governance artefacts where authorized.

For each Work Product, the repository must either contain the authoritative content or provide an explicit, stable, access-controlled reference to its authoritative location and exact revision. A link to a mutable external document without revision identity or access assurance is insufficient for a controlled baseline.

### 4.3 Exclusions and prohibited content

- Secrets, credentials, access tokens, private keys and license keys must not be committed.
- Personal or confidential information must be limited to what is necessary and authorized for the Project.
- Private AI working memory, `.workspace/` plans, local scratch files and unapproved drafts are not part of the published Project Repository unless specifically authorized and deliberately classified as Project Work Products.
- Temporary build outputs, caches and unrelated local files are excluded unless identified as required deliverables or evidence.
- WP.12 backup copies and restore evidence are governed separately, even where Git is the technical mechanism used for both repository history and backup.

## 5. Proposed logical repository structure and information model

The exact folder names can be tailored, but the repository should expose a stable, understandable structure. A suggested logical structure is:

```text
<Project-Repository>/
  README.md                       # repository purpose, navigation and use
  PROJECT.md                      # project identity and controlled context (if needed)
  work-products/
    WP.01/ ... WP.23/              # applicable Work Product content and indexes
  deliverables/                    # released/delivery packages or controlled manifests
  governance/
    decisions/                     # approved project decisions and authority records
    change-requests/               # WP.03 records or pointers to their authoritative location
  traceability/                    # controlled indexes/matrices where applicable
  .github/                         # repository collaboration configuration, if adopted
```

This is a logical example, not an approved mandatory folder tree. Project-specific structure must avoid duplicating the same authoritative fact in multiple places. If a Work Product is stored elsewhere, its index entry must identify the authoritative location, revision and access conditions.

### 5.1 Repository identity and metadata

Record, as applicable:
- Project identifier/name and repository purpose.
- Canonical GitHub repository URL and owning organization/account.
- Repository visibility/classification and data-handling constraints.
- Repository owner/administrator and operational contact.
- Default branch and adopted branch/tag/release conventions.
- Applicable Project Plan/version-control strategy revision.
- Effective date, initial establishment evidence and change history.

Do not treat repository name, GitHub description or README text alone as sufficient authority if it conflicts with approved Project records.

### 5.2 Work Product catalogue/index entry

For each stored or externally referenced Work Product, maintain a discoverable entry with:
- WP ID and title.
- ISO/AISDF classification and responsible owner/role.
- Applicability (required, conditional, not applicable with rationale, where appropriate).
- Authoritative path or external URI and exact revision/commit/version.
- Description/purpose and relevant attributes.
- Work Product lifecycle state using its own defined state vocabulary.
- Repository status (e.g. draft/in review/baselined/released/archived) only as a clearly identified supporting repository indicator, not as an ISO state unless explicitly identical.
- Related Change Request ID(s), decision/review evidence and traceability references.
- Baseline/release association and date where applicable.
- Access classification or restrictions where needed.

The index should be machine-readable where useful, but no specific file format or GitHub feature is mandated by this design.

### 5.3 Version and baseline identity

- Every controlled repository snapshot is identified by its Git commit hash.
- Branches represent lines of work and are mutable; do not use a branch name alone as the identity of an approved baseline.
- Tags/releases may provide human-readable baseline/release labels and must resolve to the intended immutable commit.
- A Work Product revision/version label remains the Work Product's own identifier; map it to its exact commit/path and preserve both.
- Baseline membership is explicitly recorded in a baseline manifest/index or equivalent controlled record, identifying each included Work Product and revision.
- A commit containing a change does not itself establish that the change is approved. Approval evidence and applicable state transition must be recorded in the Work Product/governance record.

## 6. Repository capabilities and control design

### 6.1 Store and retrieve Project Work Products

Store applicable Work Products and deliverables in version-controlled repository paths, preserving their content and history. Support retrieval by WP ID/title, path, revision/commit, baseline/release and related Change Request. For externally stored artifacts, preserve stable revision-specific references and retrieval instructions.

### 6.2 Store released Work Products

Released/baselined content must be identifiable and retrievable at the exact revision delivered or approved. Use immutable commit references and controlled tags/releases where adopted. Protect release references from unauthorized movement/deletion where platform configuration supports it. Record delivery manifest and actual delivered versions separately from planned versions.

### 6.3 Browse and catalogue content

Provide a navigable root README and structured Work Product index. Include descriptions, owners, locations, current status, revision, baseline/release membership and relevant relationships. Browseability must not depend solely on knowing a deep file path or a person's local clone.

### 6.4 Share and transfer between affected groups

Use authorized GitHub repository access, branches, PRs, controlled package/release downloads or other approved channels as appropriate. Confirm recipient access and data classification before sharing. For formal Customer delivery, use WP.10 Delivery Instructions and PM.04; repository membership or a PR link is not automatically delivery evidence.

### 6.5 Effective access controls

Define and configure access by role and least privilege, covering at least:
- Who may read/clone or download the repository.
- Who may create branches and propose changes.
- Who may write/merge to controlled branches.
- Who may administer repository settings, members, secrets and release references.
- How access is granted, reviewed, changed and revoked.
- How external/Customer access is constrained and audited where supported.

Use GitHub's available repository/organization permissions and protection features only after confirming the Project's actual plan and configuration. Branch protection/rulesets, required PR reviews, status checks, CODEOWNERS and audit-log availability are configuration options, not assumed active capabilities. Record configuration evidence in WP.05 and the Project Repository setup record. Where a control is unavailable, define and document a compensating Project procedure or risk acceptance by the authorized human.

### 6.6 Maintain descriptions and status

Maintain Work Product metadata and status in the authoritative Work Product or controlled index. Report status without overwriting the Work Product's own lifecycle state. Status updates should identify source, revision, responsible role and as-of date. Do not infer approval from a merged PR, successful CI run, GitHub issue closure or a release publication unless the governing process explicitly defines and evidences that transition.

### 6.7 Track changes to Change Requests

For changes affecting approved/baselined Work Products, link the change to the applicable WP.03 Change Request ID and its evaluation/approval evidence. PRs, commits and issues should reference the CR identifier where applicable; the CR record remains authoritative for request, impact assessment and decision. Do not allow repository workflow conventions to bypass required Customer approval or other governance. Changes to baselined Agreement and Project Plan follow approved Change Requests per PM.01.16.

### 6.8 Recover archived versions

Use Git history and controlled immutable commit references to retrieve prior committed versions. Preserve the relationship between archive/version identity and Work Product revision. Recovery of a committed version from repository history is distinct from restoration after repository loss or corruption; the latter is WP.12. Record recovery requests, target revision, result and verification where relevant. Do not promise recovery of uncommitted, untracked or ignored local content.

## 7. Lifecycle, state and repository operations

### 7.1 Applicable ISO states

Preserve Table 23 applicable states exactly:
- `updated`: the Project Repository has been updated with the applicable controlled Work Product/content change. This is not, by itself, proof that the contained Work Product was approved, validated, baselined or released.
- `recovered`: the Project Repository content/version has been recovered as required and the recovery result is evidenced. Do not use this state merely because a Git clone exists or a backup job ran; identify the recovery target and result.

The PM task table additionally uses `[established]` as the PM.01.15 output and `[updated]` for PM.01.16/PM.04.02, and `[recovered]` for PM.02.07. Preserve these task-table labels as task outputs; do not add them to or substitute them for Table 23's applicable-state list.

### 7.2 Establishment and initial population

1. Confirm approved WP.10 version-control strategy, repository scope and access requirements.
2. Create/identify the authorized GitHub repository and record its canonical identity.
3. Configure repository visibility, access, default branch and applicable protection/collaboration controls according to approved Project governance.
4. Establish the approved folder/index conventions and repository guidance.
5. Add approved Agreement and Project Plan as baselined Work Products under PM.01.16.
6. Record establishment/configuration evidence and repository revision; report the task output `[established]` without confusing it with Table 23 states.

### 7.3 Routine incorporation and update

1. Work Product owner prepares a change and identifies affected WP IDs and Change Request/decision references.
2. Proposed changes are committed on an authorized branch or submitted through the Project's approved change workflow.
3. Required technical/content reviews and formal approvals occur under the relevant Work Product process; GitHub review controls may support but do not replace them.
4. Authorized merge/update incorporates the approved content into the controlled repository branch.
5. Update catalogue/index, traceability, baseline/release references and status metadata as applicable.
6. Verify the stored content/revision and record repository state `updated` when the relevant update is complete.

### 7.4 Baseline and release capture

- Define baseline scope and approval gate in WP.10 and the applicable process.
- Identify exact commit and included Work Product revisions in a baseline manifest or equivalent.
- Preserve approval evidence and baseline decision reference.
- Create a tag/release only as an additional locator/packaging mechanism where adopted.
- Record any delivered package and exact versions separately in the delivery/acceptance evidence.

### 7.5 Archive and retrieval

- Retain history according to the Project's approved retention and legal/contractual constraints.
- Identify the target commit/tag/revision and the required Work Product paths.
- Retrieve content from repository history or the applicable archive mechanism.
- Verify identity/integrity and record the retrieval result.
- If repository-level restoration after loss/corruption is needed, invoke WP.12 backup/restore procedure and record PM.02.07 recovery verification.

## 8. Cross-Work Product boundaries

| Related WP/process | Boundary and relationship |
|---|---|
| WP.02 Agreement | Approved Agreement is stored and baselined in WP.11 under PM.01.16. Repository storage does not replace Agreement approval/signature. |
| WP.03 Change Request | Authoritative request, impact evaluation and approval/rejection remain in WP.03. Repository commits/PRs link to the CR; they do not replace it. |
| WP.04 Correction Register | Corrective actions and closure tracking remain in WP.04; repository changes link to related correction/CR records. |
| WP.05 Implementation Environment | Records actual GitHub/repository tools, configuration, access and establishment evidence. WP.11 is the repository itself. |
| WP.07 Meeting Record | Records agreements/reviews; repository may store it. A meeting record is not a repository update authorization unless governance says so. |
| WP.09 Progress Status Record | Reports project progress/status; WP.11 stores the record and can expose its status metadata. |
| WP.10 Project Plan | Defines repository/version-control strategy, baselines, access, backup/recovery and storage/handling/delivery/archive/retrieval. WP.11 implements the repository part. |
| WP.12 Project Repository Backup | Separately governs backup/recovery of repository information. Git history retrieval (WP.11) is not the same as restoration after repository loss (WP.12). |
| WP.13–WP.23 | Applicable SI Work Products are stored/referenced, versioned and incorporated according to SI tasks and baselines. WP.11 does not replace their content, verification, validation or traceability responsibilities. |
| WP.17 Software Product / SI.06 | Repository holds controlled Work Product versions and supports assembly; SI.06.05 identifies final versions and SI.06.06 hands assembled product internally to PM. Formal Customer delivery/acceptance remains PM.04/WP.01. |
| WP.01 Acceptance Record / PM.04.02 | Store approved Acceptance Record in WP.11. Repository presence is not itself Customer acceptance. |

## 9. Evidence and operational assurance

Project-specific implementation should retain evidence sufficient to demonstrate, as applicable:

- Repository identity, owner and canonical URL.
- Repository establishment and configuration baseline.
- Access/permission configuration and periodic review evidence.
- Repository structure and Work Product catalogue completeness.
- Version/commit identity for stored Work Products and baselines.
- PR/commit/CR linkage and required review/approval evidence.
- Release/baseline manifest and exact delivered revision references.
- Archive retrieval test/results for committed historical versions.
- WP.12 backup currency, exclusions and restore test/result (kept under WP.12).
- Repository status report and update history.
- Handling of access incidents, unauthorized changes, retention and decommissioning as governed by Project policy.

Evidence must be real, dated and attributable. Do not claim that GitHub features are enabled or that a repository has passed a recovery test without current configuration/test evidence.

## 10. Risks, constraints and unresolved Project-specific decisions

| ID | Risk / open decision | Required treatment |
|---|---|---|
| R-01 | GitHub account/plan may not provide every desired protection, audit or access feature. | Confirm actual plan and settings in WP.05 before relying on a feature; define compensating control or authorized risk decision. |
| R-02 | A merge/commit may be mistaken for formal Work Product approval. | Keep approval evidence and lifecycle states in the authoritative Work Product/governance process; make PR status explicitly supporting. |
| R-03 | Repository may contain secrets or restricted information. | Apply classification, least privilege, secret exclusion/scanning where available and incident response; never store credentials in Git. |
| R-04 | External artifacts may be mutable or inaccessible. | Require stable revision-specific references, access checks and retrieval evidence; otherwise store the authoritative artifact in the repository where permitted. |
| R-05 | Uncommitted/untracked files may be assumed to be protected. | Clearly state Git tracks committed content only; WP.12 must document exclusions and restore evidence. |
| R-06 | Large/binary artifacts may create repository performance or storage constraints. | Assess Project-specific limits and choose an approved storage/reference strategy; do not assume Git LFS or other service availability. |
| R-07 | Branch/tag deletion or force updates may undermine baselines. | Protect critical references where supported and retain immutable commit IDs in baseline records; define administrative safeguards. |
| R-08 | Repository retention/deletion may conflict with contract/legal requirements. | Define retention, export and decommissioning rules in Project governance before closure. |

Project-specific decisions intentionally left open include organization/account, repository naming and visibility, branch model, protected branches/rulesets, PR review policy, required checks, CODEOWNERS, issue/discussion use, release/tag naming, artifact storage, retention, external access and administrator assignments.

## 11. Formora and file-format constraints

WP.11 is a native GitHub repository and is not itself a `.fdocument` or `.fspreadsheet`. A companion `.fdocument` may describe repository usage, structure or catalogue only if useful; it cannot represent or replace the actual repository capabilities.

Formora revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft. No Formora Application behavior, GitHub integration, authentication, authorization, repository synchronization, native approval, audit, signature, backup or release automation is assumed. Any future Formora representation of a repository guide/index must use only validated Document/Spreadsheet features and retain the repository as the authoritative WP.11.

## 12. Readiness gates and approval scope

Before Project-specific establishment or operational claims:

1. Confirm the WP.10 version-control strategy and repository scope are approved.
2. Confirm GitHub organization/account, plan, repository ownership, visibility and data classification.
3. Define and configure access roles and protection/review controls; record actual evidence.
4. Establish the structure, catalogue and Work Product revision mapping.
5. Define baseline/release and Change Request linkage conventions.
6. Confirm WP.12 backup/restore coverage, exclusions, synchronization/copy currency and recovery evidence.
7. Demonstrate retrieval of a historical committed version and, separately, repository restoration under WP.12.
8. Confirm delivery and acceptance boundaries with WP.10 Delivery Instructions, WP.17 and WP.01.

**Approval requested:** approve this WP.11 logical detailed design direction only. Approval would not provision/configure a repository, approve a specific Project's access settings or branch rules, create a companion Formora artifact, approve WP.12 implementation, or establish ISO conformity/certification.
