# Controlled V7 — Manager 0.15.0 delivery (GSM / DEC-074)

[Exact release review](../../project-context/planning/GSM_CONTROLLED_RELEASE_0150_REVIEW.md) and [Git preservation contract](../../project-context/architecture/GIT_STATE_PRESERVATION.md). Controlled Linux, not Stable/Production.
Distribution `750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d`, source `439fb07af561e3e4c2a128285c08a68201a8c4a1`.
Core 0.3.1, PM/RE 0.1.3, Publishing 0.12.0 unchanged; 26 retained/new identities.

## Acquire and authenticate

Use independently reviewed SHA-256 anchors from the release review for all four delivery files. The adjacent SHA256SUMS is a reference copy, not independent trust. Define absolute reviewed roles: PROJECT, RELEASE, STORE, CONTROL, DOCS, GRANT, PLAN, BACKUP, REHEARSAL, DIST_SOURCE. Keep the target quiescent; external roles must be disjoint and protected, control owner-only 0700 on the same filesystem as the target, backup and rehearsal destinations absent with owner-only 0700 parents. Do not use the target's unverified Manager executable.

```sh
umask 077
mkdir -m 700 "$STORE" "$CONTROL"
git init --bare --template= "$STORE/repository"
git --git-dir="$STORE/repository" fetch --no-tags --no-write-fetch-head "$DIST_SOURCE" 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d
printf '%s\n' '{"commit":"750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d"}' > "$STORE/git-pin.json"
python -I -B "$RELEASE/git_distribution.py" --repository "$STORE/repository" \
  --commit 750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d \
  --registry-sha256 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc \
  --catalog-sha256 26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c
boot() {
  python -I -B "$RELEASE/bootstrap_launch.py" --project "$PROJECT" \
    --control "$CONTROL" --store "$STORE" --verifier "$RELEASE/git_distribution.py" \
    --trust-file "$RELEASE/trust.json" \
    --trust-sha256 b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59 "$@"
}
```

## Discovery before approval

```sh
boot git-discover
```

Review classification, HEAD, branch, changes and conflicts, plus full route-specific
Context/managed state, ignored files, path collisions and independent trust.
The discovery command alone is not installation readiness or authorization.
A verified-safe dirty state admits unrelated regular-file changes including
staged, partially staged, unstaged and untracked files; .serena is not special.
Never auto-ignore, stage or delete unrelated files. Existing dirty shared
paths, instructions, Context, root Git policy files, unmerged/pending Git,
unsafe links, external Git metadata, configured filters/fsmonitor, unsupported
index flags/types or unknown state block. Existing clean Git policy bytes
may receive exact approved additions only; rehearsal checks unrelated ignore
classification. Present observed exceptions before Human selection.

## Fresh or clone setup

After explicit bounded scope approval, prepare reviewed minimum Context and
grant. Fresh grant has mode, shared, personal, stageShared keys; clone grant
has personal only. See the retained [V5 grant examples](../ins-v5/README.md)
for shape, not historical release pins. Preserve existing Git index/worktree
and any unchanged existing Context; no pre-existing personal workspace
admission in fresh/clone. Non-Git fresh mode is supported without staging.

```sh
boot setup-backup --backup "$BACKUP" --rehearsal "$REHEARSAL"
boot fresh-plan --docs "$DOCS" --grant "$GRANT" --backup "$BACKUP" --rehearsal "$REHEARSAL" > "$PLAN"
# Verify actual exact planDigest and every effect against the reviewed grant.
boot fresh-apply --plan "$PLAN" --approve "$DIGEST"
# Alternative: clone route, using its own new protected backup/control roles
# boot clone-plan --grant "$GRANT" --backup "$BACKUP" --rehearsal "$REHEARSAL" > "$PLAN"
# boot clone-apply --plan "$PLAN" --approve "$DIGEST"
```

Full same-host backup includes Git index/object database; rehearsal verifies
bytes/modes and exact Git state. Staging changes only requested shared entries,
preserves original unrelated index entries/status, and checks managed bytes.
When staging is not requested, index bytes must be identical. No automatic
commit, stash, reset, clean or push. No automatic activation beyond explicitly
selected installed Domain allowlist. New local release store is
`.framework/manager/releases/fixture`.

## Exact existing Manager upgrade

V4 0.12.1, V5 0.13.0 or V6 0.14.0 to V7 0.15.0 only. Independently verify old
trust, old release store and installed shared bytes; protect existing personal
configuration and all other components. Dirty state is admitted only if
unrelated. Upgrade backup excludes volatile .workspace except config per
DEC-073, retains all Git data, and requires protected full restore rehearsal.
Use reviewed OLD_TRUST, OLD_SHA, OLD_STORE paths, new protected backup,
rehearsal and control. Do not edit, stage or run another writer between gates.

```sh
up() {
  op="$1"; shift
  boot "$op" --source-trust-file "$OLD_TRUST" --source-trust-sha256 "$OLD_SHA" \
    --source-store "$OLD_STORE" --backup "$BACKUP" --rehearsal "$REHEARSAL" "$@"
}
up upgrade-backup
up upgrade-plan > "$PLAN"
# Verify actual digest, root, Git state, six Manager-related actions and scope.
up upgrade-apply --plan "$PLAN" --approve "$DIGEST"
```

Old store remains intact, old Manager/verifier trees are retired externally.
Upgrade does not stage Git. Independently check installed status, then stage
only exact approved shared changes, excluding local stores; compare original
unrelated index entries/status and verify git-check. Do not commit unrelated
staged work as part of an adoption commit. After shared changes are committed,
exact already-adopted target may return no-op even if unrelated dirt remains.

For installed status or git-check use the independently authenticated launcher:

```sh
python -I -B "$RELEASE/trusted_launch.py" --project "$PROJECT" \
  --store "$PROJECT/.framework/manager/releases/upgrade-0.15.0" \
  --trust-file "$RELEASE/trust.json" \
  --trust-sha256 b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59 status
```

Use store fixture for fresh/clone instead. If personal config is absent,
setup-required remains valid and Domain work requires explicit selection.

## Recovery boundaries

For interrupted upgrade, preserve control, journal, marker, plan, backup and
rehearsal. Use only exact recognized-state rollback/reconciliation under
authorized recovery scope:
```sh
up upgrade-recover-plan --plan "$PLAN" > "$RECOVERY"
up upgrade-recover --plan "$PLAN" --recovery "$RECOVERY" --approve "$RECOVERY_DIGEST"
```
The dirty V6-to-V7 injected-interruption test preserved raw Git index and all
unrelated file bytes/status. Fresh/clone interruptions retain evidence and
admit inspection only (`inspect-interruption`); no blind retry or general
automatic rollback. Unknown states stop. Backup is same-host, not physically
independent. No guarantee for arbitrary concurrent/hostile writers, exhaustive
power-loss, Windows, browser, cross-host or general component migrations.
