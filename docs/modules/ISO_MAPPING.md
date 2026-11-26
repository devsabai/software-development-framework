# PM / RE — ISO reference mapping

MAP-001 | v0.1.0 | Draft — Pending Review | DEC-040, DEC-041–043

Reference: ISO/IEC 29110-5-1-2:2025, Software engineering guidelines for the generic Basic profile. Source: licensed copy supplied by Owner in ChatGPT Project; do not copy or distribute the source or reproduce its task tables. This is a selective, original design mapping with clause references, not a substitute for the standard or conformance assessment. Clause references use the printed standard numbering. ISO/IEC 29110-4-1 conformity requirements have not been assessed.

## Applicability

Clause 1 targets VSEs developing a single product by a single team, excluding safety-critical software. Clauses 5.1–5.3 support varying development approaches; §5.2 describes conditions before applying Basic profile (agreement, feasibility, team, development cycle, resources). Framework supports solo/team and different methodologies as extensions; larger/multi-team projects require tailoring and their own applicable constraints. Do not infer conformity from installing a Module. PM and SI are interrelated in the standard; Framework separates PM and RE into independent domains with optional ID references (DEC-034). Inputs may be supplied directly by Human/external sources. Missing actual agreement or other evidence is a gap, not permission to fabricate or approve it.

## PM reference mapping

Source: §§6.1–6.4, Tables 1–4, §6.4.3. The labels below are our implementation intent, not copies of ISO task text.

| ISO anchor | Proposed PM capability / evidence | Coverage intent |
|---|---|---|
| PM.O1 / PM.01 | Agreement and feasibility evidence, approved project plan, tasks, estimates, responsibilities, resources, schedule and delivery approach | Core PM |
| PM.O2 / PM.02–04 | Compare actual work with plan, record deviations/actions, obtain plan changes/acceptance evidence | Core PM |
| PM.O3 / PM.02–03 | Evaluate changes against cost/time/technical constraints; record authorized decision | Core PM; requirement content remains outside PM |
| PM.O4 / PM.02 | Track review commitments and issues using meeting records | Core PM |
| PM.O5 / PM.01–03 | Identify and monitor risks, choose responses | Core PM |
| PM.O6 / PM.01–04 | Plan version/baseline control, monitor evidence of controlled delivery | PM oversight; implementation/release engineering deferred |
| PM.O7 / PM.01–03 | Plan quality checks, track evidence and deviations | PM oversight; does not replace QA/RE |
| §6.4.3 | Keep project plan, change request, acceptance, meeting, correction, progress and validation records under controlled repository history | Work product design input |

Activity anchors: PM.01 Project planning; PM.02 Project plan execution; PM.03 Project assessment and control; PM.04 Project closure. Iteration is permitted; these are not mandatory waterfall gates. Clause 6.3 roles inform Human responsibility mapping; AI is an assistant, not an ISO customer or an independent approver. Examples of source WP references: §9 Table 21 WP.09 Progress status record; verify other WP IDs and characteristics during artifact design. Proposed Roadmap, milestone/task records, risk/issue registers, dashboards and decision log are Framework representations/extensions, not separate ISO-required documents merely because named here. Basic effort/resource/cost estimates and actuals retained as applicable evidence; advanced budget administration is deferred.

## RE reference mapping

Source: §7.2 SI.O2, relevant aspects of SI.O6/O7, §7.4.2.3 Table 6; §9 Table 25 WP.13 Requirements specification, Table 33 WP.21 Traceability record, Table 34 WP.22 Validation record.

| ISO anchor | Proposed RE capability / evidence | Coverage intent |
|---|---|---|
| SI.O2 / SI.02.02 | Elicit, analyze and specify needs, software requirements, scope/feasibility and sources | Core RE |
| SI.02.03 | Trace agreement/customer needs to requirements using stable references | Core RE |
| SI.02.04 | Technical verification: completeness, consistency, clarity, testability; record corrections and material change request | Core RE |
| SI.02.05 | Customer validation against intended needs; record approval and unresolved items | Core RE |
| SI.02.08 | Baseline approved requirements and trace evidence; retain version history | Core RE subset |
| SI.O7 | Requirements-specific verification/validation and evidence | Partial SI outcome |
| SI.O6 | Requirement change initiation/evidence only | Partial SI outcome; product assembly deferred |
| SI.02.01 | Task assignment context may come from approved plan or external source | Context, not RE management workflow |
| SI.02.06–07, conditional part of .08 | Preliminary user documentation and related approval/baseline where deliverable applies | Explicit gap / future documentation capability; not claimed covered |
| SI.03–06, SI.O1/O3–O5 and remainder of O6/O7 | Design, construction, tests, assembly and broader execution | Out of RE scope; future Modules or Project-owned evidence |

RE is not a named standalone process in this standard. Requirements specification includes functional and quality-related needs and design constraints; WP.13 informs proposed FR/NFR categories. Do not require SA or testing artifacts to exist to edit/validate a requirement locally. Future design/test links can be captured when available, but full WP.21 scope extends beyond RE; do not assert complete trace coverage. Distinguish verification (quality of specification) from customer validation (right needs) and actual implementation testing. Significant impacts go to authorized decision owner; never auto-write PM artifacts. User stories, business-rule records, prioritization and acceptance criteria are Framework representations to support practical use, not mandatory separate ISO documents. Annexes A–E are potential extension references, not fully mapped or implemented here.

## Tailoring and review

Use source anchors for standard-inspired capability, mark Framework-specific extensions and Project-specific rules separately. Record exclusions/conditional tasks and rationale; do not treat absent evidence as satisfied. Confirm ISO-specific detailed task-to-artifact fields, conditions, roles and applicable states against the licensed source before claiming any detailed mapping. No full conformance or certification claim. This is initial outcome/activity-level mapping for Foundation review; exact field/task trace matrix and work product validation follow Module Specification. No licensed PDF/ePub or copied task tables committed.
