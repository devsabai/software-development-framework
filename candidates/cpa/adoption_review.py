"""CPA source-only exact existing policy and Context adoption review.

Does not mutate target, stage Git, grant approval or replace V7 admission.
Caller supplies independently reviewed minimum Context bytes and authentic
validator. A future transaction must bind/revalidate digest, backup and
rehearse exact policy/attribute effects before applying these actions.
"""
import hashlib
import json
from pathlib import Path
import stat
import unicodedata

from platform_profile import require, safe_path, distinct_names, portable_name

POLICIES=(".gitignore",".gitattributes")
CONTEXT=("README.md","context.json","project.md")
MAX=2*1024*1024
LIMIT=20000


def sha(b):
    return hashlib.sha256(b).hexdigest()


def digest(data):
    return sha(json.dumps(data,sort_keys=True,separators=(",",":"),ensure_ascii=False,
                          allow_nan=False).encode("utf-8"))


def read_regular(path,limit=MAX):
    path=safe_path(path)
    before=path.lstat()
    require(stat.S_ISREG(before.st_mode) and before.st_size<=limit,"Bounded regular file required")
    data=path.read_bytes()
    after=path.lstat()
    require(len(data)==before.st_size and
            (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns,before.st_mode)==
            (after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns,after.st_mode),
            "File changed during review")
    return data


def policy_bytes(old, addition):
    """Append an entire exact rule block once, preserving existing bytes.

    Do not infer semantic equivalence from substrings; actual Git effect
    must be verified by a separate policy rehearsal. CRLF is preserved.
    Mixed or lone CR and BOM are explicitly reviewed, not normalized.
    """
    require(isinstance(addition,bytes) and addition.endswith(b"\n") and b"\r" not in addition and
            b"\0" not in addition and bool(addition.strip()),"Canonical LF rule block required")
    addition.decode("utf-8","strict")
    if old is None:return addition
    require(isinstance(old,bytes) and b"\0" not in old and not old.startswith(b"\xef\xbb\xbf"),
            "Unsupported policy byte profile")
    old.decode("utf-8","strict")
    normalized=old.replace(b"\r\n",b"\n")
    require(b"\r" not in normalized,"Lone CR in existing policy")
    crlf=b"\r\n" in old
    require(not crlf or b"\n" not in old.replace(b"\r\n",b""),"Mixed policy line endings")
    block=addition.rstrip(b"\n").split(b"\n")
    lines=normalized.split(b"\n")
    # Reuse only an exact full-line contiguous rule block.
    if any(lines[i:i+len(block)]==block for i in range(len(lines)-len(block)+1)):
        return old
    sep=b"\r\n" if crlf else b"\n"
    return old+(sep if old and not old.endswith(sep) else b"")+addition.replace(b"\n",sep)


def inventory(root):
    """Bounded, case/Unicode checked regular-only Context inventory."""
    root=safe_path(root)
    require(root.is_dir(),"Context root must be directory")
    paths=[];result={};nodes=[];pending=[root]
    while pending:
        folder=pending.pop()
        for child in folder.iterdir():
            child=safe_path(child);nodes.append(child)
            require(len(nodes)<=LIMIT,"Context inventory limit exceeded")
            if child.is_dir():pending.append(child)
    for p in nodes:
        name=p.relative_to(root).as_posix();paths.append(name)
        info=p.lstat()
        if stat.S_ISDIR(info.st_mode):result[name]={"type":"directory","mode":stat.S_IMODE(info.st_mode)}
        else:result[name]={"type":"file","mode":stat.S_IMODE(info.st_mode),"sha256":sha(read_regular(p))}
    distinct_names(paths)
    return dict(sorted(result.items()))


def review(project, *, documents, additions, validate_context, git_state,
           stage_policies=(), stage_context=()):
    project=safe_path(project)
    require(project.is_dir(),"Existing exact Project required")
    require(set(documents)==set(CONTEXT) and all(isinstance(b,bytes) for b in documents.values()),
            "Exact reviewed minimum Context bytes required")
    require(callable(validate_context),"Authenticated Context validator required")
    require(set(additions)==set(POLICIES),"Exact policy additions required")
    require(len(set(stage_policies))==len(stage_policies) and set(stage_policies)<=set(POLICIES),
            "Explicit policy staging selection required")
    require(len(set(stage_context))==len(stage_context) and
            all(n in {"project-context/"+x for x in CONTEXT} for n in stage_context),
            "Only explicit minimum Context staging admitted")
    # Reject root and minimum filename case aliases even on Linux.
    top=[p.name for p in project.iterdir()]
    folded=distinct_names(top)
    for n in (*POLICIES,"project-context"):
        require(portable_name(n) not in folded or folded[portable_name(n)]==n,
                "Adoption path spelling collision")
    status={}
    if git_state is not None:
        require(isinstance(git_state.get("status"),list) and "index" in git_state and
                "indexSha256" in git_state and "head" in git_state,"Exact Git before-state required")
        for n,xy in git_state["status"]:
            portable_name(n);require(n not in status,"Duplicate status path")
            status[n]=xy
    else:
        require(not stage_policies and not stage_context,"Cannot stage non-Git Project")
    policies={}
    allowed_untracked=[]
    for n in POLICIES:
        p=project/n
        old=read_regular(p) if p.exists() else None
        xy=status.get(n)
        require(xy in (None,"??"),"Modified or staged existing policy requires separate review")
        require(xy!="??" or old is not None,"Untracked policy vanished")
        if xy=="??":allowed_untracked.append(n)
        target=policy_bytes(old,additions[n])
        policies[n]={"action":"create" if old is None else "reuse" if old==target else "append",
                     "beforeSha256":sha(old) if old is not None else None,
                     "afterSha256":sha(target),"stage":n in stage_policies}
    context=project/"project-context"
    safe_path(context,exists=False)
    before=inventory(context) if context.exists() else {}
    names=distinct_names(before)
    actions={}
    for n in CONTEXT:
        require(portable_name(n) not in names or names[portable_name(n)]==n,
                "Context minimum path spelling collision")
        path=context/n;raw=read_regular(path) if path.exists() else None
        require(raw is None or raw==documents[n],"Incompatible existing Context requires review: "+n)
        actions[n]={"action":"add" if raw is None else "reuse",
                    "beforeSha256":sha(raw) if raw is not None else None,
                    "afterSha256":sha(documents[n]),"stage":"project-context/"+n in stage_context}
    # Existing Context is project-owned: admit only clean or exact untracked
    # paths in the observed inventory, never overlapping staged/modified data.
    for name,xy in status.items():
        if name.casefold().startswith("project-context/") or name.casefold()=="project-context":
            require(name.startswith("project-context/") and name[len("project-context/"):] in before
                    and xy=="??","Dirty existing Context requires separate review")
            allowed_untracked.append(name)
    verdict=validate_context(documents)
    require(verdict is True,"Context contract validation not established")
    require((inventory(context) if context.exists() else {})==before,"Context drift")
    for n,r in policies.items():
        p=project/n;current=sha(read_regular(p)) if p.exists() else None
        require(current==r["beforeSha256"],"Policy drift")
    body={"schema":"cpa-adoption-review-v1","project":str(project),
          "gitHead":None if git_state is None else git_state["head"],
          "gitStateDigest":None if git_state is None else digest(git_state),
          "policy":policies,"contextInventory":before,"context":actions,
          "reviewableUntracked":sorted(allowed_untracked),
          "requiresPolicyRehearsal":True,"mutated":False}
    return {**body,"reviewDigest":digest(body)}
