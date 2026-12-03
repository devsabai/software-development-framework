"""Local deterministic helper for approved install/update and scoped migrations.

No remote trust, arbitrary scripts, uninstall, unsupported transitions or power-loss guarantee.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
import uuid

VERSION = "0.6.0"
# The supported operator interface enforces release gates on every replan.
# Imported engine functions are internal to the disposable test harness.
_OPERATOR_RELEASE_GATES = False
CONTRACT_VERSION = "0.1.0"
LEGACY_STATE = "0.1.0"
SHARED_STATE = "0.2.0"
PUBLISHER = "document-publishing"
ID = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
STABLE = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\Z")
SEGMENT = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*\Z")
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {
    f"{p}{n}" for p in ("COM", "LPT") for n in range(1, 10)
}
MANIFEST = "manifest.json"
LOCK = "framework.lock.json"
MARKER = ".operation-in-progress"
AGENT_NAME = "AGENTS.md"
# Frozen, trusted Manager template; source example must match.
AGENT_BYTES = b"# Project Agent Instructions\n\nThis is the tool-neutral entry point for a Project consuming the AI-Assisted Software Development Framework. Use the Project's actual installed Core and selected Component rules; this file is a navigation and collaboration guide, not a grant of authority or a replacement for those rules.\n\n## Start or resume work\n\n- Verify the intended Project root, actual permissions and working directory before any write. Read .framework/manifest.json and .framework/framework.lock.json. Check the installed state through an independently trusted compatible Manager before modifying Project records or managed state.\n- Read .framework/core/README.md and .framework/core/ARTIFACTS.md, then the applicable installed Module AI.md, RULES.md, artifact/process specifications and validation instructions. Read only installed selected Modules. If a path is absent, report it rather than inventing an installation or copying upstream rules.\n- Inspect existing Project instructions, source, context and canonical records. Preserve local rules that are compatible with Core and human-approved scope. Stop on unresolved conflicts, managed drift, pending recovery or inaccessible required evidence.\n- Answer questions in the user's language; inspect actual evidence. For discussion or review, do not edit files unless requested. For authorized work, plan, edit, validate and report. Ask before consequential changes, installations, updates, recovery, publication, destructive work or remote actions. Do not fabricate decisions, approvals or results.\n\n## Manage Framework Components\n\nThe Human may ask in natural language to list installed or available Components, inspect versions, check compatibility, plan an installation/update, apply an approved plan, or inspect/recover an interrupted operation. Use actual Manager and release-tool commands, not simulated results.\n\nManager is an external independently versioned tool, not an installed Domain Module. Locate the Human-approved trusted release checkout, independently reviewed registry anchor, verified release snapshot, extracted Manager and compatible interpreter using the current authorized environment. No mandatory AI provider, plugin, IDE or fixed absolute path. If these are unavailable, request their location or provide manual CLI steps; never fetch or execute untrusted latest code automatically.\n\n| User intent | Operation |\n|---|---|\n| List installed Components, versions or integrity | Read manifest/lock; run Manager status against this Project. |\n| List available Components or exact candidate versions | Read the trusted registry, verify it using the independently trusted anchor and release verifier. Clearly distinguish local candidates from public releases. |\n| Check compatibility / install a selected Component | Verify and extract the exact candidate into external staging; run Manager plan. Core first; optional Components individually selected. |\n| Update a selected Component | Inspect actual installed version, declared transition, applicable release gates and compatibility; verify exact source and target identity; propose Manager plan. |\n| Apply | Show target, exact version, scope, digests, limits, backup/restore evidence and planDigest; require explicit Human approval of that exact plan. Replan on drift. Run status after apply. |\n| Interrupted operation | Stop other writes. Run recover-plan; show observed scope and recovery digest; run recover only after separate explicit approval. Preserve journals and backup evidence. |\n| Remove / downgrade / unsupported migration | Report unsupported; no direct deletion of .framework files or bypass of migration gates. |\n\nManager command shapes (replace placeholders with verified paths and approved digests; use the actual compatible interpreter):\n\n```text\npython -B <trusted-manager>/pilot.py status --project <absolute-project>\npython -B <trusted-manager>/pilot.py plan --project <absolute-project> --package <verified-extracted-package>\npython -B <trusted-manager>/pilot.py apply --project <absolute-project> --package <verified-extracted-package> --approve <approved-planDigest>\npython -B <trusted-manager>/pilot.py recover-plan --project <absolute-project>\npython -B <trusted-manager>/pilot.py recover --project <absolute-project> --approve <approved-recoveryDigest>\n```\n\nThese examples are not permission to apply or recover. Verify commands and supported capabilities against the actual trusted Manager version and release guide. Check exit codes and results; report actual installed state. Never approve your own plan. Never edit manifest, lock, or managed files directly. Core is required; Domain Modules are independent; a cross-domain ID reference does not imply installation or synchronization. No automatic latest, implicit component dependencies, migration or removal. T06/T07/T08 gates remain closed where applicable.\n\n## Project work\n\nUse actual Project-owned context and records; do not automatically seed examples, move existing data or replace local instructions. Keep canonical records distinct from generated documents. If optional Publishing is installed, follow its installed instructions, separately authorize runtime provision and publication, validate source and inspect actual outputs. Report stale or incomplete output; do not claim formal acceptance of a draft.\n\nUse Project-controlled context and handoff records, not assumed chat memory. Report changed files, verified status, tests and limitations, and the next action. Commit, push and release actions require their own authorization.\n"
AGENT_HASH = hashlib.sha256(AGENT_BYTES).hexdigest()


class PilotError(Exception):
    pass


def require(ok, message):
    if not ok:
        raise PilotError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reject_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    safe_chain(path)
    require(path.is_file(), f"Not a regular file: {path}")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_pairs,
                      parse_constant=lambda value: require(False, f"Invalid JSON: {value}"))


def safe_chain(path):
    # Use lexical absolute paths; do not resolve symlinks before checking them.
    for item in reversed((path, *path.parents)):
        try:
            info = item.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and
                not (getattr(info, "st_file_attributes", 0) & 0x400),
                f"Symlink/reparse point not supported: {item}")


def absolute(path):
    result = Path(os.path.abspath(path))
    safe_chain(result)
    return result


def relative_path(value):
    require(isinstance(value, str) and bool(value), "Invalid relative path")
    for segment in value.split("/"):
        require(SEGMENT.fullmatch(segment) and not segment.endswith(".")
                and segment.split(".")[0].upper() not in RESERVED,
                f"Unsafe payload path: {value}")
    return value


def stable(value):
    require(isinstance(value, str) and STABLE.fullmatch(value),
            f"Unsupported version in local pilot (stable x.y.z only): {value}")
    return tuple(map(int, value.split(".")))


def compatible(version, constraint):
    v = stable(version)
    require(isinstance(constraint, str), "Version constraint must be string")
    if STABLE.fullmatch(constraint):
        return version == constraint
    match = re.fullmatch(r">=([^ ]+) <([^ ]+)", constraint)
    require(match is not None, f"Unsupported constraint: {constraint}")
    lo, hi = map(stable, match.groups())
    require(lo < hi, f"Invalid interval: {constraint}")
    return lo <= v < hi


def keys(value, required, optional=()):
    require(isinstance(value, dict), "Expected JSON object")
    require(set(required) <= value.keys() <= set(required) | set(optional),
            f"Missing/unsupported fields: {sorted(set(required)-value.keys())}; "
            f"{sorted(value.keys()-set(required)-set(optional))}")


def identifiers(values, label, nonempty=False):
    require(isinstance(values, list) and (not nonempty or values),
            f"{label} must be a list")
    require(all(isinstance(v, str) and ID.fullmatch(v) for v in values),
            f"Invalid {label}")
    require(len(set(values)) == len(values), f"Duplicate {label}")


def paths(values):
    require(isinstance(values, list) and values, "Payload must be nonempty")
    for value in values:
        relative_path(value)
    normalized = [v.casefold() for v in values]
    require(len(set(normalized)) == len(values), "Duplicate/case-colliding path")
    # Reject file/directory prefix collisions, including differing directory case.
    prefixes = {}
    for value in values:
        parts = value.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            prior = prefixes.setdefault(prefix.casefold(), prefix)
            require(prior == prefix, f"Case-colliding directory: {prefix}")
    for value in normalized:
        require(not any(value.startswith(other + "/") for other in normalized),
                f"File/directory collision: {value}")


def validate_update(u,target,shared):
    keys(u,("directFrom","migrations"))
    require(isinstance(u["directFrom"],list) and isinstance(u["migrations"],list),"Invalid transitions")
    require(all(isinstance(x,str) for x in u["directFrom"]),"Invalid directFrom")
    require(len(set(u["directFrom"]))==len(u["directFrom"]),"Duplicate directFrom")
    for c in u["directFrom"]: compatible("0.0.0",c)
    links=[]; sources=set(); ids=set()
    for m in u["migrations"]:
        require(m is not None,"Invalid migration descriptor")
        keys(m,("id","fromVersion","mode","path","dataImpact","recovery"))
        identifiers([m["id"]],"migration ID")
        require(stable(m["fromVersion"])<stable(target),"Migration must advance version")
        require(m["fromVersion"] not in sources and m["id"] not in ids and
                not any(compatible(m["fromVersion"],c) for c in u["directFrom"]),"Ambiguous migration")
        require(m["mode"]=="instructions" and m["dataImpact"]==("configuration" if shared else "artifacts") and
                m["recovery"]=="backup-only","Unsupported migration mode/impact/recovery")
        sources.add(m["fromVersion"]); ids.add(m["id"]); links.append(m["path"])
    return links


def trusted_helper(name):
    import importlib.util
    spec=importlib.util.spec_from_file_location("aisdf_"+name,Path(__file__).with_name(name+".py"))
    engine=importlib.util.module_from_spec(spec); spec.loader.exec_module(engine)
    return engine


def validate_style(source,override=None):
    default=read_json(source/"styles/default.json")
    engine=trusted_helper("style_contract")
    engine.verify(globals(),default)
    return engine.verify(globals(),default,override)


def migration_plan(project,source,descriptor,migration_at=None):
    # Pilot allowlist: exact Project-owned publisher override and lossless known-key renames.
    recipe=read_json(source/descriptor["path"])
    if recipe.get("operation")!="rename-style-keys":
        require((source/"module.json").is_file(),"Artifact migration must be owned by a Domain Module")
        return trusted_helper("migrations").plan(globals(),project,source,descriptor,recipe,migration_at)
    require((source/"publishing.json").is_file() and descriptor["dataImpact"]=="configuration","Style migration owner mismatch")
    keys(recipe,("operation","path","renames"))
    require(recipe["operation"]=="rename-style-keys" and recipe["path"]==".framework/templates/style-override.json",
            "Unsupported migration scope")
    path=project/recipe["path"]; safe_chain(path)
    before=read_json(path)
    require(isinstance(before,dict),"Invalid style override")
    candidate=json.loads(canonical(before))
    allowed={("branding","company","organization"),("colors","primary","heading")}
    require(isinstance(recipe["renames"],list) and recipe["renames"],"Empty migration")
    for r in recipe["renames"]:
        keys(r,("object","from","to"))
        require((r["object"],r["from"],r["to"]) in allowed,"Unsupported style rename")
        obj=candidate.get(r["object"])
        require(isinstance(obj,dict) and r["from"] in obj and r["to"] not in obj,"Missing/conflicting migration key")
        value=obj.pop(r["from"])
        require(isinstance(value,str) and bool(value.strip()),"Invalid migration value")
        if r["object"]=="colors": require(re.fullmatch(r"#[0-9a-fA-F]{6}",value),"Invalid color")
        obj[r["to"]]=value
    # Validate all keys against target default, preserving unrelated settings.
    default=read_json(source/"styles/default.json")
    def check(v,b):
        require(isinstance(v,dict) and set(v)<=set(b),"Unsupported target style key")
        for k,x in v.items():
            if isinstance(b[k],dict): check(x,b[k])
            else:
                require(type(x)==type(b[k]) or (type(x) in (int,float) and type(b[k]) in (int,float)),
                        "Style type mismatch")
    check(candidate,default)
    require(isinstance(candidate.get("profileId"),str) and ID.fullmatch(candidate["profileId"]) and
            candidate["profileId"]!=default["profileId"],"Invalid override identity")
    stable(candidate.get("profileVersion"))
    validate_style(source,candidate)
    return {"id":descriptor["id"],"path":recipe["path"],"beforeHash":file_hash(path),
            "afterHash":hashlib.sha256(canonical(candidate)+b"\n").hexdigest(),"candidate":candidate}


def migration_public(migration):
    return {k:v for k,v in migration.items() if k not in ("candidate","candidateBytes")}


def migration_bytes(migration):
    return migration["candidateBytes"] if "candidateBytes" in migration else {migration["path"]:canonical(migration["candidate"])+b"\n"}


def migration_items(migration):
    return migration.get("fileChanges",[migration])


def migration_paths(migration):
    return [i["path"] for i in migration_items(migration)]


def package(root):
    safe_chain(root)
    require(root.is_dir(), f"Package directory missing: {root}")
    core = (root / "core.json").exists()
    module = (root / "module.json").exists()
    shared = (root / "publishing.json").exists()
    require(sum((core, module, shared)) == 1, "Expected exactly one recognized component descriptor")
    filename = "core.json" if core else "module.json" if module else "publishing.json"
    m = read_json(root / filename)
    if core:
        keys(m, ("kind", "id", "version", "contractVersion", "entryPoint", "payload"), ("update",))
        require(m["kind"] == m["id"] == "core", "Invalid Core identity")
        links = [filename, m["entryPoint"]]
        if "update" in m:
            require(m["update"].get("migrations")==[],"Core data migration unsupported")
            links.extend(validate_update(m["update"],m["version"],shared=False))
    elif shared:
        keys(m, ("contractVersion","kind","id","version","status","entryPoint","helper","contract",
                 "compatibility","payload","runtime","inputs","update"))
        require(m["kind"]=="shared-infrastructure" and m["id"]==PUBLISHER,"Unsupported shared component")
        require(m["status"]=="local-pilot-candidate" and m["contract"]=="ARC-007 v0.5.0","Unsupported Publishing contract")
        keys(m["compatibility"],("core",))
        compatible("0.0.0",m["compatibility"]["core"])
        require(m["inputs"]=={"artifactSpecifications":{"project-management":"0.4.0","requirement-engineering":"0.4.0"},
                "mappingVersion":"0.2.0","documentLayout":"documents-root-v1","styleProfile":"two-level-v1"},
                "Unsupported Publishing input contract")
        runtime=m["runtime"]
        keys(runtime,("python","requirements","optionalDiagrams","check"))
        require(runtime["python"]==">=3.13.0 <3.14.0","Unsupported Python runtime range")
        diagrams=runtime["optionalDiagrams"]
        keys(diagrams,("node","lock","package","renderer"))
        require(diagrams=={"node":">=24.0.0 <25.0.0","lock":"diagram-runtime/package-lock.json",
                          "package":"diagram-runtime/package.json","renderer":"diagram-runtime/render.mjs"},"Unsupported diagram runtime contract")
        require(m["entryPoint"]=="INSTALLED.md" and m["helper"]=="publish.py" and
                runtime["requirements"]=="requirements.txt" and runtime["check"]=="runtime_check.py",
                "Unsupported Publishing entry paths")
        links_migration=validate_update(m["update"],m["version"],shared=True)
        links=[filename,m["entryPoint"],m["helper"],runtime["requirements"],runtime["check"],
               diagrams["lock"],diagrams["package"],diagrams["renderer"],"mappings/compositions.json","styles/default.json",*links_migration]
    else:
        # Narrow profile of ARC-003: unsupported optional config/AI/checks/extensions
        # and nonempty migrations/shared schema dependencies fail closed.
        keys(m, ("contractVersion", "id", "name", "version", "description",
                 "classification", "capabilities", "documents", "compatibility",
                 "payload", "artifacts", "update"))
        require(isinstance(m["id"], str) and ID.fullmatch(m["id"]) and
                m["id"] not in ("core", "manager", PUBLISHER), "Invalid/reserved module ID")
        for field in ("name", "description"):
            require(isinstance(m[field], str) and m[field].strip(), f"Invalid {field}")
        identifiers([m["classification"]], "classification")
        identifiers(m["capabilities"], "capabilities", True)
        d = m["documents"]
        keys(d, ("readme", "entryPoint", "changelog", "rules", "validation"))
        require(isinstance(d["rules"], list) and d["rules"], "Rules required")
        links = [filename, d["readme"], d["entryPoint"], d["changelog"],
                 d["validation"], *d["rules"]]
        c = m["compatibility"]
        keys(c, ("core",), ("schemas",))
        compatible("0.0.0", c["core"])  # validates grammar even if not compatible
        require(c.get("schemas", []) == [], "Shared schema installation unsupported")
        require(isinstance(m["artifacts"], list), "Artifacts must be list")
        types = set()
        for artifact in m["artifacts"]:
            keys(artifact, ("type", "definitionPath"), ("schemaPath",))
            t = artifact["type"]
            require(isinstance(t, str) and t.startswith(m["id"] + ".")
                    and ID.fullmatch(t.split(".", 1)[1]) and t not in types,
                    "Invalid or duplicate owned artifact type")
            types.add(t)
            links.append(artifact["definitionPath"])
            if "schemaPath" in artifact:
                links.append(artifact["schemaPath"])
        links.extend(validate_update(m["update"],m["version"],shared=False))
    require(m["contractVersion"] == CONTRACT_VERSION, "Unsupported contractVersion")
    stable(m["version"])
    paths(m["payload"])
    for link in links:
        relative_path(link)
        require(link in m["payload"], f"Undeclared payload reference: {link}")
    hashes = {}
    for name in m["payload"]:
        f = root / name
        safe_chain(f)
        require(f.is_file(), f"Missing/non-regular payload: {name}")
        hashes[name] = file_hash(f)
    return {"kind": "core" if core else "shared-infrastructure" if shared else "module", "id": m["id"],
            "version": m["version"], "manifest": m, "files": hashes,
            "digest": digest(hashes), "source": str(root)}


def payload_root(framework, component):
    return (framework / "core" if component == "core"
            else framework / "infrastructure" / component if component == PUBLISHER
            else framework / "modules" / component)


def actual_tree(root, expected):
    safe_chain(root)
    require(root.is_dir(), f"Missing managed directory: {root}")
    files = set()
    allowed_dirs = {"/".join(p.split("/")[:i]) for p in expected
                    for i in range(1, len(p.split("/")))}
    for base, dirs, names in os.walk(root, followlinks=False):
        for name in dirs:
            path = Path(base) / name
            safe_chain(path)
            require(path.relative_to(root).as_posix() in allowed_dirs,
                    f"Unknown managed directory: {path}")
        for name in names:
            path = Path(base) / name
            safe_chain(path)
            require(path.is_file(), f"Non-regular file: {path}")
            files.add(path.relative_to(root).as_posix())
    require(files == set(expected), f"Managed file set drift: {root}")
    for name, checksum in expected.items():
        require(file_hash(root / name) == checksum, f"Managed file drift: {root / name}")


def pending_transactions(project):
    """Recognize an interrupted transaction even if a filesystem loses its marker."""
    root=project/".framework/transactions"; safe_chain(root)
    if not root.exists(): return []
    require(root.is_dir(),"Transactions root is not a directory")
    pending=[]
    for tx in sorted(root.iterdir()):
        safe_chain(tx)
        require(tx.is_dir() and re.fullmatch(r"[0-9a-f]{32}",tx.name),"Unrecognized transaction directory")
        journal=tx/"journal.json"; safe_chain(journal)
        if not journal.exists():
            # Before publishing the marker, only the writer lock and private
            # temporary file(s) can exist. No live writes are possible yet.
            for item in tx.iterdir():
                safe_chain(item)
                require(item.is_file() and (item.name=="writer.lock" or re.fullmatch(r"\.txn-[0-9a-f]{32}\.tmp",item.name)),
                        "Missing journal with staging evidence; manual recovery required")
            continue
        j=read_json(journal)
        p=j["plan"]
        require(j["journalDigest"]==digest({k:v for k,v in j.items() if k!="journalDigest"}) and
                p["planDigest"]==digest({k:v for k,v in p.items() if k!="planDigest"}) and
                j["operation"]==tx.name and p["project"]==str(project),"Transaction journal integrity failure")
        phase=j["phase"]
        if phase in ("committed","rolled-back","aborted"): continue
        if phase=="staging":
            require(not (tx/"old-live").exists() and not (tx/"rejected-new").exists(),"Unexpected live changes in staging")
            continue
        require(phase in ("prepared","displacing","installing","migrating","committing","verified","rolling-back"),"Unknown journal phase")
        pending.append(tx)
    return pending


def state(project, allow_marker=False):
    safe_chain(project)
    require(project.is_dir(), "Target project must be existing directory")
    fw = project / ".framework"
    safe_chain(fw)
    if not fw.exists():
        return {}, None
    require(fw.is_dir(), ".framework is not directory")
    for name in ("core", "modules", "infrastructure", "history", MANIFEST, LOCK, MARKER):
        safe_chain(fw / name)
    if not allow_marker:
        require(not (fw / MARKER).exists(), "Unfinished operation; use recover-plan")
        require(not pending_transactions(project),"Unfinished journal without marker; use recover-plan")
    mf, lf = fw / MANIFEST, fw / LOCK
    if not mf.exists() and not lf.exists():
        safe_chain(fw/"transactions")
        require(set(x.name for x in fw.iterdir()) <= ({"transactions",MARKER} if allow_marker else {"transactions"}),
                "Unrecognized .framework contents; refuse adoption")
        return {}, None
    require(mf.is_file() and lf.is_file(), "Manifest/lock pair incomplete")
    desired, locked = read_json(mf), read_json(lf)
    keys(desired, ("formatVersion", "components"))
    keys(locked, ("formatVersion", "components"))
    require(desired["formatVersion"] == locked["formatVersion"] and locked["formatVersion"] in (LEGACY_STATE,SHARED_STATE),
            "Unsupported project state")
    comps = locked["components"]
    require(isinstance(comps, dict) and "core" in comps, "Missing installed Core")
    require(isinstance(desired["components"], dict), "Invalid desired components")
    require((locked["formatVersion"]==SHARED_STATE)==(PUBLISHER in comps),"State format/kind mismatch")
    pins = {}
    for cid, entry in comps.items():
        require(cid == "core" or (ID.fullmatch(cid) and cid != "manager"), "Invalid locked ID")
        keys(entry, ("kind", "version", "source", "digest", "files"))
        require(entry["kind"] == ("core" if cid == "core" else "shared-infrastructure" if cid == PUBLISHER else "module"), "Locked kind mismatch")
        stable(entry["version"])
        require(isinstance(entry["files"], dict), "Invalid locked hashes")
        paths(list(entry["files"]))
        require(all(isinstance(v, str) and re.fullmatch(r"[0-9a-f]{64}", v)
                    for v in entry["files"].values()), "Invalid locked digest")
        require(digest(entry["files"]) == entry["digest"], "Lock digest mismatch")
        root = payload_root(fw, cid)
        actual_tree(root, entry["files"])
        installed = package(root)
        require(installed["id"] == cid and installed["kind"] == entry["kind"] and installed["version"] == entry["version"]
                and installed["files"] == entry["files"], "Installed manifest mismatch")
        if cid != "core":
            require(compatible(comps["core"]["version"], installed["manifest"]["compatibility"]["core"]),
                    f"Installed Core incompatible with {cid}")
        pins[cid] = entry["version"]
    require(desired["components"] == pins, "Desired state differs from verified lock")
    if (fw / "modules").exists():
        require((fw / "modules").is_dir(), "modules is not directory")
        require({p.name for p in (fw / "modules").iterdir()} == set(comps) - {"core",PUBLISHER},
                "Unknown managed module directory")
    if (fw / "infrastructure").exists():
        require((fw / "infrastructure").is_dir() and {p.name for p in (fw / "infrastructure").iterdir()} == ({PUBLISHER} if PUBLISHER in comps else set()),"Unknown infrastructure directory")
    return comps, digest({"manifest": file_hash(mf), "lock": file_hash(lf)})


def runtime_preflight(source,manifest):
    """Check the explicitly selected Manager interpreter; never execute candidate code."""
    from importlib.metadata import version, PackageNotFoundError
    actual=".".join(map(str,sys.version_info[:3]))
    require(compatible(actual,manifest["runtime"]["python"]),"Publishing Python runtime incompatible: "+actual)
    requirements=source/manifest["runtime"]["requirements"]
    safe_chain(requirements)
    deps={}
    for line in requirements.read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        match=re.fullmatch(r"([A-Za-z0-9_-]+)==([0-9]+(?:\.[0-9]+)+)",line)
        require(match is not None,"Unsupported runtime requirement")
        name,expected=match.groups()
        require(name.lower() not in {k.lower() for k in deps},"Duplicate runtime requirement")
        try: found=version(name)
        except PackageNotFoundError: found=None
        require(found==expected,"Publishing dependency incompatible: "+name+" expected "+expected+" actual "+str(found))
        deps[name]=found
    require(bool(deps),"Empty runtime requirements")
    interpreter=Path(sys.executable).resolve()
    return {"status":"python-dependencies-present","python":actual,"interpreter":str(interpreter),
            "interpreterHash":file_hash(interpreter),"requirementsHash":file_hash(requirements),
            "dependencies":deps,"diagrams":"separate required publication validation"}


def agent_entries(project):
    # Enumerate actual names, including aliases on case-sensitive hosts.
    return sorted(p.name for p in project.iterdir()
                  if p.name.casefold() in ("agents.md", "agent.md"))


def agent_install_plan(project):
    entries = agent_entries(project)
    if entries:
        observed = {name: hash_or_absent(project/name) for name in entries}
        return {"action":"preserve-existing","existing":observed,
                "note":"Project-owned instructions preserved; review integration separately"}
    return {"action":"create","path":AGENT_NAME,"beforeHash":None,
            "afterHash":AGENT_HASH,"template":"project-agent-v1",
            "ownership":"project"}


def agent_status(project):
    # Informational only: never hash, follow or enforce Project-owned instructions.
    names=agent_entries(project)
    regular=False
    if names==[AGENT_NAME]:
        try:
            safe_chain(project/AGENT_NAME)
            regular=(project/AGENT_NAME).is_file()
        except (PilotError,OSError):
            pass
    return {"status":"present" if regular else
            "absent" if not names else "existing-instructions-review",
            "paths":names,"ownership":"project","contentVerification":"not-managed"}


def agent_create_spec(plan):
    spec=plan.get("agentEntryPoint")
    if spec is None or spec.get("action")!="create": return None
    require(plan["component"]=="core" and plan["action"]=="install" and
            plan["fromVersion"] is None and spec=={"action":"create","path":AGENT_NAME,
                "beforeHash":None,"afterHash":AGENT_HASH,"template":"project-agent-v1",
                "ownership":"project"}, "Invalid Agent creation scope/template")
    return spec


def verify_agent_scope(project,plan,phase):
    spec=agent_create_spec(plan)
    if not spec: return
    entries=agent_entries(project)
    require(entries in ([],[AGENT_NAME]),"Agent instruction alias conflict; preserve existing files")
    observed=hash_or_absent(project/AGENT_NAME)
    allowed={"before":(None,),"after":(spec["afterHash"],),
             "partial":(None,spec["afterHash"])}[phase]
    require(observed in allowed,"Agent instruction drift; preserve Project-owned file")


def create_agent_exclusive(project,tx,data):
    # A separate staged inode prevents later edits mutating the journal candidate.
    verify=project/AGENT_NAME
    require(not agent_entries(project),"Agent instruction appeared before creation")
    temp=tx/"agent-create.tmp"
    durable(temp,data)
    safe_chain(verify)
    os.link(temp,verify)  # exclusive: never replace an existing destination
    sync_directory(project)
    temp.unlink(); sync_directory(tx)
    require(hash_or_absent(verify)==AGENT_HASH,"Agent instruction readback mismatch")


def make_plan(project, source, allow_marker=False, migration_at=None):
    require(not (source == project or project in source.parents and
                 (project / ".framework") in (source, *source.parents)),
            "Source cannot be the target or its managed installation")
    comps, before = state(project, allow_marker)
    pkg = package(source)
    cid = pkg["id"]
    old = comps.get(cid)
    migration=None; preflight={}
    if pkg["kind"] != "core":
        require("core" in comps, "Install Core explicitly first")
        require(compatible(comps["core"]["version"], pkg["manifest"]["compatibility"]["core"]),
                "Installed Core incompatible")
    target = payload_root(project / ".framework", cid)
    safe_chain(target)
    if old is None:
        require(not target.exists(), "Unowned target already exists")
        action = "install"
    elif old["version"] == pkg["version"]:
        require(old["digest"] == pkg["digest"], "Same version has different payload")
        action = "no-op"
    else:
        if cid=="core":
            require("update" in pkg["manifest"],"Core update path missing")
            for other in sorted(set(comps)-{"core"}):
                consumer=package(payload_root(project/".framework",other))
                require(compatible(pkg["version"],consumer["manifest"]["compatibility"]["core"]),"Target Core incompatible with "+other)
        require(stable(old["version"]) < stable(pkg["version"]), "Downgrade unsupported")
        u=pkg["manifest"]["update"]
        matches=[r for r in u["directFrom"] if compatible(old["version"],r)]
        migrations=[m for m in u["migrations"] if m["fromVersion"]==old["version"]]
        require(len(matches)+len(migrations)==1,"Missing/ambiguous update path")
        if cid==PUBLISHER:
            prior=package(target)
            for k in ("inputs","runtime","contract"):
                require(prior["manifest"][k]==pkg["manifest"][k],"Unsupported Publishing compatibility change: "+k)
            for name in ("requirements.txt","diagram-runtime/package-lock.json","diagram-runtime/package.json"):
                require(prior["files"][name]==pkg["files"][name],"Runtime dependency change requires reviewed transition")
        if migrations:
            if _OPERATOR_RELEASE_GATES:
                desc=migrations[0]
                recipe=read_json(source/desc["path"])
                gate={"rename-style-keys":"UPG-T06","rename-artifact-field":"UPG-T07",
                      "move-record-root":"UPG-T08"}.get(recipe.get("operation"),"UPG-T06/T07/T08")
                raise PilotError("Conditional release gate "+gate+" is unverified for "+
                                 cid+" "+old["version"]+" -> "+pkg["version"]+
                                 "; UP-08 reviewed transition required; no operator migration permitted")
            migration=migration_plan(project,source,migrations[0],migration_at)
        if cid==PUBLISHER:
            override_path=project/".framework/templates/style-override.json"
            oh=hash_or_absent(override_path)
            override=migration["candidate"] if migration else read_json(override_path) if oh is not None else None
            validate_style(source,override)
            preflight={"style":"pass","overrideHash":oh,"runtimeContract":"unchanged"}
        elif cid in ("project-management","requirement-engineering") and PUBLISHER in comps:
            installed=package(payload_root(project/".framework",PUBLISHER))
            expected=installed["manifest"]["inputs"]["artifactSpecifications"][cid]
            spec_path=source/"ARTIFACT_SPECIFICATION.md"
            require("ARTIFACT_SPECIFICATION.md" in pkg["files"],"Unknown artifact contract for installed Publisher")
            # Only known versioned design snapshots are accepted by this narrow reader.
            require(re.search(r"(?m)^"+("PM" if cid=="project-management" else "RE")+r"-ART-001 \| v"+re.escape(expected)+r" \|",spec_path.read_text(encoding="utf-8")),
                    "Installed Publishing consumer cannot accept target artifact specification")
            preflight={"publishingArtifactContract":expected,"status":"declared-compatible"}
        action="update"
    oldfiles = old["files"] if old else {}
    changes = {p: ("create" if p not in oldfiles else "remove" if p not in pkg["files"]
                   else "replace") for p in sorted(set(oldfiles) | set(pkg["files"]))
               if oldfiles.get(p) != pkg["files"].get(p)}
    plan = {"managerVersion": VERSION, "project": str(project), "source": str(source),
            "component": cid, "fromVersion": old["version"] if old else None,
            "toVersion": pkg["version"], "sourceDigest": pkg["digest"],
            "beforeStateDigest": before, "action": action, "payloadChanges": changes,
            "destination": target.relative_to(project).as_posix(),
            "directorySwap": action != "no-op", "payloadFiles": pkg["files"],
            "metadataWrites": [] if action == "no-op" else
            [MANIFEST, LOCK, "history/<operation-id>.json"],
            "limitations": "Local trusted source only; review source/content/criteria; "
                           "no scripts, project-data migration or crash recovery"}
    if preflight: plan["preflight"]=preflight
    if action!="no-op":
        created=set()
        targets=[target.parent]
        if migration:
            targets.extend((project/i["path"]).parent for i in migration_items(migration_public(migration)) if i["beforeHash"] is None)
        for parent in targets:
            for path in (parent,*parent.parents):
                if path==project or path==project/".framework": break
                safe_chain(path)
                if not path.exists(): created.add(path.relative_to(project).as_posix())
        plan["createDirectories"]=sorted(created,key=lambda x:(x.count("/"),x))
    if action!="no-op":
        plan["recovery"]="verified backup and journal; rollback only before commit"
        plan["metadataWrites"]=[MANIFEST,LOCK,"transactions/<operation-id>/journal.json"]
        if migration: plan["metadataWrites"].extend(migration_paths(migration_public(migration)))
        if cid=="core" and action=="install":
            plan["agentEntryPoint"]=agent_install_plan(project)
            if agent_create_spec(plan): plan["metadataWrites"].append(AGENT_NAME)
        plan["limitations"]="Local trusted source; payload/config structural checks; runtime and domain criteria not-run; no arbitrary migration"
        plan["migration"]=migration_public(migration) if migration else None
        if migration_at is not None: plan["migrationAt"]=migration_at
    if cid==PUBLISHER:
        plan["runtime"]=runtime_preflight(source,pkg["manifest"]) if action=="update" else {"status":"not-run","requirements":pkg["manifest"]["runtime"],"note":"Payload install only; no runtime installation or execution"}
        plan["stateFormatAfter"]=SHARED_STATE
    plan["planDigest"] = digest(plan)
    return plan, comps, pkg


def write_json(path, value):
    path.write_bytes(canonical(value) + b"\n")


# UP-04/05: one recoverable transaction for install and update. Legacy markers are not journals.
def sync_directory(path):
    # POSIX directory flush; Windows has no equivalent portable Python API.
    if os.name!="nt":
        fd=os.open(path,os.O_RDONLY)
        try: os.fsync(fd)
        finally: os.close(fd)


def durable(path,data,temp_root=None):
    safe_chain(path)
    tmp=(temp_root or path.parent)/(".txn-"+uuid.uuid4().hex+".tmp")
    safe_chain(tmp)
    with tmp.open("xb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp,path)
    sync_directory(path.parent)
    if temp_root is not None and temp_root!=path.parent: sync_directory(temp_root)
    require(path.read_bytes()==data,"Transaction write readback mismatch")


def tx_json(path,value):
    durable(path,canonical(value)+b"\n")


def checkpoint(tx,j,phase):
    from datetime import datetime, timezone
    j["phase"]=phase
    j["updatedAt"]=datetime.now(timezone.utc).isoformat().replace("+00:00","Z")
    body={k:v for k,v in j.items() if k!="journalDigest"}
    j["journalDigest"]=digest(body)
    tx_json(tx/"journal.json",j)


def hash_or_absent(path):
    safe_chain(path)
    if not path.exists(): return None
    require(path.is_file(),"Expected regular transaction file")
    return file_hash(path)


def tree_state(path,before,after):
    safe_chain(path)
    if not path.exists(): return "absent"
    for label,files in (("before",before),("after",after)):
        try:
            actual_tree(path,files)
            return label
        except PilotError:
            pass
    raise PilotError("Transaction payload conflict; preserve manual edits: "+str(path))


def transaction_lock(tx):
    # OS releases this lock when process terminates; marker still blocks ordinary operations.
    from contextlib import contextmanager
    @contextmanager
    def locked():
        path=tx/"writer.lock"; safe_chain(path)
        with path.open("r+b") as f:
            try:
                if os.name=="nt":
                    import msvcrt
                    msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
                else:
                    import fcntl
                    fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except OSError as exc:
                raise PilotError("Transaction still active or lock unavailable") from exc
            try: yield
            finally:
                if os.name=="nt":
                    f.seek(0); msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
                else: fcntl.flock(f,fcntl.LOCK_UN)
    return locked()


def read_transaction(project):
    fw=project/".framework"; marker=fw/MARKER
    if marker.exists():
        m=read_json(marker)
    else:
        pending=pending_transactions(project)
        require(len(pending)==1,"No unique interrupted transaction")
        m=read_json(pending[0]/"marker.json")
        require(m["operation"]==pending[0].name,"Recovered marker identity mismatch")
    keys(m,("operation","planDigest"))
    require(isinstance(m["operation"],str) and re.fullmatch("[0-9a-f]{32}",m["operation"]),"Invalid transaction marker")
    tx=fw/"transactions"/m["operation"]; safe_chain(tx)
    j=read_json(tx/"journal.json")
    require(j["journalDigest"]==digest({k:v for k,v in j.items() if k!="journalDigest"}),"Journal digest mismatch")
    p=j["plan"]
    require(p["planDigest"]==m["planDigest"]==digest({k:v for k,v in p.items() if k!="planDigest"}) and
            p["project"]==str(project) and p["action"] in ("install","update"),"Transaction plan mismatch")
    require(j["operation"]==m["operation"],"Transaction identity mismatch")
    if (tx/"marker.json").exists(): require(read_json(tx/"marker.json")==m,"Marker copy differs")
    require(j["phase"] in ("staging","prepared","displacing","installing","migrating","committing","verified","committed","rolling-back","rolled-back","aborted"),"Unknown transaction phase")
    return tx,j


def verify_migration_scope(project,mig,phase):
    if not mig or "scopeRoots" not in mig: return
    before=mig["scopeBefore"]; after=mig["scopeAfter"]
    current={}
    for root in mig["scopeRoots"]:
        base=project/root; safe_chain(base)
        if not base.exists(): continue
        require(base.is_dir(),"Migration scope not directory")
        for parent,dirs,files in os.walk(base,followlinks=False):
            for name in dirs+files: safe_chain(Path(parent)/name)
            for name in files:
                path=Path(parent)/name
                current[path.relative_to(project).as_posix()]=hash_or_absent(path)
    if phase=="before": require(current==before,"Migration scope changed")
    elif phase=="after": require(current==after,"Migration scope verification failed")
    else:
        require(set(current)<=set(before)|set(after),"Unexpected record in migration scope")
        for name in set(before)|set(after):
            require(current.get(name) in (before.get(name),after.get(name)),"Migration scope conflict: "+name)


def recovery_snapshot(project,tx,j):
    fw=project/".framework"; p=j["plan"]
    target=payload_root(fw,p["component"])
    require(target.relative_to(project).as_posix()==p["destination"],"Recovery destination mismatch")
    old=j["oldFiles"]; new=p["payloadFiles"]
    verify_migration_scope(project,p.get("migration"),"partial")
    if old: actual_tree(tx/"backup-payload",old)
    if "overrideHash" in p.get("preflight",{}) and not p.get("migration"):
        require(hash_or_absent(project/".framework/templates/style-override.json")==p["preflight"]["overrideHash"],"Override changed during transaction")
    observed=tree_state(target,old,new)
    moved=tree_state(tx/"old-live",old,new)
    require(moved in ("absent","before"),"Displaced payload mismatch")
    if old and observed!="before": require(moved=="before","Original displaced payload unavailable")
    if not old: require(moved=="absent" and observed in ("absent","after"),"Install precondition mismatch")
    if observed=="before": require(moved=="absent","Unexpected duplicate live original")
    rejected=tree_state(tx/"rejected-new",old,new)
    require(rejected in ("absent","after"),"Rejected candidate mismatch")
    require(not (observed=="after" and rejected=="after"),"Duplicate candidate payload")
    allowed={MANIFEST,LOCK}
    agent=agent_create_spec(p)
    if agent:
        verify_agent_scope(project,p,"partial")
        allowed.add(AGENT_NAME)
    if p.get("migration"): allowed.update(migration_paths(p["migration"]))
    require(set(j["files"])==allowed,"Unexpected journal file scope")
    require({e["slot"] for e in j["files"].values()}=={str(i)+".json" for i in range(len(allowed))},"Invalid journal backup slots")
    if agent:
        entry=j["files"][AGENT_NAME]
        require(entry["before"] is None and entry["after"]==agent["afterHash"],
                "Agent journal scope/hash mismatch")
    actual={}
    for name,entry in j["files"].items():
        path=fw/name if name in (MANIFEST,LOCK) else project/name
        for prefix,hashkey in (("before","before"),("after","after")):
            saved=tx/prefix/entry["slot"]
            require(hash_or_absent(saved)==entry[hashkey],"Backup/candidate file mismatch")
        value=hash_or_absent(path)
        require(value in (entry["before"],entry["after"]),"Recovery conflict; preserve manual edit: "+str(path))
        actual[name]=value
    return {"payload":observed,"displaced":moved,"rejected":rejected,"files":actual}


def early_snapshot(project,tx,j):
    p=j["plan"]
    comps,stamp=state(project,allow_marker=True)
    require(stamp==p["beforeStateDigest"],"Pre-stage state changed")
    if "overrideHash" in p.get("preflight",{}):
        require(hash_or_absent(project/".framework/templates/style-override.json")==p["preflight"]["overrideHash"],"Override changed before staging")
    old=comps.get(p["component"],{}).get("files",{})
    require(old==j["oldFiles"],"Pre-stage payload changed")
    verify_migration_scope(project,p.get("migration"),"before")
    verify_agent_scope(project,p,"before")
    if p.get("migration"):
        for item in migration_items(p["migration"]):
            require(hash_or_absent(project/item["path"])==item["beforeHash"],"Pre-stage migration input changed")
    return {"stateDigest":stamp,"phase":"no-live-writes"}


def recovery_plan(project):
    tx,j=read_transaction(project)
    snapshot=early_snapshot(project,tx,j) if j["phase"] in ("staging","aborted") else recovery_snapshot(project,tx,j)
    action="finalize-commit" if j["phase"]=="committed" else "abort-staging" if j["phase"] in ("staging","aborted") else "rollback"
    result={"operation":j["operation"],"project":str(project),"action":action,
            "journalDigest":j["journalDigest"],"observed":snapshot,"markerPresent":(project/".framework"/MARKER).exists(),
            "component":j["plan"]["component"],"fromVersion":j["plan"]["fromVersion"],
            "toVersion":j["plan"]["toVersion"]}
    result["recoveryDigest"]=digest(result)
    return result


def restore_transaction(project,tx,j):
    fw=project/".framework"; p=j["plan"]; target=payload_root(fw,p["component"])
    if j["phase"] in ("staging","aborted"):
        early_snapshot(project,tx,j)
        checkpoint(tx,j,"aborted")
        (fw/MARKER).unlink(); sync_directory(fw)
        return {"result":"staging-aborted-verified","operation":j["operation"],"journal":str(tx/"journal.json")}
    observed=recovery_snapshot(project,tx,j)
    if j["phase"]=="committed":
        require(observed["payload"]=="after" and
                all(observed["files"][n]==e["after"] for n,e in j["files"].items()),"Committed state conflict")
        verify_migration_scope(project,p.get("migration"),"after")
        state(project,allow_marker=True)
        (fw/MARKER).unlink(); sync_directory(fw)
        return {"result":"commit-verified","operation":j["operation"],"journal":str(tx/"journal.json")}
    checkpoint(tx,j,"rolling-back")
    if observed["payload"]=="after":
        os.replace(target,tx/"rejected-new")
    if j["oldFiles"] and not target.exists():
        os.replace(tx/"old-live",target)
    for name,entry in j["files"].items():
        path=fw/name if name in (MANIFEST,LOCK) else project/name
        if hash_or_absent(path)!=entry["before"]:
            require(hash_or_absent(path)==entry["after"],"Rollback conflict; preserve manual edit")
            if name==AGENT_NAME: verify_agent_scope(project,p,"partial")
            if entry["before"] is None: path.unlink(); sync_directory(path.parent)
            else:
                path.parent.mkdir(parents=True,exist_ok=True)
                durable(path,(tx/"before"/entry["slot"]).read_bytes(),tx)
    if j["oldFiles"]: actual_tree(target,j["oldFiles"])
    else: require(not target.exists(),"Install rollback target remains")
    for name in reversed(p.get("createDirectories",[])):
        path=project/name; safe_chain(path)
        if path.exists():
            require(path.is_dir() and not any(path.iterdir()),"Created directory has unexpected content; preserve it")
            path.rmdir(); sync_directory(path.parent)
    for name,entry in j["files"].items():
        path=fw/name if name in (MANIFEST,LOCK) else project/name
        require(hash_or_absent(path)==entry["before"],"Rollback readback mismatch")
    verify_migration_scope(project,p.get("migration"),"before")
    _,stamp=state(project,allow_marker=True)
    require(stamp==p["beforeStateDigest"],"Rollback state differs")
    checkpoint(tx,j,"rolled-back")
    (fw/MARKER).unlink(); sync_directory(fw)
    return {"result":"rolled-back-verified","operation":j["operation"],"journal":str(tx/"journal.json")}


def recover(project,approved):
    tx,j=read_transaction(project)
    with transaction_lock(tx):
        current=recovery_plan(project)
        require(current["recoveryDigest"]==approved,"Recovery plan changed or approval incorrect")
        tx,j=read_transaction(project)
        marker=project/".framework"/MARKER
        if not marker.exists():
            os.link(tx/"marker.json",marker); sync_directory(marker.parent)
        return restore_transaction(project,tx,j)


def restore_rehearsal(tx,j):
    """Restore affected before-state into an isolated tree and check readback."""
    old=j["oldFiles"]; p=j["plan"]
    def copy_for_rehearsal(dst,src):
        # Private new tree; no replacement/activation, never use live-write machinery.
        safe_chain(dst); safe_chain(src)
        with src.open("rb") as f, dst.open("xb") as out:
            shutil.copyfileobj(f,out); out.flush(); os.fsync(out.fileno())
    with tempfile.TemporaryDirectory(prefix="restore-rehearsal-",dir=tx) as d:
        root=Path(d); target=root/p["destination"]
        if old:
            actual_tree(tx/"backup-payload",old)
            for name in old:
                dst=target/name; dst.parent.mkdir(parents=True,exist_ok=True)
                copy_for_rehearsal(dst,tx/"backup-payload"/name)
            actual_tree(target,old)
            restored=package(target)
            require(restored["id"]==p["component"] and restored["version"]==p["fromVersion"] and restored["files"]==old,"Restore rehearsal payload mismatch")
        else: require(not target.exists(),"Restore rehearsal expected absent payload")
        observed={}
        for name,entry in j["files"].items():
            saved=tx/"before"/entry["slot"]
            require(hash_or_absent(saved)==entry["before"],"Restore rehearsal backup mismatch")
            path=root/".framework"/name if name in (MANIFEST,LOCK) else root/name
            if entry["before"] is not None:
                path.parent.mkdir(parents=True,exist_ok=True)
                copy_for_rehearsal(path,saved)
            observed[name]=hash_or_absent(path)
            require(observed[name]==entry["before"],"Restore rehearsal readback mismatch")
        stamp=None if observed[MANIFEST] is None and observed[LOCK] is None else digest({"manifest":observed[MANIFEST],"lock":observed[LOCK]})
        require(stamp==p["beforeStateDigest"],"Restore rehearsal metadata state differs")
        if old:
            locked=read_json(root/".framework"/LOCK)["components"][p["component"]]
            require(locked["files"]==old and locked["digest"]==digest(old),"Restore rehearsal lock differs")
        return {"status":"pass","scope":"affected before-state only; no execution of restored code",
                "payloadDigest":digest(old),"fileHashes":observed,"stateDigest":stamp}


def apply_update(project,source,approved,migration_at=None):
    p,comps,pkg=make_plan(project,source,migration_at=migration_at)
    require(p["action"] in ("install","update") and p["planDigest"]==approved,"Plan changed or approval digest incorrect")
    fw=project/".framework"; marker=fw/MARKER
    operation=uuid.uuid4().hex
    tx=fw/"transactions"/operation; safe_chain(tx)
    target=payload_root(fw,pkg["id"])
    old=comps.get(pkg["id"],{}).get("files",{})
    # Approximate payload + backup capacity only, not a reservation.
    size=sum((target/n).stat().st_size for n in old)+sum((source/n).stat().st_size for n in pkg["files"])
    if agent_create_spec(p): size+=len(AGENT_BYTES)
    if p["migration"]:
        size+=sum((project/i["path"]).stat().st_size for i in migration_items(p["migration"]) if i["beforeHash"] is not None) * 2
    require(shutil.disk_usage(project).free>size*3+1048576,"Insufficient staging/backup space")
    prepared=False; acquired=False
    try:
        tx.mkdir(parents=True)
        durable(tx/"writer.lock",b"1")
        with transaction_lock(tx):
            j={"operation":operation,"plan":p,"oldFiles":old,"files":{}}
            checkpoint(tx,j,"staging")
            durable(tx/"marker.json",canonical({"operation":operation,"planDigest":approved})+b"\n")
            # Publish a complete marker exclusively (hard link, same filesystem).
            os.link(tx/"marker.json",marker); acquired=True
            sync_directory(fw)
            current,comps,pkg=make_plan(project,source,allow_marker=True,migration_at=migration_at)
            require(current["planDigest"]==approved,"State changed before staging")
            for folder,src,files in (("backup-payload",target,old),("new",source,pkg["files"])):
                for name in files:
                    dst=tx/folder/name; dst.parent.mkdir(parents=True,exist_ok=True)
                    durable(dst,(src/name).read_bytes())
                if files: actual_tree(tx/folder,files)
            comps[pkg["id"]]={k:pkg[k] for k in ("kind","version","source","digest","files")}
            fmt=SHARED_STATE if PUBLISHER in comps else LEGACY_STATE
            changes={MANIFEST:canonical({"formatVersion":fmt,"components":{k:v["version"] for k,v in comps.items()}})+b"\n",
                     LOCK:canonical({"formatVersion":fmt,"components":comps})+b"\n"}
            if p["migration"]:
                desc=next(m for m in pkg["manifest"]["update"]["migrations"] if m["id"]==p["migration"]["id"])
                mig=migration_plan(project,source,desc,migration_at)
                require(migration_public(mig)==p["migration"],"Migration changed")
                changes.update(migration_bytes(mig))
            if agent_create_spec(p): changes[AGENT_NAME]=AGENT_BYTES
            files={}
            for i,(name,data) in enumerate(changes.items()):
                path=fw/name if name in (MANIFEST,LOCK) else project/name
                slot=str(i)+".json"; prior=path.read_bytes() if hash_or_absent(path) is not None else None
                for folder,value in (("before",prior),("after",data)):
                    (tx/folder).mkdir(exist_ok=True)
                    if value is not None: durable(tx/folder/slot,value)
                files[name]={"slot":slot,"before":hashlib.sha256(prior).hexdigest() if prior is not None else None,"after":hashlib.sha256(data).hexdigest() if data is not None else None}
            if p["migration"]:
                for item in migration_items(p["migration"]):
                    require(files[item["path"]]["before"]==item["beforeHash"] and files[item["path"]]["after"]==item["afterHash"],"Migration input/candidate drift")
            if agent_create_spec(p):
                require(files[AGENT_NAME]["before"] is None and
                        files[AGENT_NAME]["after"]==AGENT_HASH,"Agent staging drift")
            current,_,_=make_plan(project,source,allow_marker=True,migration_at=migration_at)
            require(current["planDigest"]==approved,"State changed during staging")
            j={"operation":operation,"plan":p,"oldFiles":old,"files":files}
            j["restoreRehearsal"]=restore_rehearsal(tx,j)
            current,_,_=make_plan(project,source,allow_marker=True,migration_at=migration_at)
            require(current["planDigest"]==approved,"State changed during restore rehearsal")
            checkpoint(tx,j,"prepared"); prepared=True
            try:
                checkpoint(tx,j,"displacing")
                if old: os.replace(target,tx/"old-live"); sync_directory(target.parent); sync_directory(tx)
                checkpoint(tx,j,"installing")
                target.parent.mkdir(parents=True,exist_ok=True)
                os.replace(tx/"new",target); sync_directory(target.parent); sync_directory(tx)
                checkpoint(tx,j,"migrating")
                if p["migration"]:
                    for item in migration_items(p["migration"]):
                        name=item["path"]; entry=files[name]; path=project/name
                        require(hash_or_absent(path)==entry["before"],"Migration input drift")
                        if changes[name] is None: path.unlink(); sync_directory(path.parent)
                        else:
                            path.parent.mkdir(parents=True,exist_ok=True)
                            durable(path,changes[name],tx)
                verify_migration_scope(project,p.get("migration"),"after")
                if agent_create_spec(p):
                    verify_agent_scope(project,p,"before")
                    create_agent_exclusive(project,tx,changes[AGENT_NAME])
                    verify_agent_scope(project,p,"after")
                checkpoint(tx,j,"committing")
                for name in (MANIFEST,LOCK):
                    require(hash_or_absent(fw/name)==files[name]["before"],"State drift during commit")
                    durable(fw/name,changes[name],tx)
                state(project,allow_marker=True)
                if "overrideHash" in p.get("preflight",{}) and not p["migration"]:
                    require(hash_or_absent(project/".framework/templates/style-override.json")==p["preflight"]["overrideHash"],"Override changed during update")
                observed=recovery_snapshot(project,tx,j)
                require(observed["payload"]=="after" and all(observed["files"][n]==e["after"] for n,e in files.items()),"Target verification failed")
                checkpoint(tx,j,"verified")
                checkpoint(tx,j,"committed")
                marker.unlink(); sync_directory(fw)
                return {"result":"payload-and-state-verified","plan":p,"journal":str(tx/"journal.json"),"domainCriteria":"not-run"}
            except Exception as exc:
                try:
                    # If commit was durably recorded, finalize instead of undoing it.
                    actual=read_json(tx/"journal.json")
                    result=restore_transaction(project,tx,actual)
                except Exception as recovery:
                    raise PilotError(f"Recovery required; preserve {marker} and {tx}: {exc}; {recovery}") from recovery
                if result["result"]=="commit-verified": return {"result":"payload-and-state-verified","plan":p,"journal":result["journal"],"domainCriteria":"not-run"}
                raise PilotError("Apply failed; verified rollback: "+str(exc)) from exc
    except Exception:
        # No active payload/data writes are permitted before the prepared checkpoint.
        if not prepared and acquired and marker.exists():
            actual=read_json(tx/"journal.json")
            if actual["phase"]=="staging":
                early_snapshot(project,tx,actual)
                checkpoint(tx,actual,"aborted"); marker.unlink(); sync_directory(fw)
        raise


def apply(project,source,approved,migration_at=None):
    p,_,_=make_plan(project,source,migration_at=migration_at)
    require(p["planDigest"]==approved,"Plan changed or approval digest incorrect")
    return {"result":"no-op","plan":p} if p["action"]=="no-op" else apply_update(project,source,approved,migration_at)


def main():
    global _OPERATOR_RELEASE_GATES
    _OPERATOR_RELEASE_GATES = True
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("plan", "apply", "status", "recover-plan", "recover"))
    parser.add_argument("--project", required=True)
    parser.add_argument("--package")
    parser.add_argument("--approve")
    parser.add_argument("--migration-at",help="Explicit UTC effective timestamp for artifact revision migration; same value for plan/apply")
    args = parser.parse_args()
    try:
        project = absolute(args.project)
        if args.operation=="recover-plan":
            result=recovery_plan(project)
        elif args.operation=="recover":
            require(args.approve,"Recovery approval digest required")
            result=recover(project,args.approve)
        elif args.operation == "status":
            comps, stamp = state(project)
            result = {"result": "verified-managed-state" if comps else "not-installed",
                      "components": {k: v["version"] for k, v in comps.items()},
                      "stateDigest": stamp, "domainCriteria": "not-run",
                      "agentEntryPoint":agent_status(project)}
        else:
            require(args.package, "--package is required")
            source = absolute(args.package)
            if args.operation == "plan":
                result = make_plan(project, source,migration_at=args.migration_at)[0]
            else:
                require(args.approve, "--approve digest is required")
                result = apply(project, source, args.approve,args.migration_at)
        print(json.dumps(result, indent=2, ensure_ascii=True))
        return 0
    except (PilotError, OSError, ValueError, TypeError, KeyError) as exc:
        print(f"Blocked/failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
