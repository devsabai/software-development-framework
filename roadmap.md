# AISDF Master Roadmap

- **Document status:** Proposed execution roadmap (planning baseline; not a release or ISO conformity claim)
- **Last reconciled:** 2026-12-29
- **Repository branch:** `main`
- **Repository baseline inspected:** `49ecfd41278ee7f00421f7a021294752e80af852`
- **Logical Template Design Baseline:** `architecture/work-product-template-design-specification.md`, approved revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`
- **Formora adopted working baseline:** `devsabai/formora-spec` revision `0faf93b2399b5705e21fbabd488e5371fdce557f` (Draft specifications; read-only for AISDF)

> This roadmap is a planning and status instrument. It does not grant approval for a Work Product design, prototype, baseline promotion, Formora change, or implementation. User approval remains the controlling decision gate. No ISO conformity or certification is claimed.

## 1. Purpose and scope

This roadmap coordinates completion of AISDF as an AI-assisted Software Development Framework and the preparation of its ISO/IEC 29110-5-1-2:2025 Work Product support. It separates four kinds of work that must not be conflated:

1. Framework architecture, roles, tasks, workflows, adoption, installation and update behavior.
2. ISO Work Product definitions, detailed designs, templates and prototypes (WP.01–WP.23).
3. Technical validation of Formora document/sheet artifacts and preservation behavior.
4. End-to-end operational trials and evidence-based assessment.

The ISO Work Product set WP.01–WP.23 must be retained. AISDF additions may supplement it but must not silently remove ISO content. The ISO profile is a basis for coverage, not evidence that AISDF or a Project conforms. Applicability and implementation evidence must be assessed separately.

## 2. Status vocabulary and decision gates

| Status | Meaning |
|---|---|
| Complete | Work item has the stated deliverable and its defined checks/evidence are complete. |
| Approved | User explicitly approved that specific design or artifact at the stated scope. |
| Draft | Artifact exists but has not received separate approval. |
| In progress | Work has started; exit criteria remain. |
| Pending | Not yet started or awaiting a prerequisite/decision. |
| Blocked | Cannot safely proceed until a named dependency or capability is resolved. |
| Not evidenced | Repository/history currently does not provide sufficient evidence; do not infer completion. |

Approval is granular: Direction approval does not approve Detailed Design; Detailed Design approval does not approve a Template/Prototype Approach or generated artifact; Approach approval does not approve the resulting Prototype; technical validation does not itself constitute User approval. `verified`, `validated`, `baselined`, `published`, `delivered` and `accepted` are Work Product/process states and must only be recorded when their actual criteria and evidence are met.

## 3. Current baseline and completed milestones

### 3.1 Governance and design

- WP.01–WP.23 Directions have been individually approved.
- The WP.01–WP.23 reconciliation has been approved.
- The overall logical Template Design Specification is approved at the exact revision recorded above. Its scope is logical design and representation rules; it does not approve generated artifacts, Application behavior, migration or ISO conformity.
- Formora is adopted as the working native file-format specification at the exact revision above. Core/Document/Spreadsheet and Collaboration Extension specifications are Draft; capabilities not demonstrated by the adopted specifications or Application must not be assumed.
- Formora repository is treated as read-only for AISDF adoption/review unless separately authorized.

### 3.2 Detailed Design approval status

- WP.01–WP.18 Detailed Designs: approved individually, as recorded in the approval register.
- WP.19 Test Cases and Test Procedures: approved design restored by **Controlled Reconstruction** after the original file could not be found in tracked repository/history. The recovered document is not claimed byte-for-byte identical to the missing original.
- WP.20 Software Test Report: new Detailed Design Proposal explicitly approved on 2026-12-29.
- WP.21 Traceability Record: the current approval evidence establishes Direction and Template/Prototype Approach, but an approved Detailed Design artifact has not been located. Do not claim alignment to an approved WP.21 Detailed Design.
- WP.22 Validation Record: approved Direction and Approach; no approved Detailed Design artifact has been located.
- WP.23 Verification Record: approved Direction; no approved Detailed Design artifact has been located.

### 3.3 Existing Draft Prototypes

| Work Product | Artifact | Current disposition |
|---|---|---|
| WP.13 Requirements Specification | `templates/prototypes/WP.13-Requirements-Specification.fdocument` | Draft; not promoted to Approved |
| WP.19 Test Cases and Test Procedures | `templates/prototypes/WP.19-Test-Cases-and-Test-Procedures.fdocument` | Draft; User chose to keep as-is |
| WP.20 Software Test Report | `templates/prototypes/WP.20-Software-Test-Report.fdocument` | Draft; User chose to keep as-is |
| WP.21 Traceability Record | `templates/prototypes/WP.21-Traceability-Record.fspreadsheet` | Draft; User chose to keep as-is |
| WP.22 Validation Record | `templates/prototypes/WP.22-Validation-Record.fdocument` | Draft; User explicitly decided to keep unchanged; **must not be changed to Approved without separate explicit approval** |

No WP.23 Prototype is recorded in the current prototype directory. The existence of these five artifacts does not imply they are production-ready templates or ISO-conformant.

## 4. Work Product roadmap (WP.01–WP.23)

All 23 Directions are approved. The following table tracks the next deliverables; it intentionally does not infer approval from file existence.

| WP | Work Product | Detailed Design | Prototype / Template | Next work |
|---|---|---|---|---|
| 01 | Acceptance Record | Approved | Not created | Prepare Approach, then Draft prototype |
| 02 | Agreement | Approved | Not created | Prepare Approach, then Draft prototype |
| 03 | Change Request | Approved | Not created | Prepare Approach, then Draft prototype |
| 04 | Correction Register | Approved | Not created | Prepare Approach, then Draft prototype |
| 05 | Implementation Environment | Approved | Not created | Prepare Approach, then Draft prototype |
| 06 | Maintenance Documentation | Approved | Not created | Prepare Approach, then Draft prototype |
| 07 | Meeting Record | Approved | Not created | Prepare Approach, then Draft prototype |
| 08 | Product Operation Guideline | Approved | Not created | Prepare Approach, then Draft prototype |
| 09 | Progress Status Record | Approved | Not created | Prepare Approach, then Draft prototype |
| 10 | Project Plan | Approved | Not created | Prepare Approach, then Draft prototype |
| 11 | Project Repository | Approved | Not created | Prepare Approach, then Draft prototype |
| 12 | Project Repository Backup | Approved | Not created | Prepare Approach, then Draft prototype |
| 13 | Requirements Specification | Approved | Draft exists | Revalidate when appropriate; keep Draft until separately approved |
| 14 | Software | Approved | Not created | Prepare Approach, then Draft prototype |
| 15 | Software Components | Approved | Not created | Prepare Approach, then Draft prototype |
| 16 | Software Design | Approved | Not created | Prepare Approach, then Draft prototype |
| 17 | Software Product | Approved | Not created | Prepare Approach, then Draft prototype |
| 18 | Software User Documentation | Approved | Not created | Prepare Approach, then Draft prototype |
| 19 | Test Cases and Test Procedures | Approved (Controlled Reconstruction) | Draft exists | Keep Draft; complete outstanding technical checks before any promotion request |
| 20 | Software Test Report | Approved | Draft exists | Keep Draft; complete Application preservation check before any promotion request |
| 21 | Traceability Record | **Not evidenced** | Draft exists | Resolve Detailed Design evidence gap; do not claim design alignment; retain Draft |
| 22 | Validation Record | **Not evidenced** | Draft exists | Prepare/approve Detailed Design separately; retain current Draft unchanged unless User requests refinement |
| 23 | Verification Record | **Not evidenced** | Not created | Prepare Detailed Design Proposal, obtain approval, then Approach and Prototype approvals |

### 4.1 Per-WP production sequence

For each WP, follow this controlled sequence:

1. Reconcile ISO clause/table/process inputs and applicable states.
2. Confirm Direction and Detailed Design evidence; recover missing prior work only with explicit User authorization and label the recovery accurately.
3. Present Template/Prototype Approach and obtain separate User approval.
4. Create a Draft artifact within the approved scope.
5. Run relevant static, schema, semantic and cross-WP checks; record checks not run and why.
6. Test Formora Application behavior and independent Reader/Writer preservation where available and authorized.
7. Present evidence and limitations for User review.
8. Change status only on explicit User decision; record revision and approval evidence.

## 5. Technical validation roadmap

The following are known outstanding checks from the latest prototype reviews. Recheck current tool/application availability before execution; do not install packages or alter external environments without authorization.

| WP | Static/content checks | XSD / Schematron | Formora Application + independent preservation |
|---|---|---|---|
| WP.13 | Prior checks passed | Prior XSD/Schematron checks passed | Not yet evidenced; open/edit/save/reopen and independent Reader/Writer round-trip remain |
| WP.19 | Content/design review passed with noted usability/anchor observation | Not run in its review | Not run |
| WP.20 | XML/content assertions and `git diff --check` passed | XSD and Schematron passed | Not run |
| WP.21 | XML/content assertions and README guidance passed | Not run during latest revalidation due missing validator runtime/tools | Not run; WP.21 Detailed Design comparison also open |
| WP.22 | XML/content assertions and `git diff --check` passed | Not run due unavailable validation tooling in that execution environment | Not run; WP.22 Detailed Design comparison also open |

A schema pass is not an Application round-trip pass. An Application visual save/reopen is not, by itself, proof of lossless XML preservation. Test only disposable copies; preserve originals and capture reproducible evidence. Where required tooling is unavailable, report **Not Run/Blocked**, not Pass.

## 6. Framework completion roadmap

**Current release posture: BETA — controlled pilot use is open (2026-12-30).** The repository now provides a BETA workflow guide and inspect-first installation/update prompts. Adoption remains a guided snapshot process; the manifest format and automated installation/update/rollback mechanics are not yet standardized or implemented as a complete installer. Pilot use must preserve the limitations and approval gates stated in the README and Workflow Guide.

The repository README identifies the following Framework areas as still requiring development and validation. They are separate from the 23 template artifacts.

| Workstream | Scope / expected outcome | Status |
|---|---|---|
| Foundation and Architecture | Maintain principles, boundaries, component responsibilities and adoption model | Foundation documentation exists; continue consistency review |
| Role catalogue | Define role context, authority, responsibilities, inputs/outputs, handoffs and support-role invocation | Pending further specification |
| Task specifications | Define role-owned tasks, triggers, preconditions, steps, outputs and completion criteria | Pending further specification |
| Workflow and lifecycle | Define user intent handling, task routing, approvals, state transitions, exceptions and escalation | Pending further specification |
| Work Product definitions and metadata | Complete WP contracts, identity, revision, status, traceability and evidence metadata | In progress; tied to WP.01–WP.23 work |
| Project adoption and context | Support new/existing Project discovery, context capture, tailoring and ownership boundaries | Architecture documented; operational validation pending |
| Installation and update mechanics | Safe User-initiated install/update; preserve Project config, context, Work Products, source and human edits | Pending implementation and validation |
| ISO traceability and conformity evidence | Map applicable clauses/annexes to roles, tasks, WPs, tools and objective evidence | Mapping/evidence criteria need completion; no conformity claim |
| Integration and release | Integrate Framework components, version manifests, compatibility checks, upgrade/rollback and release evidence | Pending |

## 7. Recommended execution phases and dependencies

### Phase A — Close design evidence gaps

1. Inspect repository/history and approval records for WP.21 Detailed Design; if absent, present a controlled next step rather than asserting approval.
2. Prepare a WP.22 Detailed Design Proposal based on its approved Direction, ISO and TDS; the current Draft Prototype remains unchanged unless separately instructed.
3. Prepare WP.23 Detailed Design Proposal based on its approved Direction and ISO.
4. Obtain User decisions for each proposal independently.

**Exit gate:** WP.21–WP.23 design status and evidence are unambiguous; no artifact is treated as approved by inference.

### Phase B — Complete the WP prototype set

1. Progress WP.23 after its Detailed Design and Approach approvals.
2. Create the remaining WP.01–WP.12 and WP.14–WP.18 Draft prototypes through individually approved Approaches.
3. Keep existing WP.13/WP.19/WP.20/WP.21/WP.22 artifacts Draft unless the User separately approves promotion.

**Exit gate:** Draft artifacts exist for all applicable WP.01–WP.23, with review evidence and known limitations recorded.

### Phase C — Technical validation and preservation

1. Resolve validator runtime/tool availability without unapproved environment changes.
2. Execute XSD, Schematron and semantic validation against the pinned Formora revision.
3. Run disposable-copy Application open/edit/save/reopen trials.
4. Run independent Reader/Writer round-trip and preservation checks; capture before/after evidence and unknown-content/ID/order preservation.
5. Correct defects only within approved scope; re-run affected checks.

**Exit gate:** each artifact has an evidence-based validation record and explicit Not Run/Blocked items; User decides any promotion individually or under a separately approved batch scope.

### Phase D — Establish the Template Baseline

1. Reconcile all WP artifacts against ISO, approved Detailed Designs, TDS and Formora baseline.
2. Verify cross-WP boundaries, references, lifecycle states, traceability and revision context.
3. Record artifact inventory, exact hashes/revisions, validation evidence, exceptions and approval records.
4. Present the baseline package for User approval.

**Exit gate:** User explicitly approves the defined baseline scope. Baseline approval does not imply ISO conformity.

### Phase E — Complete and validate AISDF Framework

1. Complete Role Catalogues and Task Specifications.
2. Complete workflow, authority, approval and exception contracts.
3. Complete Work Product metadata and ISO traceability/evidence mapping.
4. Implement and test User-initiated Project installation/update, protection and rollback behavior.
5. Integrate components and run end-to-end trials across new and existing Project scenarios.
6. Prepare release notes, compatibility constraints and evidence-based assessment; obtain User release decision.

**Exit gate:** Framework release package and operational evidence are reviewed and explicitly approved by User.

## 8. Immediate next actions

Recommended order, subject to User direction:

1. **WP.21 Detailed Design evidence reconciliation** — establish whether a prior approved design can be recovered from authoritative evidence; otherwise ask User how to proceed with a new proposal.
2. **WP.22 Detailed Design Proposal** — separate from the already approved Approach and unchanged Draft Prototype.
3. **WP.23 Detailed Design Proposal** — then proceed through its individual approval gates.
4. **WP.23 Approach and Draft Prototype** after design approval.
5. **Technical validation planning** — identify available tools/Application and propose safe trial setup before changing the environment.

Do not interpret this order as blanket authorization to create or modify artifacts. Each detailed design proposal, approach, prototype and promotion remains subject to its applicable User decision.

## 9. Governance and maintenance

- Update this roadmap when a material approval, artifact, validation result, blocker, baseline or release decision changes.
- Record exact commit/revision IDs and evidence locations; do not use vague labels such as “latest” where an exact revision is available.
- Keep execution plans and private working notes under `.workspace/work/`; do not publish them as Project Work Products.
- Commit and push coherent public roadmap/status updates; verify remote ref and clean worktree.
- Preserve user authority: AI may propose, prepare and validate within scope, but cannot self-approve, sign, accept or claim independent verification.
- Preserve all applicable ISO Work Products and process requirements; additions must be explicitly identified as AISDF extensions.

## 10. Change log

| Date | Change |
|---|---|
| 2026-12-29 | Initial Master Roadmap reconciled against repository baseline `49ecfd4`, approved design records, prototype inventory and current review evidence. |
| 2026-12-30 | Opened controlled BETA pilot use; added the end-to-end Software Project Workflow Guide and revised README install/update prompts to reflect current adoption limitations. |
