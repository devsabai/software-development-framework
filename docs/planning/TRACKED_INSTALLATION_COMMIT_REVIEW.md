# UP-07.4 — Local Shared Framework Baseline Commit

DEC-065 | Exact local commit and history verification complete. Actual clone verification and UP-07.05 adoption are separate pending gates.

Owner explicitly approved exact commit scope `13d217386a9e510d915eb7c1b18d547b71b7cbfc173da79459188c1479343d0d`, serialized scope file SHA-256 `ed09fa1cf7c4b196d32d0b8917b54a7ad779ad3beca2299bc2e353e40c6ef80c`, 90 paths and complete index digest `02987b599364935c14806d9735f2f8f73d1a88b9496e6903590424d0b7c74610`. Origin fetch succeeded: before commit ahead 1/behind 0; 34 checkpoint inputs, both independent backup/restore pairs, eight release versions, seven extracted packages and portable state verified. Privacy scan of actual staged blobs found four previously reviewed managed usage examples only. No new staging or file-byte change before commit.

Commit `1ca6a9603bd94488407aef1627a5338eab6bf3df`, parent `5534d5f8cf729b6128f7c7d3e287c057563fb966`, tree `eeb1403e8e15ce3d1ba3e782893b7f402d3e08ec`, message `chore: track verified portable framework installation`. All 260 tree entries equal the approved index; exactly 90 changed paths and committed blob SHA-256 match. 70 tracked Framework files (68 payload and two metadata); 33 local recovery files remain ignored; all 103 original managed files unchanged. Index empty of staged changes after commit. Local branch ahead 2/behind 0 against observed upstream `1a8230cf8c25e76dffe9f1a9600b397abe21af6d`; no push. Manager 0.7.0 trusted status and git-check verified state `1f9d35b579c25f4b6d209a11e840caef66436185759114435a2b4ded9e703aeb`, including both newly reachable commits in that exact history range. No local recovery/marker, workspace, runtime, archive or generated document paths in either tree. Domain criteria not run.

Default staged whitespace check reported 4,335 CRLF diagnostics in 36 release files. All match verified release byte profile, with no additional trailing space/tab on reported lines. Owner authorized command-local cr-at-eol profile-aware check; exit 0, no Git config, attributes, managed bytes or index modification. [Structured commit evidence](TRACKED_INSTALLATION_COMMIT_EVIDENCE.json) records actual hashes and Manager result.

Privacy limitation: a pre-existing local path reference remains in the parent source commit's adoption plan, even though the new committed bytes are sanitized. It is not an actual credential finding, but remains in reachable history. Review and explicitly resolve disclosure policy before any future push; no history rewrite or tag movement performed. Limited pattern scan is not comprehensive secret audit.

## Next separately gated actions

- [Actual clone verification proposal](TRACKED_INSTALLATION_CLONE_PROPOSAL.json) is not executed. Clone exact committed local baseline into a new disjoint sibling using no-local/no-hardlinks; verify tracked bytes, portable state, trust, history and local data exclusions without reinstall or dependency provisioning. Retain evidence and original repository unchanged. This is same-host verification, not cross-machine acceptance.
- [Revised UP-07.05 adoption plan](INTERNAL_DOGFOODING_ADOPTION_PLAN.md) remains a proposal only; approve after actual clone acceptance, exact scope/backup/restore review. No canonical records, context documents or AGENTS edits yet.

This review and revised planning/evidence are written after the authorized commit and remain unstaged for separate review. Historical approved staging scope and release identities preserved. No migration, push, public release or dependency installation.

## Subsequent actual clone verification

The separately approved [actual clone verification](TRACKED_INSTALLATION_CLONE_REVIEW.md) passed all eight criteria. UP-07.4 is complete within same-host scope; adoption and any future push remain separately gated.
