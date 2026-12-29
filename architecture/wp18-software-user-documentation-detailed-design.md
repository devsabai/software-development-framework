# WP.18 Software User Documentation — Detailed Design

**Status:** Approved Logical Detailed Design
**Date:** 2026-12-29
**Basis:** ISO/IEC 29110-5-1-2:2025, Table 30 and SI.05 Table 9 (including SI.05.09–SI.05.11)
**Related approved baselines:** WP.18 approved direction; WP.13 Requirements Specification; WP.14 Software; WP.16 Software Design; WP.17 Software Product; WP.19 Software Test Specification; WP.21 Traceability Record; Work Product Template Design Specification revision `d89dca29775a7a3ecac1e157537169b91ed7d53e`

## 1. Purpose and design boundary

WP.18 Software User Documentation describes how to use the software based on its User Interface. It is written in terms understandable by users and provides task-oriented information that enables the intended users to operate the software and obtain assistance when needed.

WP.18 is distinct from:
- **WP.06 Maintenance Documentation:** information for maintenance personnel, not end-user procedures;
- **WP.08 Product Operation Guideline:** operational/administrative guidance for operating and managing the product, not the user-facing description of using the software through its UI;
- **WP.13 Requirements Specification:** authoritative requirements, not instructions for users;
- **WP.17 Software Product:** identifies and assembles the consistent product set and references the applicable WP.18 revision; and
- **WP.01 Acceptance Record:** customer acceptance evidence, not user documentation approval.

WP.18 documents the user-facing behavior of an identified software version. It does not define or authorize changes to the software itself.

## 2. ISO source requirements preserved

### 2.1 Table 30 — Software user documentation

- **WP ID:** WP.18
- **Name:** Software user documentation
- **Source:** Software implementation
- **Description:** Describes the way of using the software based on the user interface.
- **Characteristics that may apply:**
  1. User procedures for performing specified tasks using the software.
  2. Installation and de-installation procedures.
  3. Brief description of the intended use of the software (the concept of operations).
  4. The supplied and required resources.
  5. Needed operational environment.
  6. Availability of problem reporting and assistance.
  7. Procedures to access and exit the software.
  8. Lists and explains software commands and messages to the user.
  9. As appropriate for the identified risk, warnings, cautions and notes, with corrections.
  10. Troubleshooting and error-correction procedures.
- The documentation is written in terms understandable by users.
- **Exact applicable states:** `preliminary`, `verified`, `baselined`.

The characteristics are applicability-based (“may have”); the design must record applicability and rationale rather than silently treating every item as universally mandatory or omitting a relevant item without explanation.

### 2.2 SI.05 — Software integration and tests (Table 9)

SI.05 ensures that integrated software components satisfy software requirements. It includes documented and verified operational and software user documentation, and a verified software baseline.

| Task | ISO activity and WP.18 relationship |
|---|---|
| SI.05.09 | AN develops the software user documentation from Software `[verified]`; output Software User Documentation `[initiated]`. This is a conditional task: documentation is developed if it is listed in the Delivery Instructions. |
| SI.05.10 | AN and CUS verify and obtain approval of the documentation. Verify consistency with the Software; make corrections until approved by CUS. Output includes Software User Documentation `[verified]` and Verification Record `[published]`. The task is conditional on WP.18 being listed in the Delivery Instructions; verification results are documented in the Verification Record. |
| SI.05.11 | TL incorporates software work products into the baseline, including Software User Documentation `[verified]`, and updates the Project Repository. The product baseline name is defined in the version-control strategy. |

**State distinction:** Table 30 defines the WP.18 applicable states exactly as `preliminary`, `verified`, and `baselined`. SI.05.09's `[initiated]` and SI.05.10's `[verified]` are task input/output labels; SI.05.11's `[verified]` is the item incorporated into the product baseline. Do not add `initiated` as a Table 30 WP.18 state or confuse `verified` with `baselined`.

## 3. Proposed logical structure

### 3.1 Document identity and applicability
- WP ID/name and unique documentation identifier.
- Document title, version/revision, language and publication date.
- Product name, software version/release and UI version/build to which the instructions apply.
- Intended audience/user groups, skill assumptions and relevant user context.
- Delivery Instructions reference and explicit applicability decision (included/required or not applicable), with decision authority and rationale.
- Document owner/preparer (AN), reviewer/verification participants and Customer approval reference (CUS), where applicable.
- Status history using only the Table 30 states.
- Related Software, Requirements Specification, Product Operation Guideline, Verification Record and product baseline references.

A user document must not appear to apply to a software version or UI that differs from the identified target. Material UI or behavior changes trigger impact assessment and revision of affected procedures, screenshots, commands, messages and troubleshooting guidance.

### 3.2 User-oriented content model

The document should select and organize the following sections according to product scope, intended audience and applicability:

