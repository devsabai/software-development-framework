"""Local resource preparation for disposable regression fixtures only."""
import hashlib
import json
from pathlib import Path
import shutil


def prepare_operator(project, manager):
    home=project/".framework-manager"
    version=json.loads((manager.parent/"manager.json").read_bytes())["version"]
    if version not in ("0.10.0","0.11.0"):
        return manager, None
    operator=home/"bin"/version
    if not operator.exists():
        shutil.copytree(manager.parent,operator,ignore=shutil.ignore_patterns("__pycache__"))
    recovery=home/"recovery"
    recovery.mkdir(parents=True,exist_ok=True)
    return operator/"pilot.py",recovery


def stage(project,source,role):
    """Copy an explicitly selected fixture into its local role once; do not mask drift."""
    source=Path(source).absolute()
    root=project/".framework-manager"/role
    if root in source.parents:
        return source
    root.mkdir(parents=True,exist_ok=True)
    destination=root/(hashlib.sha256(str(source).encode()).hexdigest()[:16]+"-"+source.name)
    if not destination.exists():
        shutil.copytree(source,destination,symlinks=True)
    return destination


def local_args(project,args):
    args=list(args)
    for i,arg in enumerate(args[:-1]):
        if arg in ("--package","--registry-store"):
            args[i+1]=stage(project,args[i+1],"packages" if arg=="--package" else "releases")
    return args
