# UX validation — candidate 0.1.0

Human/AI documentary checks; not a consumer executable validator. In a review record identify exact source revisions, criterion, actual evidence and result (pass / fail / not-run / unverified / not-applicable with reason), reviewer relationship and corrective action. Re-check affected subjects after changes. Independent review requires actual independent authorized reviewer; AI self-check is not independent.

| Check | Focus | Required check |
|---|---|---|
| UX-V01 | Evidence and identity | Check Core envelope, declared types, source revision, actual research versus hypothesis and approved data use. |
| UX-V02 | Trace and scope | Check actor/goal, requirement/criterion references and unresolved coverage. |
| UX-V03 | Interaction coherence | Check fields, explicit entries, actors, graph endpoints, reachability from entries and to terminal, terminal has no outgoing edges, nonterminal exit paths, handoff/authorization boundaries, normal/alternate/error states and source consistency. If Mermaid used, check mm_ aliases (ASCII ^mm_[0-9]{3,}$, positive running number), uniqueness, complete one-to-one mapping to represented source nodes and edge endpoints, rendering evidence and semantic/visual review; not-run is not pass. |
| UX-V04 | System consistency | Check behavior, permissions and interface assumptions against actual SD/external design; report discrepancies. |
| UX-V05 | Usability and accessibility | Identify applicable criteria, method and actual checks; untested claims stay unverified. |
| UX-V06 | Prototype and assets | Check fidelity, actual asset/version/rights, limitations and no implemented-UI claim. |
| UX-V07 | Review and feedback | Check real participants/reviewer relationship, observations, findings/corrections and actual decisions. |
| UX-V08 | Handoff custody | Check exact sources and asset rights, unresolved gaps, approvals and controlled revisions; no unauthorized transfer. |

Block verified/approved/baselined claims where material evidence or approval is missing. Candidate test fixtures do not establish real-project conformity, customer approval or readiness; actual pilot and Owner approval required to become available-pilot.
