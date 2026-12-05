# Framework Profile

Tracked installation mode approved under DEC-065; see [actual clone acceptance](planning/TRACKED_INSTALLATION_CLONE_REVIEW.md). This operator guide is not a duplicate pin catalogue. [Manifest](../.framework/manifest.json) is desired component selection authority and [portable lock](../.framework/framework.lock.json) records exact installed identities. Actual Manager verification is required before Project writes.

## Verified Linux operator (DEC-070, controlled local scope)

For the explicitly accepted AISDF Linux clone `/home/sarankon/serena/project/software-development-framework`, use independently verified project-local Manager **0.11.0** at `.framework-manager/bin/0.11.0/pilot.py`, verifier `.framework-manager/bin/release-verifier/0.11.0/git_distribution.py`, release store `.framework-manager/releases/011/`, and distinct clone-local recovery store `.framework-manager/recovery/`. This is the controlled local release only; do not assume any other clone or Windows host has this operator or recovery scope. See [exact Linux release and adoption review](planning/MANAGER_011_LINUX_RELEASE_REVIEW.md). Preserve original external PC-06 and local 0.10 evidence; do not overwrite or move historical journals. No migration or remote release.

Verify the root, local source tag and exact distribution commit, verifier SHA-256 `f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12`, complete Git V2 distribution and the materialized Manager inventory against the accepted manifest and payload digest in the review. For this clone only, with the verified isolated Python 3.13 interpreter and the exact reviewed paths, the following read-only command shapes apply (Bash/sh):

```sh
ROOT=/home/sarankon/serena/project/software-development-framework
PY="$ROOT/.workspace/runtime/m11-publishing/bin/python"
M="$ROOT/.framework-manager/bin/0.11.0/pilot.py"
V="$ROOT/.framework-manager/bin/release-verifier/0.11.0/git_distribution.py"
S="$ROOT/.framework-manager/releases/011"
R="$ROOT/.framework-manager/recovery"
A=27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51
H=e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624
H2=07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0
C=e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2
K=1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600
printf '%s  %s\n' 'f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12' "$V" | sha256sum -c -
"$PY" -B "$V" verify --project "$ROOT" --store "$S" --commit "$C" --registry-sha256 "$A" --catalog-sha256 "$K"
# Check materialized Manager bytes against exact released manifest and payload; never run unverified bytes.
"$PY" -B "$M" status --project "$ROOT" --recovery-store "$R" --registry-store "$S" --registry-sha256 "$A" --registry-store "$S" --registry-sha256 "$H" --registry-store "$S" --registry-sha256 "$H2"
"$PY" -B "$M" context-validate --project "$ROOT" --core-version 0.3.0 --registry-store "$S" --registry-sha256 "$A" --registry-store "$S" --registry-sha256 "$H" --registry-store "$S" --registry-sha256 "$H2"
"$PY" -B "$M" git-check --project "$ROOT" --recovery-store "$R" --registry-store "$S" --registry-sha256 "$A" --registry-store "$S" --registry-sha256 "$H" --registry-store "$S" --registry-sha256 "$H2"
```

Require exit 0, managed and Git release integrity verified, provenance verified-local-release, Context pass, recovery none-observed, readiness ready. The `transactionCapability` field in read-only status is not-assessed; actual native capability was separately probed, and any mutation still requires its own preflight and approvals. Missing/drifted paths, anchors, pending recovery or ambiguous host require read-only reconciliation. Independent backup waiver applied only to this Manager change, not later operations. Browser Publishing remains blocked by Chromium sandbox; no unsafe fallback. The original Windows adoption below remains historical/host-specific, not an instruction to use 0.8 on this Linux clone.

## Historical verified operator (original Windows PC-06 scope)

Actual internal adoption completed under DEC-066; see [PC-REV-014](planning/PROJECT_CONTEXT_ACTUAL_ADOPTION_REVIEW.md). Use independently verified external Manager 0.8.0, [PC05 catalogue](../releases/LOCAL_PILOT_PC05_REGISTRY.json), [PC05 trusted anchor](../releases/LOCAL_PILOT_PC05_REGISTRY.sha256), [historical UP074 catalogue](../releases/LOCAL_PILOT_UP074_REGISTRY.json) and [historical anchor](../releases/LOCAL_PILOT_UP074_REGISTRY.sha256). Use exact verified extracted bytes, never source or latest. Approved local operator area is the sibling pc06-operator-9949ae2, with packages/manager/0.8.0, registries/local-pilot-pc05, registries/local-pilot-up074 and original recovery/ root. Resolve actual paths, verify root identity and exact packages/anchors; do not create a replacement recovery directory or silently move journals. On a separate clone establish its own approved disjoint operator/recovery scope. Retain Manager 0.7.0 and historical store for legacy recovery. See [release guide](../releases/README.md).

Run trusted Manager status and git-check using both explicit registry-store/registry-sha256 pairs, PC05 first, and explicit --recovery-store for status and operations. Use context-validate --core-version 0.3.0 with the same trust. Require readiness ready, managedIntegrity verified, provenance verified-local-release, context pass and recovery none-observed before Context-dependent work. Offline integrity is not trusted readiness. Review applicable Git history; no automatic update/reinstallation on clone.

## Session and recovery

Read [Project Context](README.md), its index and identity under the installed [Context contract](../.framework/core/PROJECT_CONTEXT.md) before Domain tasks. [Project identity and operating context](project.md) is the live Context; canonical records retain their own authority. Read [installed Core](../.framework/core/README.md) and selected Module entry points, [PM](../.framework/modules/project-management/AI.md) or [RE](../.framework/modules/requirement-engineering/AI.md). Stop writes if Manager reports drift, active operation or pending recovery; preserve journals and request exact authorized recovery. Local transaction/marker, workspace, release storage, runtime and derived outputs are ignored; shared payload and manifest/lock are tracked. Keep independent verified backups and do not copy local journals to another target. Source and installed bytes are separate. No dependency installation or publication without separate approval.
