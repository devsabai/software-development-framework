"""Deterministic DEC-071 versioned source candidate composition.

Reads the existing source inventories and explicit MFM source additions. Writes
only a new candidate directory, not installed state or release registry/tags.
The actual source commit and independent review of the output are required for
a future release. Never substitute these working bytes for historical releases.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SPECS = {
    "core": ("core", "core.json", "0.3.0", "0.3.1"),
    "project-management": ("modules/project-management", "module.json", "0.1.2", "0.1.3"),
    "requirement-engineering": ("modules/requirement-engineering", "module.json", "0.1.2", "0.1.3"),
    "document-publishing": ("publishing", "publishing.json", "0.11.1", "0.11.2"),
    "manager": ("manager", "manager.json", "0.11.0", "0.12.0"),
}
ACTIVATION = {"schemaVersion": "0.1.0", "scope": "workspace",
              "config": ".workspace/config/framework.json",
              "entryPoint": "MODULE_ACTIVATION.md"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def source_bytes(path):
    path = Path(path).absolute()
    for p in (path, *path.parents):
        require(not p.is_symlink(), "Symlink in source path")
    raw = path.read_bytes()
    raw.decode("utf-8")
    require(b"\r" not in raw and b"\x00" not in raw and not raw.startswith(b"\xef\xbb\xbf"),
            "Source payload must be explicit LF UTF-8: " + str(path))
    return raw


def replace(raw, before, after):
    before, after = before.encode(), after.encode()
    require(raw.count(before) == 1, "Source changed; review composition rule: " + before.decode())
    return raw.replace(before, after, 1)


def path_guidance(raw):
    for old, new in (
        (".framework/core/", ".framework/installed/core/"),
        (".framework/modules/", ".framework/installed/modules/"),
        (".framework/infrastructure/", ".framework/installed/infrastructure/"),
        (".framework/manifest.json", ".framework/installed/manifest.json"),
        (".framework/framework.lock.json", ".framework/installed/framework.lock.json"),
    ):
        raw = raw.replace(old.encode(), new.encode())
    return raw


def _manager_helpers(files):
    # New operator reuses only explicit helper profiles; do not expose the
    # legacy mutating CLI from the new-layout package.
    raw = files["pilot.py"]
    raw = replace(raw, 'VERSION = "0.11.0"', 'VERSION = "0.12.0"')
    raw = replace(raw, '("update", "projectContext"))', '("update", "projectContext", "moduleActivation"))')
    raw = replace(raw, 'catalog.get("schema")=="git-distribution-v2"',
                  'catalog.get("schema") in ("git-distribution-v2", "git-distribution-v3")')
    raw = replace(raw, 'sys.exit(main())',
                  'sys.exit("Legacy CLI disabled in Manager 0.12.0; use mfm_operator.py")')
    files["pilot.py"] = raw
    gate = files["context_gate.py"]
    gate = replace(gate, 'REQUIRED_VERSION = "0.3.0"',
                   'REQUIRED_VERSIONS = {"0.3.0", "0.3.1"}')
    gate = replace(gate, 'version==REQUIRED_VERSION and descriptor.get("projectContext")==PROFILE,',
                   'version in REQUIRED_VERSIONS and descriptor.get("projectContext")==PROFILE and\n'
                   '                   (descriptor.get("moduleActivation")=='+repr(ACTIVATION)+
                   ' if version=="0.3.1" else "moduleActivation" not in descriptor),')
    gate = replace(gate, 'return version==REQUIRED_VERSION or comps.get("core",{}).get("version")==REQUIRED_VERSION',
                   'return version in REQUIRED_VERSIONS or comps.get("core",{}).get("version") in REQUIRED_VERSIONS')
    gate = replace(gate, 'core_entry["version"]==REQUIRED_VERSION', 'core_entry["version"] in REQUIRED_VERSIONS')
    files["context_gate.py"] = gate
    trust = files["context_trust.py"]
    trust = replace(trust, 'CORE_VERSION = "0.3.0"', 'CORE_VERSIONS = {"0.3.0", "0.3.1"}')
    trust = replace(trust, 'version == CORE_VERSION', 'version in CORE_VERSIONS')
    trust = replace(trust, '("update",))', '("update", "moduleActivation"))')
    trust = replace(trust, 'descriptor["version"] == CORE_VERSION and',
                    'descriptor["version"] == version and\n'
                    '                   (descriptor.get("moduleActivation")=='+repr(ACTIVATION)+
                    ' if version=="0.3.1" else "moduleActivation" not in descriptor) and')
    files["context_trust.py"] = trust
    ops = files["context_operations.py"]
    ops = replace(ops, '".framework-manager" not in\n                      {part.casefold() for part in v.path_segments(path)}',
                  'not ({".framework-manager", ".workspace"} &\n'
                  '                           {part.casefold() for part in v.path_segments(path)}) and\n'
                  '                      not path.casefold().startswith(".framework/")')
    files["context_operations.py"] = ops


def component(cid):
    folder, descriptor, old, new = SPECS[cid]
    source = ROOT / folder
    desc = json.loads(source_bytes(source / descriptor))
    require(desc["id"] == cid and desc["version"] == old, "Unexpected baseline version")
    files = {n: source_bytes(source / n) for n in desc["payload"]}
    desc["version"] = new
    if cid != "manager":
        desc["update"] = {"directFrom": [old], "migrations": []}
    if cid in ("project-management", "requirement-engineering", "document-publishing"):
        # The candidate is intentionally narrow: only the new Core has the
        # mandatory activation contract; historical readers remain historical.
        desc["compatibility"]["core"] = ">=0.3.1 <0.3.2"
    if cid == "core":
        desc["moduleActivation"] = dict(ACTIVATION)
        files["module_activation.py"] = source_bytes(HERE / "module_activation.py")
        files["MODULE_ACTIVATION.md"] = (
            "# Personal Module Activation — Core 0.3.1 candidate\n\n"
            "After exact trusted Manager/Context/recovery validation, use the Manager personal setup "
            "and session gate. Read only selected enabled Domain entry points. Missing, invalid or "
            "stale local allowlist blocks Domain execution. No auto-enable, cross-domain writes or "
            "access-control claim. Recheck before writes/resume. Core and Context remain mandatory; "
            "Publishing is separately authorized. Personal preferences live only in ignored "
            ".workspace/config/framework.json. The workspace is disposable; its deletion resets "
            "preferences, not shared installation or recovery.\n").encode()
        files["README.md"] = path_guidance(files["README.md"]).replace(b"0.3.0 development candidate", b"0.3.1 development candidate")
        files["README.md"] += b"\n## Mandatory Domain gate\n\nRead [MODULE_ACTIVATION.md](MODULE_ACTIVATION.md). Use the verified Manager session result before loading Domain instructions.\n"
        files["AGENT_WORKSPACE.md"] += b"\nPersonal settings in config/ persist by convention across sessions, but are disposable with the workspace. Re-create only through explicit personal setup. No recovery or trust anchors live here.\n"
    elif cid == "manager":
        _manager_helpers(files)
        desc["helper"] = "mfm_operator.py"
        for n in ("module_activation.py", "shared_installation.py", "layout_transaction.py",
                  "shared_workflow.py", "mfm_operator.py", "shared_installation_gitignore.txt",
                  "fresh_setup.py", "transition_rehearsal.py", "migration_operator.py"):
            files[n] = source_bytes(HERE / n)
        files["README.md"] = (
            "# Manager 0.12.0 source candidate\n\n"
            "Use mfm_operator.py for the explicit shared layout, personal activation and recovery "
            "workflow. The legacy pilot.py CLI is disabled; its verified helper code is used internally. "
            "Use an independently authenticated launcher; installed-project scope permits status, Git review, session and approved personal setup only. Shared mutation remains disposable-only. Independently approve "
            "exact operator, verifier, registry and distribution identities before any operation. "
            "See the Core activation rules and the documented release/adoption gates.\n").encode()
    elif cid == "document-publishing":
        files["shared_output_review.py"] = source_bytes(HERE / "shared_output_review.py")
        files["model.py"] = replace(files["model.py"], 'VERSION = "0.11.0"', 'VERSION = "0.11.2"')
        files["INSTALLED.md"] = path_guidance(files["INSTALLED.md"]).replace(b"0.11.1 local draft pilot candidate", b"0.11.2 local draft pilot candidate")
        files["INSTALLED.md"] = files["INSTALLED.md"].replace(b">=0.2.2 <0.3.1", b">=0.3.1 <0.3.2")
        files["INSTALLED.md"] += b"\nReview shared current outputs, retained history, portal and Git index with shared_output_review.py before Human-authorized publication. No automatic Git operation or issued approval.\n"
    else:
        files["AI.md"] = path_guidance(files["AI.md"])
        files["AI.md"] += b"\nBefore this Domain workflow, require current verified Manager session selection of this enabled Domain. Do not enable another Domain or bypass the personal allowlist.\n"
        files["CHANGELOG.md"] += ("\n## "+new+" — DEC-071 source candidate\n\n"
                                  "Core 0.3.1 compatibility and mandatory personal activation gate; "
                                  "existing artifact contract retained.\n").encode()
    desc["payload"] = sorted(files)
    files[descriptor] = canonical(desc)
    return files


def verifier_bytes():
    original = source_bytes(ROOT / "releases/git_distribution.py")
    require(hashlib.sha256(original).hexdigest() ==
            "f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12",
            "Frozen V2 verifier source changed")
    marker = b'\nif __name__=="__main__":'
    require(original.count(marker) == 1, "V2 CLI marker changed")
    return original.split(marker)[0] + b"\n\n" + source_bytes(HERE / "distribution_v3_fragment.py")


def compose(destination):
    destination = Path(destination).absolute()
    require(not destination.exists() and destination.parent.is_dir(), "New composition root required")
    require(destination != ROOT and destination not in ROOT.parents,
            "Cannot compose over source Project")
    if ROOT in destination.parents:
        require((ROOT / ".workspace/work") in destination.parents,
                "Composition within Project must be ignored work space")
    destination.mkdir()
    inventory = {}
    for cid, (folder, _, _, version) in SPECS.items():
        files = component(cid)
        inventory[cid] = {"version": version, "files": {}}
        for n, raw in sorted(files.items()):
            p = destination / folder / n
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("xb") as f:
                f.write(raw)
            inventory[cid]["files"][n] = hashlib.sha256(raw).hexdigest()
    p = destination / "releases/git_distribution.py"
    p.parent.mkdir()
    p.write_bytes(verifier_bytes())
    return {"components": inventory, "verifierSha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            "scope": "source-candidate-not-release"}
