"""Offline local candidate snapshots; no remote trust, latest resolution or migration."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import zipfile

SCHEMA = "local-release-registry-v1"
PROFILE = "utf8-explicit-eol-v1"
SOURCES = {
    "core": ("core", "core.json", "core"),
    "manager": ("manager", "manager.json", "manager"),
    "project-management": ("modules/project-management", "module.json", "module"),
    "requirement-engineering": ("modules/requirement-engineering", "module.json", "module"),
    "document-publishing": ("publishing", "publishing.json", "shared-infrastructure"),
}
MANAGER_FILES = ("README.md", "manager.json", "migrations.py", "pilot.py", "style_contract.py")
CONTEXT_MANAGER_FILES = MANAGER_FILES + ("context_validator.py","context_trust.py",
    "context_operations.py","context_transaction.py","context_gate.py","managed_coordination.py")
CONTEXT_ASSETS = {"PROJECT_CONTEXT.md","context/validator.py",
    "context/schemas/project-context.schema.json","context/schemas/project-context-identity.schema.json",
    "context/templates/README.md","context/templates/context.json","context/templates/project.md",
    "context/prompts/SETUP.md"}
CONTEXT_CAPABILITY = {"contractId":"core.project-context","contractVersion":"0.1.0",
    "schemaVersion":"0.1.0","bundleManifest":"context/bundle.json"}
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\Z")
HEX = re.compile(r"[0-9a-f]{64}\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")
SEGMENT = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*\Z")
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"{p}{n}" for p in ("COM", "LPT") for n in range(1, 10)}
MAX_BYTES = 32 * 1024 * 1024
MAX_FILES = 256


class ReleaseError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ReleaseError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()


def pairs(items):
    result = {}
    for k, v in items:
        require(k not in result, f"Duplicate key: {k}")
        result[k] = v
    return result


def parse(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=pairs,
                      parse_constant=lambda x: require(False, f"Invalid JSON constant: {x}"))


def exact(obj, fields):
    require(isinstance(obj, dict) and set(obj) == set(fields), "Unexpected metadata fields")


def safe(path):
    for part in reversed((path, *path.parents)):
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and not (getattr(info, "st_file_attributes", 0) & 0x400),
                f"Unsafe symlink/reparse path: {part}")
    return path


def absolute(path):
    return safe(Path(os.path.abspath(path)))


def read(path):
    safe(path)
    require(path.is_file() and path.stat().st_size <= MAX_BYTES, f"Missing/oversized file: {path}")
    return path.read_bytes()


def check_hash(value):
    require(isinstance(value, str) and HEX.fullmatch(value), "Invalid SHA-256")


def identity(cid, version):
    require(isinstance(cid, str) and cid in SOURCES, "Unsupported component")
    require(isinstance(version, str) and VERSION.fullmatch(version), "Expected exact stable SemVer")
    return f"{cid}/v{version}"


def paths(names):
    require(isinstance(names, list) and 0 < len(names) <= MAX_FILES, "Invalid payload list")
    seen = {}
    for name in names:
        require(isinstance(name, str), "Invalid payload path")
        parts = name.split("/")
        for part in parts:
            require(SEGMENT.fullmatch(part) and not part.endswith(".") and
                    part.split(".")[0].upper() not in RESERVED, f"Unsafe path: {name}")
        for n in range(1, len(parts)+1):
            prefix = "/".join(parts[:n])
            require(seen.setdefault(prefix.casefold(), prefix) == prefix, "Case collision")
    folded = [n.casefold() for n in names]
    require(len(set(folded)) == len(names), "Duplicate path")
    require(not any(a.startswith(b+"/") for a in folded for b in folded), "File/directory collision")


def git(repo, *args):
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True)
    return p.stdout


def blob(repo, commit, name):
    # Resolve exact committed regular file, never read working tree bytes or run candidate code.
    listing = git(repo, "ls-tree", "-z", commit, "--", name)
    records = listing.rstrip(b"\0").split(b"\0")
    require(len(records) == 1 and b"\t" in records[0], f"Missing committed path: {name}")
    meta, actual = records[0].split(b"\t", 1)
    mode, kind, oid = meta.split()
    require(actual.decode() == name and kind == b"blob" and mode in (b"100644", b"100755"),
            f"Not a committed regular file: {name}")
    data = git(repo, "cat-file", "blob", oid.decode())
    require(len(data) <= MAX_BYTES and b"\r" not in data and b"\0" not in data and
            not data.startswith(b"\xef\xbb\xbf"),
            f"Unsupported byte profile: {name}")
    data.decode("utf-8", errors="strict")
    return data


def manager_files(version, descriptor):
    if version in ("0.5.1","0.6.0","0.7.0"):
        require("payload" not in descriptor,"Historical Manager descriptor changed")
        return list(MANAGER_FILES)
    expected = CONTEXT_MANAGER_FILES + (("platform_operations.py",) if version=="0.11.0" else ())
    require(version in ("0.8.0","0.9.0","0.10.0","0.11.0") and isinstance(descriptor.get("payload"),list)
            and len(descriptor["payload"])==len(expected)
            and set(descriptor["payload"])==set(expected),
            "Unsupported Manager payload profile")
    return list(expected)


def context_bundle_check(files, descriptor):
    require(descriptor.get("projectContext")==CONTEXT_CAPABILITY,
            "Unsupported Core Context capability")
    require({n for n in files if n=="PROJECT_CONTEXT.md" or n.startswith("context/")}
            ==CONTEXT_ASSETS|{"context/bundle.json"},"Context payload mismatch")
    raw=files["context/bundle.json"]
    bundle=parse(raw)
    exact(bundle,("formatVersion","contractId","contractVersion","schemaVersion","files"))
    require(raw==canonical(bundle)+b"\n" and bundle["formatVersion"]=="0.1.0"
            and all(bundle[k]==CONTEXT_CAPABILITY[k] for k in
                    ("contractId","contractVersion","schemaVersion"))
            and isinstance(bundle["files"],dict) and set(bundle["files"])==CONTEXT_ASSETS,
            "Invalid Context bundle inventory")
    require(all(bundle["files"][n]==sha(files[n]) for n in CONTEXT_ASSETS),
            "Context bundle member mismatch")


def descriptor_check(cid, version, files):
    source, desc, kind = SOURCES[cid]
    require(desc in files, "Descriptor missing")
    m = parse(files[desc])
    require(isinstance(m, dict) and m.get("id") == cid and m.get("version") == version,
            "Descriptor identity mismatch")
    if kind != "module":
        require(m.get("kind") == kind, "Descriptor kind mismatch")
    names = manager_files(version,m) if cid == "manager" else m.get("payload")
    paths(names)
    require(set(names) == set(files), "Descriptor payload mismatch")
    if cid == "manager":
        require(m.get("helper") == "pilot.py" and m.get("entryPoint") == "README.md", "Unsupported Manager")
    if cid=="core":
        if version=="0.3.0":context_bundle_check(files,m)
        else:require(version in ("0.2.0","0.2.1","0.2.2") and "projectContext" not in m,
                     "Unsupported Core release profile")
    return kind


def archive(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_STORED) as z:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0))
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(entry, data)
    return out.getvalue()


def unpack(data, hashes):
    require(isinstance(hashes, dict), "Invalid file hashes")
    paths(list(hashes))
    for h in hashes.values():
        check_hash(h)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        entries = z.infolist()
        require(len(entries) == len(hashes) and {i.filename for i in entries} == set(hashes),
                "Archive member set mismatch")
        require(sum(i.file_size for i in entries) <= MAX_BYTES, "Archive too large")
        files = {}
        for i in entries:
            require(i.compress_type == zipfile.ZIP_STORED and i.flag_bits == 0 and
                    stat.S_ISREG(i.external_attr >> 16) and not i.is_dir(),
                    "Unsupported archive member")
            value = z.read(i)
            require(sha(value) == hashes[i.filename], f"Member hash mismatch: {i.filename}")
            files[i.filename] = value
    return files


def stable_new_manager(version):
    return isinstance(version,str) and VERSION.fullmatch(version) and tuple(map(int,version.split("."))) >= (0,10,0)


def make_entry(repo, item):
    exact(item, ("id","version","source","descriptor","payloadDigest","commit","tag","lfPaths"))
    cid, ver, commit = item["id"], item["version"], item["commit"]
    require(not (cid=="manager" and stable_new_manager(ver)),
            "Manager 0.10.0 and later require Git-native distribution, not ZIP build")
    tag = identity(cid, ver)
    require(item["tag"] == tag and (item["source"],item["descriptor"]) == SOURCES[cid][:2],
            "Source/tag convention mismatch")
    check_hash(item["payloadDigest"])
    require(isinstance(commit,str) and COMMIT.fullmatch(commit) and
            git(repo,"rev-parse",commit+"^{commit}").decode().strip() == commit, "Expected exact commit")
    desc = parse(blob(repo,commit,item["source"]+"/"+item["descriptor"]))
    names = manager_files(ver,desc) if cid == "manager" else desc.get("payload")
    paths(names)
    lf = item["lfPaths"]
    require(isinstance(lf,list) and all(isinstance(n,str) for n in lf) and
            len(set(lf))==len(lf) and set(lf)<=set(names),"Invalid LF path selection")
    # Historical byte exceptions are allowed only for the exact reviewed
    # existing candidate identities. New versions must use all-LF payloads.
    files = {n:blob(repo,commit,item["source"]+"/"+n) for n in names}
    # Explicit profile reproduces the exact mixed historic payload identity.
    files = {n:b if n in lf else b.replace(b"\n",b"\r\n") for n,b in files.items()}
    kind = descriptor_check(cid,ver,files)
    # Verify canonical shared source at the exact proposed commit; never import it.
    if cid=="manager" and ver in ("0.8.0","0.9.0","0.10.0"):
        require(files["context_validator.py"]==blob(repo,commit,"core/context/validator.py"),
                "Manager/Core validator source mismatch")
    if cid=="core" and ver=="0.3.0":
        require(files["context/validator.py"]==blob(repo,commit,"manager/context_validator.py"),
                "Core/Manager validator source mismatch")
    hashes = {n:sha(b) for n,b in files.items()}
    payload = sha(canonical(hashes))
    require(payload == item["payloadDigest"], f"Prior approved payload digest mismatch: {cid} {ver}")
    historical = parse(read(Path(__file__).absolute().with_name("LOCAL_PILOT_INPUT.json")))["components"]
    prior = [p for p in historical if (p["id"],p["version"]) == (cid,ver)]
    if prior:
        require(len(prior)==1 and item==prior[0], "Historical component identity conflict")
    else:
        require(set(lf)==set(names), "New component versions require all-LF payloads")
    data = archive(files)
    manifest = {"schema":"local-release-manifest-v1","status":"local-pilot-candidate",
                "id":cid,"version":ver,"kind":kind,"commit":commit,"tag":tag,"source":item["source"],
                "profile":PROFILE,"lfPaths":sorted(lf),"payloadDigest":payload,"files":hashes,
                "archive":"package.zip","archiveSha256":sha(data)}
    manifest_bytes = json_bytes(manifest)
    row = {"id":cid,"version":ver,"kind":kind,"commit":commit,"tag":tag,
           "payloadDigest":payload,"archiveSha256":sha(data),"manifestSha256":sha(manifest_bytes)}
    return row, manifest_bytes, data


def disjoint(a,b):
    require(a != b and a not in b.parents and b not in a.parents, "Source/store/destination overlap")


def validate_store_location(repo, store):
    # Only immediate new snapshot directories in the reserved ignored storage
    # area may overlap the source checkout. Never allow arbitrary source paths.
    if repo in store.parents:
        base = safe(repo/"releases/storage")
        require(store.parent == base and SEGMENT.fullmatch(store.name) and
                not store.name.endswith(".") and store.name.split(".")[0].upper() not in RESERVED,
                "In-repository store must be a direct child of releases/storage")
        rel = store.relative_to(repo).as_posix()
        require(not git(repo,"ls-files","-z","--","releases/storage"), "Tracked storage paths are not allowed")
        require(git(repo,"check-ignore","--no-index","--",rel+"/").strip(),
                "Release storage must be ignored by Git")
    else:
        disjoint(repo,store)


def build(repo, spec_path, store):
    validate_store_location(repo,store)
    require(not store.exists() and store.parent.is_dir(), "Store must be a new directory under existing parent")
    require(git(repo,"rev-parse","--show-toplevel").decode().strip().replace("\\","/").casefold()
            == repo.as_posix().casefold(), "Expected source repository root")
    spec = parse(read(spec_path))
    exact(spec,("schema","profile","components"))
    require(spec["schema"]=="local-release-input-v1" and spec["profile"]==PROFILE,"Unsupported build input")
    require(isinstance(spec["components"],list) and 0<len(spec["components"])<=MAX_FILES,"Invalid components")
    rows = []
    with tempfile.TemporaryDirectory(prefix=".release-stage-",dir=store.parent) as temp:
        stage = Path(temp)/"snapshot"
        stage.mkdir()
        seen = set()
        for item in spec["components"]:
            row, m, z = make_entry(repo,item)
            key = (row["id"],row["version"])
            require(key not in seen,"Duplicate component/version")
            seen.add(key)
            target = stage/key[0]/key[1]
            target.mkdir(parents=True)
            (target/"release.json").write_bytes(m)
            (target/"package.zip").write_bytes(z)
            rows.append(row)
        registry = {"schema":SCHEMA,"status":"local-pilot-candidate","profile":PROFILE,
                    "components":sorted(rows,key=lambda r:(r["id"],r["version"]))}
        raw = json_bytes(registry)
        (stage/"registry.json").write_bytes(raw)
        checked={(row["id"],row["version"]):verify_entry(stage,row) for row in rows}
        verify_context_pair(checked)
        # Single authorized writer; never replace an existing snapshot.
        require(not store.exists(), "Store appeared during build")
        stage.rename(store)
    return {"result":"built","store":str(store),"registrySha256":sha(raw),"components":len(rows)}


def registry(store, expected):
    check_hash(expected)
    raw = read(store/"registry.json")
    require(sha(raw)==expected,"Trusted registry hash mismatch")
    r = parse(raw)
    exact(r,("schema","status","profile","components"))
    require(r["schema"]==SCHEMA and r["status"]=="local-pilot-candidate" and r["profile"]==PROFILE,
            "Unsupported registry")
    rows = r["components"]
    require(isinstance(rows,list) and 0<len(rows)<=MAX_FILES,"Invalid registry components")
    seen = set()
    for row in rows:
        exact(row,("id","version","kind","commit","tag","payloadDigest","archiveSha256","manifestSha256"))
        tag = identity(row["id"],row["version"])
        require(row["tag"]==tag and row["kind"]==SOURCES[row["id"]][2] and
                isinstance(row["commit"],str) and COMMIT.fullmatch(row["commit"]),"Invalid registry identity")
        require(tag not in seen,"Duplicate registry identity")
        seen.add(tag)
        for key in ("payloadDigest","archiveSha256","manifestSha256"):
            check_hash(row[key])
    return rows


def verify_entry(store,row):
    root = store/row["id"]/row["version"]
    raw = read(root/"release.json")
    require(sha(raw)==row["manifestSha256"],"Release manifest hash mismatch")
    m = parse(raw)
    exact(m,("schema","status","id","version","kind","commit","tag","source","profile",
             "payloadDigest","files","archive","archiveSha256","lfPaths"))
    for key in ("id","version","kind","commit","tag","payloadDigest","archiveSha256"):
        require(m[key]==row[key],f"Manifest mismatch: {key}")
    require(m["schema"]=="local-release-manifest-v1" and m["status"]=="local-pilot-candidate" and
            m["profile"]==PROFILE and m["source"]==SOURCES[row["id"]][0] and m["archive"]=="package.zip",
            "Unsupported release manifest")
    data = read(root/"package.zip")
    require(sha(data)==row["archiveSha256"],"Archive hash mismatch")
    files = unpack(data,m["files"])
    lf=m["lfPaths"]
    require(isinstance(lf,list) and all(isinstance(n,str) for n in lf) and
            len(set(lf))==len(lf) and set(lf)<=set(files),"Invalid LF profile")
    for n,b in files.items():
        b.decode("utf-8",errors="strict")
        normalized=b.replace(b"\r\n",b"\n")
        require(b"\r" not in normalized and b"\0" not in b and not b.startswith(b"\xef\xbb\xbf") and
                b==(normalized if n in lf else normalized.replace(b"\n",b"\r\n")), "Byte profile mismatch")
    require(sha(canonical(m["files"]))==row["payloadDigest"],"Payload hash mismatch")
    require(descriptor_check(row["id"],row["version"],files)==row["kind"],"Component kind mismatch")
    return files


def verify_context_pair(checked):
    core=checked.get(("core","0.3.0"))
    for version in ("0.8.0","0.9.0","0.10.0","0.11.0"):
        manager=checked.get(("manager",version))
        if core is not None and manager is not None:
            require(core["context/validator.py"]==manager["context_validator.py"],
                    "Registry Core/Manager validator mismatch")


def select(rows,cid,ver):
    identity(cid,ver)
    matching=[r for r in rows if r["id"]==cid and r["version"]==ver]
    require(len(matching)==1,"Exact component/version not in registry")
    return matching[0]


def extract(store,row,destination):
    disjoint(store,destination)
    # In-project stores must not be extracted over the source/dogfood project.
    if store.parent.name == "storage" and store.parent.parent.name == "releases":
        repo = store.parent.parent.parent
        if (repo/".git").exists():
            disjoint(repo,destination)
    require(not destination.exists() and destination.parent.is_dir(),"Destination must be new under existing parent")
    files=verify_entry(store,row)
    with tempfile.TemporaryDirectory(prefix=".release-extract-",dir=destination.parent) as temp:
        stage=Path(temp)/"payload"
        stage.mkdir()
        for name,data in files.items():
            f=stage/name
            f.parent.mkdir(parents=True,exist_ok=True)
            with f.open("xb") as out:
                out.write(data)
            require(sha(read(f))==sha(data),"Extracted byte mismatch")
        require(not destination.exists(),"Destination appeared during extraction")
        stage.rename(destination)
    return {"result":"extracted","destination":str(destination),"payloadDigest":row["payloadDigest"]}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="op",required=True)
    b=sub.add_parser("build")
    for arg in ("repo","spec","store"):
        b.add_argument("--"+arg,required=True)
    for op in ("verify","extract"):
        q=sub.add_parser(op)
        q.add_argument("--store",required=True)
        q.add_argument("--registry-sha256",required=True)
        if op=="extract":
            for arg in ("component","version","destination"):
                q.add_argument("--"+arg,required=True)
    a=p.parse_args()
    try:
        store=absolute(a.store)
        if a.op=="build":
            result=build(absolute(a.repo),absolute(a.spec),store)
        else:
            rows=registry(store,a.registry_sha256)
            if a.op=="verify":
                checked={(row["id"],row["version"]):verify_entry(store,row) for row in rows}
                verify_context_pair(checked)
                result={"result":"verified-local-candidates","components":rows}
            else:
                result=extract(store,select(rows,a.component,a.version),absolute(a.destination))
        print(json.dumps(result,indent=2))
        return 0
    except (ReleaseError, OSError, ValueError, TypeError, KeyError, AttributeError,
            zipfile.BadZipFile, subprocess.CalledProcessError) as e:
        print(f"Release operation blocked: {e}",file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())
