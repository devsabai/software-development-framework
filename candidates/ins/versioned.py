"""Compose a new INS V5 distribution from an independently verified V4.

No historical payload changes. No refs, tags, commits or live installation are
made by this composer. Source inputs must match the named committed snapshot.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import types

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PARENT="388c18644a4da94bd70c3051ac4e5f8b258d522f"
REGISTRY="0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
CATALOG="9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e"
VERIFIER="aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb"
LAUNCHER="7cc7d524a231bb68ad216a0a5f202b79494289c00225139e18176bb87e79eb50"
INPUTS=("install_session.py","clone_session.py","ins_operator.py",
        "distribution_v5_fragment.py","bootstrap_launch.py","versioned.py")


def require(ok,message):
    if not ok:raise ValueError(message)


def sha(b):return hashlib.sha256(b).hexdigest()


def replace(raw,old,new):
    require(raw.count(old)==1,"Expected single exact overlay: "+repr(old))
    return raw.replace(old,new)


def committed(commit):
    require(len(commit)==40 and all(c in "0123456789abcdef" for c in commit),"Exact commit required")
    require(subprocess.check_output(["git","-C",str(ROOT),"rev-parse",commit+"^{commit}"]).decode().strip()==commit,
            "Source commit differs")
    sources={}
    for n in INPUTS:
        rel="candidates/ins/"+n
        b=subprocess.check_output(["git","-C",str(ROOT),"show",commit+":"+rel])
        require((HERE/n).read_bytes()==b,"Source differs from committed input: "+n)
        require(b"\r" not in b and b"\0" not in b,"Unexpected source byte profile")
        sources[n]=b
    return sources


def prepare(old,source_commit,destination):
    old=Path(old).absolute()
    raw=(old/"git_distribution.py").read_bytes()
    launcher=(old/"trusted_launch.py").read_bytes()
    require(sha(raw)==VERIFIER and sha(launcher)==LAUNCHER,"Historical V4 trust bytes differ")
    v=types.ModuleType("verified_v4");exec(compile(raw,"<verified-v4>","exec"),v.__dict__)
    store=old/"store"
    require(v.parse(v.read(store/"git-pin.json",4096))=={"commit":PARENT},"Historical V4 pin differs")
    catalog,payloads,count=v.verify(store/"repository",PARENT,REGISTRY,CATALOG)
    require(count==387 and len(payloads)==23,"Historical V4 inventory differs")
    sources=committed(source_commit)
    man=dict(payloads["manager","0.12.1"])
    man["pilot.py"]=replace(man["pilot.py"],b'VERSION = "0.12.1"',b'VERSION = "0.13.0"')
    man["pilot.py"]=replace(man["pilot.py"],b'"git-distribution-v3", "git-distribution-v4")',
                            b'"git-distribution-v3", "git-distribution-v4", "git-distribution-v5")')
    m=man["mfm_operator.py"]
    require(m.count(b'"0.12.1"')==2,"Historical installed gate differs")
    m=m.replace(b'"0.12.1"',b'"0.13.0"')
    m=replace(m,b'        pilot.require(args.op in ("status", "git-check", "session", "personal-plan", "personal-apply",\n                                  "transition-plan", "transition-apply",\n                                  "transition-recover-plan", "transition-recover"),',
        b'        from install_session import PENDING\n        pilot.safe_chain(project/PENDING)\n        pilot.require(not (project/PENDING).exists(), "Pending INS setup requires review")\n        pilot.require(args.op in ("status", "git-check", "session", "personal-plan", "personal-apply"),')
    m=replace(m,b'    if a.op == "status":\n        return workflow.readiness(project, **opts)',
        b'''    if a.op == "status":
        if not (project/".framework/installed").exists():
            from shared_installation import verify_operator
            from layout_transaction import assert_idle, _git_policy
            assert_idle(project)
            _git_policy(project)
            op=verify_operator(project,**opts)
            validator=pilot.trusted_helper("context_validator")
            operations=pilot.trusted_helper("context_operations")
            api=pilot.trusted_helper("context_trust")
            snapshot=operations.validate_local_minimum(validator,project)
            origin=snapshot["contract"]["origin"]
            api.verify_context(pilot,snapshot,op["trust"],origin["coreVersion"],origin["registrySha256"])
            pilot.require(not (project/"AGENTS.md").exists(),"Unexpected Context-only instructions")
            return {"mode":"context-only","context":"pass","managerVersion":"0.13.0",
                    "recovery":"none-observed","components":{}}
        return workflow.readiness(project, **opts)''')
    man["mfm_operator.py"]=m
    for n in ("install_session.py","clone_session.py","ins_operator.py"):
        man[n]=sources[n]
    man["README.md"]+=b"\nINS Manager 0.13.0: separately authenticated bootstrap launcher for bounded Linux fresh and clone setup. One approved plan, explicit personal allowlist. Pending INS marker blocks installed use. No generic update, migration or automatic recovery.\n"
    desc=v.parse(man["manager.json"])
    desc["version"]="0.13.0";desc["payload"]=sorted(man)
    man["manager.json"]=v.canonical(desc)
    hashes=v.file_map(man)
    manifest={"schema":"git-manager-release-v1","id":"manager","version":"0.13.0",
              "sourceCommit":source_commit,"payloadDigest":sha(v.canonical(hashes)),"files":hashes}
    manifest_raw=v.json_bytes(manifest)
    ref={k:manifest[k] for k in ("id","version","sourceCommit","payloadDigest")}
    ref["manifestSha256"]=sha(manifest_raw)
    files=v.blobs(store/"repository",v.inventory(store/"repository",PARENT,bare=True),bare=True)
    files["history/v4/distribution.json"]=files.pop("distribution.json")
    prefix="components/manager/0.13.0/"
    require(not any(n.startswith(prefix) for n in files),"Manager identity already exists")
    files[prefix+"release.json"]=manifest_raw
    files.update({prefix+"payload/"+n:b for n,b in man.items()})
    newcat={"schema":"git-distribution-v5","registrySha256":REGISTRY,"manager":ref,
            "historicalRegistrySha256":catalog["historicalRegistrySha256"],
            "retainedManagers":[catalog["manager"],*catalog["retainedManagers"]],
            "previousDistribution":{"commit":PARENT,"registrySha256":REGISTRY,"catalogSha256":CATALOG}}
    files["distribution.json"]=v.json_bytes(newcat)
    v.names_ok(list(files))
    require(sum(map(len,files.values()))<=v.MAX_TOTAL,"Distribution too large")
    # Append the V5 verifier before the old main guard. V4 remains callable.
    split=b'\nif __name__ == "__main__":\n    try:\n        main_v4()'
    require(raw.count(split)==1,"Historical verifier entry point differs")
    verifier=raw.split(split)[0]+b"\n\n"+sources["distribution_v5_fragment.py"]
    installed=replace(launcher,b'approved["version"] == "0.12.1"',b'approved["version"] == "0.13.0"')
    installed=replace(installed,b'cat["schema"] == "git-distribution-v4"',b'cat["schema"] == "git-distribution-v5"')
    # The installed operator keeps the previously admitted read/personal gates;
    # the independent bootstrap owns fresh and clone. No V5 transition waiver.
    installed=replace(installed,b'"transition-plan", "transition-apply", "transition-recover-plan", "transition-recover"',
                      b'"status", "git-check"')
    compile(verifier,"<v5-verifier>","exec")
    compile(installed,"<v5-installed-launcher>","exec")
    for n,b in man.items():
        if n.endswith(".py"):compile(b,n,"exec")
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
    write("bootstrap_launch.py",sources["bootstrap_launch.py"])
    result={"scope":"prepared-tree-not-release","sourceCommit":source_commit,"manager":ref,
            "registrySha256":REGISTRY,"catalogSha256":sha(files["distribution.json"]),
            "historicalRegistrySha256":newcat["historicalRegistrySha256"],
            "verifierSha256":sha(verifier),"launcherSha256":sha(installed),
            "bootstrapSha256":sha(sources["bootstrap_launch.py"]),
            "distributionFiles":v.file_map(files),"sourceFiles":{n:sha(b) for n,b in sources.items()}}
    write("review.json",v.json_bytes(result))
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    for n in ("old-release","source-commit","destination"):p.add_argument("--"+n,required=True)
    a=p.parse_args()
    r=prepare(a.old_release,a.source_commit,a.destination)
    print(json.dumps({**{k:v for k,v in r.items() if k not in ("distributionFiles","sourceFiles")},
                     "files":len(r["distributionFiles"])},indent=2))
