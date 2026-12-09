"""Build and verify an exact disposable V8 composition for acceptance.

Does not publish refs, install into the source Project, tag or grant release.
Fetches only the exact pinned public V7 distribution when no local verified
input is supplied. Candidate trust generated here is test-local evidence.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import types

import versioned as v


def git(repo,*args,input_data=None,index=None):
    env={k:x for k,x in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,
               GIT_NO_LAZY_FETCH="1",GIT_TERMINAL_PROMPT="0",
               GIT_OPTIONAL_LOCKS="0",GIT_AUTHOR_NAME="CPA Disposable",
               GIT_AUTHOR_EMAIL="fixture@example.invalid",GIT_COMMITTER_NAME="CPA Disposable",
               GIT_COMMITTER_EMAIL="fixture@example.invalid",
               GIT_AUTHOR_DATE="2000-01-01T00:00:00+00:00",
               GIT_COMMITTER_DATE="2000-01-01T00:00:00+00:00")
    if index is not None:env["GIT_INDEX_FILE"]=str(index)
    r=subprocess.run(["git","--no-replace-objects","--literal-pathspecs",
                      "--git-dir="+str(repo),*args],
                     env=env,input=input_data,capture_output=True,timeout=180)
    v.require(r.returncode==0,"Candidate Git operation failed: "+r.stderr.decode("utf-8","replace"))
    return r.stdout


def fetch_old(root):
    root=Path(root).absolute();root.mkdir()
    for n in ("git_distribution.py","trusted_launch.py","bootstrap_launch.py","trust.json"):
        src=v.ROOT/"releases/gsm-v7"/n
        (root/n).write_bytes(src.read_bytes())
    store=root/"store";store.mkdir();repo=store/"repository"
    git(repo,"init","--bare","--template=")
    git(repo,"fetch","--no-tags","--no-write-fetch-head",
        "https://github.com/devsabai/software-development-framework.git",v.PARENT)
    (store/"git-pin.json").write_text(json.dumps({"commit":v.PARENT}),encoding="utf-8")
    v.load_old(root)
    return root


def build(old,source,destination):
    old=Path(old).absolute();destination=Path(destination).absolute()
    review=v.prepare(old,source,destination)
    prior,_,_,_,old_store,_,old_payloads,_=v.load_old(old)
    store=destination/"store";store.mkdir()
    repo=store/"repository";shutil.copytree(old_store/"repository",repo,symlinks=False)
    prev=prior.blobs(repo,prior.inventory(repo,v.PARENT,bare=True),bare=True)
    files={p.relative_to(destination/"distribution").as_posix():p.read_bytes()
           for p in (destination/"distribution").rglob("*") if p.is_file()}
    v.require(prior.file_map(files)==review["distributionFiles"],"Candidate prepared bytes differ")
    v.require(set(prev)<=set(files),"Historical entries disappeared")
    index=destination/"composition.index"
    git(repo,"read-tree",v.PARENT,index=index)
    rows=[]
    for n,b in sorted(files.items()):
        if prev.get(n)==b:continue
        oid=git(repo,"hash-object","-w","--stdin",input_data=b).strip()
        rows.append(b"100644 "+oid+b"\t"+n.encode("utf-8")+b"\0")
    git(repo,"update-index","-z","--index-info",input_data=b"".join(rows),index=index)
    tree=git(repo,"write-tree",index=index).decode().strip()
    commit=git(repo,"commit-tree",tree,"-p",v.PARENT,
               input_data=("CPA V8 disposable candidate "+source+"\n").encode()).decode().strip()
    index.unlink()
    (store/"git-pin.json").write_text(json.dumps({"commit":commit}),encoding="utf-8")
    trust={k:review["manager"][k] for k in ("version","sourceCommit","manifestSha256","payloadDigest")}
    trust.update(distributionCommit=commit,registrySha256=review["registrySha256"],
                 catalogSha256=review["catalogSha256"],verifierSha256=review["verifierSha256"],
                 historicalRegistrySha256=review["historicalRegistrySha256"])
    raw=prior.json_bytes(trust);(destination/"trust.json").write_bytes(raw)
    verifier=(destination/"git_distribution.py").read_bytes()
    v.require(v.sha(verifier)==review["verifierSha256"],"Candidate verifier differs")
    mod=types.ModuleType("verified_cpa_candidate")
    exec(compile(verifier,"<cpa-verifier>","exec"),mod.__dict__)
    catalog,payloads,count=mod.verify(repo,commit,trust["registrySha256"],trust["catalogSha256"])
    v.require(count==len(files) and len(payloads)==27 and
              all(payloads[k]==b for k,b in old_payloads.items()),"Candidate historical retention differs")
    v.require(mod.blobs(repo,mod.inventory(repo,commit,bare=True),bare=True)==files,
              "Candidate Git readback differs")
    result={"scope":"disposable-not-release","commit":commit,"source":source,
            "tree":tree,"trustSha256":v.sha(raw),"launcherSha256":review["launcherSha256"],
            "bootstrapSha256":review["bootstrapSha256"],"distributionFiles":count,
            "identities":len(payloads)}
    (destination/"fixture-result.json").write_bytes(prior.json_bytes(result))
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    p.add_argument("--old-release")
    p.add_argument("--source-commit",required=True)
    p.add_argument("--destination",required=True)
    a=p.parse_args()
    if a.old_release:print(json.dumps(build(a.old_release,a.source_commit,a.destination),indent=2))
    else:
        with tempfile.TemporaryDirectory(prefix="cpa-v7-pinned-") as td:
            print(json.dumps(build(fetch_old(Path(td)/"v7"),a.source_commit,a.destination),indent=2))
