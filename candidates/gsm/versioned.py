"""Compose immutable V7 Manager from the verified exact V6 distribution.

Only explicit, committed GSM overlay inputs are admitted. No Git refs or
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
PARENT="fb4a20b4546fce76c0308a20a076749e772a2d92"
REGISTRY="0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
CATALOG="99637259998cf7f30e37fdb94c4c06abf7f4f776826fd14a1cc4718844414ede"
VERIFIER="ca46194d2059cffb91345bd5dbe2ca64167581e26b8bf26504e71922dbfbcab6"
LAUNCHER="504e2bc27fcbb3753945e215bb270f3db38240db92bf457d0359f760e5c9ae75"
BOOTSTRAP="45b506a54f3693bc1a70e127048302b94d6f5d6aea255f29c9d072a284026c8d"
TRUST="8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a"
INPUTS=("git_state.py","setup_backup.py","overlay.py","distribution_v7_fragment.py","versioned.py")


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
        b=subprocess.check_output(["git","-C",str(ROOT),"show",commit+":candidates/gsm/"+n])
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
            "Historical V6 trust bytes differ")
    v=types.ModuleType("verified_v6")
    exec(compile(raw,"<verified-v6>","exec"),v.__dict__)
    store=old/"store"
    require(v.parse(v.read(store/"git-pin.json",4096))=={"commit":PARENT},"Historical V6 pin differs")
    catalog,payloads,count=v.verify(store/"repository",PARENT,REGISTRY,CATALOG)
    require(count==444 and len(payloads)==25,"Historical V6 inventory differs")
    return v,raw,launcher,bootstrap,store,catalog,payloads,v.parse(trust_raw)


def compose_payload(v, old_payload, sources, source_trust):
    mod=types.ModuleType("gsm_exact_overlay")
    exec(compile(sources["overlay.py"],"<gsm-overlay>","exec"),mod.__dict__)
    man=mod.compose(dict(old_payload),sources,source_trust)
    desc=v.parse(man["manager.json"]);desc["version"]="0.15.0";desc["payload"]=sorted(man)
    man["manager.json"]=v.canonical(desc)
    for n,b in man.items():
        if n.endswith(".py"):
            compile(b,n,"exec")
    return man


def prepare(old,source_commit,destination):
    v,raw,launcher,bootstrap,store,catalog,payloads,source_trust=load_old(old)
    sources=committed(source_commit)
    man=compose_payload(v,payloads["manager","0.14.0"],sources,source_trust)
    hashes=v.file_map(man)
    manifest={"schema":"git-manager-release-v1","id":"manager","version":"0.15.0",
              "sourceCommit":source_commit,"payloadDigest":sha(v.canonical(hashes)),"files":hashes}
    manifest_raw=v.json_bytes(manifest)
    ref={k:manifest[k] for k in ("id","version","sourceCommit","payloadDigest")}
    ref["manifestSha256"]=sha(manifest_raw)
    files=v.blobs(store/"repository",v.inventory(store/"repository",PARENT,bare=True),bare=True)
    files["history/v6/distribution.json"]=files.pop("distribution.json")
    prefix="components/manager/0.15.0/"
    require(not any(n.startswith(prefix) for n in files),"Manager identity already exists")
    files[prefix+"release.json"]=manifest_raw
    files.update({prefix+"payload/"+n:b for n,b in man.items()})
    newcat={"schema":"git-distribution-v7","registrySha256":REGISTRY,"manager":ref,
            "historicalRegistrySha256":catalog["historicalRegistrySha256"],
            "retainedManagers":[catalog["manager"],*catalog["retainedManagers"]],
            "previousDistribution":{"commit":PARENT,"registrySha256":REGISTRY,"catalogSha256":CATALOG}}
    files["distribution.json"]=v.json_bytes(newcat)
    v.names_ok(list(files))
    require(sum(map(len,files.values()))<=v.MAX_TOTAL,"Distribution too large")
    split=b'\nif __name__ == "__main__":\n    main_v4()'
    require(raw.count(split)==1,"Historical verifier entry point differs")
    verifier=raw.split(split)[0]+b"\n\n"+sources["distribution_v7_fragment.py"]
    installed=replace(launcher,b'approved["version"] == "0.14.0"',b'approved["version"] == "0.15.0"')
    installed=replace(installed,b'cat["schema"] == "git-distribution-v6"',b'cat["schema"] == "git-distribution-v7"')
    boot=replace(bootstrap,b'"0.14.0"',b'"0.15.0"',2)
    boot=replace(boot,b'"git-distribution-v6"',b'"git-distribution-v7"')
    boot=replace(boot,b'"fresh-plan","fresh-apply"',b'"git-discover","setup-backup","fresh-plan","fresh-apply"')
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
