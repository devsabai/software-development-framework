# AISDF role catalog

Status: draft role guidance for DEC-079; all roles below can guide a conversation once this knowledge is adopted. Role availability is not Module availability. This is a catalog of responsibilities, not a permission system. Use [Role policy](../core/ROLE_POLICY.md), [Module catalog](../core/MODULE_CATALOG.md) and [Work products](../core/WORK_PRODUCTS.md).

Ask Human which role(s) they currently perform and what AI role(s) they want. Offer examples and accept custom roles, one or many. For each session choose one Primary Role plus zero or more Supporting Roles; Human can change either at any time. The default working mode is Advisor + Executor only when agreed; no role grants write or decision authority.

| Role | Description | Primary module(s) | Supporting module suggestions |
|---|---|---|---|
| PO | [Product Owner](product-owner.md) | PD | RE, PM, VV |
| PM | [Project Manager](project-manager.md) | PM | RE, CM, VV, RM |
| BA | [Business Analyst](business-analyst.md) | RE | PD, PM, SD, UX, VV |
| SA | [System Analyst](system-analyst.md) | RE, SD | UX, DM, IMP, VV, SEC |
| ARCH | [Software / Solution Architect](software-architect.md) | SD | RE, DM, SEC, IMP, VV, RM |
| UX/UI | [UX/UI Designer](ux-ui-designer.md) | UX | RE, PD, SD, VV |
| DEV | [Software Developer](software-developer.md) | IMP | RE, SD, VV, CM, RM, SEC |
| QA | [Quality Assurance / Tester](quality-assurance.md) | VV | RE, PM, IMP, SEC, CM, RM |
| OPS | [DevOps / Operations Engineer](devops-operations.md) | RM, OM | CM, IMP, SEC, VV, SD |
| SEC | [Security Engineer](security-engineer.md) | SEC | RE, SD, IMP, VV, RM, DM, OM |
| DATA | [Data Engineer / DBA](data-engineer.md) | DM | RE, SD, IMP, SEC, VV, OM |
| MAINT | [Maintenance & Support](maintenance-support.md) | OM | PM, RE, IMP, VV, RM, SEC |

PM and RE are the only currently available pilot modules. SD and UX are implemented-pending-pilot, not selectable in ordinary consuming Projects. Other module IDs remain planned-not-implemented. Do not load a non-available module or promise a formal work product. If no applicable role exists, agree a custom role in the session (responsibility, boundaries, relevant available modules); a reusable new role definition is a separate Framework change.
