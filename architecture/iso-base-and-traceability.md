# ISO/IEC 29110-5-1-2:2025 Base and Traceability

**Status:** Agreed base policy; detailed clause/task/work-product mapping is an open specification to be completed.

## 1. Reference basis

AISDF uses ISO/IEC 29110-5-1-2:2025, *Software engineering guidelines for the generic Basic profile*, as its base for software Project Management and Software Implementation guidance.

The supplied edition identifies the following structure:
- Clauses 1–5: scope, normative references, terms and definitions, conventions, and profile overview.
- Clause 6: Project Management (PM) process.
- Clause 7: Software Implementation (SI) process.
- Clause 8: roles.
- Clause 9: work products.
- Clause 10: software tools.
- Annex A: support process.
- Annex B: additional testing tasks.
- Annex C: accessibility tasks.
- Annex D: security additions.
- Annex E: deployment packages.

This list is an architecture-level index, not a substitute for the licensed standard.

## 2. Retention policy

AISDF must retain a traceable representation of the entire ISO base, including all applicable main-body clauses and all annexes. AISDF may add capabilities and extensions, but must not silently remove, omit, or replace an ISO-derived process, activity, task, role, or work product.

This rule applies at Framework design and maintenance time. A Project-specific applicability decision does not remove the corresponding element from the Framework or its mapping.

The mapping must distinguish:
- requirements and guidance in the main body;
- informative annex material;
- AISDF-added extensions;
- Project-specific tailoring and applicability decisions.

## 3. Profile scope and applicability

The standard's stated scope is the software Generic Basic profile for VSEs, for non-safety-critical software development projects, and a single product developed by a single work team. AISDF may support broader contexts, but must record where a Project is outside the stated profile scope and identify any additional controls or standards needed.

The profile's entry conditions in Clause 5.2 should be represented in AISDF readiness and tailoring guidance. Where a Project does not meet a condition, the gap and approved treatment must be recorded; the condition must not be silently erased.

## 4. Initial coverage map

| ISO reference | Subject | AISDF architectural home | Mapping requirement |
|---|---|---|---|
| Clauses 1–5 | Scope, terms, conventions, overview, entry conditions | Foundation and Standards Mapping | Preserve scope boundaries, terminology, and readiness references |
| Clause 6 | Project Management process | Planning and Project Control; Process and Workflow | Map every PM purpose, outcome, role, activity, and task |
| Clause 7 | Software Implementation process | Software Engineering; Process and Workflow | Map every SI purpose, outcome, role, activity, and task |
| Clause 8 | Role descriptions | Role System and Governance | Map each defined role and its responsibilities/participation |
| Clause 9 | Work-product descriptions | Work Product Management | Map each work product, its state/content/relationships as specified |
| Clause 10 | Software tools | Tools and External Integrations | Preserve tool considerations as guidance; do not mandate a specific vendor |
| Annex A | Support process | Support/Operations extension | Retain as an available process extension and map its tasks and products |
| Annex B | Additional testing tasks | Quality and Testing | Retain all additional testing tasks, role, and work products as an available extension |
| Annex C | Accessibility tasks | Accessibility extension | Retain additional accessibility tasks and their Project planning implications |
| Annex D | Security additions | Security and Risk | Retain security-related tasks and work products as an available extension |
| Annex E | Deployment packages | Adoption and Deployment Guidance | Retain deployment-package guidance and its relationship to the Basic profile |

This initial map is intentionally at clause/annex level. A subsequent detailed mapping must enumerate each applicable activity, task, role, and work product with stable identifiers from the standard where available.

## 5. Applicability and tailoring records

For each mapped element, the Framework should support these Project-level statuses:
- **Applicable:** adopted for the Project.
- **Conditionally applicable:** applies when a stated condition is met; condition and treatment are recorded.
- **Not applicable:** excluded from this Project's execution only with rationale, impact assessment, and authorized decision.
- **Pending assessment:** not yet assessed; must not be treated as not applicable.
- **Implemented / Verified:** implementation and evidence status, recorded separately from applicability.

Applicability and implementation are separate dimensions. A Project must not mark an element implemented merely because it is applicable, nor mark it not applicable merely because it has not yet been implemented.

A detailed record should identify the ISO reference, source type (main body or informative annex), AISDF component, Project process/work product, status, rationale, authority, evidence, and affected extensions.

## 6. Extensions and conflict handling

AISDF may add practices from other standards, engineering disciplines, or Project-specific needs. Each extension must identify its source or rationale and map its relationship to the ISO base.

If an extension appears to conflict with a base element:
1. retain the base reference and its original intent in the mapping;
2. describe the conflict and scope;
3. identify whether the extension supplements, tailors, or requires an alternative control;
4. assess the impact and required authority;
5. record the approved resolution and evidence.

An extension cannot be used as an undocumented reason to erase a base element.

## 7. Conformity and evidence boundaries

The architecture and mapping are not a conformity assessment. AISDF must not claim that a Project conforms to ISO/IEC 29110-5-1-2:2025 merely because the Framework is installed or the high-level mapping exists.

Any future conformity statement must be based on:
- the applicable conformity requirements and profile scope;
- complete detailed mapping;
- Project-specific applicability and tailoring records;
- objective evidence that required processes and work products are implemented;
- the relevant assessment method and authorized assessment outcome.

## 8. Copyright boundary

The AISDF repository should contain original descriptions, references, mappings, and implementation guidance. It must not reproduce substantial text, tables, diagrams, or templates from the licensed ISO publication without permission. The licensed standard remains the authoritative source for its full wording.

## 9. Completion criteria for detailed mapping

The detailed mapping is complete only when:
- every main-body clause and every Annex A–E element has been reviewed;
- all relevant activities, tasks, roles, and work products have traceable records;
- source type and normative/informative status are distinguished;
- extensions and Project tailoring are visible and justified;
- no base element has disappeared through renaming, consolidation, or implementation convenience;
- verification evidence and ownership are defined.
