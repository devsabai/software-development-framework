"""CPA read-only LFS pointer evidence, no git-lfs execution.

This does not calculate full porcelain status or authorize active LFS setup.
It establishes precise canonical pointer and local-content evidence for a
future isolated, independently authenticated LFS transaction.
"""
import hashlib
import re
from pathlib import Path

from platform_profile import require, safe_path, portable_name
from filter_admission import git, audit

POINTER=re.compile(rb"version https://git-lfs.github.com/spec/v1\noid sha256:([0-9a-f]{64})\nsize (0|[1-9][0-9]{0,18})\n\Z")


def pointer(raw):
    m=POINTER.fullmatch(raw)
    require(m is not None,"Unsupported/noncanonical Git LFS pointer")
    size=int(m[2])
    require(size<=2**63-1,"Unsupported Git LFS size")
    return {"oid":m[1].decode("ascii"),"size":size}


def content(path):
    path=safe_path(path)
    require(path.is_file(),"Expected regular LFS content")
    start=path.stat()
    h=hashlib.sha256();n=0
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk);n+=len(chunk)
    end=path.stat()
    require(n==start.st_size and (start.st_dev,start.st_ino,start.st_size,start.st_mtime_ns)==
            (end.st_dev,end.st_ino,end.st_size,end.st_mtime_ns),"LFS content drift")
    return {"sha256":h.hexdigest(),"size":n}


def entries(project,rev=None):
    args=("ls-files","--stage","-z") if rev is None else ("ls-tree","-r","-z",rev)
    result={}
    for row in git(project,*args).split(b"\0"):
        if not row:continue
        header,name=row.split(b"\t",1);fields=header.split();n=name.decode("utf-8","strict")
        portable_name(n)
        require(n not in result and len(fields)==3 and fields[0] in (b"100644",b"100755"),
                "Unsupported Git LFS entry")
        if rev is None:require(fields[2]==b"0","Unmerged LFS entry")
        else:require(fields[1]==b"blob","Nonblob LFS entry")
        oid=(fields[1] if rev is None else fields[2]).decode("ascii")
        require(re.fullmatch(r"[0-9a-f]{40}",oid),"Unsupported Git object ID")
        result[n]={"mode":fields[0].decode(),"blob":oid}
    return result


def read_pointer(project,entry):
    if entry is None:return None
    oid=entry["blob"]
    size=int(git(project,"cat-file","-s",oid))
    require(0<size<=1024,"LFS index/HEAD must contain a bounded pointer")
    raw=git(project,"cat-file","blob",oid)
    require(len(raw)==size,"Pointer blob size drift")
    return {**entry,**pointer(raw),"pointerSha256":hashlib.sha256(raw).hexdigest()}


def object_evidence(project,p):
    oid=p["oid"];path=project/".git/lfs/objects"/oid[:2]/oid[2:4]/oid
    safe_path(path,exists=False)
    if not path.exists():return "absent"
    actual=content(path)
    require(actual=={"sha256":oid,"size":p["size"]},"Local LFS object integrity mismatch")
    return "verified"


def inspect(project,planned_paths=()):
    project=safe_path(project)
    state=audit(project,planned_paths)
    require(state["configuration"]=="standard-lfs" and not state["unknownFilterPaths"] and
            not state["managedTransforms"],"Standard LFS without managed filter collision required")
    # External storage/transport configuration is not yet admitted. Do not
    # read .lfsconfig or invoke its commands.
    from filter_admission import config_records
    config=config_records(git(project,"config","--null","--list"))
    require(not any(k.startswith("lfs.") or ".lfs" in k for k in config if not k.startswith("filter.lfs.")),
            "LFS-specific external/configuration policy requires review")
    require(not (project/".lfsconfig").exists(),"Project .lfsconfig requires review")
    before=entries(project);head=entries(project,"HEAD");out={}
    for name in state["activeLfsPaths"]:
        idx=read_pointer(project,before.get(name));base=read_pointer(project,head.get(name))
        require(idx is not None or base is not None,"Active planned LFS path requires review")
        path=project/name;safe_path(path,exists=False)
        working=content(path) if path.exists() else None
        local={}
        for p in (idx,base):
            if p is not None:local[p["oid"]]=object_evidence(project,p)
        if working is None:classification="absent"
        elif idx is None:classification="untracked-after-index-deletion"
        elif working["sha256"]==idx["pointerSha256"]:classification="pointer-bytes"
        elif working=={"sha256":idx["oid"],"size":idx["size"]}:classification="materialized-content"
        else:classification="different-from-index-pointer"
        out[name]={"index":idx,"head":base,"working":working,
                   "classification":classification,"localObjects":local}
    require(before==entries(project) and head==entries(project,"HEAD") and state==audit(project,planned_paths),
            "LFS evidence drift")
    for name,r in out.items():
        p=project/name
        require((content(p) if p.exists() else None)==r["working"],"LFS working content drift")
    return {"scope":"read-only pointer evidence; active LFS setup remains gated",
            "gitFilterAudit":state,"paths":out,"mutated":False}
