"""CPA filter-free source Git state candidate.

Computes stage/working status for ordinary stage-zero entries, including
canonical Git LFS pointers, without invoking LFS filters. Built-in Git
normalization is used only on non-filter paths; no object writes. Actual
transaction integration, full inventory, backup and release gates separate.
"""
import hashlib
import os
from pathlib import Path
import stat

from platform_profile import require,safe_path,portable_name
from filter_admission import git,audit,attributes,config_records
from lfs_evidence import entries,inspect as lfs_inspect

PENDING=("index.lock","MERGE_HEAD","MERGE_MSG","CHERRY_PICK_HEAD","REVERT_HEAD",
         "rebase-apply","rebase-merge","sequencer","BISECT_START","BISECT_LOG",
         "AUTO_MERGE","commondir","objects/info/alternates","objects/info/http-alternates",
         "info/sparse-checkout","worktrees")


def names(raw):
    require(not raw or raw.endswith(b"\0"),"Malformed Git path list")
    result=[x.decode("utf-8","strict") for x in raw.split(b"\0") if x]
    for name in result:portable_name(name)
    require(len(result)==len(set(result)),"Duplicate Git paths")
    return result


def raw_index(project):
    path=safe_path(project/".git/index")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_metadata(project):
    meta=safe_path(project/".git")
    require(meta.is_dir(),"Standalone Git metadata required")
    for n in PENDING:
        p=meta/n;safe_path(p,exists=False)
        require(not p.exists(),"Pending Git metadata: "+n)
    require(not any(meta.glob("sharedindex.*")),"Split index unsupported")


def flags(project,entries):
    result=set()
    raw=git(project,"ls-files","-v","-z")
    for row in raw.split(b"\0"):
        if not row:continue
        require(row[:2]==b"H ","Unsupported Git index flag")
        name=row[2:].decode("utf-8","strict");portable_name(name)
        require(name not in result,"Duplicate Git index flag")
        result.add(name)
    require(result==set(entries),"Index flags differ")


def file_mode(project):
    raw=git(project,"config","--bool","--get","core.filemode",codes=(0,1)).strip()
    require(raw in (b"",b"true",b"false"),"Unknown Git filemode")
    return raw==b"true" or (not raw and os.name!="nt")


def observe(project,planned_paths=()):
    project=safe_path(project)
    check_metadata(project)
    config=audit(project,planned_paths)
    require(not config["unknownFilterPaths"] and not config["managedTransforms"],
            "Unknown or managed-path filter")
    head=git(project,"rev-parse","--verify","HEAD^{commit}").decode("ascii").strip()
    branch=git(project,"symbolic-ref","-q","HEAD").decode("utf-8").strip()
    require(branch.startswith("refs/heads/"),"Committed branch required")
    index_digest=raw_index(project)
    index=entries(project);base=entries(project,head);flags(project,index)
    lfs=lfs_inspect(project,planned_paths)["paths"] if config["activeLfsPaths"] else {}
    attr=attributes(project,sorted(index))
    mode_check=file_mode(project)
    # Batch built-in Git hashes for ordinary paths. Attribute audit above
    # excludes all external filters on these paths. No -w, no object writes.
    ordinary=[];stats={}
    for n in sorted(index):
        path=project/n;safe_path(path,exists=False)
        if not path.exists():continue
        info=path.lstat();require(stat.S_ISREG(info.st_mode),"Unsupported worktree node")
        stats[n]=(info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_mode)
        if attr[n]["filter"] in ("unspecified","unset"):ordinary.append(n)
    hashes={}
    if ordinary:
        raw=git(project,"hash-object","--stdin-paths",input_data=("\n".join(ordinary)+"\n").encode("utf-8"))
        values=raw.decode("ascii").splitlines()
        require(len(values)==len(ordinary) and all(len(v)==40 and all(c in "0123456789abcdef" for c in v) for v in values),
                "Unexpected batched Git hashes")
        hashes=dict(zip(ordinary,values))
    rows=[]
    staged=set()
    for n in sorted(set(index)|set(base)):
        old=base.get(n);new=index.get(n)
        x=" " if old==new else "A" if old is None else "D" if new is None else "M"
        if x!=" ":staged.add(n)
        y=" "
        if new is not None:
            path=project/n;safe_path(path,exists=False)
            if not path.exists():y="D"
            else:
                info=path.lstat();require(stat.S_ISREG(info.st_mode),"Unsupported worktree node")
                f=attr[n]["filter"]
                if f=="lfs":
                    require(n in lfs,"Missing LFS pointer evidence")
                    rec=lfs[n]
                    require(rec["index"] is not None and rec["index"]["blob"]==new["blob"],
                            "LFS index evidence differs")
                    clean=rec["classification"] in ("pointer-bytes","materialized-content")
                else:
                    require(f in ("unspecified","unset"),"Unknown worktree filter")
                    # Hash without writing; Git performs built-in text/EOL
                    # normalization. Attribute and config checks precede and
                    # follow the command. Quiescent Project required.
                    clean=hashes[n]==new["blob"]
                after=path.lstat()
                require((info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_mode)==
                        (after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns,after.st_mode)==stats[n],
                        "Working file changed during inspection")
                if not clean or (mode_check and bool(info.st_mode & stat.S_IXUSR)!=(new["mode"]=="100755")):y="M"
        if x+y!="  ":rows.append([n,x+y])
    # Git's staged-only view does not run working tree clean filters. Exclude
    # intent-to-add entries, which cannot be treated as ordinary staged data.
    staged_actual=set(names(git(project,"diff","--cached","--name-only","-z",
        "--no-renames","--no-ext-diff","--no-textconv","--ita-invisible-in-index",head)))
    require(staged_actual==staged,"Intent-to-add or unsupported staged state")
    untracked=names(git(project,"ls-files","--others","--exclude-standard","-z"))
    for n in untracked:
        require(safe_path(project/n).is_file(),"Unsupported untracked node")
        rows.append([n,"??"])
    check_metadata(project)
    require(raw_index(project)==index_digest and entries(project)==index and entries(project,head)==base
            and git(project,"rev-parse","HEAD").decode("ascii").strip()==head
            and git(project,"symbolic-ref","-q","HEAD").decode("utf-8").strip()==branch
            and audit(project,planned_paths)==config and attributes(project,sorted(index))==attr
            and names(git(project,"ls-files","--others","--exclude-standard","-z"))==untracked,
            "Git state drift")
    if lfs:require(lfs_inspect(project,planned_paths)["paths"]==lfs,"LFS evidence drift")
    return {"scope":"filter-free-git-state-source-candidate","head":head,"branch":branch,
            "index":{n:[v["mode"],v["blob"]] for n,v in sorted(index.items())},
            "indexSha256":index_digest,"status":sorted(rows),
            "filterConfigurationSha256":config["configSha256"],"lfsEvidence":lfs}