1. **Purpose and concept of operations** — brief description of intended use, principal capabilities and expected user outcomes.
2. **Audience and prerequisites** — intended users, required accounts/permissions, knowledge, supplied and required resources.
3. **Operational environment** — supported environment, dependencies, devices/platforms, connectivity and other user-visible prerequisites.
4. **Installation and de-installation** — procedures where installation/de-installation is within the user's responsibility and applicable to the delivery model.
5. **Access and exit** — how users enter, authenticate/access where relevant, navigate into the software and exit safely.
6. **Task procedures** — step-by-step instructions for specified tasks using the actual User Interface, including preconditions, actions, expected results, alternate/error paths and completion criteria.
7. **Commands and messages** — list and explanation of commands and user-facing messages, including meaning and appropriate user response.
8. **Warnings, cautions and notes** — risk-appropriate notices, with corrections or safe actions where relevant.
9. **Troubleshooting and error correction** — recognizable symptoms/messages, likely user-remediable causes, safe corrective steps, escalation conditions and actions users must not perform.
10. **Problem reporting and assistance** — availability and means of obtaining help, reporting problems, and information users should provide.

The section sequence is a proposed AISDF organization, not a prescribed ISO order. Do not include administrator, maintenance or internal operational procedures here merely because they exist; link to WP.08/WP.06 where appropriate and authorized for the audience.

### 3.3 Task procedure record

For each specified user task, provide as applicable:
- Task identifier and user-oriented title.
- User goal and expected outcome.
- Applicable user role/permission and preconditions.
- Required resources and starting UI location/state.
- Numbered UI actions using labels and terminology consistent with the identified software version.
- Expected result after significant actions and successful completion criteria.
- Alternate paths, validation feedback, user-facing messages and recovery guidance.
- Risk-related warning/caution/note and safe corrective action.
- Related requirement/feature reference and relevant test or validation evidence reference, where available.
- Screenshot or other UI illustration with caption/alternative text and version applicability, where useful.

Procedures must be executable and understandable by their intended users. Do not invent UI labels, screens, behavior, error messages or screenshots when the corresponding software is unavailable; mark them as project-specific content to be supplied and verified.

### 3.4 UI illustrations and controlled media
- Use screenshots only when they materially clarify a procedure or visible control.
- Identify the software/UI version represented and keep images consistent with the documented release.
- Caption each image and explain the relevant control/action in text; do not rely on color or image alone to convey essential instructions.
- Maintain image references and asset integrity according to the adopted Formora Document Image contract (external assets under the Project Folder `images/` path, safe relative references); do not embed binary/Base64 payloads in document XML.
- If a screenshot becomes stale after a UI change, update or remove it through a reviewed document revision; never silently leave misleading UI evidence.

These are AISDF documentation-quality controls. Table 30 itself does not prescribe screenshot format, accessibility conformance criteria or an image asset storage mechanism.

### 3.5 User language and readability
- Use terms understandable by the intended users and consistent with the actual UI.
- Explain technical terms when users need them; prefer task-oriented wording and direct instructions.
- Keep warnings and recovery steps close to the action or condition to which they apply.
- Distinguish user actions from system behavior and expected results.
- Record language/locale and any translation/review status if multiple language versions are delivered.

These are proposed controls to implement the ISO requirement that the documentation be written in terms understandable by users; they do not assert a specific readability standard or translation requirement in the source.

## 4. Verification, Customer approval and baseline

### 4.1 Preliminary (`preliminary`)
- AN prepares the preliminary user documentation when WP.18 is included in the Delivery Instructions, following SI.05.09.
- The preliminary version is associated with the software/UI version and relevant intended users.
- Content and screenshots remain subject to verification and Customer approval; preliminary content must not be represented as verified or baselined.

### 4.2 Verified (`verified`)
- AN and CUS perform SI.05.10.
- Verify consistency of the user documentation with the corresponding Software `[verified]`, including UI labels, navigation, task results, commands/messages and error behavior covered by the documentation.
- Make corrections until the document is approved by CUS.
- Publish the Verification Record documenting the verification results and resolution of identified defects.
- Preserve the identity/revision of the exact documentation and software that were compared, verification outcome, issues/corrections and Customer approval evidence.

The Table 30 state `verified` is associated with the SI.05.10 output. The Customer approval is part of the task's completion criterion; do not infer it from an AI review or from a document's existence.

### 4.3 Baselined (`baselined`)
- TL performs SI.05.11 by incorporating the verified WP.18 revision into the software product baseline, where WP.18 is applicable and included in Delivery Instructions.
- Record the exact baseline name/identifier defined by the Project Plan version-control strategy, exact WP.18 revision, repository reference and baseline incorporation evidence.
- Update the Project Repository as required by SI.05.11.
- Preserve the verified document as the authoritative baseline version; subsequent edits require controlled revision and re-verification as appropriate.

`verified` and `baselined` are separate states. A verified document is not baselined merely because it has been reviewed or stored in a working folder.

## 5. Applicability and delivery variants

