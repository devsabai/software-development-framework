"""Source-only DRE overlay on the DEC-071 reviewed composition.

Produces two component candidate trees for disposable tests. Not a release
builder: V3 verifier/Manager trust profiles still require a versioned change.
Preserve old component descriptors, tags and actual installation.
"""
import json
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location("dre_base_mfm_compose", HERE.parent / "mfm/compose.py")
mfm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mfm)


def replace(raw, before, after):
    return mfm.replace(raw, before, after)


def publishing():
    files = mfm.component("document-publishing")
    files["renderer_service.py"] = mfm.source_bytes(HERE / "renderer_service.py")
    desc = json.loads(files["publishing.json"])
    desc["version"] = "0.12.0"
    desc["update"] = {"directFrom": ["0.11.2"], "migrations": []}
    # Keep the existing runtime descriptor shape: optionalDiagrams is Node.
    files["model.py"] = replace(files["model.py"], 'VERSION = "0.11.2"', 'VERSION = "0.12.0"')
    n = files["narrative.py"]
    n = replace(n, "def make(ir,p):", "def _node_make(ir,p):")
    n = replace(n, "\ndef restore(ir, manifest):", """
def make(ir,p):
    from renderer_service import render
    return render(ir,p,blocks=blocks,allowed=allowed,sha=sha,node_adapter=_node_make)


def restore(ir, manifest):""")
    files["narrative.py"] = n
    p = files["publish.py"]
    p = replace(p, "from narrative import make, restore, blocks, DIAGRAM_ENGINE",
                "from narrative import make, restore, blocks\nfrom renderer_service import provenance, select, RENDERERS")
    p = replace(p, '"profileHash":digest(p),"generatorVersion":VERSION}',
                '"profileHash":digest(p),"generatorVersion":VERSION,"rendererProvenance":provenance()}')
    p = replace(p, '"diagramEngine":DIAGRAM_ENGINE,"browserVersion":view["browserVersion"],"diagrams":view["diagrams"],',
                '"diagramEngine":view["rendererProvenance"]["engine"],"rendererProvenance":view["rendererProvenance"],\n                  "browserVersion":view["browserVersion"],"diagrams":view["diagrams"],')
    p = replace(p, 'view=restore(ir,old)', 'require(old.get("rendererProvenance")==provenance(),"Renderer provenance differs")\n        view=restore(ir,old)')
    p = replace(p, 'a.add_argument("--recipe"); a.add_argument("--root")',
                'a.add_argument("--recipe"); a.add_argument("--root")\n    a.add_argument("--diagram-renderer",choices=RENDERERS,default="python",help="Explicit optional backend; no fallback")')
    p = replace(p, "args=a.parse_args()\n    style=", "args=a.parse_args()\n    select(args.diagram_renderer)\n    style=")
    p = replace(p, '"id":"mermaid-render"', '"id":"diagram-render"')
    files["publish.py"] = p
    check = files["runtime_check.py"]
    check = replace(check, "def inspect():", "def inspect(renderer=\"python\"):\n    from renderer_service import RENDERERS\n    if renderer not in RENDERERS: raise ValueError(\"Unknown diagram renderer\")")
    check = replace(check, 'if all(c["status"]=="pass" for c in checks):',
                    'if renderer=="python":\n        diagrams.update(status="deferred",renderer="python",note="Python drawing engine deferred until real use; no Node probe")\n    elif all(c["status"]=="pass" for c in checks):')
    check = replace(check, 'result=inspect()', 'import argparse\n    parser=argparse.ArgumentParser()\n    parser.add_argument("--diagram-renderer",choices=("python","nodejs"),default="python")\n    result=inspect(parser.parse_args().diagram_renderer)')
    files["runtime_check.py"] = check
    files["INSTALLED.md"] += b"\n## Renderer selection (DEC-072 candidate)\n\nDefault Python backend does not render diagrams yet; pending diagrams block promotion. Select --diagram-renderer nodejs explicitly when the independently prepared optional Node runtime is authorized. No fallback, automatic install or browser bypass. Canonical syntax stays unchanged. Python drawing capability is added when required by real use.\n"
    desc["payload"] = sorted(files)
    files["publishing.json"] = mfm.canonical(desc)
    return files


def manager_inventory():
    # This is an inventory integration candidate, not a runnable new Manager
    # release. Do not change its version/identity to imply a trusted release.
    files = mfm.component("manager")
    files["node_inventory.py"] = mfm.source_bytes(HERE / "node_inventory.py")
    raw = files["migration_operator.py"]
    start = raw.index(b"def inventory(project, *, marker=False):")
    end = raw.index(b"\ndef _preserved(snapshot):", start)
    raw = raw[:start] + b"from node_inventory import inventory\n\n" + raw[end:]
    files["migration_operator.py"] = raw
    # Keep original versioned descriptor out of this non-release overlay.
    del files["manager.json"]
    return files


def compose(destination):
    dest = Path(destination).absolute()
    mfm.require(dest.parent.is_dir() and not dest.exists() and dest != ROOT and
                ROOT not in dest.parents and dest not in ROOT.parents,
                "New disposable composition outside source Project required")
    dest.mkdir()
    for folder, files in (("publishing", publishing()), ("manager-inventory", manager_inventory())):
        for n, raw in files.items():
            p = dest / folder / n
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("xb") as f:
                f.write(raw)
    return dest
