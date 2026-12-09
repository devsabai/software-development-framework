# Controlled V8 — Manager 0.16.0 delivery (CPA / DEC-076)

[Exact release review](../../project-context/planning/CPA_CONTROLLED_RELEASE_0160_REVIEW.md) records the independently reviewed anchors and acceptance scope. Controlled native Windows (NTFS) and Linux, not Stable/Production. Distribution `227117d96e62d41a3092bd676ccf96e53ca288c0`, exact source `e74748c85f8626fb502317d0492165968476ee94`. Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0 unchanged; 27 release identities, 514 distribution files.

## 1. Discovery and supported platform

Use trusted local Git and Python; acceptance used Windows Server 2022 / Ubuntu 24.04 with Python 3.12. No WSL requirement for the admitted Windows profile. Require a quiescent local Project, regular supported nodes, committed standalone Git branch when Git is present, no pending transaction or unsupported flags/config, disjoint absolute roles and same-volume external control. Windows admits only a current-user-owned local fixed NTFS tree with supported DACLs, trusted principals (current user/SYSTEM/Administrators), no junctions/reparse points/hardlinks or named alternate streams. Do not change a live Project's owner, ACL, Git configuration, LFS or other files to force admission. Unknown state requires review; arbitrary ACL/SACL, unsupported attributes, network/removable filesystems, long/alias collisions and general migration are not accepted. Linux uses owner-only 0700 protected roles.

Read the current Project's instructions and Context before approval. Verify the four delivery files with the independently reviewed SHA-256 anchors in the exact release review (adjacent SHA256SUMS is a reference copy, not independent trust). Use an external protected release source/store and bootstrap, never a target-local unverified operator. A discovery request does not authorize Project writes.

## 2. External protected roles — native Windows example (PowerShell)

Assign actual absolute paths first: $Project, $Release (verified delivery files), $Private (new empty disjoint root on the Project volume), $Docs (reviewed three Context files), $Grant, $Plan, $Recovery. Set $DistSource to the authorized repository URL. For a new external root and new empty control only, the following is the same owner/current-user ACL pattern used in the native fixture; verify the resulting roles and stop on any error. Do not use these commands on existing Project paths or elevate automatically.

```powershell
$ErrorActionPreference = 'Stop'
$Sid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
function New-PrivateRole([string]$Path) {
    if (Test-Path -LiteralPath $Path) { throw 'Role must be new and absent' }
    New-Item -ItemType Directory -Path $Path | Out-Null
    & icacls.exe $Path /setowner "*$Sid"
    if ($LASTEXITCODE -ne 0) { throw 'Owner admission failed' }
    & icacls.exe $Path /inheritance:r /grant:r "*${Sid}:(OI)(CI)F"
    if ($LASTEXITCODE -ne 0) { throw 'ACL admission failed' }
}
New-PrivateRole $Private
$Control = Join-Path $Private 'control'
New-PrivateRole $Control
$Store = Join-Path $Private 'store'
$Backup = Join-Path $Private 'backup'
$Rehearsal = Join-Path $Private 'rehearsal'
New-Item -ItemType Directory -Path $Store | Out-Null
$Repo = Join-Path $Store 'repository'
$Dist = '227117d96e62d41a3092bd676ccf96e53ca288c0'
$TrustSha = 'ba04214a9e2b0600a8eab925e370da4650d5c1526b1b9ceae285823916b8ff77'
git init --bare --template= $Repo
if ($LASTEXITCODE -ne 0) { throw 'Store init failed' }
git "--git-dir=$Repo" fetch --no-tags --no-write-fetch-head $DistSource $Dist
if ($LASTEXITCODE -ne 0) { throw 'Exact distribution fetch failed' }
[IO.File]::WriteAllText((Join-Path $Store 'git-pin.json'),('{"commit":"' + $Dist + '"}'),[Text.UTF8Encoding]::new($false))
python -I -B -X utf8 (Join-Path $Release 'git_distribution.py') --repository $Repo --commit $Dist --registry-sha256 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc --catalog-sha256 8444c17fccf1e0743a39d6cbec82cd120b61e55ae1324411b82c0d3bfdd2ccb1
if ($LASTEXITCODE -ne 0) { throw 'Distribution verification failed' }
function boot {
    python -I -B -X utf8 (Join-Path $Release 'bootstrap_launch.py') --project $Project --control $Control --store $Store --verifier (Join-Path $Release 'git_distribution.py') --trust-file (Join-Path $Release 'trust.json') --trust-sha256 $TrustSha @args
    if ($LASTEXITCODE -ne 0) { throw 'Exact operator blocked' }
}
boot git-discover
```

Keep outputs as UTF-8 JSON; do not redirect through legacy Windows PowerShell's UTF-16 default. Use `[IO.File]::WriteAllText(...,[Text.UTF8Encoding]::new($false))` with the joined JSON output or another verified UTF-8 no-BOM writer. The commands above are operator guidance based on tested native APIs and exact CLI, not a separate installer script. On Linux use the same exact CLI with absolute roles and owner-only 0700 parents/control (see [historical V7 shell syntax](../gsm-v7/README.md), replace all trust/version pins with this V8 review; never execute V7 for a V8 route).

## 3. Git and adoption review before approval

`git-discover` classifies protected conflicts, reviewable untracked root Git policies and Context, unrelated staged/unstaged/untracked state and standard LFS pointer evidence without invoking external LFS filters. Check ignored paths, actual platform/ACL profile, existing Context identity and exact route-specific conditions independently; discovery alone does not authorize install. Standard canonical Git LFS config and pointers are supported only within tested local profile; arbitrary filter programs, external LFS storage/transport/config, extensions, filters or other transformations on managed paths, pending Git metadata, incompatible Context, modified/staged overlapping policy, unknown paths or unsupported state block. No uninstalling Git LFS or changing global configuration.

