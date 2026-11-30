# Installed Document Publishing — 0.10.0 local draft pilot

Shared infrastructure, not a Domain Module. Explicitly select through trusted Manager 0.3.0 with compatible Core 0.2.x. Install copies declared files only into .framework/infrastructure/document-publishing/. Manager status verifies payload identity, not runnable dependencies or domain work. Use installed scripts, mapping and defaults; never mix latest upstream. No implicit installation, updates, migrations, source edits or publishing. No PM/RE dependency; inputs are selected record contracts, not installed-module requirements.

## Runtime, outside managed payload

Use an authorized isolated Python 3.13 environment outside .framework/infrastructure/ and installed requirements.txt (exact dependency versions, not hash locked). Do not create bytecode or node_modules in managed payload: always run Python with -B. Manager does not invoke pip/npm or scripts. Optional diagrams: Node 24 and trusted local Chrome/Edge with the pinned Mermaid/Puppeteer lock. Provision a separate trusted directory outside managed payload with exact copies of diagram-runtime/package.json, package-lock.json, render.mjs; run npm ci --ignore-scripts --no-audit --no-fund there only after approval. Set AISDF_DIAGRAM_RUNTIME to its absolute path in the operator environment. External renderer/package/lock bytes must match installed copies; package versions checked. This is not complete dependency integrity or security verification. No scripts/config from records may select runtime. No automatic download. Without optional runtime, diagrams are pending and required output verification incomplete.

Run runtime_check.py with the chosen Python -B before publication; reports Python dependency versions and optional diagram availability, not browser rendering acceptance. Runtime is not pinned into Manager lock yet, so verify actual environment each time. Node version range is declared for operator verification; availability check alone does not prove version compliance.

## Workflow

Read Core and selected installed Domain instructions if present. Validate actual source against accepted artifact specifications (PM/RE 0.4.0), explicit root ID, mapping 0.2.0, documents-root-v1 and effective profile. Only five supported draft recipes; no full schema, approved/issued output or migration.

Windows CMD example from consuming Project root (replace interpreter path with authorized environment):

```bat
set PUB=.framework\infrastructure\document-publishing
C:\path\to\venv\Scripts\python.exe -B "%PUB%\runtime_check.py"
C:\path\to\venv\Scripts\python.exe -B "%PUB%\publish.py" validate --records documents/markdown/project-management/records --mapping "%PUB%/mappings/compositions.json" --output documents --recipe pm-project-plan --root PLN-001
```

After explicit output authorization replace validate with publish; use status to check freshness. publish-all/status-all omit recipe and select a single PLN/SRS root. RE root uses documents/markdown/requirement-engineering/records and recipe re-specification or re-requirement-register. Add --override .framework/templates/style-override.json only when authorized; same selection for validate/publish/status/index. --output identifies documents/, not generated/. Use index --output documents for catalogue refresh; supply same style selection. No automatic config discovery. Never create source records from examples or rewrite generated history. If unavailable/failed, report pending/stale, preserve prior generation and investigate. Exit 0 is draft data verification/validation or portal refresh, not Human approval; 2 incomplete/stale, 1 blocked/failed.

## Upgrade boundary

0.9.0 first installable candidate; 0.10.0 declares directFrom 0.9.0 with unchanged input/runtime contracts and no data migration. Manager 0.3.0 supports scoped recoverable update; see Manager guide. Previous standalone exports can be inspected using supported layout/manifest readers; no automatic adoption/migration. Manager does not regenerate outputs or modify style override on install. Preserve canonical records and histories; no real adoption before approved scope and relevant ARC-008 gates.
