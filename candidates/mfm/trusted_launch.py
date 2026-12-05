"""Independent launcher for a reviewed V3 Manager, using only stdlib initially.

Run a separately reviewed copy of this launcher from outside the target.
The caller supplies independent SHA-256 anchors; a tracked configuration alone
is not authority. No tracked Manager Python executes until its exact inventory
and the exact verifier have been authenticated. Verified copies execute in an
isolated Python process; this is not a sandbox against arbitrary host writers.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import types


def require(ok, message):
    if not ok:
        raise ValueError(message)


def absolute(path):
    p = Path(os.path.abspath(path))
    for q in reversed((p, *p.parents)):
        try:
            info = q.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and
                not getattr(info, "st_file_attributes", 0) & 0x400,
                "Unsafe path: " + str(q))
    return p


def read(path, limit):
    p = absolute(path)
    info = p.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size <= limit,
            "Expected bounded single-link regular file")
    raw = p.read_bytes()
    require(len(raw) == info.st_size and len(raw) <= limit, "File changed during read")
    return raw


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pairs(items):
    d = {}
    for k, v in items:
        require(k not in d, "Duplicate trust field")
        d[k] = v
    return d


def parse(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                      parse_constant=lambda v: (_ for _ in ()).throw(ValueError("Invalid constant")))


def trust_file(project, path, digest):
    path = absolute(path)
    require(project not in path.parents, "Independent trust input must be outside Project")
    raw = read(path, 65536)
    require(sha(raw) == digest, "Independent trust file digest differs")
    approved = parse(raw)
    require(isinstance(approved, dict) and set(approved) == {
        "version", "sourceCommit", "manifestSha256", "payloadDigest", "verifierSha256",
        "distributionCommit", "registrySha256", "catalogSha256", "historicalRegistrySha256"},
        "Unexpected trust profile")
    require(approved["version"] == "0.12.0", "Only the new Manager profile is supported")
    return approved


def verify(project, store, approved):
    project, store = absolute(project), absolute(store)
    home = project / ".framework/manager"
    require(store.parent == home / "releases" and store.is_dir(), "Unexpected release-store role")
    require(parse(read(store / "git-pin.json", 4096)) == {"commit": approved["distributionCommit"]},
            "Distribution pin differs")
    ver = approved["version"]
    verifier = home / "bin/release-verifier" / ver / "git_distribution.py"
    require({p.name for p in verifier.parent.iterdir()} == {"git_distribution.py"},
            "Verifier inventory differs")
    raw = read(verifier, 2 * 1024 * 1024)
    require(sha(raw) == approved["verifierSha256"], "Verifier digest differs")
    mod = types.ModuleType("mfm_independently_verified_distribution")
    mod.__file__ = str(verifier)
    exec(compile(raw, str(verifier), "exec"), mod.__dict__)
    cat, payloads, _ = mod.verify(store / "repository", approved["distributionCommit"],
                                 approved["registrySha256"], approved["catalogSha256"])
    require(cat["schema"] == "git-distribution-v3" and
            cat["manager"] == {"id": "manager", **{k: approved[k] for k in
                              ("version", "sourceCommit", "manifestSha256", "payloadDigest")}} and
            cat["historicalRegistrySha256"] == approved["historicalRegistrySha256"],
            "Approved V3 identity differs")
    expected = payloads["manager", ver]
    actual = home / "bin" / ver
    seen = set()
    require(actual.is_dir(), "Tracked Manager missing")
    for folder, dirs, files in os.walk(actual, followlinks=False):
        base = absolute(folder)
        for n in dirs:
            d = absolute(base / n)
            require(d.is_dir() and any(k.startswith(d.relative_to(actual).as_posix() + "/")
                                       for k in expected), "Unexpected Manager directory")
        for n in files:
            p = base / n
            key = p.relative_to(actual).as_posix()
            require(key in expected and read(p, 2 * 1024 * 1024) == expected[key],
                    "Tracked Manager byte drift: " + key)
            seen.add(key)
    require(seen == set(expected), "Tracked Manager inventory differs")
    return expected


def launch(project, store, trust, digest, args, *, fixture_root=None):
    project = absolute(project)
    require(project.is_dir(), "Existing Project required")
    trust = absolute(trust)
    approved = trust_file(project, trust, digest)
    payload = verify(project, store, approved)
    # Only explicit subcommand arguments; trust/target options cannot be
    # substituted by an extra occurrence in the forwarded argument vector.
    require(args and args[0] in {"status", "git-check", "install-plan", "install-apply",
                "personal-plan", "personal-apply", "session", "recover-plan", "recover",
                "transition-plan", "transition-apply", "transition-recover-plan", "transition-recover"},
            "Unsupported operation")
    forbidden = ("--project", "--store", "--trust-file", "--trust-sha256", "--fixture-root",
                 "--installed-project")
    require(not any(any(a == f or a.startswith(f + "=") for f in forbidden) for a in args),
            "Forwarded target/trust substitution forbidden")
    if fixture_root is None:
        # Actual adoption is a separate gate; these operations are valid only
        # after the new installed layout and independent release are approved.
        scope = ["--installed-project"]
    else:
        scope = ["--fixture-root", str(absolute(fixture_root))]
    with tempfile.TemporaryDirectory(prefix="mfm-verified-operator-") as tmp:
        root = Path(tmp)
        require(project not in root.parents and root not in project.parents,
                "Verified runtime must be outside Project")
        for name, data in payload.items():
            p = root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("xb") as f:
                f.write(data)
        require(all(read(root / n, 2 * 1024 * 1024) == b for n, b in payload.items()),
                "Verified copy differs")
        # Recheck actual tracked payload and independent trust immediately
        # before running the verified copy. The operator checks again.
        require(trust_file(project, trust, digest) == approved and verify(project, store, approved) == payload,
                "Trust or tracked payload changed before launch")
        script = ("import sys,runpy; root=sys.argv.pop(1); sys.path.insert(0,root); "
                  "sys.argv[0]=root+'/mfm_operator.py'; "
                  "runpy.run_path(sys.argv[0],run_name='__main__')")
        cmd = [sys.executable, "-I", "-B", "-c", script, str(root),
               "--project", str(project), "--store", str(absolute(store)),
               "--trust-file", str(trust), "--trust-sha256", digest, *scope, *args]
        return subprocess.run(cmd, cwd=root, check=False).returncode


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for n in ("project", "store", "trust-file", "trust-sha256"):
        p.add_argument("--" + n, required=True)
    p.add_argument("--fixture-root")
    p.add_argument("operation", nargs=argparse.REMAINDER)
    a = p.parse_args()
    try:
        sys.exit(launch(a.project, a.store, a.trust_file, a.trust_sha256, a.operation,
                        fixture_root=a.fixture_root))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("Verified launch blocked: " + str(exc), file=sys.stderr)
        sys.exit(1)
