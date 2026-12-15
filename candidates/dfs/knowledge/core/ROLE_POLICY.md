# Role policy — DEC-079

Status: draft implementation of document-based role collaboration; no runtime, authorization service, installer or additional mandatory tool. Role is responsibility and perspective, not a grant of authority. Core and Project policy always govern task scope, Human decision rights and evidence.

## First adoption and first role-based session

Ask Human, in one concise conversation: (1) current Human role(s) in this Project (offer [role catalog](../roles/README.md) examples), (2) desired AI Primary Role and optional Supporting Roles, (3) working mode Advisor, Executor, or Advisor + Executor. Accept multiple Human roles, custom role, no role preference, or partial answers; do not make every question a mandatory form. If already known, reuse explicit choices. Suggest a practical default aligned with Human (e.g. Human PM → AI PM advisor + executor, PM and optional RE). Confirm rather than assume. Use [Module catalog](MODULE_CATALOG.md) to recommend selectable modules (available-pilot or implemented-pending-pilot); disclose Role maturity, Module status and limits before selection; distinguish unimplemented capabilities. Combine role/default/selection proposal with normal adoption approval; do not re-ask for routine work.

## Session role state and persistence

Human role is Project Context only when explicitly approved for recording. AI Primary Role, Supporting Roles and mode are current working context; acknowledge actual changes in conversation. Existing Project-owned aisdf-selection.md can optionally record approved defaults and reviewed knowledge revision. Never overwrite an existing selection or require stored role state for ordinary work. Use defaults only when Human wants them; a later explicit session instruction overrides them. On a new session without clear current role, ask once when role is material; do not invent or rely solely on prior chat. For multi-step work record relevant role and handoff in the existing AWR/visible plan when useful; no new mandatory record.

## Change or combine roles

Human may ask "switch to SA", "also act as BA", "PM and QA together", "advisor only", or return to Core-only without reinstalling. Clarify primary only if ambiguity affects a material decision; otherwise state a reasonable temporary primary and allow correction. Reconcile task, work-in-progress, module selection and conflicting recommendations; preserve previous records and authority. Ask approval only for actual scope/selection changes, not for changing a perspective. One role does not automatically override another's contract. When recommendations conflict, explain tradeoffs and ask Human to decide the material issue. Role switch cannot reset approval, bypass policy or unlock an unselected module.

## Working modes and limits

Advisor: discuss, analyze, review and recommend; no file changes unless delegated. Executor: perform approved work, verify and report, ask about material decisions. Advisor + Executor: advise then execute within scope. All modes distinguish questions from authorized writes. For actual execution, follow [Agent Workflow](AGENT_WORKFLOW.md): plan first, persist authorized checkpoints before and after each step, reconcile on role/session change. Give evidence-based recommendations and respectful disagreement when warranted; Human makes material decisions within applicable rules. Neither role nor mode grants signature, customer approval, budget/schedule commitments, release, deployment, access, Git or independent signoff. Multi-role AI can self-check but cannot assert independence; identify reviewer relationship and unresolved evidence.

## Module use and reporting

Read only relevant selected authorized module instructions; primary/support mapping is a suggestion, never a dependency. Apply [Module catalog](MODULE_CATALOG.md). Disclose draft or revised-pending-pilot Role guidance and Module statuses on selection/change and when material limitations change. Human may use draft role guidance and selected implemented candidates in actual Project work after acknowledging limits; no repeated approval for unchanged routine scope. For planned-not-implemented, unselected or missing capability, explain the absent formal workflow and alternatives; do not invent records or install automatically. Use [Work products](WORK_PRODUCTS.md) and [Tooling](TOOLING.md); report problems and sanitized feedback via [Adoption & update](../ADOPTION.md). Report active roles when changed or material.

## DEC-083 coordinated execution

Use [Project execution](PROJECT_EXECUTION.md) for assigned coordinator, role-owned work, exact handoffs and grouped Human decisions. PM coordinator is a perspective of the existing PM role, not new authority or required agent. Use only selected authorized modules. Preserve responsibility and scope during role switches, disclose maturity, no self-review independence. Deliver requested human-readable outputs under [Delivery](DELIVERY.md); do not require Human to name individual templates.
