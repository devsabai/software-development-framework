"""Compose and build V3 distribution strictly in a disposable Git fixture.

Uses existing independently pinned V2 objects read-only. Source and distribution
commits created here are fixture identities, never actual release identities.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import types

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "candidates/mfm"))
import compose
import controlled_build
del sys.path[0]
spec = importlib.util.spec_from_file_location("mfm_fixture_archive", ROOT / "releases/local_release.py")
archive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(archive)

BASE_COMMIT = "e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2"
BASE_REGISTRY = "27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51"
BASE_CATALOG = "1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600"


def git(repo, *args, data=None):
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0",
               GIT_AUTHOR_NAME="Disposable MFM Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Disposable MFM Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")
    return subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull,
                           "-c", "commit.gpgsign=false", "-C", str(repo), *args],
                          input=data, env=env, check=True, capture_output=True).stdout


def write(root, name, raw):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("xb") as f:
        f.write(raw)


def commit(repo, parent=None):
    git(repo, "add", "-f", "--", ".")
    tree = git(repo, "write-tree").decode().strip()
    args = ["commit-tree", tree, "-m", "Disposable MFM test fixture"]
    if parent:
        args.extend(["-p", parent])
    oid = git(repo, *args).decode().strip()
    git(repo, "update-ref", "refs/heads/fixture", oid)
    return oid


def build(base, original):
    base, original = Path(base).absolute(), Path(original).absolute()
    if base == ROOT or ROOT in base.parents or base in ROOT.parents:
        raise ValueError("V3 fixture must be outside source Project")
    source = base / "composed"
    inventory = compose.compose(source)
    verifier_path = source / "releases/git_distribution.py"
    verifier = types.ModuleType("mfm_v3_verifier")
    exec(compile(verifier_path.read_bytes(), str(verifier_path), "exec"), verifier.__dict__)

    # Build from an exact disposable committed source snapshot, not composed
    # or dirty working bytes. The source Project itself is never committed.
    reviewed = base / "reviewed-source"
    reviewed.mkdir()
    for cid, (folder, descriptor, _, version) in compose.SPECS.items():
        desc = json.loads((ROOT / folder / descriptor).read_bytes())
        for n in desc["payload"]:
            write(reviewed, folder + "/" + n, (ROOT / folder / n).read_bytes())
    for name in ("compose.py", "distribution_v3_fragment.py", "module_activation.py",
                 "shared_installation.py", "layout_transaction.py", "shared_workflow.py",
                 "mfm_operator.py", "shared_installation_gitignore.txt", "fresh_setup.py",
                 "shared_output_review.py", "trusted_launch.py", "transition_rehearsal.py", "migration_operator.py"):
        write(reviewed, "candidates/mfm/" + name, (ROOT / "candidates/mfm" / name).read_bytes())
    write(reviewed, "releases/git_distribution.py", (ROOT / "releases/git_distribution.py").read_bytes())
    write(reviewed, ".gitattributes", b"* -text !eol\n")
    git(reviewed, "init", "-q", "--template=")
    source_commit = commit(reviewed)
    # A dirty working file must not affect the exact committed build.
    working = reviewed / "core/README.md"
    working.write_bytes(working.read_bytes() + b"\nUnreviewed working tree edit\n")
    prepared = base / "prepared-distribution"
    composer_sha = hashlib.sha256((ROOT / "candidates/mfm/compose.py").read_bytes()).hexdigest()
    inventory_sha = hashlib.sha256(compose.canonical(inventory)).hexdigest()
    review = controlled_build.prepare(reviewed, source_commit, prepared,
                                      composer_sha256=composer_sha,
                                      inventory_sha256=inventory_sha, old_store=original)
    assert review["sourceCommit"] == source_commit
    assert review["sourceFiles"]["core/README.md"] != hashlib.sha256(working.read_bytes()).hexdigest()
    assert (prepared / "git_distribution.py").read_bytes() == verifier_path.read_bytes()
    try:
        controlled_build.prepare(reviewed, source_commit, base / "rejected",
                                 composer_sha256=composer_sha,
                                 inventory_sha256="0"*64, old_store=original)
    except ValueError:
        pass
    else:
        raise AssertionError("Unreviewed inventory was accepted")
    assert not (base / "rejected").exists()

    dist = prepared / "distribution"
    git(dist, "init", "-q", "--template=")
    git(dist, "fetch", "--no-tags", str(original / "repository"), BASE_COMMIT)
    commit_id = commit(dist, BASE_COMMIT)
    store = base / "store"
    repo = store / "repository"
    repo.mkdir(parents=True)
    git(repo, "init", "--bare", "-q", "--template=")
    git(repo, "fetch", "--no-tags", str(dist), commit_id)
    write(store, "git-pin.json", verifier.json_bytes({"commit": commit_id}))
    approved = {k: review["manager"][k] for k in ("version", "sourceCommit", "manifestSha256", "payloadDigest")}
    approved.update(distributionCommit=commit_id, registrySha256=review["registrySha256"],
                    catalogSha256=review["catalogSha256"],
                    historicalRegistrySha256=review["historicalRegistrySha256"],
                    verifierSha256=review["verifierSha256"])
    verified_cat, payloads, count = verifier.verify(repo, commit_id,
        approved["registrySha256"], approved["catalogSha256"])
    assert verified_cat["manager"] == review["manager"]
    assert count == len(review["distributionFiles"])
    return source, verifier_path, store, approved, inventory, count


def load_controlled(base, release, trust_sha256, launcher_sha256):
    """Run the same tests against exact independently pinned local release bytes.

    Read the controlled store without mutating it; all installations and
    injected failures remain inside the test's temporary directory.
    """
    base, release = Path(base).absolute(), Path(release).absolute()
    trust = (release / "trust.json").read_bytes()
    assert hashlib.sha256(trust).hexdigest() == trust_sha256
    approved = json.loads(trust)
    raw = (release / "git_distribution.py").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == approved["verifierSha256"]
    launcher = (release / "trusted_launch.py").read_bytes()
    assert hashlib.sha256(launcher).hexdigest() == launcher_sha256
    verifier = types.ModuleType("mfm_exact_controlled_verifier")
    exec(compile(raw, "<verified-controlled-release>", "exec"), verifier.__dict__)
    store = release / "store"
    cat, payloads, count = verifier.verify(store / "repository", approved["distributionCommit"],
        approved["registrySha256"], approved["catalogSha256"])
    assert cat["manager"] == {"id": "manager", **{k: approved[k] for k in
        ("version", "sourceCommit", "manifestSha256", "payloadDigest")}}
    assert cat["historicalRegistrySha256"] == approved["historicalRegistrySha256"]
    assert verifier.parse((store / "git-pin.json").read_bytes()) == {"commit": approved["distributionCommit"]}
    source = base / "composed"
    inventory = {"components": {}, "verifierSha256": approved["verifierSha256"],
                 "scope": "source-candidate-not-release"}
    for cid, (folder, _, _, version) in compose.SPECS.items():
        payload = payloads[cid, version]
        for n, data in payload.items():
            write(source, folder + "/" + n, data)
        inventory["components"][cid] = {"version": version, "files": verifier.file_map(payload)}
    review = json.loads((release / "review.json").read_bytes())
    assert review["sourceCommit"] == approved["sourceCommit"]
    assert review["launcherSha256"] == launcher_sha256
    assert hashlib.sha256(compose.canonical(inventory)).hexdigest() == review["inventorySha256"]
    verifier_path = source / "releases/git_distribution.py"
    write(source, "releases/git_distribution.py", raw)
    write(base / "prepared-distribution", "trusted_launch.py", launcher)
    return source, verifier_path, store, approved, inventory, count
