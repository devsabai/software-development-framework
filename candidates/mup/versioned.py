"""Prepare immutable V6 distribution from independently verified exact V5.

Only committed MUP inputs are admitted for release composition. This script
does not create refs, tags, commits, or perform an installation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import types

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PARENT="11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2"
REGISTRY="0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
CATALOG="eb442fd89fafa81aaac9c23cca196a81f715e908f6892b784ad367067d7bde3d"
VERIFIER="b893517b135ddd36bbc3328c02bdd5808edb7a0c18c2caf6e63d3885ebad3cd4"
LAUNCHER="cd5636797ebd7421ed6ff0b5ea5cff32593c2fd49a5fa5778ebd65dd22922c3e"
BOOTSTRAP="7b679b48ba3742eb52843c8cc491b123fa4c1f33be32da335e2d4c6e1c7553b9"
INPUTS=("manager_upgrade.py","manager_upgrade_contract.py","manager_upgrade_cli.py",
        "distribution_v6_fragment.py","versioned.py")
OPS=("upgrade-backup","upgrade-plan","upgrade-apply","upgrade-recover-plan","upgrade-recover")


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
        b=subprocess.check_output(["git","-C",str(ROOT),"show",commit+":candidates/mup/"+n])
        require((HERE/n).read_bytes()==b,"Source differs from committed input: "+n)
        require(b"\r" not in b and b"\0" not in b,"Unexpected source byte profile")
        sources[n]=b
    return sources


def load_old(old):
    old=Path(old).absolute()
    raw=(old/"git_distribution.py").read_bytes()
    launcher=(old/"trusted_launch.py").read_bytes()
    bootstrap=(old/"bootstrap_launch.py").read_bytes()
    require((sha(raw),sha(launcher),sha(bootstrap))==(VERIFIER,LAUNCHER,BOOTSTRAP),
            "Historical V5 trust bytes differ")
    v=types.ModuleType("verified_v5")
    exec(compile(raw,"<verified-v5>","exec"),v.__dict__)
    store=old/"store"
    require(v.parse(v.read(store/"git-pin.json",4096))=={"commit":PARENT},"Historical V5 pin differs")
    catalog,payloads,count=v.verify(store/"repository",PARENT,REGISTRY,CATALOG)
    require(count==414 and len(payloads)==24,"Historical V5 inventory differs")
    return v,raw,launcher,bootstrap,store,catalog,payloads


def compose_payload(v, old_payload, sources):
    man=dict(old_payload)
    man["pilot.py"]=replace(man["pilot.py"],b'VERSION = "0.13.0"',b'VERSION = "0.14.0"')
    man["pilot.py"]=replace(man["pilot.py"],b'"git-distribution-v4", "git-distribution-v5")',
                            b'"git-distribution-v4", "git-distribution-v5", "git-distribution-v6")')
    man["mfm_operator.py"]=replace(man["mfm_operator.py"],b'"0.13.0"',b'"0.14.0"',3)
    ins=replace(man["ins_operator.py"],b'"0.13.0"',b'"0.14.0"',3)
    route=(b'    argv = sys.argv[1:] if argv is None else argv\n'
           b'    if len(argv) > 12 and argv[12] in '+repr(OPS).encode()+b':\n'
           b'        from manager_upgrade_cli import main as upgrade_main\n'
           b'        return upgrade_main(argv)\n')
    ins=replace(ins,b'def main(argv=None):\n',b'def main(argv=None):\n'+route)
    man["ins_operator.py"]=ins
    for n in ("manager_upgrade.py","manager_upgrade_contract.py","manager_upgrade_cli.py"):
        man[n]=sources[n]
    man["README.md"]+=b"\nMUP Manager 0.14.0: exact V4/V5 to V6 Manager-only upgrade through authenticated bootstrap; full verified backup and restore rehearsal, exact plan, retained old state and reviewed rollback. No generic migration or automatic Git actions.\n"
    desc=v.parse(man["manager.json"]);desc["version"]="0.14.0";desc["payload"]=sorted(man)
    man["manager.json"]=v.canonical(desc)
    for n,b in man.items():
        if n.endswith(".py"):
            compile(b,n,"exec")
    return man


def prepare(old,source_commit,destination):
    v,raw,launcher,bootstrap,store,catalog,payloads=load_old(old)
    sources=committed(source_commit)
    man=compose_payload(v,payloads["manager","0.13.0"],sources)
    hashes=v.file_map(man)
    manifest={"schema":"git-manager-release-v1","id":"manager","version":"0.14.0",
              "sourceCommit":source_commit,"payloadDigest":sha(v.canonical(hashes)),"files":hashes}
    manifest_raw=v.json_bytes(manifest)
    ref={k:manifest[k] for k in ("id","version","sourceCommit","payloadDigest")}
    ref["manifestSha256"]=sha(manifest_raw)
    files=v.blobs(store/"repository",v.inventory(store/"repository",PARENT,bare=True),bare=True)
    files["history/v5/distribution.json"]=files.pop("distribution.json")
    prefix="components/manager/0.14.0/"
    require(not any(n.startswith(prefix) for n in files),"Manager identity already exists")
    files[prefix+"release.json"]=manifest_raw
    files.update({prefix+"payload/"+n:b for n,b in man.items()})
    newcat={"schema":"git-distribution-v6","registrySha256":REGISTRY,"manager":ref,
            "historicalRegistrySha256":catalog["historicalRegistrySha256"],
            "retainedManagers":[catalog["manager"],*catalog["retainedManagers"]],
            "previousDistribution":{"commit":PARENT,"registrySha256":REGISTRY,"catalogSha256":CATALOG}}
    files["distribution.json"]=v.json_bytes(newcat)
    v.names_ok(list(files))
    require(sum(map(len,files.values()))<=v.MAX_TOTAL,"Distribution too large")
    split=b'\nif __name__ == "__main__":\n    main_v4()'
    require(raw.count(split)==1,"Historical verifier entry point differs")
    verifier=raw.split(split)[0]+b"\n\n"+sources["distribution_v6_fragment.py"]
    installed=replace(launcher,b'approved["version"] == "0.13.0"',b'approved["version"] == "0.14.0"')
    installed=replace(installed,b'cat["schema"] == "git-distribution-v5"',b'cat["schema"] == "git-distribution-v6"')
    boot=replace(bootstrap,b'"0.13.0"',b'"0.14.0"',2)
    boot=replace(boot,b'"git-distribution-v5"',b'"git-distribution-v6"')
    boot=replace(boot,b'"inspect-interruption"}',b'"inspect-interruption", '+b", ".join(json.dumps(op).encode() for op in OPS)+b"}")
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
