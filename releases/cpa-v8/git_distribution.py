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
HISTORICAL_REGISTRIES = {
    "07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0": "LOCAL_PILOT_UP074_REGISTRY.json",
    "e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624": "LOCAL_PILOT_PC05_REGISTRY.json",
}
PRIOR_MANAGER = {"id":"manager", "version":"0.10.0",
                 "sourceCommit":"de4cec6ac058c8aae34554c10ee320e64edd4ac4",
                 "manifestSha256":"8500b6037d7f86f855a15b568e1a0b3aa5bbb2614ca1ef1a9c4fa539da422fdd",
                 "payloadDigest":"761458b4c197220da89bb584db4c50095d6dbcce9aa215018b29fc990378b6e4"}


def manager_files(repo, commit, version, files):
    tree=inventory(repo,commit,prefix="manager/")
    d=parse(blobs(repo,{"manager/manager.json":tree["manager/manager.json"]})["manager/manager.json"])
    require(d["id"]=="manager" and d["version"]==version,"Wrong Manager descriptor version")
    names_ok(d["payload"])
    payload=source_payload(repo,commit,"manager",d["payload"],d["payload"])
    hashes=file_map(payload)
    manifest={"schema":"git-manager-release-v1","id":"manager","version":version,
              "sourceCommit":commit,"payloadDigest":sha(canonical(hashes)),"files":hashes}
    raw=json_bytes(manifest); prefix="components/manager/"+version+"/"
    files[prefix+"release.json"]=raw
    files.update({prefix+"payload/"+n:b for n,b in payload.items()})
    return {"id":"manager","version":version,"sourceCommit":commit,
            "manifestSha256":sha(raw),"payloadDigest":manifest["payloadDigest"]}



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
    tree=inventory(repo,commit,prefix="manager/")
    descriptor=parse(blobs(repo,{"manager/manager.json":tree["manager/manager.json"]})["manager/manager.json"])
    version=descriptor["version"]
    require(version in ("0.10.0","0.11.0"),"Unsupported Manager release version")
    ref=manager_files(repo,commit,version,files)
    catalog={"schema":"git-distribution-v1","registrySha256":anchor,"manager":ref}
    count=len(rows)+1
    if version=="0.11.0":
        for historical,name in sorted(HISTORICAL_REGISTRIES.items()):
            path="releases/"+name
            raw=blobs(repo,inventory(repo,commit,prefix=path))[path]
            old=registry_rows(raw,historical)
            require(all(rows.get(k)==v for k,v in old.items()),"Historical registry identity conflict")
            files["registries/"+historical+"/registry.json"]=raw
        prior=manager_files(repo,PRIOR_MANAGER["sourceCommit"],"0.10.0",files)
        require(prior==PRIOR_MANAGER,"Prior Git Manager identity changed")
        catalog.update(schema="git-distribution-v2",historicalRegistrySha256=sorted(HISTORICAL_REGISTRIES),
                       retainedManagers=[prior])
        count+=1
    files[CATALOG_NAME]=json_bytes(catalog)
    names_ok(list(files));require(sum(map(len,files.values()))<=MAX_TOTAL,"Distribution too large")
    dest.mkdir()
    for n,b in sorted(files.items()):
        path=dest/n;path.parent.mkdir(parents=True,exist_ok=True);safe(path)
        with path.open("xb") as out:out.write(b)
    return {"result":"distribution-prepared","sourceCommit":commit,"registrySha256":anchor,
            "catalogSha256":sha(files[CATALOG_NAME]),"files":len(files),"componentIdentities":count,
            "manager":catalog["manager"]}


