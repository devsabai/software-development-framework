# Controlled V6 — Manager 0.14.0 delivery

DEC-073 / MUP. Linux controlled release, not Stable/Production. [Exact release review](../../project-context/planning/MUP_CONTROLLED_RELEASE_0140_REVIEW.md), [upgrade contract](../../project-context/architecture/MANAGER_UPGRADE_CONTRACT.md).
Distribution `fb4a20b4546fce76c0308a20a076749e772a2d92`; source `a128fcbbf061026e51b4e39055fcae7146cc20af`.
Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0 unchanged. All V4/V5 identities retained.

## Independent verification and roles

Verify the four delivery files against independently reviewed SHA-256 values in the release review; SHA256SUMS alone is not an independent trust anchor. Use a quiescent approved target, private disjoint external release/store/control/backup/restore roles, trusted Python and Git. Confirm exact target root, Git state, authorization and actual filesystem capabilities. Do not use a historical fixture API for a real Project. The distribution is a Git commit, not a GitHub release asset.

Illustrative Linux shell commands; define exact approved absolute paths first.
```sh
umask 077
mkdir -m 700 "$STORE" "$CONTROL"
git init --bare --template= "$STORE/repository"
git --git-dir="$STORE/repository" fetch --no-tags --no-write-fetch-head "$DIST_SOURCE" fb4a20b4546fce76c0308a20a076749e772a2d92
printf '%s\n' '{"commit":"fb4a20b4546fce76c0308a20a076749e772a2d92"}' > "$STORE/git-pin.json"
python -I -B "$RELEASE/git_distribution.py" --repository "$STORE/repository" \
  --commit fb4a20b4546fce76c0308a20a076749e772a2d92 \
  --registry-sha256 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc \
  --catalog-sha256 99637259998cf7f30e37fdb94c4c06abf7f4f776826fd14a1cc4718844414ede
boot() {
  python -I -B "$RELEASE/bootstrap_launch.py" --project "$PROJECT" \
    --control "$CONTROL" --store "$STORE" --verifier "$RELEASE/git_distribution.py" \
    --trust-file "$RELEASE/trust.json" \
    --trust-sha256 8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a "$@"
}
```
No local hardlinks, shared object stores, unsafe links or mutable remote config in the store.

## Fresh setup or clean clone

Use reviewed minimum Context, explicit Mode 01/02 grant and external exact plan file.
For the grant schema see the retained [V5 setup guide](../ins-v5/README.md);
use **V6** independently verified launcher, store and trust above, not V5 pins.
```sh
boot fresh-plan --docs "$DOCS" --grant "$GRANT" > "$PLAN"
# Verify plan and approved scope; DIGEST is its actual planDigest.
boot fresh-apply --plan "$PLAN" --approve "$DIGEST"
# Clone uses a new external empty control and personal allowlist grant.
boot clone-plan --grant "$GRANT" > "$PLAN"
boot clone-apply --plan "$PLAN" --approve "$DIGEST"
```
Fresh and clone use target-local store `.framework/manager/releases/fixture`.
No automatic commit or push. Do not overwrite conflicting Context or instructions.

## Existing verified V4 or V5 Framework upgrade

Only the exact historical Manager 0.12.1 V4 or 0.13.0 V5 → 0.14.0 V6 transitions are admitted. Independently verify old trust and its launcher against the applicable historical release review. Source store is the exact target-local existing store. Project must be a clean committed standalone Git root with verified shared index, valid required Context, no pending operation, and a valid or absent personal configuration. An explicitly reviewed bounded Owner grant or exact plan approval is required, not generic discovery permission. Preserve personal state, all installed components, documents, local historical stores and other Project-owned data.

Choose new disjoint backup and rehearsal directories whose parents are owner-only mode 0700. They must not already exist. Control must be new, empty, owner-only 0700, on the same filesystem as Project. Backup covers full Project including Git, excluding volatile workspace except `.workspace/config`; approved npm links are preserved by the typed inventory. Same-host backup is not a separate physical-disk backup.
```sh
up() {
  op="$1"; shift
  boot "$op" --source-trust-file "$OLD_TRUST" --source-trust-sha256 "$OLD_SHA" \
    --source-store "$OLD_STORE" --backup "$BACKUP" --rehearsal "$REHEARSAL" "$@"
}
up upgrade-backup
up upgrade-plan > "$PLAN"
# Verify actual planDigest, full affected paths, backup digest, source/target pins,
# exact Project, preservation, Git effects and authorized scope.
up upgrade-apply --plan "$PLAN" --approve "$DIGEST"
```
Do not fetch, stage, commit, edit or run another writer between backup/plan/apply.
Old version-specific Manager/verifier directories are retired to control;
new exact Manager/verifier/store are published, project-config changes only
Manager identity. Original local release store stays intact. No automatic Git
staging; inspect exact action paths and separately stage only tracked shared
changes, excluding local stores, journal, backup, workspace. Verify installed
status and Git check with `$PROJECT/.framework/manager/releases/upgrade-0.14.0`.
After verified shared commit, repeat upgrade-plan is a read-only no-op for this
exact upgraded baseline; do not use it as a downgrade.

## Interrupted operation

Preserve original target, control, plan, trust, backup and rehearsal. Do not
delete markers or retry with new control. If the approved scope includes recovery,
inspect exact state and review the returned recovery digest:
```sh
up upgrade-recover-plan --plan "$PLAN" > "$RECOVERY"
up upgrade-recover --plan "$PLAN" --recovery "$RECOVERY" --approve "$RECOVERY_DIGEST"
```
This is bounded rollback/reconciliation, not general recovery or downgrade.
Unknown state or conflicting edits block recovery. Keep all evidence.
The tests exercised one injected interruption before config publication, not
all crash/power-loss or hostile-writer boundaries.

## Independent installed status

```sh
python -I -B "$RELEASE/trusted_launch.py" --project "$PROJECT" \
  --store "$PROJECT/.framework/manager/releases/upgrade-0.14.0" \
  --trust-file "$RELEASE/trust.json" \
  --trust-sha256 8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a status
# same invocation with git-check after approved exact staging
```
For fresh or clone use `releases/fixture` instead. Missing personal setup is
not an error to be silently repaired; require explicit personal selection
before Domain work. Generic upgrade/migration, Windows, browser, cross-host,
real external adoption, production and exhaustive recovery are not accepted.
