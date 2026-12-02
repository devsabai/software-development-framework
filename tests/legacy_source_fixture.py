"""Pinned legacy source fixtures, separate from released-package verification."""
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
REVISION="8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8"

def stage_legacy(destination, component):
    if component == "core":
        path, descriptor = "core", "core.json"
    elif component == "publishing":
        path, descriptor = "publishing", "publishing.json"
    elif component in ("project-management", "requirement-engineering"):
        path, descriptor = "modules/"+component, "module.json"
    else:
        raise ValueError("Unknown legacy fixture component")
    def blob(name):
        return subprocess.check_output(["git","show",REVISION+":"+path+"/"+name], cwd=ROOT)
    manifest=json.loads(blob(descriptor))
    destination=Path(destination)
    destination.mkdir(parents=True,exist_ok=False)
    for name in manifest["payload"]:
        p=destination/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(blob(name))
    return destination