def verify(repo,commit,anchor,catalog_anchor):
    inspect_bare(repo)
    tree=inventory(repo,commit,bare=True)
    allfiles=blobs(repo,tree,bare=True)
    require(sha(allfiles[CATALOG_NAME])==hash_value(catalog_anchor),"Distribution catalogue hash mismatch")
    catalog=parse(allfiles[CATALOG_NAME])
    require(isinstance(catalog,dict),"Invalid distribution catalogue")
    v2=catalog.get("schema")=="git-distribution-v2"
    exact(catalog,("schema","registrySha256","manager","historicalRegistrySha256","retainedManagers") if v2
          else ("schema","registrySha256","manager"))
    require(catalog["schema"] in ("git-distribution-v1","git-distribution-v2") and catalog["registrySha256"]==anchor,
            "Distribution registry identity mismatch")
    rows=registry_rows(allfiles[REGISTRY_NAME],anchor)
    expected={REGISTRY_NAME,CATALOG_NAME,".gitattributes"}
    require(allfiles[".gitattributes"]==b"* -text !eol\n","Distribution byte profile mismatch")
    if v2:
        require(catalog["historicalRegistrySha256"]==sorted(HISTORICAL_REGISTRIES),"Historical registry inventory mismatch")
        require(catalog["retainedManagers"]==[PRIOR_MANAGER],"Retained Manager identity mismatch")
        for historical in catalog["historicalRegistrySha256"]:
            path="registries/"+historical+"/registry.json"
            old=registry_rows(allfiles[path],historical)
            require(all(rows.get(k)==v for k,v in old.items()),"Historical registry identity conflict")
            expected.add(path)
    payloads={}
    for (cid,ver),row in rows.items():
        prefix="components/"+cid+"/"+ver+"/"
        mp=prefix+"release.json"; m=legacy_manifest(allfiles[mp],row)
        paths={n:prefix+"payload/"+n for n in m["files"]}
        payload={n:allfiles[p] for n,p in paths.items()}
        require(file_map(payload)==m["files"],"Git payload hash mismatch")
        expected|={mp,*paths.values()};payloads[cid,ver]=payload
    selected="0.11.0" if v2 else "0.10.0"
    refs=[(catalog["manager"],selected)]+([(PRIOR_MANAGER,"0.10.0")] if v2 else [])
    for ref,version in refs:
        exact(ref,("id","version","sourceCommit","manifestSha256","payloadDigest"))
        require(ref["id"]=="manager" and ref["version"]==version,"Wrong Manager release")
        commit_value(ref["sourceCommit"])
        mp="components/manager/"+version+"/release.json";raw=allfiles[mp]
        require(sha(raw)==hash_value(ref["manifestSha256"]),"Git Manager manifest mismatch")
        m=parse(raw);exact(m,("schema","id","version","sourceCommit","payloadDigest","files"))
        require(m["schema"]=="git-manager-release-v1" and all(m[k]==ref[k] for k in ("id","version","sourceCommit","payloadDigest")),
                "Git Manager identity mismatch")
        names_ok(list(m["files"]));paths={n:"components/manager/"+version+"/payload/"+n for n in m["files"]}
        payload={n:allfiles[p] for n,p in paths.items()}
        require(file_map(payload)==m["files"] and sha(canonical(m["files"]))==ref["payloadDigest"],
                "Git Manager payload mismatch")
        d=parse(payload["manager.json"])
        require(d["id"]=="manager" and d["version"]==version and set(d["payload"])==set(payload)
                and len(d["payload"])==len(payload),"Manager descriptor inventory mismatch")
        expected|={mp,*paths.values()};payloads["manager",version]=payload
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
    require(cid!="manager" or ver==catalog["manager"]["version"],"Historical Manager cannot be installed by this tool")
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