Existing `.gitignore` and `.gitattributes` are reused or receive exact approved append-only additions, with LF/CRLF preserved; verify semantic effects in the disposable policy rehearsal. Existing minimum Context files must be byte-identical to independently reviewed valid handoff files. Preserve extra files; add only missing reviewed minimum files. Do not auto-repair or merge incompatible data. Existing AGENTS/instructions still require their own route review. Explicitly choose whether to stage managed shared bytes and exactly which policy/Context files may be staged. If a policy or Context file would be normalized in the index, block that requested staging route; preserve its working bytes and consider an independently approved no-stage route.

## 4. Fresh or clone setup

After bounded Human approval, prepare reviewed minimum Context and exact JSON grant. Fresh grant fields are mode, shared, personal, stageShared, stagePolicies, stageContext. Mode 01 uses `"context-only"` and empty shared/personal arrays; Mode 02 uses `"framework"`, Core mandatory, optional selected Domain/Publishing, and explicit installed Domain allowlist. Example, no Git staging:

```json
{"mode":"framework","shared":["core","project-management","requirement-engineering"],"personal":["project-management"],"stageShared":false,"stagePolicies":[],"stageContext":[]}
```

If staging is authorized, `stageShared:true` and independently selected exact policy names (".gitignore", ".gitattributes") and minimum Context paths ("project-context/README.md", "project-context/context.json", "project-context/project.md"). No implicit staging of user-owned data. Clone grant has personal only (e.g. {"personal":["requirement-engineering"]}); verified shared baseline mandatory. No existing personal workspace for fresh/clone. If a no-stage install is selected, later shared Git verification requires separately approved exact staging.

```powershell
boot setup-backup --backup $Backup --rehearsal $Rehearsal
$Json = (boot fresh-plan --docs $Docs --grant $Grant --backup $Backup --rehearsal $Rehearsal) -join "`n"
[IO.File]::WriteAllText($Plan,$Json,[Text.UTF8Encoding]::new($false))
# Review exact planDigest, all actions, adoptionReview and scope against grant.
boot fresh-apply --plan $Plan --approve $Digest
```

For clone use clone-plan (no --docs) and clone-apply with separate fresh protected control/backup/rehearsal. Fresh/clone full same-host backup and restore rehearsal preserve supported data/modes/ACLs, original Git index/objects and unrelated files. When no staging, raw index bytes must be identical. With staging, only explicit managed/approved handoff entries may change. No automatic stash/reset/clean/commit/push. Local store for fresh/clone: .framework/manager/releases/fixture. No general repair, automatic publication or Domain activation beyond explicit personal grant.

## 5. Exact existing Manager upgrade and recovery

V4 0.12.1, V5 0.13.0, V6 0.14.0 or V7 0.15.0 to V8 0.16.0 only. Native Windows predecessor tests use verified exact shared checkout fixtures, not a claim that historical releases themselves ran on Windows. Independently verify old trust, old Project-local store, Context and shared installation. Use new protected backup/rehearsal/control, verified OLD_TRUST, OLD_SHA, OLD_STORE. Windows backup includes admitted full native tree; Linux retains its historical protected backup scope including Git and personal config, excluding volatile .workspace except config. Same-host backup is not physical disk independence.

```powershell
function up {
    $Op = $args[0]
    $Rest = @($args | Select-Object -Skip 1)
    boot $Op --source-trust-file $OldTrust --source-trust-sha256 $OldSha --source-store $OldStore --backup $Backup --rehearsal $Rehearsal @Rest
}
up upgrade-backup
$Json = (up upgrade-plan) -join "`n"
[IO.File]::WriteAllText($Plan,$Json,[Text.UTF8Encoding]::new($false))
# Compare the six Manager-only actions, original Git state, source and target.
up upgrade-apply --plan $Plan --approve $Digest
```

Preserve old local release store, application, installed components, Context and personal state; old Manager/verifier retired externally. Upgrade does not stage Git. New store: .framework/manager/releases/upgrade-0.16.0. Separate approval for exact shared staging; never commit unrelated staged work. For interrupted upgrade preserve original journal, marker, backup, rehearsal, plan and control. Use only recognized recovery, separate exact recovery approval:

```powershell
$Json = (up upgrade-recover-plan --plan $Plan) -join "`n"
[IO.File]::WriteAllText($Recovery,$Json,[Text.UTF8Encoding]::new($false))
up upgrade-recover --plan $Plan --recovery $Recovery --approve $RecoveryDigest
```

Fresh/clone interruption is inspection-only (inspect-interruption); unknown states stop. No general crash/power-cut/concurrent-hostile writer guarantee. No arbitrary ACL/SACL restoration, alternate-stream recovery, cross-host backup or generic component migration.

## 6. Verify installed state and real-use feedback

Use independently authenticated launcher and actual local store. Example for fresh/clone (adjust for upgrade):

```powershell
$InstalledStore = Join-Path $Project '.framework/manager/releases/fixture'
python -I -B -X utf8 (Join-Path $Release 'trusted_launch.py') --project $Project --store $InstalledStore --trust-file (Join-Path $Release 'trust.json') --trust-sha256 $TrustSha status
```

Use the same invocation with git-check after authorized shared staging. Verify actual managed bytes, Context, recovery state, activation and unrelated Git preservation. PM/RE remain optional documentation-first pilots; only explicitly enabled modules may be used. A setup result is not customer/production acceptance. Send sanitized authorized real-use evidence via [UP-07 guide](../../project-context/planning/UP07_EXTERNAL_USAGE_GUIDE.md); no automatic transfer. Actual AISDF source Project remains installed V7 until separate authorized adoption.
