"""CPA source candidate: read-only Git filter admission.

The V7 target status path must not run untrusted external filters. Standard
LFS config is distinguishable from arbitrary filters. Dormant standard LFS
(no indexed/committed active paths and no planned managed transforms) can
be evaluated without launching git-lfs. Active LFS is explicitly deferred
until a verified executable and isolated status/preservation route exist.
"""
import hashlib
import os
from pathlib import Path
import subprocess

from platform_profile import require, safe_path, portable_name

STANDARD = {
    "filter.lfs.clean":"git-lfs clean -- %f",
    "filter.lfs.smudge":"git-lfs smudge -- %f",
    "filter.lfs.process":"git-lfs filter-process",
    "filter.lfs.required":"true",
}
BLOCK_KEYS = {"core.fsmonitor","core.worktree","core.sparsecheckout",
              "core.sparsecheckoutcone","core.splitindex","core.hookspath",
              "core.attributesfile"}


def git(project,*args,input_data=None,codes=(0,)):
    root=safe_path(project)
    env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0",GIT_TERMINAL_PROMPT="0",GIT_NO_LAZY_FETCH="1")
    r=subprocess.run(["git","--no-optional-locks","--no-replace-objects","--literal-pathspecs","-C",str(root),*args],
                     env=env,input=input_data,capture_output=True,timeout=30)
    require(r.returncode in codes,"Git read-only inspection failed")
    return r.stdout


def config_records(raw):
    require(not raw or raw.endswith(b"\0"),"Malformed Git config")
    result={}
    for item in raw.split(b"\0"):
        if not item:continue
        key,sep,value=item.partition(b"\n")
        require(bool(sep),"Implicit/unknown Git configuration")
        k=key.decode("utf-8","strict").lower()
        v=value.decode("utf-8","strict")
        result.setdefault(k,[]).append(v)
    return result


def filter_config(records):
    filters={k:v for k,v in records.items() if k.startswith("filter.")}
    unsupported=sorted(k for k in records if k in BLOCK_KEYS or k.startswith(("extensions.","include.","includeif.")) or k.endswith((".promisor",".partialclonefilter")))
    require(not unsupported,"Unsupported Git config: "+", ".join(unsupported))
    if not filters:return "none"
    require(set(filters)==set(STANDARD),"Unknown or incomplete Git filter configuration")
    for k,v in STANDARD.items():
        require(bool(filters[k]) and all(x==v for x in filters[k]),"Nonstandard Git LFS configuration: "+k)
    return "standard-lfs"


def tracked_names(project):
    index=git(project,"ls-files","--stage","-z")
    head=git(project,"ls-tree","-r","-z","HEAD")
    names=set()
    for raw,source in ((index,"index"),(head,"head")):
        seen=set()
        for row in raw.split(b"\0"):
            if not row:continue
            info,sep,name=row.partition(b"\t")
            require(bool(sep),"Invalid Git record")
            fields=info.split()
            require(len(fields)==3 and fields[0] in (b"100644",b"100755") and
                    (fields[-1]==b"0" if source=="index" else fields[1]==b"blob"),
                    "Unsupported index/tree entry")
            n=name.decode("utf-8","strict");key=portable_name(n)
            require(key not in seen,"Case collision or duplicate Git entry")
            seen.add(key);names.add(n)
    from platform_profile import distinct_names
    distinct_names(sorted(names))
    return sorted(names)


def attributes(project,names,*,cached=False):
    if not names:return {}
    require(len(set(names))==len(names),"Duplicate attribute query path")
    for name in names:portable_name(name)
    keys=("filter","working-tree-encoding","ident")
    raw=git(project,"check-attr",*(["--cached"] if cached else []),
            "-z","--stdin",*keys,input_data=b"".join(n.encode("utf-8")+b"\0" for n in names))
    require(raw.endswith(b"\0"),"Malformed attribute output")
    parts=raw[:-1].split(b"\0")
    require(len(parts)==len(names)*len(keys)*3,"Unexpected attribute result")
    result={}
    for i in range(0,len(parts),3):
        name,key,value=(p.decode("utf-8","strict") for p in parts[i:i+3])
        require(name in names and key in keys and key not in result.get(name,{}),"Invalid attribute result")
        result.setdefault(name,{})[key]=value
    require(all(set(r)==set(keys) for r in result.values()),"Incomplete attributes")
    return result


def audit(project,planned_paths=()):
    """No git status, checkout, diff or add. Return classification, not config values."""
    project=safe_path(project)
    reported=safe_path(Path(git(project,"rev-parse","--show-toplevel").decode("utf-8").strip()))
    require(reported.samefile(project), "Exact Git root identity required")
    require(safe_path(project/".git").is_dir(),"Standalone Git repository required")
    before=git(project,"config","--null","--list")
    mode=filter_config(config_records(before))
    tracked=tracked_names(project)
    names=sorted(set(tracked)|set(planned_paths))
    attrs=[attributes(project,names),attributes(project,names,cached=True)]
    active=set();managed=set();unknown=set()
    for records in attrs:
        for n,v in records.items():
            if v["filter"] not in ("unspecified","unset"):
                if v["filter"]=="lfs" and mode=="standard-lfs":active.add(n)
                else:unknown.add(n)
            if n in planned_paths and any(x not in ("unspecified","unset") for x in v.values()):
                managed.add(n)
    require(before==git(project,"config","--null","--list"),"Git configuration drift")
    require(tracked==tracked_names(project),"Git path inventory drift")
    require(attrs==[attributes(project,names),attributes(project,names,cached=True)],"Git attribute drift")
    blockers=[]
    if unknown:blockers.append("unknown-filter-attributes")
    if managed:blockers.append("managed-transform")
    if active:blockers.append("active-lfs-requires-isolated-verified-route")
    return {"configuration":mode,"configSha256":hashlib.sha256(before).hexdigest(),
            "activeLfsPaths":sorted(active),"managedTransforms":sorted(managed),
            "unknownFilterPaths":sorted(unknown),"blockers":blockers,
            "statusSafeForFilterScope":not blockers,
            "scope":"filter-audit-only; other Git gates still required"}
