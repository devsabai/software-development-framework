"""Independently pinned bootstrap launcher for controlled INS Manager 0.13.0.

Run only after verifying this file's SHA-256 against independently approved
release evidence. Authenticate all distribution bytes before executing code.
This is not a security sandbox; use a quiescent target and private control.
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


def require(ok,message):
    if not ok:
        raise ValueError(message)


def absolute(path):
    p=Path(os.path.abspath(path))
    for q in reversed((p,*p.parents)):
        try:
            info=q.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and not getattr(info,"st_file_attributes",0)&0x400,
                "Unsafe path: "+str(q))
    return p


def read(path,limit):
    p=absolute(path);info=p.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink==1 and info.st_size<=limit,
            "Expected bounded single-link regular file")
    data=p.read_bytes()
    require(len(data)==info.st_size,"File changed during read")
    return data


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pairs(items):
    result={}
    for k,v in items:
        require(k not in result,"Duplicate JSON key")
        result[k]=v
    return result


def parse(raw):
    return json.loads(raw.decode("utf-8"),object_pairs_hook=pairs,
                      parse_constant=lambda v: (_ for _ in ()).throw(ValueError("Invalid constant")))


def authenticate(a):
    project,control,store,verifier,trust=map(absolute,
        (a.project,a.control,a.store,a.verifier,a.trust_file))
    require(project.is_dir() and control.is_dir(),"Existing project and control required")
    require(sys.platform=="linux","Controlled INS entry point requires Linux")
    require(control.stat().st_uid==os.getuid() and stat.S_IMODE(control.stat().st_mode)==0o700,
            "Owner-only control directory (0700) required")
    for x,y in ((project,control),(project,store),(project,verifier),(project,trust),
                (control,store),(control,verifier),(control,trust)):
        require(x!=y and x not in y.parents and y not in x.parents,"Disjoint input and target roles required")
    require(project.stat().st_dev==control.stat().st_dev,"Same-filesystem control required")
    raw=read(trust,65536)
    require(sha(raw)==a.trust_sha256,"Independent trust digest differs")
    approved=parse(raw)
    require(set(approved)=={"version","sourceCommit","manifestSha256","payloadDigest","verifierSha256",
                            "distributionCommit","registrySha256","catalogSha256","historicalRegistrySha256"}
            and approved["version"]=="0.15.0","Unexpected INS trust profile")
    vraw=read(verifier,2*1024*1024)
    require(sha(vraw)==approved["verifierSha256"],"Independent verifier digest differs")
    require(parse(read(store/"git-pin.json",4096))=={"commit":approved["distributionCommit"]},
            "Distribution pin differs")
    v=types.ModuleType("verified_ins_distribution");v.__file__=str(verifier)
    exec(compile(vraw,str(verifier),"exec"),v.__dict__)
    catalog,payloads,_=v.verify(store/"repository",approved["distributionCommit"],
                                approved["registrySha256"],approved["catalogSha256"])
    require(catalog["schema"]=="git-distribution-v7" and
            catalog["manager"]=={"id":"manager",**{k:approved[k] for k in
                ("version","sourceCommit","manifestSha256","payloadDigest")}} and
            catalog["historicalRegistrySha256"]==approved["historicalRegistrySha256"],
            "Exact V5 trust differs")
    return payloads["manager","0.15.0"]


def main():
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    for name in ("project","control","store","verifier","trust-file","trust-sha256"):
        p.add_argument("--"+name,required=True)
    p.add_argument("operation",nargs=argparse.REMAINDER)
    a=p.parse_args()
    args=a.operation
    require(args and args[0] in {"git-discover","setup-backup","fresh-plan","fresh-apply","clone-plan","clone-apply","inspect-interruption", "upgrade-backup", "upgrade-plan", "upgrade-apply", "upgrade-recover-plan", "upgrade-recover"},
            "Unsupported bootstrap operation")
    forbidden=("--project","--control","--store","--verifier","--trust-file","--trust-sha256")
    require(not any(any(x==n or x.startswith(n+"=") for n in forbidden) for x in args),
            "Forwarded role substitution forbidden")
    payload=authenticate(a)
    with tempfile.TemporaryDirectory(prefix="aisdf-ins-verified-") as folder:
        root=Path(folder);project=absolute(a.project);control=absolute(a.control)
        require(all(x!=root and x not in root.parents and root not in x.parents for x in (project,control)),
                "Verified runtime must be disjoint")
        for n,data in payload.items():
            path=root/n
            path.parent.mkdir(parents=True,exist_ok=True)
            with path.open("xb") as f:f.write(data)
        require(all(read(root/n,2*1024*1024)==b for n,b in payload.items()),"Verified runtime bytes differ")
        require(authenticate(a)==payload,"Release changed before execution")
        script=("import sys,runpy; root=sys.argv.pop(1); sys.path.insert(0,root); "
                "sys.argv[0]=root+'/ins_operator.py'; runpy.run_path(sys.argv[0],run_name='__main__')")
        cmd=[sys.executable,"-I","-B","-c",script,str(root)]
        for n in ("project","control","store","verifier","trust-file","trust-sha256"):
            cmd.extend(["--"+n,getattr(a,n.replace("-","_"))])
        return subprocess.run([*cmd,*args],cwd=root,check=False).returncode


if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as exc:
        print("INS launcher blocked: "+str(exc),file=sys.stderr)
        sys.exit(1)
