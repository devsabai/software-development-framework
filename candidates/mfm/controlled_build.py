"""Prepare an exact V3 distribution tree from an independently reviewed Git commit.

No tag, commit, push, install or release publication. A new output directory
contains candidate bytes and review metadata only. The caller must separately
approve the exact final distribution commit and verifier before deployment.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import tempfile
import types
import zipfile

import compose

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE_COMMIT = "e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2"
BASE_REGISTRY = "27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51"
BASE_CATALOG = "1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600"
BASE_VERIFIER = "f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12"


def load(raw, name, path):
    mod = types.ModuleType(name)
    mod.__file__ = str(path)
    exec(compile(raw, str(path), "exec"), mod.__dict__)
    return mod


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def v2():
    raw = (ROOT / "releases/git_distribution.py").read_bytes()
    require(sha(raw) == BASE_VERIFIER, "Frozen V2 verifier differs from reviewed anchor")
    return load(raw, "mfm_build_v2", ROOT / "releases/git_distribution.py")


def write(root, name, data):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def archive_identity(payload):
    # Legacy identity field only, not a ZIP transport or a stored archive.
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_STORED) as z:
        for name, data in sorted(payload.items()):
            entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(entry, data)
    return sha(out.getvalue())


def commit_snapshot(repo, commit, destination, composer_sha256):
    """Copy only required committed regular blobs; never read working payloads."""
    v = v2()
    repo = v.absolute(repo)
    require(v.git(repo, "rev-parse", "--show-toplevel").decode().strip() == str(repo),
            "Expected exact source repository root")
    v.commit_value(commit)
    require(v.git(repo, "rev-parse", commit + "^{commit}").decode().strip() == commit,
            "Expected exact source commit")
    # Admit the composer by explicit independently reviewed digest and pin its
    # input code to the source commit. No checkout, tag or source mutation.
    prefix = "candidates/mfm/"
    rows = v.inventory(repo, commit, prefix=prefix)
    composer_path = prefix + "compose.py"
    composer = v.blobs(repo, {composer_path: rows[composer_path]})[composer_path]
    require(sha(composer) == v.hash_value(composer_sha256), "Committed composer digest mismatch")
    require(composer == (HERE / "compose.py").read_bytes(),
            "Build tool/composer revision differs; review exact build revision")
    wanted = {composer_path: rows[composer_path]}
    for name in ("distribution_v3_fragment.py", "module_activation.py", "shared_installation.py",
                 "layout_transaction.py", "shared_workflow.py", "mfm_operator.py",
                 "shared_installation_gitignore.txt", "fresh_setup.py", "shared_output_review.py",
                 "trusted_launch.py", "transition_rehearsal.py", "migration_operator.py"):
        n = prefix + name
        wanted[n] = rows[n]
    for cid, (folder, descriptor, old, new) in compose.SPECS.items():
        table = v.inventory(repo, commit, prefix=folder + "/")
        desc_path = folder + "/" + descriptor
        desc = v.parse(v.blobs(repo, {desc_path: table[desc_path]})[desc_path])
        require(desc["id"] == cid and desc["version"] == old, "Unexpected committed baseline")
        v.names_ok(desc["payload"])
        require(desc_path in {folder + "/" + n for n in desc["payload"]}, "Missing descriptor member")
        for n in desc["payload"]:
            path = folder + "/" + n
            wanted[path] = table[path]
    n = "releases/git_distribution.py"
    table = v.inventory(repo, commit, prefix=n)
    wanted[n] = table[n]
    raw = v.blobs(repo, wanted)
    require(sha(raw[n]) == BASE_VERIFIER, "Committed V2 verifier differs")
    for path, data in raw.items():
        write(destination, path, data)
    return {"sourceCommit": commit, "sourceFiles": {k: sha(b) for k, b in raw.items()}}


def distribution_files(composed, inventory, source_commit, old_store):
    """Construct exact candidate tree bytes; no Git object writes."""
    v = load((composed / "releases/git_distribution.py").read_bytes(),
             "mfm_build_v3", composed / "releases/git_distribution.py")
    old_store = v.absolute(old_store)
    pin = v.parse(v.read(old_store / "git-pin.json", 4096))
    require(pin == {"commit": BASE_COMMIT}, "Expected reviewed V2 distribution store")
    old_cat, _, _ = v.verify_v2(old_store / "repository", BASE_COMMIT, BASE_REGISTRY, BASE_CATALOG)
    old_files = v.blobs(old_store / "repository",
                        v.inventory(old_store / "repository", BASE_COMMIT, bare=True), bare=True)
    files = {}
    for name, raw in old_files.items():
        if name == "registry.json":
            name = "registries/" + BASE_REGISTRY + "/registry.json"
        elif name == "distribution.json":
            name = "history/v2/distribution.json"
        files[name] = raw
    registry = v.parse(old_files["registry.json"])
    seen = {(row["id"], row["version"]) for row in registry["components"]}
    v.commit_value(source_commit)
    for cid, (folder, descriptor, _, version) in compose.SPECS.items():
        item = inventory["components"][cid]
        require(item["version"] == version, "Unexpected candidate version")
        payload = {n: v.read(composed / folder / n) for n in item["files"]}
        hashes = v.file_map(payload)
        require(hashes == item["files"], "Composed bytes changed")
        prefix = "components/" + cid + "/" + version + "/"
        require((cid, version) not in seen and not any(n.startswith(prefix) for n in files),
                "Version identity already exists")
        digest = v.sha(v.canonical(hashes))
        if cid == "manager":
            m = {"schema": "git-manager-release-v1", "id": cid, "version": version,
                 "sourceCommit": source_commit, "payloadDigest": digest, "files": hashes}
            raw = v.json_bytes(m)
            ref = {k: m[k] for k in ("id", "version", "sourceCommit", "payloadDigest")}
            ref["manifestSha256"] = v.sha(raw)
        else:
            row = {"id": cid, "version": version,
                   "kind": "core" if cid == "core" else
                           "shared-infrastructure" if cid == "document-publishing" else "module",
                   "commit": source_commit, "tag": cid + "/v" + version,
                   "payloadDigest": digest, "archiveSha256": archive_identity(payload)}
            m = {"schema": "local-release-manifest-v1", "status": "local-pilot-candidate",
                 **row, "source": folder, "profile": "utf8-explicit-eol-v1", "files": hashes,
                 "archive": "package.zip", "lfPaths": sorted(payload)}
            raw = v.json_bytes(m)
            registry["components"].append({**row, "manifestSha256": v.sha(raw)})
        files[prefix + "release.json"] = raw
        files.update({prefix + "payload/" + n: b for n, b in payload.items()})
    files["registry.json"] = v.json_bytes(registry)
    anchor = v.sha(files["registry.json"])
    history = sorted([BASE_REGISTRY, *old_cat["historicalRegistrySha256"]])
    cat = {"schema": "git-distribution-v3", "registrySha256": anchor, "manager": ref,
           "historicalRegistrySha256": history,
           "retainedManagers": [old_cat["manager"], *old_cat["retainedManagers"]],
           "previousDistribution": {"commit": BASE_COMMIT, "registrySha256": BASE_REGISTRY,
                                    "catalogSha256": BASE_CATALOG}}
    files["distribution.json"] = v.json_bytes(cat)
    v.names_ok(list(files))
    require(sum(map(len, files.values())) <= v.MAX_TOTAL, "Distribution exceeds byte limit")
    return files, {"sourceCommit": source_commit, "registrySha256": anchor,
                   "catalogSha256": v.sha(files["distribution.json"]),
                   "historicalRegistrySha256": history, "manager": ref,
                   "verifierSha256": inventory["verifierSha256"],
                   "distributionFiles": {n: sha(b) for n, b in files.items()},
                   "scope": "prepared-tree-not-release"}


def prepare(repo, commit, destination, *, composer_sha256, inventory_sha256, old_store):
    v = v2()
    repo, dest = v.absolute(repo), v.absolute(destination)
    require(dest.parent.is_dir() and not dest.exists(), "New output directory required")
    require(dest != repo and dest not in repo.parents and
            (repo not in dest.parents or (repo / ".workspace/work") in dest.parents),
            "Output cannot overlap source or live managed paths")
    old_store = v.absolute(old_store)
    require(dest != old_store and old_store not in dest.parents and dest not in old_store.parents,
            "Output cannot overlap historical store")
    with tempfile.TemporaryDirectory(prefix="mfm-exact-source-") as tmp:
        tmp = Path(tmp)
        snapshot = tmp / "source"
        snapshot.mkdir()
        source_info = commit_snapshot(repo, commit, snapshot, composer_sha256)
        composer_path = snapshot / "candidates/mfm/compose.py"
        composer = load(composer_path.read_bytes(), "mfm_committed_composer", composer_path)
        composed = tmp / "composed"
        inventory = composer.compose(composed)
        require(sha(composer.canonical(inventory)) == v.hash_value(inventory_sha256),
                "Composed candidate differs from independently reviewed inventory")
        files, review = distribution_files(composed, inventory, commit, old_store)
        dest.mkdir()
        for n, data in files.items():
            write(dest / "distribution", n, data)
        write(dest, "git_distribution.py", (composed / "releases/git_distribution.py").read_bytes())
        launcher = (snapshot / "candidates/mfm/trusted_launch.py").read_bytes()
        write(dest, "trusted_launch.py", launcher)
        review.update(source_info, inventorySha256=inventory_sha256, launcherSha256=sha(launcher))
        write(dest, "review.json", composer.canonical(review))
        require(all(sha((dest / "distribution" / n).read_bytes()) == h
                    for n, h in review["distributionFiles"].items()), "Output readback differs")
        return review


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for n in ("repo", "commit", "destination", "composer-sha256", "inventory-sha256", "old-store"):
        p.add_argument("--" + n, required=True)
    a = p.parse_args()
    result = prepare(a.repo, a.commit, a.destination, composer_sha256=a.composer_sha256,
                     inventory_sha256=a.inventory_sha256, old_store=a.old_store)
    print(json.dumps({k: v for k, v in result.items() if k not in ("sourceFiles", "distributionFiles")},
                     indent=2))
