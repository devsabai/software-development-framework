# Manager 0.9.0 — Controlled pre-release review

Owner authorized proceeding through GitHub pre-release and subsequently performing the Clinic One pilot in its own session. This review records delegated engineering verification, not target installation approval or stable release acceptance.

## Frozen source and candidate

- Exact source: 463a25e34487c320b4499936b9d1c8cf8c89921b.
- Manager payload digest: 2f16a4505fe2769ae91e2f3b360dd8a9e95270311714bc566f8282e3b0c02eab.
- Manager package ZIP SHA-256: 7d77b1e2740268e4a357530ea634dbe0246e4e5cc5c5a4a1c8aac5a62439fd79.
- Manager manifest SHA-256: 98fc87a579fdc63e7e2fb22976bcb5fb71669e4cbc1e71c37806c12bb3167b87.
- [Build input](../../releases/LOCAL_PILOT_090_INPUT.json), [registry](../../releases/LOCAL_PILOT_090_REGISTRY.json), [registry anchor](../../releases/LOCAL_PILOT_090_REGISTRY.sha256), [Manager manifest](../../releases/manifests/manager/0.9.0/release.json).
- All 13 prior PC-05 component archive and manifest bytes identical; new snapshot contains 14 component identities and 29 regular transport members. No modification of prior releases.

| Asset | Bytes | SHA-256 |
|---|---:|---|
| local-pilot-090.zip | 1562281 | 6f6b14faf6af0711dd920914616392b4dfce3c1c866fb53196bfb39c5086db46 |
| registry.json | 6611 | 27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51 |
| local_release.py | 20922 | cf179609f3b8ea70e317eac5c7e45620111c8bf4046a6a7f59c997c887667f9f |
| SHA256SUMS.txt | 249 | d6b9abdd90665f0f7ef6cb4c9125a009223c8bc4d2acbd183b945f23935347c7 |

## Engineering acceptance

All 252 discovered test IDs across 22 suites reconciled with actual verbose test results: 251 passed, zero failed, one environmental skip (symlink creation not permitted on Windows host). Windows junction rejection passed. The combined run had not yet written its final summary when the gate was reconciled; nine completed split suites (all exit 0) cover the remainder and the union covers every discovered test ID. See ignored .workspace/work/090-release-gate.json and logs. The source implementation and tests are frozen in the above commit; release metadata added separately.

Extracted operator acceptance from the actual verified 0.9 transport passed 3/3 tests. Mode 01 trusted Context only, Mode 02 Core plus PM/RE/Publishing all ready, repeat no-op, exact Git shared index, original application bytes preserved, no sibling folders observed. Process interruption at prepared and loss of both markers detected; approved recovery and retry passed. Role/case/Git ignore policy rejection passed.

Source text and Git diff checks passed. This is bounded Windows engineering evidence; no signed provenance, independent live AI session, arbitrary host, production, general OS sandbox, or physical power-loss guarantee. Existing historical recovery requires original evidence/operator. No real Clinic One modifications.

## Distribution gate

Source and candidate identities verified. Public availability and anonymous remote acquisition must be verified before enabling the new Bootstrap. Distribution evidence will be appended only from observed results.
