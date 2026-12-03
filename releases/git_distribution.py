"""Git-native controlled distribution: exact regular blobs, no ZIP creation or checkout.

Source build preserves previously published component byte identities. The 0.10
operator has a Git-native manifest; legacy archive SHA-256 values are retained as
historical identity metadata for the frozen Core/lock contract, not transport.
Consumer verification requires independently approved commit and digests.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

MAX_TOTAL = 32 * 1024 * 1024
MAX_FILES = 4096
HEX = re.compile(r"[0-9a-f]{64}\Z")
OID = re.compile(r"[0-9a-f]{40}\Z")
SEG = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*\Z")
RESERVED = {"CON","PRN","AUX","NUL"} | {f"{p}{i}" for p in ("COM","LPT") for i in range(1,10)}
VERSION = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)\Z")
COMPONENTS = {"core":"core","manager":"manager","project-management":"modules/project-management",
              "requirement-engineering":"modules/requirement-engineering","document-publishing":"publishing"}
REGISTRY_NAME = "registry.json"
CATALOG_NAME = "distribution.json"


class DistributionError(ValueError):pass


def require(ok,message):
    if not ok:raise DistributionError(message)


def sha(data):return hashlib.sha256(data).hexdigest()


def canonical(data):return json.dumps(data,sort_keys=True,ensure_ascii=True,separators=(",",":")).encode()


def json_bytes(data):return canonical(data)+b"\n"


def parse(data):
    def pairs(items):
        result={}
        for k,v in items:
            require(k not in result,"Duplicate JSON key")
            result[k]=v
        return result
    return json.loads(data.decode("utf-8"),object_pairs_hook=pairs,
                      parse_constant=lambda _:require(False,"Invalid JSON constant"))


def exact(value,keys):
    require(isinstance(value,dict) and set(value)==set(keys),"Unexpected metadata fields")


def hash_value(value):
    require(isinstance(value,str) and HEX.fullmatch(value),"Invalid SHA-256")
    return value


def commit_value(value):
    require(isinstance(value,str) and OID.fullmatch(value),"Exact commit required")
    return value


def safe(path):
    for part in reversed((path,*path.parents)):
        try:info=part.lstat()
        except FileNotFoundError:continue
        require(not stat.S_ISLNK(info.st_mode) and not getattr(info,"st_file_attributes",0)&0x400
                and (not stat.S_ISREG(info.st_mode) or info.st_nlink==1),"Unsafe link or reparse path")
    return path


def absolute(path):return safe(Path(os.path.abspath(path)))


def validate_path(name):
    require(isinstance(name,str) and name,"Invalid path")
    for part in name.split("/"):
        require(SEG.fullmatch(part) and not part.endswith(".")
                and part.split(".")[0].upper() not in RESERVED,"Unsafe release path")
    return name


def names_ok(names):
    require(0<len(names)<=MAX_FILES and len(names)==len(set(names)),"Invalid release inventory")
    folded={}
    for n in names:
        if n!=".gitattributes":validate_path(n)
        parts=n.split("/")
        for i in range(1,len(parts)+1):
            prefix="/".join(parts[:i])
            require(folded.setdefault(prefix.casefold(),prefix)==prefix,"Case alias in release")
    lower={n.casefold() for n in names}
    require(not any("/".join(n.split("/")[:i]) in lower for n in lower for i in range(1,len(n.split("/")))),
            "File/directory conflict")


def read(path,limit=MAX_TOTAL):
    safe(path)
    require(path.is_file() and path.stat().st_size<=limit,"Missing/oversized regular file")
    data=path.read_bytes();require(len(data)<=limit,"Read limit exceeded")
    return data


def git_env():
    env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_NO_LAZY_FETCH="1",
               GIT_OPTIONAL_LOCKS="0",GIT_TERMINAL_PROMPT="0")
    return env


def git(repo,*args,input_data=None,bare=False):
    base=["git","--no-replace-objects","--literal-pathspecs"]
    base+=["--git-dir="+str(repo)] if bare else ["-C",str(repo)]
    p=subprocess.run(base+list(args),input=input_data,capture_output=True,env=git_env(),timeout=90)
    require(p.returncode==0,"Git operation failed")
    return p.stdout


def inspect_bare(repo):
    safe(repo); require(repo.is_dir() and (repo/"objects").is_dir(),"Missing bare object repository")
    require(read(repo/"HEAD",4096),"Missing Git HEAD")
    require(read(repo/"config",65536),"Missing Git config")
    for n in ("objects/info/alternates","objects/info/http-alternates","commondir"):
        p=repo/n; safe(p); require(not p.exists(),"External Git object store forbidden")
    # Reject config includes, promisor remotes, worktree and arbitrary extensions.
    cfg=git(repo,"config","--file",str(repo/"config"),"--no-includes","--null","--list",bare=True)
    allowed={b"core.repositoryformatversion",b"core.filemode",b"core.bare",b"core.symlinks",
             b"core.ignorecase",b"core.logallrefupdates",b"core.precomposeunicode"}
    pairs={}
    for rec in cfg.split(b"\0"):
        if not rec:continue
        k,sep,v=rec.partition(b"\n")
        require(sep and k in allowed and k not in pairs,"Unsupported Git object store config")
        pairs[k]=v
    require(pairs.get(b"core.bare")==b"true" and pairs.get(b"core.repositoryformatversion")==b"0",
            "Expected SHA-1 bare repository")
    count=0
    for directory,dirs,files in os.walk(repo,followlinks=False):
        for n in dirs+files:
            p=Path(directory)/n;safe(p);count+=1
            require(count<=MAX_FILES*4,"Git store inventory limit")
            if n in files:require(p.is_file(),"Nonregular Git object store entry")


def inventory(repo,commit,bare=False,prefix=None):
    commit_value(commit)
    require(git(repo,"cat-file","-t",commit,bare=bare)==b"commit\n","Not a Git commit")
    args=["ls-tree","-r","-z",commit]
    if prefix:args+=["--",prefix]
    rows={}
    for rec in git(repo,*args,bare=bare).split(b"\0"):
        if not rec:continue
        header,n=rec.split(b"\t",1);n=n.decode("utf-8")
        mode,kind,oid=header.decode("ascii").split()
        require(mode in ("100644","100755") and kind=="blob" and OID.fullmatch(oid)
                and n not in rows,"Nonregular or duplicate Git tree entry")
        rows[n]=oid
    names_ok(list(rows))
    return rows


def blobs(repo,rows,bare=False):
    order=list(rows);names_ok(order)
    request="".join(rows[n]+"\n" for n in order).encode("ascii")
    checks=git(repo,"cat-file","--batch-check",input_data=request,bare=bare).splitlines()
    require(len(checks)==len(order),"Unexpected Git object count")
    sizes=[]
    for n,line in zip(order,checks):
        oid,kind,size=line.decode("ascii").split()
        require(oid==rows[n] and kind=="blob","Expected Git blob")
        size=int(size); require(0<=size<=MAX_TOTAL,"Oversized blob")
        sizes.append(size)
    require(sum(sizes)<=MAX_TOTAL,"Release bytes exceed limit")
    raw=git(repo,"cat-file","--batch",input_data=request,bare=bare)
    offset=0; result={}
    for n,size in zip(order,sizes):
        end=raw.index(b"\n",offset)
        oid,kind,nbytes=raw[offset:end].decode("ascii").split()
        require(oid==rows[n] and kind=="blob" and int(nbytes)==size,"Git object identity changed")
        offset=end+1; value=raw[offset:offset+size]
        require(len(value)==size and raw[offset+size:offset+size+1]==b"\n","Incomplete Git blob")
        require(hashlib.sha1(("blob "+str(size)+"\0").encode("ascii")+value).hexdigest()==oid,
                "Git blob hash mismatch")
        result[n]=value;offset+=size+1
    require(offset==len(raw),"Unexpected Git object data")
    return result


def source_payload(repo,commit,source,files,lf):
    tree=inventory(repo,commit,prefix=source+"/")
    prefix=source+"/"
    wanted={prefix+n:tree[prefix+n] for n in files}
    values=blobs(repo,wanted)
    result={}
    for n in files:
        b=values[prefix+n]
        require(b"\r" not in b and b"\0" not in b and not b.startswith(b"\xef\xbb\xbf"),"Bad source byte profile")
        b.decode("utf-8")
        result[n]=b if n in lf else b.replace(b"\n",b"\r\n")
    return result


def file_map(payload):return {n:sha(b) for n,b in sorted(payload.items())}


def registry_rows(raw,anchor):
    require(sha(raw)==hash_value(anchor),"Registry anchor mismatch")
    r=parse(raw);exact(r,("schema","status","profile","components"))
    require(r["schema"]=="local-release-registry-v1" and r["profile"]=="utf8-explicit-eol-v1"
            and r["status"]=="local-pilot-candidate","Unsupported retained registry")
    rows={}
    require(isinstance(r["components"],list) and 0<len(r["components"])<=256,"Registry size")
    for x in r["components"]:
        exact(x,("id","version","kind","commit","tag","payloadDigest","archiveSha256","manifestSha256"))
        cid,ver=x["id"],x["version"]
        require(cid in COMPONENTS and VERSION.fullmatch(ver) and x["tag"]==cid+"/v"+ver
                and (cid,ver) not in rows,"Invalid component identity")
        commit_value(x["commit"])
        for k in ("payloadDigest","archiveSha256","manifestSha256"):hash_value(x[k])
        rows[cid,ver]=x
    return rows


def legacy_manifest(raw,row):
    require(sha(raw)==row["manifestSha256"],"Retained manifest hash mismatch")
    m=parse(raw)
    exact(m,("schema","status","id","version","kind","commit","tag","source","profile","payloadDigest","files","archive","archiveSha256","lfPaths"))
    require(all(m[k]==row[k] for k in ("id","version","kind","commit","tag","payloadDigest","archiveSha256"))
            and m["schema"]=="local-release-manifest-v1" and m["status"]=="local-pilot-candidate"
            and m["source"]==COMPONENTS[row["id"]] and m["profile"]=="utf8-explicit-eol-v1"
            and m["archive"]=="package.zip","Retained identity mismatch")
    names_ok(list(m["files"]));require(len(m["files"])<=256,"Component inventory limit")
    for h in m["files"].values():hash_value(h)
    require(sha(canonical(m["files"]))==row["payloadDigest"],"Payload identity mismatch")
    require(isinstance(m["lfPaths"],list) and len(set(m["lfPaths"]))==len(m["lfPaths"])
            and set(m["lfPaths"])<=set(m["files"]),"Invalid byte profile")
    return m


def build(repo,commit,dest,registry,anchor):
    require(not dest.exists() and dest.parent.is_dir(),"New distribution directory required")
    require(commit_value(commit)==git(repo,"rev-parse",commit).decode().strip(),"Unresolved source")
    raw=read(registry,1024*1024)
    rows=registry_rows(raw,anchor)
    files={REGISTRY_NAME:raw,".gitattributes":b"* -text !eol\n"}
    for (cid,ver),row in rows.items():
        path="releases/manifests/"+cid+"/"+ver+"/release.json"
        # Metadata itself is read from the exact new source commit.
        source_tree=inventory(repo,commit,prefix=path)
        mraw=blobs(repo,source_tree)[path]
        m=legacy_manifest(mraw,row)
        payload=source_payload(repo,row["commit"],m["source"],m["files"],m["lfPaths"])
        require(file_map(payload)==m["files"],"Historical committed bytes differ")
        prefix="components/"+cid+"/"+ver+"/"
        files[prefix+"release.json"]=mraw
        files.update({prefix+"payload/"+n:b for n,b in payload.items()})
    manager_tree=inventory(repo,commit,prefix="manager/")
    descriptor=parse(blobs(repo,{"manager/manager.json":manager_tree["manager/manager.json"]})["manager/manager.json"])
    require(descriptor["id"]=="manager" and descriptor["version"]=="0.10.0","Expected 0.10.0 descriptor")
    names_ok(descriptor["payload"])
    payload=source_payload(repo,commit,"manager",descriptor["payload"],descriptor["payload"])
    hashes=file_map(payload)
    manifest={"schema":"git-manager-release-v1","id":"manager","version":"0.10.0",
              "sourceCommit":commit,"payloadDigest":sha(canonical(hashes)),"files":hashes}
    mraw=json_bytes(manifest)
    prefix="components/manager/0.10.0/"
    files[prefix+"release.json"]=mraw
    files.update({prefix+"payload/"+n:b for n,b in payload.items()})
    catalog={"schema":"git-distribution-v1","registrySha256":anchor,
             "manager":{"id":"manager","version":"0.10.0","sourceCommit":commit,
                        "manifestSha256":sha(mraw),"payloadDigest":manifest["payloadDigest"]}}
    files[CATALOG_NAME]=json_bytes(catalog)
    names_ok(list(files));require(sum(map(len,files.values()))<=MAX_TOTAL,"Distribution too large")
    dest.mkdir()
    for n,b in sorted(files.items()):
        path=dest/n;path.parent.mkdir(parents=True,exist_ok=True);safe(path)
        with path.open("xb") as out:out.write(b)
    return {"result":"distribution-prepared","sourceCommit":commit,"registrySha256":anchor,
            "catalogSha256":sha(files[CATALOG_NAME]),"files":len(files),"componentIdentities":len(rows)+1,
            "manager":catalog["manager"]}


def verify(repo,commit,anchor,catalog_anchor):
    inspect_bare(repo)
    tree=inventory(repo,commit,bare=True)
    allfiles=blobs(repo,tree,bare=True)
    require(sha(allfiles[CATALOG_NAME])==hash_value(catalog_anchor),"Distribution catalogue hash mismatch")
    catalog=parse(allfiles[CATALOG_NAME])
    exact(catalog,("schema","registrySha256","manager"))
    require(catalog["schema"]=="git-distribution-v1" and catalog["registrySha256"]==anchor,
            "Distribution registry identity mismatch")
    rows=registry_rows(allfiles[REGISTRY_NAME],anchor)
    expected={REGISTRY_NAME,CATALOG_NAME,".gitattributes"}
    require(allfiles[".gitattributes"]==b"* -text !eol\n","Distribution byte profile mismatch")
    payloads={}
    for (cid,ver),row in rows.items():
        prefix="components/"+cid+"/"+ver+"/"
        mp=prefix+"release.json"; m=legacy_manifest(allfiles[mp],row)
        paths={n:prefix+"payload/"+n for n in m["files"]}
        payload={n:allfiles[p] for n,p in paths.items()}
        require(file_map(payload)==m["files"],"Git payload hash mismatch")
        expected|={mp,*paths.values()};payloads[cid,ver]=payload
    ref=catalog["manager"];exact(ref,("id","version","sourceCommit","manifestSha256","payloadDigest"))
    require(ref["id"]=="manager" and ref["version"]=="0.10.0","Wrong Manager release")
    commit_value(ref["sourceCommit"])
    mp="components/manager/0.10.0/release.json";raw=allfiles[mp]
    require(sha(raw)==hash_value(ref["manifestSha256"]),"Git Manager manifest mismatch")
    m=parse(raw);exact(m,("schema","id","version","sourceCommit","payloadDigest","files"))
    require(m["schema"]=="git-manager-release-v1" and all(m[k]==ref[k] for k in ("id","version","sourceCommit","payloadDigest")),
            "Git Manager identity mismatch")
    names_ok(list(m["files"]));paths={n:"components/manager/0.10.0/payload/"+n for n in m["files"]}
    payload={n:allfiles[p] for n,p in paths.items()}
    require(file_map(payload)==m["files"] and sha(canonical(m["files"]))==ref["payloadDigest"],
            "Git Manager payload mismatch")
    d=parse(payload["manager.json"])
    require(d["id"]=="manager" and d["version"]=="0.10.0" and set(d["payload"])==set(payload)
            and len(d["payload"])==len(payload),"Manager descriptor inventory mismatch")
    expected|={mp,*paths.values()};payloads["manager","0.10.0"]=payload
    require(set(allfiles)==expected,"Unexpected Git distribution tree entries")
    return catalog,payloads,len(allfiles)


def bind_store(project,store,commit):
    safe(project);safe(store)
    home=project/".framework-manager"
    require(store.parent==home/"releases" and store.is_dir(),"Store must be a direct Project-local releases child")
    pin=store/"git-pin.json";raw=json_bytes({"commit":commit})
    safe(pin)
    if pin.exists():require(read(pin,4096)==raw,"Existing store pin differs")
    else:
        with pin.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())


def materialize(project,store,commit,anchor,catalog_anchor,cid,ver):
    catalog,payloads,_=verify(store/"repository",commit,anchor,catalog_anchor)
    require((cid,ver) in payloads,"Unknown exact release")
    require(cid!="manager" or ver=="0.10.0","Historical Manager cannot be installed by this tool")
    home=project/".framework-manager"
    dest=home/"bin"/ver if cid=="manager" else home/"packages"/cid/ver
    safe(dest);require(dest.parent.is_dir() and not dest.exists(),"New destination required")
    bind_store(project,store,commit)
    dest.mkdir()
    for n,b in sorted(payloads[cid,ver].items()):
        path=dest/n;safe(path);path.parent.mkdir(parents=True,exist_ok=True)
        with path.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
        require(read(path)==b,"Materialized readback differs")
    return {"result":"materialized","component":cid,"version":ver,"commit":commit,"destination":str(dest)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="operation",required=True)
    b=sub.add_parser("build")
    for k in ("repo","commit","destination","registry","registry-sha256"):b.add_argument("--"+k,required=True)
    for op in ("verify","materialize"):
        q=sub.add_parser(op)
        for k in ("project","store","commit","registry-sha256","catalog-sha256"):q.add_argument("--"+k,required=True)
        if op=="materialize":
            q.add_argument("--component",required=True);q.add_argument("--version",required=True)
    a=parser.parse_args()
    if a.operation=="build":
        result=build(absolute(a.repo),a.commit,absolute(a.destination),absolute(a.registry),a.registry_sha256)
    else:
        project,store=absolute(a.project),absolute(a.store)
        require(project.is_dir() and store.parent==project/".framework-manager/releases" and store.is_dir(),
                "Expected Project-local release store")
        if a.operation=="verify":
            c,p,n=verify(store/"repository",a.commit,a.registry_sha256,a.catalog_sha256)
            result={"result":"verified-git-distribution","commit":a.commit,"registrySha256":a.registry_sha256,
                    "catalogSha256":a.catalog_sha256,"componentIdentities":len(p),"files":n}
        else:
            result=materialize(project,store,a.commit,a.registry_sha256,a.catalog_sha256,a.component,a.version)
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    try:main()
    except (DistributionError,OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as exc:
        print("Git distribution blocked: "+str(exc),file=sys.stderr);sys.exit(1)
