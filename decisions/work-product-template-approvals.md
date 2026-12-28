# Work Product Template Individual Approval Register

**Purpose:** Record User decisions for each AISDF Work Product template independently. Approval of a template's direction does not approve other templates, the overall Template Design Specification, or a generated prototype/file unless explicitly stated.

**Governing design reference:** [Work Product Template Design Specification](../architecture/work-product-template-design-specification.md). The specification remains **Proposed** as a shared design reference; individual template decisions are recorded here.

## Decision rules

- Present and review one Work Product template at a time.
- A decision applies only to the identified WP and the exact direction presented.
- **Approved direction** authorizes AISDF to proceed with detailed template design/prototyping for that WP, subject to ISO source reconciliation, Formora capability/preservation gates, and later artifact validation.
- It does not mean the actual template file is complete, validated, baselined, or approved.
- A request to revise or discuss leaves that WP unapproved until a later explicit decision.
- Preserve the ISO Work Product identifiers and required content; AISDF additions must remain distinguishable.

## Individual decisions

| ISO WP | Work Product | Decision | Date | Scope / notes |
|---|---|---|---|---|
| WP.01 | Acceptance record | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.01 Acceptance Record direction. This is not approval of a generated .fdocument, nor a claim that ISO reconciliation or Formora implementation validation is complete. |
| WP.02 | Agreement | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.02 Agreement direction. This authorizes detailed design/prototyping for WP.02 only; it does not approve a generated artifact or claim ISO/Formora implementation validation. |
| WP.03 | Change request | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.03 Change Request direction. This authorizes detailed design/prototyping for WP.03 only; it does not approve a generated artifact or claim ISO/Formora implementation validation. |
| WP.04 | Correction Register | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.04 Correction Register direction. This authorizes detailed design/prototyping for WP.04 only; it does not approve a generated artifact or claim ISO/Formora implementation validation. |
| WP.05 | Implementation environment | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.05 Implementation environment direction. This authorizes detailed design/prototyping for WP.05 only; it does not approve a generated artifact or claim ISO/Formora implementation validation. |
| WP.06 | Maintenance documentation | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.06 Maintenance Documentation direction. This authorizes detailed design/prototyping for WP.06 only; it does not approve a generated artifact or claim ISO/Formora implementation validation. |
| WP.07 | Meeting record | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.07 Meeting Record direction. This authorizes detailed design/prototyping for WP.07 only; it does not approve a generated artifact or claim ISO/Formora implementation validation. |
| WP.08 | Product operation guideline | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.08 Product operation guideline direction. This authorizes detailed design/prototyping for WP.08 only; it does not approve a generated .fdocument or claim ISO conformity/Formora Application support. |
| WP.09 | Progress status record | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.09 Progress status record direction. This authorizes detailed design/prototyping for WP.09 only; it does not approve a generated .fspreadsheet or claim ISO conformity/Formora Application support. |
| WP.10 | Project plan | **Approved direction** | 2026-12-28 | User explicitly approved the presented WP.10 Project Plan direction. This authorizes detailed design/prototyping for WP.10 only; it does not approve a generated .fdocument or linked .fspreadsheet, nor claim ISO conformity/Formora Application support. |
| WP.11 | Project repository | **Approved direction** | 2026-12-28 | User approved the GitHub-based Project Repository direction: one GitHub Repository per Project; Git is the primary Work Product storage and version-control mechanism; GitHub Settings govern repository access and access to contained Work Products; Catalogue/Configuration document repository contents and controls without duplicating Git versioning or GitHub access control. WP.12 backup/recovery remains separate. Approval does not approve a generated artifact or establish that all ISO characteristics are automatically satisfied by GitHub. |
| WP.12 | Project repository backup | **Approved direction** | 2026-12-28 | User approved the revised direction: the Git Repository and its committed version history are treated as the backup mechanism; restoring a committed version by Git rollback/checkout/restore is treated as Restore. Repository clones on working machines are additional distributed copies. No separate dedicated Backup Repository is mandated. The template must still address synchronization/copy currency, committed versus uncommitted/untracked data boundaries, and evidence that the required restore operation works. This is the AISDF implementation interpretation, not a claim that Git alone automatically proves every ISO WP.12 characteristic. Approval authorizes detailed design/prototyping only; it does not approve a generated artifact or establish ISO/Formora Application conformance. |
| WP.13 | Requirements specification | **Approved direction** | 2026-12-28 | User explicitly approved the WP.13 Requirements Specification direction. The approved direction uses a controlled `.fdocument` with uniquely identified, clear and verifiable/assessable software requirements; explicit prompts for the ISO Table 25 quality characteristics and applicable constraints; Agreement requirement ID traceability; relevant Product Description/Project Plan context; and distinct SI.02.04 verification (WP.23) and SI.02.05 customer validation/approval (WP.22) handoffs. ISO states `verified`, `validated`, and `baselined` remain distinct from Draft/proposal status. This authorizes detailed design/prototyping only; it does not approve the existing Draft prototype or a generated artifact, nor establish ISO conformity or Formora Application support. |
| WP.14 | Software | **Approved direction** | 2026-12-28 | User approved the WP.14 Software direction: the integrated Software Item is represented by authoritative native repository/source/build/package artifacts; an optional companion `.fdocument` Software Build & Integration Manifest may identify repository revision, integrated component revisions, build/toolchain/dependencies, executable artifacts and digests, integration/test and correction references, and baseline identity. Preserve ISO states `tested`, `corrected`, `baselined`; support SI.04 construction/unit test, SI.05 integration/test/correction, and SI.06 handoff. Keep WP.14 distinct from WP.15 component inventory and WP.17 Software Product. Approval authorizes detailed design/prototyping only; it does not approve a generated artifact, establish ISO conformity, or prove Formora Application support. |
| WP.15–WP.20 | As listed in the Basic Profile catalogue | Not yet reviewed | — | Individual decisions required. |
| WP.21 | Traceability record | Not yet reviewed for individual approval | — | Existing Draft prototype and its Revalidation do not constitute User approval. |
| WP.22–WP.23 | As listed in the Basic Profile catalogue | Not yet reviewed | — | Individual decisions required. |

## Current position

- WP.01 through WP.14 directions: approved.
- WP.15 through WP.23 directions: not yet approved.
- WP.15 is next for individual review.
- Overall Work Product Template Design Specification: remains Proposed; it is a shared design reference and is not being promoted to Approved by the per-template decisions.
- No production template is claimed complete or approved by this register.
