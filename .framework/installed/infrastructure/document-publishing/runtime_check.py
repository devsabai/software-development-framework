"""Read-only runtime capability check; does not install or execute renderer."""
import json
from importlib.metadata import version, PackageNotFoundError
from pathlib import Path
import sys
import shutil
import subprocess
from model import safe, read, sha
import os

ROOT=Path(__file__).parent

def diagram_runtime(default):
    # Explicit operator-controlled path, never selected from a document or profile.
    root=safe(os.environ.get("AISDF_DIAGRAM_RUNTIME") or default)
    if root!=safe(default):
        for name in ("render.mjs","package.json","package-lock.json"):
            if sha(read(root/name))!=sha(read(safe(default)/name)):
                raise ValueError("External diagram runtime payload differs: "+name)
    for name,expected in (("mermaid","12.3.0"),("puppeteer-core","25.19.0")):
        data=json.loads(read(root/"node_modules"/name/"package.json").decode("utf-8"))
        if data.get("version")!=expected:
            raise ValueError("Diagram package version differs: "+name)
    return root

def python_checks():
    checks=[]
    def add(name,ok,actual):
        checks.append({"id":name,"status":"pass" if ok else "fail","actual":actual})
    add("python",sys.version_info[:2]==(3,13),sys.version.split()[0])
    for line in (ROOT/"requirements.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        name,expected=line.split("==")
        try: actual=version(name)
        except PackageNotFoundError: actual=None
        add(name,actual==expected,actual)
    return checks


def inspect(renderer="python"):
    from renderer_service import RENDERERS
    if renderer not in RENDERERS: raise ValueError("Unknown diagram renderer")
    checks=python_checks()
    diagrams={"status":"not-run","note":"Optional; package metadata and browser paths only, not a rendering or security check"}
    if renderer=="python":
        diagrams.update(status="deferred",renderer="python",note="Python drawing engine deferred until real use; no Node probe")
    elif all(c["status"]=="pass" for c in checks):
        try:
            from narrative import browser_path
            root=diagram_runtime(ROOT/"diagram-runtime")
            node=shutil.which("node"); browser=browser_path()
            node_version=subprocess.run([node,"--version"],capture_output=True,text=True,check=True,timeout=10).stdout.strip() if node else None
            node_ok=bool(node_version and node_version.startswith("v24."))
            diagrams.update(status="unverified" if node_ok and browser else "unavailable",path=str(root),node=node,nodeVersion=node_version,browser=browser)
        except (OSError,ValueError,RuntimeError) as e:
            diagrams.update(status="unavailable",reason=str(e))
        except Exception as e:
            diagrams.update(status="unavailable",reason=type(e).__name__)
    ok=all(c["status"]=="pass" for c in checks)
    return {"status":"python-dependencies-present" if ok else "runtime-blocked","checks":checks,"diagrams":diagrams}

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--diagram-renderer",choices=("python","nodejs"),default="python")
    result=inspect(parser.parse_args().diagram_renderer)
    print(json.dumps(result,indent=2))
    sys.exit(0 if result["status"]=="python-dependencies-present" else 2)
