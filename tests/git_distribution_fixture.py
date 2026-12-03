"""Disposable Git fixture builders. Never commit or push the real source branch."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("git_distribution_test_tool",ROOT/"releases/git_distribution.py")
distribution=importlib.util.module_from_spec(spec)
spec.loader.exec_module(distribution)
ANCHOR=(ROOT/"releases/LOCAL_PILOT_090_REGISTRY.sha256").read_text().strip()


def git(repo,*args,data=None):
    env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0")
    p=subprocess.run(["git","-c","user.name=Disposable acceptance","-c","user.email=fixture@example.invalid",
                      "-c","commit.gpgsign=false","-c","core.hooksPath="+str(repo/"no-hooks"),
                      "-C",str(repo),*args],input=data,capture_output=True,env=env,timeout=90)
    if p.returncode:raise AssertionError(p.stderr.decode("utf-8","replace"))
    return p.stdout


def fetch_bare(source,destination,ref):
    """No checkout, local clone optimization, links, alternates or shared objects."""
    destination.mkdir(parents=True)
    git(destination,"init","--bare","--template=")
    git(destination,"fetch","--no-tags","--no-write-fetch-head","--no-auto-maintenance",
        str(source),ref)
    distribution.inspect_bare(destination)


def legacy_to_git_store(source,dest,anchor):
    """TEST ONLY: convert synthetic or historical ZIP fixture into exact Git blobs."""
    raw=(source/"registry.json").read_bytes()
    rows=distribution.registry_rows(raw,anchor)
    with tempfile.TemporaryDirectory(prefix="aisdf-010-legacy-fixture-") as folder:
        tree=Path(folder)
        (tree/".gitattributes").write_bytes(b"* -text !eol\n")
        (tree/"registry.json").write_bytes(raw)
        for (cid,ver),row in rows.items():
            root=source/cid/ver
            mraw=(root/"release.json").read_bytes()
            m=distribution.legacy_manifest(mraw,row)
            archive=(root/"package.zip").read_bytes()
            assert distribution.sha(archive)==row["archiveSha256"]
            with zipfile.ZipFile(root/"package.zip") as z:
                payload={n:z.read(n) for n in m["files"]}
            assert distribution.file_map(payload)==m["files"]
            target=tree/"components"/cid/ver
            target.mkdir(parents=True)
            (target/"release.json").write_bytes(mraw)
            for n,b in payload.items():
                p=target/"payload"/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        git(tree,"init","--initial-branch=distribution","--template=")
        git(tree,"add","--",".")
        git(tree,"commit","-m","Disposable legacy fixture as Git regular blobs")
        commit=git(tree,"rev-parse","HEAD").decode().strip()
        fetch_bare(tree,dest/"repository",commit)
        (dest/"git-pin.json").write_bytes(distribution.json_bytes({"commit":commit}))
        return commit


def build_fixture(work):
    src=work/"source.git";dest=work/"distribution"
    fetch_bare(ROOT,src,"HEAD:refs/heads/baseline")
    base=git(src,"rev-parse","refs/heads/baseline").decode().strip()
    git(src,"read-tree",base)
    descriptor=json.loads((ROOT/"manager/manager.json").read_bytes())
    for name in ["manager/"+n for n in descriptor["payload"]]+["releases/git_distribution.py"]:
        raw=(ROOT/name).read_bytes()
        assert b"\r" not in raw
        oid=git(src,"hash-object","-w","--stdin",data=raw).decode().strip()
        git(src,"update-index","--add","--cacheinfo","100644,"+oid+","+name)
    tree=git(src,"write-tree").decode().strip()
    commit=git(src,"commit-tree",tree,"-p",base,"-m","Disposable candidate snapshot").decode().strip()
    git(src,"update-ref","refs/heads/fixture",commit)
    result=distribution.build(src,commit,dest,ROOT/"releases/LOCAL_PILOT_090_REGISTRY.json",ANCHOR)
    git(dest,"init","--initial-branch=distribution","--template=")
    git(dest,"add","--",".")
    git(dest,"commit","-m","Disposable Git-native distribution fixture")
    result["distributionCommit"]=git(dest,"rev-parse","HEAD").decode().strip()
    return dest,result