WP.18 is a conditional task under SI.05.09 and SI.05.10: it is developed and verified if listed in the Delivery Instructions. The approved WP.18 direction also identifies applicability-based coverage of its content characteristics.

For each Project/release:
- Determine whether WP.18 is included in the signed/approved Delivery Instructions and identify the applicable product/release and user audiences.
- If included, define the applicable Table 30 content and provide the preliminary, verified and baselined records required by the lifecycle.
- If not included, record the authorized applicability/disposition decision in the Project's delivery planning records; do not create a fictitious verified/baselined WP.18 or imply the SI.05.09/.10 conditional task was performed.
- For SaaS/managed-service or other delivery variants, tailor installation, de-installation, access, environment, assistance and task instructions to the actual user experience. Do not assume an installation procedure is required when the user does not install the service; record the rationale and still cover applicable user procedures.

This design does not decide the applicability for any specific Project or delivery variant.

## 6. Cross-Work-Product controls

- **WP.10 Project Plan / Delivery Instructions:** determines deliverables, applicable releases/media and whether WP.18 is required; supplies version-control and baseline rules.
- **WP.13 Requirements Specification:** provides the authoritative user-visible requirements and intended capabilities; user procedures must not contradict them.
- **WP.14 Software:** the actual verified software/UI is the reference for consistency verification.
- **WP.16 Software Design:** provides design context only where needed to explain user-visible behavior; internal design details do not automatically belong in user documentation.
- **WP.17 Software Product:** references the exact WP.18 revision included in the consistent delivered product set where applicable.
- **WP.19 Software Test Specification / WP.20 Software Test Report:** may provide evidence of task flows, expected results and tested software version; test artifacts are not substitutes for user-facing instructions.
- **WP.21 Traceability Record:** may link user-facing tasks/features to requirements and test coverage; WP.18 remains readable and usable without requiring users to interpret traceability matrices.
- **WP.08 Product Operation Guideline:** operational/management procedures remain separate; cross-reference only content intended and authorized for end users.
- **WP.06 Maintenance Documentation:** maintenance environment and maintenance-personnel procedures remain separate.
- **WP.01 Acceptance Record:** formal Customer acceptance evidence is distinct from the SI.05.10 Customer approval of WP.18.
- **WP.11 Project Repository / WP.12 Project Repository Backup:** store/retrieve the exact baselined document and preserve it under the applicable repository/backup controls.

## 7. Formora constraints and implementation readiness

The adopted Formora specification revision `0faf93b2399b5705e21fbabd488e5371fdce557f` remains Draft for Core, Document, Spreadsheet, Repository and Collaboration Extension. This proposal treats `.fdocument` as the preferred candidate representation consistent with the approved WP.18 direction, not as proof of Application editing, review, approval, publishing or accessibility capabilities.

- Use the Document structure and supported text/heading/list/table/link/image constructs actually defined by the adopted Formora specification; do not invent unsupported schema constructs.
- Use Document Image external asset references under the Project Folder `images/` path, with safe relative paths; missing assets must be diagnosed and not silently removed.
- Do not assume Formora itself provides role-based permissions, Customer approval, verification workflow, immutable baselines, version comparison, audit trails, or user-document publication/hosting.
- Record SI.05.10 verification and Customer approval evidence using supported project records/processes; do not infer approval from author metadata or a collaboration suggestion.
- Before a generated template/prototype is considered, validate that the complete content structure, links, tables, screenshots/assets, and exact state/evidence references survive serialization and round-trip without loss.
- Evaluate readability and actual UI consistency with representative users and the target software version; schema validation alone cannot establish user comprehension or procedural correctness.

## 8. Open design decisions for later implementation

1. Project-specific user groups, language/locale, terminology and documentation delivery format.
2. Which Table 30 characteristics apply to each product and delivery variant, based on the Delivery Instructions.
3. Exact UI/software version identifiers and the evidence source used to validate labels, flows, messages and screenshots.
4. Screenshot/illustration capture, alternative text, asset ownership and review process.
5. Customer/user representatives participating in SI.05.10 and the authorized approval evidence mechanism.
6. Readability/usability review method and any applicable accessibility requirements for the target Project.
7. Publication/distribution channel and how the exact baselined documentation is linked to each product release.
8. Revision and re-verification triggers after UI, behavior, supported environment, or user workflow changes.

## 9. Explicit exclusions and approval boundary

This proposal does not approve Project-specific user procedures, actual UI screenshots, product behavior, language translations, accessibility conformity, a Customer's approval, generated Formora files, a production template/prototype, Formora Application capabilities, publication/hosting configuration, migration, or ISO conformity/certification.

**Requested decision:** approve or request revision of this WP.18 logical Detailed Design. Approval would authorize the next controlled design/validation step for WP.18 only, subject to the approved WP.18 direction, TDS, Project Plan, applicable Delivery Instructions and Formora readiness gates.
