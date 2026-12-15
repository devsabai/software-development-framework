# Customer Confirmation Package — DEC-081

Status: DEC-081 document composition with DEC-082 real-use policy. This derived customer-facing composition is not a canonical artifact type, module, runtime or independent approval. Use actual authorized Project sources and selected authorized modules. SD/UX implemented-pending-pilot contracts can be used in actual Projects after disclosed limits and explicit selection via Adopt/Update. If unselected or missing, use clearly labeled informal design/UX or approved existing Project mappings. No automatic issue, customer acceptance, Stable readiness or conformity claim.

## Purpose and inputs

PM coordinates the combined package; BA verifies requirements, SA verifies functional/system design, UX/UI contributes interaction where actually assigned and available. Do not implicitly assign roles, install modules, or change other-domain records. Confirm audience, purpose, delivery scope, disclosure and approval authority. Prepare plan/checkpoints under DEC-080. Use exact source IDs/revisions or approved external source/version/evidence. Preserve canonical records; no second copy as source of truth. If any input is missing, mark scope/gap, owner and next action; do not invent values.

## Composition

| Section | Source owner | Minimum content and checks |
|---|---|---|
| 1. Project Plan | PM | Actual agreement/objectives, scope/exclusions, deliverables, milestones, dependencies, responsibilities, estimates/constraints and review/confirmation gates; label proposed versus committed. Internal commercial/quality details only if approved for disclosure. |
| 2. Requirement Overview | RE | Business objectives, actors, scope, functional and nonfunctional needs, business rules, criteria, constraints, questions and actual requirement selection/revisions. Overview is not automatically full SRS. |
| 3. Functional Design Overview | SD when available or reviewed informal design | System context, components, behavior, roles/permissions, interfaces, integrations, state/error paths, constraints, decisions and unresolved design questions. Identify design level; no claim of detailed design if incomplete. |
| 4. Business & System Flow | RE/SD respective subject owner | Business process and system interaction, actors, triggers, normal/alternate/error paths, outcomes, links to requirements/design. Clearly label diagram source/version; explicit owner for mixed flows. |
| 5. Screen Design & Screen Flow (if relevant) | UX when available or reviewed informal design | User journey/screen intent, fields/actions, navigation/states, wireframe fidelity, error/empty/loading, accessibility/usability assumptions, trace. Mockup is not implemented UI or verified accessibility. |
| 6. Traceability summary | Derived across actual RE/SD/UX/test references | Agreement/need -> requirement/criterion -> design element/flow -> screen where relevant -> actual test case/procedure/evidence if available. Both directions, source versions, missing/unverified links and next actions; never fabricate IDs. |
| 7. Review & Confirmation Record | PM coordinates; each domain owns actual verification/validation | Exact package/version and constituent source revisions, review scope, participants/authority, findings/corrections, outstanding issues, decisions and actual customer disposition/date/evidence when obtained. Distinguish requirement validation, technical design verification and acceptance. |

## Assembly and issue workflow

1. Define scope, customer-facing content, sources and review/confirmation criteria; checkpoint plan. Select actual canonical source versions. Record missing sources and actual draft/approved/baselined state.
2. Compose [blank package outline](templates/customer-confirmation-package.md). Use [Delivery](DELIVERY.md): expand the seven agreed sections into readable Markdown from exact sources and DOCX by default when actual authorized capability supports it; explicit format or scope overrides. No separate publishing module required; missing requested export is partial/blocked, not done.
3. Review with relevant roles: check trace, plan/scope/requirements/design/flow/screen consistency, approved disclosures and exact evidence. Review selected candidate formal records in normal authorized Project work; retain disclosed limits and actual verification/approval gates. Record actual findings and corrections in appropriate selected owner records; self-review is not independent. Report unavailable formal checks.
4. Request actual approval to issue exact reviewed package and format; preserve issued copy, source revision manifest, delivery channel and authorized evidence under agreed Project location. Drafting is not sending. No automatic publication or customer contact.
5. Collect actual feedback/disposition (not reviewed / changes requested / partially confirmed / confirmed for specified scope / rejected); record exact decision maker, scope, revision, date and evidence. Do not set customer confirmation on behalf of customer. Route changes to owners, revalidate impacted versions, issue a new revision only with authority; preserve previous issued copy.

## Gate and ISO alignment

The package supports PM.01 / WP.10, SI.02 / WP.13 and SI.03 / WP.16; trace and review support WP.21–23. It is an AISDF composition, not a required ISO-named document. Overview confirmation alone does not complete SI.02/SI.03 or establish contractual acceptance. Detailed architecture/component/interface design, objective verification and actual integration test cases/procedures/review (WP.19), controlled repository/baseline remain separate applicable evidence. VV is planned-not-implemented; use actual reviewed interim Project test mapping if authorized and report gaps. User documentation, construction/unit tests, integration, delivery and maintenance are not covered by this package alone. No conformity claim.

DEC-083: coordinate outcome, handoffs, grouped decisions and affected revisions via [Project execution](PROJECT_EXECUTION.md). Provide separate readable Plan, SRS or Design when requested, not only a combined overview. Preserve source selection, actual format checks and issued copy; distinguish draft and actual customer disposition.
