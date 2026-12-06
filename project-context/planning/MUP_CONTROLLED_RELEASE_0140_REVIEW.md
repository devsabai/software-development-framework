# MUP-07 — Controlled Local V6 release review

DEC-073 Owner-approved scope: exact independent Manager-only V4/V5 → V6, bounded
grant with AI verification of actual digest, protected same-host full backup
excluding volatile workspace but retaining personal config, Linux acceptance,
release/commit/push and actual AISDF adoption. No change to other Components,
personal setup or historical release identities. Actual adoption and remote
readback are separately observed evidence, not implied by this release review.

## Exact identities

| Item | Value |
|---|---|
| Manager | 0.14.0 |
| Source commit | a128fcbbf061026e51b4e39055fcae7146cc20af |
| Distribution commit | fb4a20b4546fce76c0308a20a076749e772a2d92 |
| Distribution tree | 02d8f4c180419e0c719fe00ed76e699d908cd2e3 |
| Previous V5 distribution | 11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2 |
| Annotated tag object | f4506cd095b778d7e728ad2a073b27aab702a937 |
| Registry SHA-256 | 0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc |
| Catalogue SHA-256 | 99637259998cf7f30e37fdb94c4c06abf7f4f776826fd14a1cc4718844414ede |
| Manager manifest SHA-256 | cb122724eea30b31881fbdd5eec26de841eb3cbb38f5cfe4288329ede41c12fa |
| Manager payload digest | 978fc5fae5181e97ce55168890be4d1167735f68513abf3255a2659014fa834f |
| Independent trust SHA-256 | 8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a |
| Verifier SHA-256 | ca46194d2059cffb91345bd5dbe2ca64167581e26b8bf26504e71922dbfbcab6 |
| Bootstrap launcher SHA-256 | 45b506a54f3693bc1a70e127048302b94d6f5d6aea255f29c9d072a284026c8d |
| Installed launcher SHA-256 | 504e2bc27fcbb3753945e215bb270f3db38240db92bf457d0359f760e5c9ae75 |

The independent V6 verifier authenticated 444 distribution files, 25 release
identities and 28 Manager payload files. Every V5 identity (including retained
V4 identities) was compared byte-for-byte. The registry is unchanged; the
historical V5 catalogue is retained under history/v5/distribution.json.
Core 0.3.1, PM/RE 0.1.3 and Publishing 0.12.0 are unchanged.
No artifact/schema/layout migration for these components; T06–08 do not apply
to this exact Manager-only transition, not a closure of historical gaps.
See [exact delivery files](../../releases/mup-v6/README.md).

## Focused controlled Linux acceptance

| Check | Result |
|---|---|
| test_mup_candidate.py | 6 passed; actual V4/V5 retention plus synthetic negative contract checks |
| Exact V4 upgrade | 1 passed (88.822 s); absent personal state, wrong approval, source/backup drift, Git stage verification and no-op |
| Exact V5 upgrade | 1 passed (123.214 s); configured personal state preserved |
| Exact interruption and verified rollback | 1 passed (64.423 s); injected config-retirement boundary, marker blocks ordinary operator, V4 state and Git check restored |
| Exact V6 fresh/clone and Context-only | 2 passed (101.009 s) |
| test_install_session_candidate.py | 8 passed (75.194 s) |
| Supplemental exact V6 invalid independent trust | Rejected before target/control writes |

Total 19 focused test methods, 0 final failures/skips, plus supplemental
invalid-trust check. Not a full combined suite or production/platform
acceptance. The first V5 tool attempt was unverified; subsequent protected log
and exit artifact established a pass. The wrapper duplicate attempt was
blocked by exclusive log creation; no result inferred from that error.
Protected evidence root: /home/sarankon/serena/aisdf-mup-0140-20261206.
Log SHA-256 (exit 0 read back):
- v5-r1.log: 04639c8ad883279d6c6931a8467268a32f860b693934e3ac31157717b7cc9bc9
- recovery-r1.log: 752ca6eaa0de5586977c4deaa03177499ba25ba972052cd775a465be9c9e2db9
- fresh-clone-r1.log: f64661e10eeb4991a72d8b0f95f1494df0029b9933271bbb41a180f61ffe17bc
- ins-regression.log: 9109c44404ebf266d5448cb0c5bf446ee5db6e1b68358f9e8bdc1293120fe102

## Scope and limitations

Use the authenticated V6 external bootstrap and independently verified old trust.
Only existing clean standalone Git Framework installations with exact V4/V5
Manager identity and verified required Context, no pending operation and valid
or absent personal setup are admitted. Full protected same-host backup and
restore rehearsal required; no separate disk guarantee. Exact affected path
list, digest and root identities bind plan. Marker and journal preserve pending
state; old version trees retired, old local store retained. Upgrade does not
stage Git; independent status and exact shared Git staging/review are required.
Rollback is bounded to recognized states, not a downgrade or a general recovery
operation. Interruption test covers one injected boundary, not all crash,
power-loss, concurrent/hostile writer or filesystem failure scenarios. Windows,
cross-host/browser and real external adoption remain outside this acceptance.
Python drawing engine remains deferred. Actual AISDF install and remote readback
still pending at this release gate. No GitHub Release object implied.
