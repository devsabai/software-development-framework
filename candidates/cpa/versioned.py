"""Compose immutable V8 Manager candidate from the verified exact V7 distribution.

Only explicit, committed CPA overlay inputs are admitted. No Git refs or
installed payloads are modified by this builder.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import types

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PARENT="750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d"
REGISTRY="0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
CATALOG="26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c"
VERIFIER="8b3f1445f33ff58ba94b7ad5c761c126c425fadacce337c5b8e7b2c91c86eeb4"
LAUNCHER="06064a7950e8a0cd26e2a336af96a33dece264a6944ccaa70acf2642e5dcfb9c"
BOOTSTRAP="0b65a62a3c56b71c0b1a841bf0bfe4aafeafe2654b8a0f5fa143f33be475aa91"
TRUST="b171f154216356d28c3270001f8401d9ba3e1d2388705665ef66f434c57a7f59"
INPUTS=("platform_profile.py","filter_admission.py","lfs_evidence.py","safe_git_state.py",
        "adoption_review.py","windows_backup.py","git_state_adapter.py","setup_backup_adapter.py",
        "overlay.py","distribution_v8_fragment.py","versioned.py")


def require(ok,message):
    if not ok:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def replace(raw,old,new,count=1):
    require(raw.count(old)==count,"Expected exact overlay: "+repr(old))
    return raw.replace(old,new)


def committed(commit):
    require(len(commit)==40 and all(c in "0123456789abcdef" for c in commit),"Exact commit required")
    require(subprocess.check_output(["git","-C",str(ROOT),"rev-parse",commit+"^{commit}"]).decode().strip()==commit,
            "Source commit differs")
    sources={}
    for n in INPUTS:
        b=subprocess.check_output(["git","-C",str(ROOT),"show",commit+":candidates/cpa/"+n])
        require((HERE/n).read_bytes()==b,"Source differs from committed input: "+n)
        require(b"\r" not in b and b"\0" not in b,"Unexpected source byte profile")
        sources[n]=b
    return sources


def load_old(old):
    old=Path(old).absolute()
    raw=(old/"git_distribution.py").read_bytes()
    launcher=(old/"trusted_launch.py").read_bytes()
    bootstrap=(old/"bootstrap_launch.py").read_bytes()
    trust_raw=(old/"trust.json").read_bytes()
    require((sha(raw),sha(launcher),sha(bootstrap),sha(trust_raw))==(VERIFIER,LAUNCHER,BOOTSTRAP,TRUST),
            "Historical V7 trust bytes differ")
    v=types.ModuleType("verified_v7")
    exec(compile(raw,"<verified-v7>","exec"),v.__dict__)
    store=old/"store"
    require(v.parse(v.read(store/"git-pin.json",4096))=={"commit":PARENT},"Historical V7 pin differs")
    catalog,payloads,count=v.verify(store/"repository",PARENT,REGISTRY,CATALOG)
    require(count==476 and len(payloads)==26,"Historical V7 inventory differs")
    return v,raw,launcher,bootstrap,store,catalog,payloads,v.parse(trust_raw)


def compose_payload(v, old_payload, sources, source_trust):
    mod=types.ModuleType("cpa_exact_overlay")
    exec(compile(sources["overlay.py"],"<cpa-overlay>","exec"),mod.__dict__)
    man=mod.compose(dict(old_payload),sources,source_trust)
    desc=v.parse(man["manager.json"]);desc["version"]="0.16.0";desc["payload"]=sorted(man)
    man["manager.json"]=v.canonical(desc)
    for n,b in man.items():
        if n.endswith(".py"):
            compile(b,n,"exec")
    return man


def prepare(old,source_commit,destination):
    v,raw,launcher,bootstrap,store,catalog,payloads,source_trust=load_old(old)
    sources=committed(source_commit)
    man=compose_payload(v,payloads["manager","0.15.0"],sources,source_trust)
    hashes=v.file_map(man)
    manifest={"schema":"git-manager-release-v1","id":"manager","version":"0.16.0",
              "sourceCommit":source_commit,"payloadDigest":sha(v.canonical(hashes)),"files":hashes}
    manifest_raw=v.json_bytes(manifest)
    ref={k:manifest[k] for k in ("id","version","sourceCommit","payloadDigest")}
    ref["manifestSha256"]=sha(manifest_raw)
    files=v.blobs(store/"repository",v.inventory(store/"repository",PARENT,bare=True),bare=True)
    files["history/v7/distribution.json"]=files.pop("distribution.json")
    prefix="components/manager/0.16.0/"
    require(not any(n.startswith(prefix) for n in files),"Manager identity already exists")
    files[prefix+"release.json"]=manifest_raw
    files.update({prefix+"payload/"+n:b for n,b in man.items()})
    newcat={"schema":"git-distribution-v8","registrySha256":REGISTRY,"manager":ref,
            "historicalRegistrySha256":catalog["historicalRegistrySha256"],
            "retainedManagers":[catalog["manager"],*catalog["retainedManagers"]],
            "previousDistribution":{"commit":PARENT,"registrySha256":REGISTRY,"catalogSha256":CATALOG}}
    files["distribution.json"]=v.json_bytes(newcat)
    v.names_ok(list(files))
    require(sum(map(len,files.values()))<=v.MAX_TOTAL,"Distribution too large")
    split=b'\nif __name__ == "__main__":\n    main_v4()'
    require(raw.count(split)==1,"Historical verifier entry point differs")
    verifier=raw.split(split)[0]+b"\n\n"+sources["distribution_v8_fragment.py"]
    installed=replace(launcher,b'approved["version"] == "0.15.0"',b'approved["version"] == "0.16.0"')
    installed=replace(installed,b'cat["schema"] == "git-distribution-v7"',b'cat["schema"] == "git-distribution-v8"')
    boot=replace(bootstrap,b'"0.15.0"',b'"0.16.0"',2)
    boot=replace(boot,b'"git-distribution-v7"',b'"git-distribution-v8"')
    # The launcher's SHA-256 is an independent trust anchor; embed the
    # reviewed platform profile bytes in that anchor, never import from target.
    embedded=("import types as _platform_types\n"
              "_platform=_platform_types.ModuleType('verified_cpa_platform')\n"
              "exec(compile("+repr(sources["platform_profile.py"])+",'<verified-cpa-platform>','exec'),_platform.__dict__)\n").encode()
    def platformize(raw):
        start=raw.index(b"def absolute(path):")
        stop=raw.index(b"\n\ndef read(",start)
        return raw[:start]+embedded+b"\ndef absolute(path):\n    return _platform.safe_path(Path(os.path.abspath(path)),exists=False)"+raw[stop:]
    installed=platformize(installed);boot=platformize(boot)
    installed=replace(installed,b'root = Path(tmp)',b'root = absolute(tmp)')
    boot=replace(boot,b'root=Path(folder);',b'root=absolute(folder);')
    installed=replace(installed,b'[sys.executable, "-I", "-B", "-c", script',b'[sys.executable, "-I", "-B", "-X", "utf8", "-c", script')
    boot=replace(boot,b'[sys.executable,"-I","-B","-c",script',b'[sys.executable,"-I","-B","-X","utf8","-c",script')
    boot=replace(boot,b'    require(sys.platform=="linux","Controlled INS entry point requires Linux")\n    require(control.stat().st_uid==os.getuid() and stat.S_IMODE(control.stat().st_mode)==0o700,\n            "Owner-only control directory (0700) required")',
                 b'    _platform.protected_role(control)')
    boot=replace(boot,b'"Exact V5 trust differs"',b'"Exact V8 candidate trust differs"')
    for n,b in (("verifier",verifier),("installed launcher",installed),("bootstrap",boot)):
        compile(b,n,"exec")
    require(committed(source_commit)==sources,"Source changed during composition")
    dest=v.absolute(destination)
    require(not dest.exists() and dest.parent.is_dir() and ROOT!=dest and ROOT not in dest.parents
            and dest not in ROOT.parents,"New disjoint external destination required")
    dest.mkdir(mode=0o700)
    def write(n,b):
        p=dest/n;p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f:f.write(b)
    for n,b in files.items():write("distribution/"+n,b)
    write("git_distribution.py",verifier)
    write("trusted_launch.py",installed)
    write("bootstrap_launch.py",boot)
    result={"scope":"prepared-tree-not-release","sourceCommit":source_commit,"manager":ref,
            "registrySha256":REGISTRY,"catalogSha256":sha(files["distribution.json"]),
            "historicalRegistrySha256":newcat["historicalRegistrySha256"],
            "verifierSha256":sha(verifier),"launcherSha256":sha(installed),
            "bootstrapSha256":sha(boot),"distributionFiles":v.file_map(files),
            "sourceFiles":{n:sha(b) for n,b in sources.items()}}
    write("review.json",v.json_bytes(result))
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    for n in ("old-release","source-commit","destination"):p.add_argument("--"+n,required=True)
    a=p.parse_args()
    r=prepare(a.old_release,a.source_commit,a.destination)
    print(json.dumps({**{k:v for k,v in r.items() if k not in ("distributionFiles","sourceFiles")},
                     "files":len(r["distributionFiles"])},indent=2))
