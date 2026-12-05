# Installed Document Publishing — 0.12.0 local draft pilot candidate

Shared infrastructure, not a Domain Module. Explicitly select through trusted compatible Manager; candidate Core range >=0.3.1 <0.3.2. Verify exact released endpoints separately. Install copies declared files only into .framework/installed/infrastructure/document-publishing/. Manager status verifies payload identity, not runnable dependencies or domain work. Use installed scripts, mapping and defaults; never mix latest upstream. No implicit installation, updates, migrations, source edits or publishing. No PM/RE dependency; inputs are selected record contracts, not installed-module requirements.

## Runtime, outside managed payload

Use an authorized isolated Python 3.13 environment outside .framework/installed/infrastructure/ and installed requirements.txt (exact dependency versions, not hash locked). Do not create bytecode or node_modules in managed payload: always run Python with -B. Manager does not invoke pip/npm or scripts. Optional diagrams: Node 24 and trusted local Chrome/Edge with the pinned Mermaid/Puppeteer lock. Provision a separate trusted directory outside managed payload with exact copies of diagram-runtime/package.json, package-lock.json, render.mjs; run npm ci --ignore-scripts --no-audit --no-fund there only after approval. Set AISDF_DIAGRAM_RUNTIME to its absolute path in the operator environment. External renderer/package/lock bytes must match installed copies; package versions checked. This is not complete dependency integrity or security verification. No scripts/config from records may select runtime. No automatic download. Without optional runtime, selected required diagrams cannot verify; no incomplete generation is promoted. Recipes without promoted diagrams can still publish.

Run runtime_check.py with the chosen Python -B before publication; reports Python dependency versions and optional diagram availability, not browser rendering acceptance. Manager update preflight uses the selected Manager interpreter (run plan/apply with the authorized Publishing environment) and binds executable hash/version and dependency version metadata to approval. Fresh install remains payload-only. Publisher rechecks Python and dependencies before publication and Node 24 before rendering. Runtime is not fully pinned into lock and metadata checks do not establish package integrity; verify actual environment each time. Required diagram success is a separate publication gate.

## Workflow

Read actual installed Core and selected installed Domain instructions if present. For Context-required Core, verify trusted Manager readiness and load authorized relevant Project Context under its installed contract before publication planning or writes; Context is not a replacement for canonical source records or a publishing authorization. Validate actual source against accepted artifact specifications (PM/RE 0.4.0), explicit root ID, mapping 0.2.0, documents-root-v1 and effective profile. Only five supported draft recipes; no full schema, approved/issued output or migration.

Windows CMD example from consuming Project root (replace interpreter path with authorized environment):

```bat
set PUB=.framework\infrastructure\document-publishing
C:\path\to\venv\Scripts\python.exe -B "%PUB%\runtime_check.py"
C:\path\to\venv\Scripts\python.exe -B "%PUB%\publish.py" validate --records documents/markdown/project-management/records --mapping "%PUB%/mappings/compositions.json" --output documents --recipe pm-project-plan --root PLN-001
```

After explicit output authorization replace validate with publish; use status to check freshness. publish-all/status-all omit recipe and select a single PLN/SRS root. RE root uses documents/markdown/requirement-engineering/records and recipe re-specification or re-requirement-register. Add --override .framework/templates/style-override.json only when authorized; same selection for validate/publish/status/index. --output identifies documents/, not generated/. Use index --output documents for catalogue refresh; supply same style selection. No automatic config discovery. Never create source records from examples or rewrite generated history. If unavailable/failed, report pending/stale, preserve prior generation and investigate. Exit 0 is draft data verification/validation or portal refresh, not Human approval; 2 incomplete/stale, 1 blocked/failed.

## Upgrade boundary

0.11.1 bridge candidate declares directFrom 0.11.0 with unchanged input/runtime contracts, dependency files, mappings and no data migration. Earlier 0.9.0/0.10.0 to 0.11.0 transitions remain historical. Manager 0.5.0 supports scoped recoverable update and mandatory affected-state restore rehearsal. Failed required rendering returns incomplete-diagram with no new current; previous verified pointer retained. If legacy current is incomplete, regenerate explicitly; no automatic repair. See Manager guide. Previous standalone exports can be inspected using supported layout/manifest readers; no automatic adoption/migration. Manager does not regenerate outputs or modify style override on install. Preserve canonical records and histories; no real adoption before approved scope and relevant ARC-008 gates.

Review shared current outputs, retained history, portal and Git index with shared_output_review.py before Human-authorized publication. No automatic Git operation or issued approval.

## Renderer selection (DEC-072 candidate)

Default Python backend does not render diagrams yet; pending diagrams block promotion. Select --diagram-renderer nodejs explicitly when the independently prepared optional Node runtime is authorized. No fallback, automatic install or browser bypass. Canonical syntax stays unchanged. Python drawing capability is added when required by real use.
