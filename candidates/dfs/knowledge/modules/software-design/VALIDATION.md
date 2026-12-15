# SD validation — candidate 0.1.0

Human/AI documentary checks; not a consumer executable validator. In a review record identify exact source revisions, criterion, actual evidence and result (pass / fail / not-run / unverified / not-applicable with reason), reviewer relationship and corrective action. Re-check affected subjects after changes. Independent review requires actual independent authorized reviewer; AI self-check is not independent.

| Check | Focus | Required check |
|---|---|---|
| SD-V01 | Identity and shape | Check Core metadata, prefix/type, unique IDs, revisions, declared field kinds; blanks require explicit gaps in drafts. |
| SD-V02 | Requirement trace | Check exact source versions, requirement/criterion links, forward/backward coverage and unresolved items within declared scope. |
| SD-V03 | Structural consistency | Check component membership, dependencies, interface participants/operations and architecture constraints; no contradiction with source design. |
| SD-V04 | Flow and behavior | Check explicit entry, node/actor identity, valid endpoints, reachability from entries and to terminal, terminal has no outgoing edges, nonterminal has exit path, handoff fields and boundary, normal/alternate/error semantics and exact references. If Mermaid used, check MM- aliases (ASCII ^MM-[0-9]{3,}$, positive running number), uniqueness, complete one-to-one mapping to represented source nodes and edge endpoints, source revision, rendering evidence and actual semantic/visual review; not-run is not pass. |
| SD-V05 | Feasibility and constraints | Check supported alternatives, quality targets, data, privacy, security and accessibility as applicable; distinguish evidence from assumptions. |
| SD-V06 | Stage completeness | Overview may leave detail open; construction gate requires sufficiently detailed components/interfaces, constraints, error paths and decisions. |
| SD-V07 | Review evidence | Check actual reviewer relationship, subjects, criteria, findings, corrections and authority; self-check not independent. |
| SD-V08 | Integration test design | Check actual test cases/procedures, source links and review evidence or explicit gaps; never infer from criteria. |
| SD-V09 | Baseline/change custody | Check immutable selected revisions, review disposition and actual approval; no silent rebaseline or cross-domain writes. |
| SD-V10 | Derived delivery | Check view source versions, omissions, trace and status, disclosure authority and exact issued custody. |

Block verified/approved/baselined claims where material evidence or approval is missing. Candidate test fixtures do not establish real-project conformity, customer approval or readiness; actual pilot and Owner approval required to become available-pilot.

DEC-083 supplementary delivery check (not a new domain ID): apply [Delivery](../../core/DELIVERY.md) to agreed readable views, exact source coverage, flow/trace, actual output and format/layout evidence, and stale/partial handling. No claim of verified domain or independent approval from an export.

DEC-083: verify FL display mapping, MM- alias contract, exact source caption, actual font/render/layout and output consistency as applicable under [Delivery](../../core/DELIVERY.md), [Document conventions](../../core/DOCUMENT_CONVENTIONS.md) and [Document style](../../core/DOCUMENT_STYLE.md). No approval inferred from rendering.