"""Appended to the frozen V2 verifier by compose.py; source candidate only.

The complete V2 tree is independently authenticated from its retained commit.
V3 adds new identities without modifying the older registry rows or payloads.
"""
verify_v2 = verify
BASE_COMMIT = "e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2"
BASE_REGISTRY = "27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51"
BASE_CATALOG = "1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600"
NEW_VERSIONS = {"core": "0.3.1", "project-management": "0.1.3",
                "requirement-engineering": "0.1.3", "document-publishing": "0.11.2"}


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v3":
        return verify_v2(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": BASE_COMMIT,
                "registrySha256": BASE_REGISTRY, "catalogSha256": BASE_CATALOG},
            "V3 historical distribution identity mismatch")
    old_catalog, old_payloads, _ = verify_v2(repo, BASE_COMMIT, BASE_REGISTRY, BASE_CATALOG)
    old_files = blobs(repo, inventory(repo, BASE_COMMIT, bare=True), bare=True)
    expected = {}
    for name, raw in old_files.items():
        if name == REGISTRY_NAME:
            name = "registries/" + BASE_REGISTRY + "/registry.json"
        elif name == CATALOG_NAME:
            name = "history/v2/distribution.json"
        require(allfiles.get(name) == raw, "Historical distribution bytes changed: " + name)
        expected[name] = raw
    historical = sorted([BASE_REGISTRY, *old_catalog["historicalRegistrySha256"]])
    require(catalog["historicalRegistrySha256"] == historical and
            catalog["retainedManagers"] == [old_catalog["manager"], *old_catalog["retainedManagers"]],
            "Historical inventory mismatch")
    old_rows = registry_rows(old_files[REGISTRY_NAME], BASE_REGISTRY)
    rows = registry_rows(allfiles[REGISTRY_NAME], anchor)
    require(all(rows.get(k) == v for k, v in old_rows.items()) and
            set(rows) - set(old_rows) == set(NEW_VERSIONS.items()),
            "Unexpected changed or new Component identity")
    expected[REGISTRY_NAME] = allfiles[REGISTRY_NAME]
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    payloads = dict(old_payloads)
    for cid, version in NEW_VERSIONS.items():
        row = rows[cid, version]
        prefix = "components/" + cid + "/" + version + "/"
        manifest_path = prefix + "release.json"
        raw = allfiles[manifest_path]
        m = legacy_manifest(raw, row)
        require(set(m["lfPaths"]) == set(m["files"]), "New Component requires LF profile")
        payload = {n: allfiles[prefix + "payload/" + n] for n in m["files"]}
        require(file_map(payload) == m["files"], "New Component payload differs")
        desc = parse(payload["core.json" if cid == "core" else
                             "publishing.json" if cid == "document-publishing" else "module.json"])
        require(desc["id"] == cid and desc["version"] == version and
                set(desc["payload"]) == set(payload) and len(desc["payload"]) == len(payload),
                "New Component descriptor differs")
        expected[manifest_path] = raw
        expected.update({prefix + "payload/" + n: b for n, b in payload.items()})
        payloads[cid, version] = payload
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.12.0", "Unsupported V3 Manager")
    commit_value(ref["sourceCommit"])
    require(all(rows[cid, version]["commit"] == ref["sourceCommit"]
                for cid, version in NEW_VERSIONS.items()), "Candidate source snapshot differs")
    prefix = "components/manager/0.12.0/"
    raw = allfiles[prefix + "release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    m = parse(raw)
    exact(m, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(m["schema"] == "git-manager-release-v1" and
            all(m[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager release identity mismatch")
    names_ok(list(m["files"]))
    payload = {n: allfiles[prefix + "payload/" + n] for n in m["files"]}
    require(file_map(payload) == m["files"] and sha(canonical(m["files"])) == ref["payloadDigest"],
            "Manager payload differs")
    d = parse(payload["manager.json"])
    require(d["id"] == "manager" and d["version"] == "0.12.0" and
            d["helper"] == "mfm_operator.py" and set(d["payload"]) == set(payload) and
            len(d["payload"]) == len(payload), "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[prefix + "release.json"] = raw
    expected.update({prefix + "payload/" + n: b for n, b in payload.items()})
    payloads["manager", "0.12.0"] = payload
    require(allfiles == expected, "Unexpected V3 distribution entries")
    return catalog, payloads, len(allfiles)


def main_v3():
    p = argparse.ArgumentParser(description="Verify exact V3/V2 local Git distribution")
    for k in ("repository", "commit", "registry-sha256", "catalog-sha256"):
        p.add_argument("--" + k, required=True)
    a = p.parse_args()
    c, payloads, count = verify(absolute(a.repository), a.commit, a.registry_sha256, a.catalog_sha256)
    print(json.dumps({"result": "verified-git-distribution", "schema": c["schema"],
                      "files": count, "componentIdentities": len(payloads)}, indent=2))



"""V4 extends the exact controlled DEC-071 V3 distribution with DEC-072 identities."""
verify_v3 = verify
V4_BASE_COMMIT = "e11ce044424d6eea8d373cb67d66b9caf6610b48"
V4_BASE_REGISTRY = "1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94"
V4_BASE_CATALOG = "4cb2901d4e1add0c79e984e1cd50d7670a3b2c143febf46e731043c82b58bac5"
V4_NEW_VERSIONS = {"document-publishing": "0.12.0"}


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v4":
        return verify_v3(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V4_BASE_COMMIT,
                "registrySha256": V4_BASE_REGISTRY, "catalogSha256": V4_BASE_CATALOG},
            "V4 historical distribution identity mismatch")
    old_catalog, old_payloads, _ = verify_v3(repo, V4_BASE_COMMIT, V4_BASE_REGISTRY, V4_BASE_CATALOG)
    old_files = blobs(repo, inventory(repo, V4_BASE_COMMIT, bare=True), bare=True)
    expected = {}
    for name, raw in old_files.items():
        if name == REGISTRY_NAME:
            name = "registries/" + V4_BASE_REGISTRY + "/registry.json"
        elif name == CATALOG_NAME:
            name = "history/v3/distribution.json"
        require(allfiles.get(name) == raw, "Historical distribution bytes changed: " + name)
        expected[name] = raw
    historical = sorted([V4_BASE_REGISTRY, *old_catalog["historicalRegistrySha256"]])
    require(catalog["historicalRegistrySha256"] == historical and
            catalog["retainedManagers"] == [old_catalog["manager"], *old_catalog["retainedManagers"]],
            "Historical inventory mismatch")
    old_rows = registry_rows(old_files[REGISTRY_NAME], V4_BASE_REGISTRY)
    rows = registry_rows(allfiles[REGISTRY_NAME], anchor)
    require(all(rows.get(k) == v for k, v in old_rows.items()) and
            set(rows) - set(old_rows) == set(V4_NEW_VERSIONS.items()),
            "Unexpected changed or new Component identity")
    expected[REGISTRY_NAME] = allfiles[REGISTRY_NAME]
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    payloads = dict(old_payloads)
    for cid, version in V4_NEW_VERSIONS.items():
        row = rows[cid, version]
        prefix = "components/" + cid + "/" + version + "/"
        manifest_path = prefix + "release.json"
        raw = allfiles[manifest_path]
        m = legacy_manifest(raw, row)
        require(set(m["lfPaths"]) == set(m["files"]), "New Component requires LF profile")
        payload = {n: allfiles[prefix + "payload/" + n] for n in m["files"]}
        require(file_map(payload) == m["files"], "New Component payload differs")
        desc = parse(payload["core.json" if cid == "core" else
                             "publishing.json" if cid == "document-publishing" else "module.json"])
        require(desc["id"] == cid and desc["version"] == version and
                set(desc["payload"]) == set(payload) and len(desc["payload"]) == len(payload),
                "New Component descriptor differs")
        expected[manifest_path] = raw
        expected.update({prefix + "payload/" + n: b for n, b in payload.items()})
        payloads[cid, version] = payload
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.12.1", "Unsupported V4 Manager")
    commit_value(ref["sourceCommit"])
    require(all(rows[cid, version]["commit"] == ref["sourceCommit"]
                for cid, version in V4_NEW_VERSIONS.items()), "Candidate source snapshot differs")
    prefix = "components/manager/0.12.1/"
    raw = allfiles[prefix + "release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    m = parse(raw)
    exact(m, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(m["schema"] == "git-manager-release-v1" and
            all(m[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager release identity mismatch")
    names_ok(list(m["files"]))
    payload = {n: allfiles[prefix + "payload/" + n] for n in m["files"]}
    require(file_map(payload) == m["files"] and sha(canonical(m["files"])) == ref["payloadDigest"],
            "Manager payload differs")
    d = parse(payload["manager.json"])
    require(d["id"] == "manager" and d["version"] == "0.12.1" and
            d["helper"] == "mfm_operator.py" and set(d["payload"]) == set(payload) and
            len(d["payload"]) == len(payload), "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[prefix + "release.json"] = raw
    expected.update({prefix + "payload/" + n: b for n, b in payload.items()})
    payloads["manager", "0.12.1"] = payload
    require(allfiles == expected, "Unexpected V4 distribution entries")
    return catalog, payloads, len(allfiles)


def main_v4():
    p = argparse.ArgumentParser(description="Verify exact V4/V3/V2 local Git distribution")
    for k in ("repository", "commit", "registry-sha256", "catalog-sha256"):
        p.add_argument("--" + k, required=True)
    a = p.parse_args()
    c, payloads, count = verify(absolute(a.repository), a.commit, a.registry_sha256, a.catalog_sha256)
    print(json.dumps({"result": "verified-git-distribution", "schema": c["schema"],
                      "files": count, "componentIdentities": len(payloads)}, indent=2))



"""V5 adds only the INS Manager to the exact V4 distribution."""
verify_v4 = verify
V5_BASE_COMMIT = "388c18644a4da94bd70c3051ac4e5f8b258d522f"
V5_BASE_REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
V5_BASE_CATALOG = "9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e"


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v5":
        return verify_v4(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(anchor == V5_BASE_REGISTRY and catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V5_BASE_COMMIT,
                "registrySha256": V5_BASE_REGISTRY, "catalogSha256": V5_BASE_CATALOG},
            "V5 predecessor or unchanged registry differs")
    old, payloads, _ = verify_v4(repo, V5_BASE_COMMIT, V5_BASE_REGISTRY, V5_BASE_CATALOG)
    expected = blobs(repo, inventory(repo, V5_BASE_COMMIT, bare=True), bare=True)
    expected["history/v4/distribution.json"] = expected.pop(CATALOG_NAME)
    require(catalog["historicalRegistrySha256"] == old["historicalRegistrySha256"] and
            catalog["retainedManagers"] == [old["manager"], *old["retainedManagers"]],
            "Historical inventory differs")
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.13.0", "Unsupported V5 Manager")
    commit_value(ref["sourceCommit"])
    prefix = "components/manager/0.13.0/"
    raw = allfiles[prefix+"release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    m = parse(raw)
    exact(m, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(m["schema"] == "git-manager-release-v1" and
            all(m[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager identity differs")
    names_ok(list(m["files"]))
    payload = {n: allfiles[prefix+"payload/"+n] for n in m["files"]}
    require(file_map(payload) == m["files"] and sha(canonical(m["files"])) == ref["payloadDigest"],
            "Manager payload differs")
    d = parse(payload["manager.json"])
    require(d["id"] == "manager" and d["version"] == "0.13.0" and
            d["helper"] == "mfm_operator.py" and set(d["payload"]) == set(payload) and
            len(d["payload"]) == len(payload) and
            {"ins_operator.py", "install_session.py", "clone_session.py"} <= set(payload),
            "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    expected[prefix+"release.json"] = raw
    expected.update({prefix+"payload/"+n:b for n,b in payload.items()})
    require(allfiles == expected, "Unexpected or changed V5 distribution entries")
    return catalog, {**payloads, ("manager", "0.13.0"):payload}, len(allfiles)



"""V6 adds one Manager to the exact V5 distribution, retaining all identities."""
verify_v5 = verify
V6_BASE_COMMIT = "11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2"
V6_BASE_REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
V6_BASE_CATALOG = "eb442fd89fafa81aaac9c23cca196a81f715e908f6892b784ad367067d7bde3d"


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v6":
        return verify_v5(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(anchor == V6_BASE_REGISTRY and catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V6_BASE_COMMIT,
                "registrySha256": V6_BASE_REGISTRY, "catalogSha256": V6_BASE_CATALOG},
            "V6 predecessor or registry differs")
    old, payloads, _ = verify_v5(repo, V6_BASE_COMMIT, V6_BASE_REGISTRY, V6_BASE_CATALOG)
    expected = blobs(repo, inventory(repo, V6_BASE_COMMIT, bare=True), bare=True)
    expected["history/v5/distribution.json"] = expected.pop(CATALOG_NAME)
    require(catalog["historicalRegistrySha256"] == old["historicalRegistrySha256"] and
            catalog["retainedManagers"] == [old["manager"], *old["retainedManagers"]],
            "Historical inventory differs")
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.14.0", "Unsupported V6 Manager")
    commit_value(ref["sourceCommit"])
    prefix = "components/manager/0.14.0/"
    raw = allfiles[prefix+"release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    manifest = parse(raw)
    exact(manifest, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(manifest["schema"] == "git-manager-release-v1" and
            all(manifest[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager identity differs")
    names_ok(list(manifest["files"]))
    payload = {n: allfiles[prefix+"payload/"+n] for n in manifest["files"]}
    require(file_map(payload) == manifest["files"] and
            sha(canonical(manifest["files"])) == ref["payloadDigest"], "Manager payload differs")
    desc = parse(payload["manager.json"])
    require(desc["id"] == "manager" and desc["version"] == "0.14.0" and
            desc["helper"] == "mfm_operator.py" and set(desc["payload"]) == set(payload) and
            len(desc["payload"]) == len(payload) and
            {"ins_operator.py", "install_session.py", "clone_session.py",
             "manager_upgrade.py", "manager_upgrade_contract.py"} <= set(payload),
            "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    expected[prefix+"release.json"] = raw
    expected.update({prefix+"payload/"+n:b for n,b in payload.items()})
    require(allfiles == expected, "Unexpected or changed V6 distribution entries")
    return catalog, {**payloads, ("manager", "0.14.0"):payload}, len(allfiles)



"""V7 adds one Manager to the exact V6 distribution, retaining all identities."""
verify_v6 = verify
V7_BASE_COMMIT = "fb4a20b4546fce76c0308a20a076749e772a2d92"
V7_BASE_REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
V7_BASE_CATALOG = "99637259998cf7f30e37fdb94c4c06abf7f4f776826fd14a1cc4718844414ede"


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v7":
        return verify_v6(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(anchor == V7_BASE_REGISTRY and catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V7_BASE_COMMIT,
                "registrySha256": V7_BASE_REGISTRY, "catalogSha256": V7_BASE_CATALOG},
            "V7 predecessor or registry differs")
    old, payloads, _ = verify_v6(repo, V7_BASE_COMMIT, V7_BASE_REGISTRY, V7_BASE_CATALOG)
    expected = blobs(repo, inventory(repo, V7_BASE_COMMIT, bare=True), bare=True)
    expected["history/v6/distribution.json"] = expected.pop(CATALOG_NAME)
    require(catalog["historicalRegistrySha256"] == old["historicalRegistrySha256"] and
            catalog["retainedManagers"] == [old["manager"], *old["retainedManagers"]],
            "Historical inventory differs")
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.15.0", "Unsupported V7 Manager")
    commit_value(ref["sourceCommit"])
    prefix = "components/manager/0.15.0/"
    raw = allfiles[prefix+"release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    manifest = parse(raw)
    exact(manifest, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(manifest["schema"] == "git-manager-release-v1" and
            all(manifest[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager identity differs")
    names_ok(list(manifest["files"]))
    payload = {n: allfiles[prefix+"payload/"+n] for n in manifest["files"]}
    require(file_map(payload) == manifest["files"] and
            sha(canonical(manifest["files"])) == ref["payloadDigest"], "Manager payload differs")
    desc = parse(payload["manager.json"])
    require(desc["id"] == "manager" and desc["version"] == "0.15.0" and
            desc["helper"] == "mfm_operator.py" and set(desc["payload"]) == set(payload) and
            len(desc["payload"]) == len(payload) and
            {"ins_operator.py", "install_session.py", "clone_session.py",
             "manager_upgrade.py", "manager_upgrade_contract.py", "git_state.py", "setup_backup.py"} <= set(payload),
            "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    expected[prefix+"release.json"] = raw
    expected.update({prefix+"payload/"+n:b for n,b in payload.items()})
    require(allfiles == expected, "Unexpected or changed V7 distribution entries")
    return catalog, {**payloads, ("manager", "0.15.0"):payload}, len(allfiles)



"""V8 adds one Manager to the exact V7 distribution, retaining all identities."""
verify_v7 = verify
V8_BASE_COMMIT = "750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d"
V8_BASE_REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
V8_BASE_CATALOG = "26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c"


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v8":
        return verify_v7(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(anchor == V8_BASE_REGISTRY and catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V8_BASE_COMMIT,
                "registrySha256": V8_BASE_REGISTRY, "catalogSha256": V8_BASE_CATALOG},
            "V8 predecessor or registry differs")
    old, payloads, _ = verify_v7(repo, V8_BASE_COMMIT, V8_BASE_REGISTRY, V8_BASE_CATALOG)
    expected = blobs(repo, inventory(repo, V8_BASE_COMMIT, bare=True), bare=True)
    expected["history/v7/distribution.json"] = expected.pop(CATALOG_NAME)
    require(catalog["historicalRegistrySha256"] == old["historicalRegistrySha256"] and
            catalog["retainedManagers"] == [old["manager"], *old["retainedManagers"]],
            "Historical inventory differs")
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.16.0", "Unsupported V8 Manager")
    commit_value(ref["sourceCommit"])
    prefix = "components/manager/0.16.0/"
    raw = allfiles[prefix+"release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    manifest = parse(raw)
    exact(manifest, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(manifest["schema"] == "git-manager-release-v1" and
            all(manifest[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager identity differs")
    names_ok(list(manifest["files"]))
    payload = {n: allfiles[prefix+"payload/"+n] for n in manifest["files"]}
    require(file_map(payload) == manifest["files"] and
            sha(canonical(manifest["files"])) == ref["payloadDigest"], "Manager payload differs")
    desc = parse(payload["manager.json"])
    require(desc["id"] == "manager" and desc["version"] == "0.16.0" and
            desc["helper"] == "mfm_operator.py" and set(desc["payload"]) == set(payload) and
            len(desc["payload"]) == len(payload) and
            {"ins_operator.py", "install_session.py", "clone_session.py",
             "manager_upgrade.py", "manager_upgrade_contract.py", "git_state.py", "setup_backup.py",
             "platform_profile.py", "safe_git_state.py", "filter_admission.py", "lfs_evidence.py",
             "adoption_review.py", "windows_backup.py"} <= set(payload),
            "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    expected[prefix+"release.json"] = raw
    expected.update({prefix+"payload/"+n:b for n,b in payload.items()})
    require(allfiles == expected, "Unexpected or changed V8 distribution entries")
    return catalog, {**payloads, ("manager", "0.16.0"):payload}, len(allfiles)


if __name__ == "__main__":
    main_v4()
