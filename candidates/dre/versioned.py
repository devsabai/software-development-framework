"""DEC-072 versioned composition from independently admitted V3 payloads.

This builds source candidate bytes and a V4 distribution tree, not a release
commit, tag or installed state. The caller supplies a reviewed source identity
and must compare the deterministic candidate inventory before publication.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import types

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location("dre_overlay", HERE / "compose.py")
overlay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(overlay)
mfm = overlay.mfm
PARENT = "e11ce044424d6eea8d373cb67d66b9caf6610b48"
REGISTRY = "1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94"
CATALOG = "4cb2901d4e1add0c79e984e1cd50d7670a3b2c143febf46e731043c82b58bac5"
VERIFIER = "1928b3e8206e30d326ea88d020ab72bdfd8fd74db6b902c3f9d74a20cd128201"
TARGETS = {"core": "0.3.1", "project-management": "0.1.3",
           "requirement-engineering": "0.1.3", "document-publishing": "0.12.0"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load(raw):
    v = types.ModuleType("dre_verified_distribution")
    exec(compile(raw, "<verified-distribution>", "exec"), v.__dict__)
    return v


def v3(verifier_path, store):
    raw = Path(verifier_path).read_bytes()
    mfm.require(sha(raw) == VERIFIER, "Historical V3 verifier differs")
    v = load(raw)
    store = v.absolute(store)
    mfm.require(v.parse(v.read(store / "git-pin.json", 4096)) == {"commit": PARENT},
                "Historical V3 pin differs")
    cat, payloads, count = v.verify(store / "repository", PARENT, REGISTRY, CATALOG)
    mfm.require(count == 337 and len(payloads) == 21, "Historical V3 inventory differs")
    return raw, v, cat, payloads


def verifier_bytes(raw):
    mfm.require(sha(raw) == VERIFIER, "Historical V3 verifier differs")
    marker = b'\nif __name__ == "__main__":'
    mfm.require(raw.count(marker) == 1, "Historical verifier CLI boundary differs")
    return raw.split(marker)[0] + b"\n\n" + mfm.source_bytes(HERE / "distribution_v4_fragment.py")


def components(payloads):
    # Verify working baseline composition still reproduces the exact old
    # release, not just the same version. Use only new DEC-072 changes.
    for cid in ("manager", "document-publishing"):
        old = "0.12.0" if cid == "manager" else "0.11.2"
        mfm.require(mfm.component(cid) == payloads[cid, old],
                    "Baseline composition differs from admitted V3: " + cid)
    pub = overlay.publishing()
    desc = json.loads(pub["publishing.json"])
    desc["update"] = {"directFrom": ["0.11.1", "0.11.2"], "migrations": []}
    pub["publishing.json"] = mfm.canonical(desc)
    pub["INSTALLED.md"] = pub["INSTALLED.md"].replace(
        b"0.11.2 local draft pilot candidate", b"0.12.0 local draft pilot candidate")
    man = overlay.manager_inventory()
    d = json.loads(payloads["manager", "0.12.0"]["manager.json"])
    d["version"] = "0.12.1"
    man["pilot.py"] = mfm.replace(man["pilot.py"], 'VERSION = "0.12.0"', 'VERSION = "0.12.1"')
    man["pilot.py"] = mfm.replace(man["pilot.py"], '"git-distribution-v2", "git-distribution-v3"',
                                  '"git-distribution-v2", "git-distribution-v3", "git-distribution-v4"')
    man["mfm_operator.py"] = man["mfm_operator.py"].replace(b'"0.12.0"', b'"0.12.1"')
    man["migration_operator.py"] = man["migration_operator.py"].replace(
        b'"document-publishing": "0.11.2"', b'"document-publishing": "0.12.0"').replace(
        b'new["managerVersion"] == "0.12.0"', b'new["managerVersion"] == "0.12.1"')
    man["README.md"] += b"\nDEC-072 Manager 0.12.1: exact ignored Node npm .bin link exception in migration inventory only.\n"
    man["README.md"] = man["README.md"].replace(b"0.12.0 source candidate", b"0.12.1 source candidate")
    d["payload"] = sorted([*man, "manager.json"])
    man["manager.json"] = mfm.canonical(d)
    return {("manager", "0.12.1"): man, ("document-publishing", "0.12.0"): pub}


def launcher_bytes():
    raw = mfm.source_bytes(HERE.parent / "mfm/trusted_launch.py")
    mfm.require(sha(raw) == "d38b80d56514ff9e6f0cbda9a0bf656fb902ccfbeccafb98281e18c25d260373",
                "Historical launcher source differs")
    return mfm.replace(mfm.replace(raw, 'approved["version"] == "0.12.0"',
                                  'approved["version"] == "0.12.1"'),
                       'cat["schema"] == "git-distribution-v3"', 'cat["schema"] == "git-distribution-v4"')


def source_paths():
    paths = {"releases/git_distribution.py", "candidates/mfm/compose.py",
             "candidates/mfm/trusted_launch.py", "candidates/mfm/distribution_v3_fragment.py"}
    for cid in ("manager", "document-publishing"):
        folder, descriptor, _, _ = mfm.SPECS[cid]
        d = json.loads(mfm.source_bytes(ROOT / folder / descriptor))
        paths.update(folder + "/" + n for n in d["payload"])
    paths.update("candidates/mfm/" + n for n in (
        "module_activation.py", "shared_installation.py", "layout_transaction.py",
        "shared_workflow.py", "mfm_operator.py", "shared_installation_gitignore.txt",
        "fresh_setup.py", "transition_rehearsal.py", "migration_operator.py",
        "shared_output_review.py"))
    paths.update("candidates/dre/" + n for n in (
        "compose.py", "versioned.py", "distribution_v4_fragment.py",
        "node_inventory.py", "renderer_service.py"))
    return sorted(paths)


def verify_source(v, commit):
    # Build only when every input is exactly the reviewed regular Git blob.
    # No dirty source bytes may be labeled with an unrelated commit.
    mfm.require(v.git(ROOT,"rev-parse","--show-toplevel").decode().strip()==str(ROOT),
                "Expected exact source repository root")
    mfm.require(v.git(ROOT,"rev-parse",commit+"^{commit}").decode().strip()==commit,
                "Expected exact source commit")
    paths = source_paths()
    rows = {}
    for prefix in ("manager/", "publishing/", "candidates/mfm/", "candidates/dre/",
                   "releases/git_distribution.py"):
        table = v.inventory(ROOT,commit,prefix=prefix)
        rows.update({n:table[n] for n in paths if n in table})
    mfm.require(set(rows)==set(paths), "Incomplete committed source inputs")
    committed = v.blobs(ROOT,rows)
    mfm.require(all(mfm.source_bytes(ROOT/n)==b for n,b in committed.items()),
                "Working source differs from exact committed inputs")
    return v.file_map(committed)


def prepare(old_verifier, old_store, source_commit, destination, *, expected_inventory):
    raw, v, cat, old = v3(old_verifier, old_store)
    v.commit_value(source_commit)
    source_hashes = verify_source(v, source_commit)
    payloads = components(old)
    new_verifier = verifier_bytes(raw)
    launcher = launcher_bytes()
    inv = {"components": {cid: {"version": ver, "files": v.file_map(p)}
                         for (cid,ver),p in payloads.items()},
           "verifierSha256": sha(new_verifier), "launcherSha256": sha(launcher)}
    inv_digest = sha(mfm.canonical(inv))
    mfm.require(inv_digest == expected_inventory, "Candidate inventory differs")
    mfm.require(verify_source(v, source_commit)==source_hashes, "Source changed during composition")
    old_files = v.blobs(Path(old_store)/"repository",
                       v.inventory(Path(old_store)/"repository", PARENT, bare=True), bare=True)
    files = {}
    for name, data in old_files.items():
        if name == "registry.json":
            name = "registries/" + REGISTRY + "/registry.json"
        elif name == "distribution.json":
            name = "history/v3/distribution.json"
        files[name] = data
    registry = v.parse(old_files["registry.json"])
    import io
    import stat
    import zipfile
    for (cid,ver),payload in payloads.items():
        hashes = v.file_map(payload)
        digest = v.sha(v.canonical(hashes))
        prefix = "components/" + cid + "/" + ver + "/"
        mfm.require(not any(n.startswith(prefix) for n in files), "Version identity exists")
        if cid == "manager":
            manifest = {"schema": "git-manager-release-v1", "id": cid, "version": ver,
                        "sourceCommit": source_commit, "payloadDigest": digest, "files": hashes}
            data = v.json_bytes(manifest)
            ref = {k:manifest[k] for k in ("id","version","sourceCommit","payloadDigest")}
            ref["manifestSha256"] = sha(data)
        else:
            buf = io.BytesIO()
            with zipfile.ZipFile(buf,"w",compression=zipfile.ZIP_STORED) as z:
                for n,b in sorted(payload.items()):
                    e = zipfile.ZipInfo(n,date_time=(1980,1,1,0,0,0))
                    e.create_system = 3
                    e.external_attr = (stat.S_IFREG | 0o644) << 16
                    z.writestr(e,b)
            row = {"id":cid,"version":ver,"kind":"shared-infrastructure","commit":source_commit,
                   "tag":cid+"/v"+ver,"payloadDigest":digest,"archiveSha256":sha(buf.getvalue())}
            manifest = {"schema":"local-release-manifest-v1","status":"local-pilot-candidate",
                        **row,"source":"publishing","profile":"utf8-explicit-eol-v1",
                        "files":hashes,"archive":"package.zip","lfPaths":sorted(payload)}
            data = v.json_bytes(manifest)
            registry["components"].append({**row,"manifestSha256":sha(data)})
        files[prefix+"release.json"] = data
        files.update({prefix+"payload/"+n:b for n,b in payload.items()})
    files["registry.json"] = v.json_bytes(registry)
    anchor = sha(files["registry.json"])
    historical = sorted([REGISTRY,*cat["historicalRegistrySha256"]])
    catalogue = {"schema":"git-distribution-v4","registrySha256":anchor,"manager":ref,
                 "historicalRegistrySha256":historical,
                 "retainedManagers":[cat["manager"],*cat["retainedManagers"]],
                 "previousDistribution":{"commit":PARENT,"registrySha256":REGISTRY,"catalogSha256":CATALOG}}
    files["distribution.json"] = v.json_bytes(catalogue)
    v.names_ok(list(files))
    mfm.require(sum(map(len,files.values())) <= v.MAX_TOTAL, "Distribution byte limit")
    dest = v.absolute(destination)
    mfm.require(not dest.exists() and dest.parent.is_dir() and dest != ROOT and
                ROOT not in dest.parents and dest not in ROOT.parents,
                "New external candidate directory required")
    dest.mkdir()
    def write(n,b):
        p=dest/n
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f:f.write(b)
    for n,b in files.items():write("distribution/"+n,b)
    write("git_distribution.py",new_verifier)
    write("trusted_launch.py",launcher)
    write("inventory.json",mfm.canonical(inv))
    result={"scope":"prepared-tree-not-release","sourceCommit":source_commit,"manager":ref,
            "registrySha256":anchor,"catalogSha256":sha(files["distribution.json"]),
            "historicalRegistrySha256":historical,"inventorySha256":inv_digest,
            "verifierSha256":sha(new_verifier),"launcherSha256":sha(launcher),
            "distributionFiles":v.file_map(files), "sourceFiles":source_hashes}
    write("review.json",mfm.canonical(result))
    return result


def main():
    import argparse
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for n in ("old-verifier", "old-store", "source-commit", "destination", "expected-inventory"):
        p.add_argument("--" + n, required=True)
    a = p.parse_args()
    r = prepare(a.old_verifier,a.old_store,a.source_commit,a.destination,
                expected_inventory=a.expected_inventory)
    print(json.dumps({k:v for k,v in r.items() if k not in ("sourceFiles","distributionFiles")},
                     indent=2))


if __name__ == "__main__":
    main()
