"""Pure, allowlisted migration planning for local Manager; no external scripts.

All returned candidate bytes are staged and checked by the transaction engine.
"""
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re


def plan(api,project,source,descriptor,recipe,at):
    require=api["require"]; read_json=api["read_json"]; safe=api["safe_chain"]
    canonical=api["canonical"]; hash_file=api["file_hash"]; paths=api["paths"]
    manifest=read_json(source/"module.json")
    cid=manifest["id"]
    require(cid in ("project-management","requirement-engineering"),"Unsupported migration owner")
    require(descriptor["dataImpact"]=="artifacts","Artifact migration impact required")
    types={a["type"] for a in manifest["artifacts"]}
    require("ARTIFACT_SPECIFICATION.md" in manifest["payload"] and all(a["definitionPath"]=="ARTIFACT_SPECIFICATION.md" for a in manifest["artifacts"]), "Target artifact catalog must be declared payload")
    catalog=(source/"ARTIFACT_SPECIFICATION.md").read_text(encoding="utf-8")
    definitions={cid+"."+typ:(prefix,{f.removesuffix("[]") for f in fields.strip().split(", ") if not f.endswith("?")}) for prefix,typ,fields in re.findall(r"(?m)^\| ([A-Z]{3}) / ([a-z-]+) \| ([^|]+) \|",catalog)}
    require(set(definitions)==types,"Target artifact catalog differs from descriptor")
    op=recipe.get("operation")
    current=f"documents/markdown/{cid}/records"
    legacy=f"docs/markdown/{cid}/records"
    entries=[]; data={}; ids=set(); scope_before={}
    def inventory(root):
        base=project/root; safe(base)
        require(base.is_dir(),"Missing records root")
        records=[]
        # Reject symlink/reparse directories even if they contain no records.
        import os
        for parent,dirs,files in os.walk(base,followlinks=False):
            for name in sorted(dirs+files): safe(Path(parent)/name)
            for name in sorted(files):
                p=Path(parent)/name
                require(p.is_file() and p.suffix==".md","Only canonical Markdown records supported")
                records.append(p)
        require(records,"Empty records root")
        paths([p.relative_to(project).as_posix() for p in records])
        return sorted(records)
    def decode(p):
        raw=p.read_bytes()
        s=raw.decode("utf-8")
        # Preserve all original narrative bytes after the closing fence.
        match=re.match(r"(# [^\r\n]+\r?\n(?:\r?\n)*```json\r?\n)(.*?)(\r?\n```(?:\r?\n|$))",s,re.S)
        require(match is not None,"Invalid Markdown envelope: "+str(p))
        env=json.loads(match[2],object_pairs_hook=api["reject_pairs"],parse_constant=lambda _:require(False,"Nonfinite JSON"))
        require(isinstance(env,dict),"Invalid envelope")
        required={"id","type","title","revision","createdAt","updatedAt"}
        require(required<=set(env)<=required|{"references","metadata"},"Unknown/missing envelope keys")
        require(isinstance(env["id"],str) and re.fullmatch(r"[A-Z]{3}-[0-9]{3,}",env["id"]) and
                p.name==env["id"]+".md" and env["type"] in types and env["id"] not in ids,
                "Record identity/type/duplicate mismatch")
        require(env["id"].startswith(definitions[env["type"]][0]+"-"),"Artifact prefix mismatch")
        require(isinstance(env["title"],str) and match[1].splitlines()[0]=="# "+env["title"],"Title mismatch")
        require(type(env["revision"]) is int and env["revision"]>=1,"Invalid revision")
        created=utc(env["createdAt"]); updated=utc(env["updatedAt"])
        require(created<=updated,"Invalid timestamp order")
        refs=env.get("references",[])
        require(isinstance(refs,list) and all(isinstance(x,str) and re.fullmatch(r"[A-Z]{3}-[0-9]{3,}",x) for x in refs) and len(set(refs))==len(refs),"Invalid references")
        ids.add(env["id"])
        # Reject non-finite JSON values, including exponent overflow.
        json.dumps(env,allow_nan=False)
        scope_before[p.relative_to(project).as_posix()]=hashlib.sha256(raw).hexdigest()
        return raw,s,match,env,updated
    def utc(s):
        require(isinstance(s,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z",s),"Invalid UTC timestamp")
        return datetime.fromisoformat(s.replace("Z","+00:00"))
    def change(name,before,after):
        safe(project/name)
        entries.append({"path":name,"beforeHash":hashlib.sha256(before).hexdigest() if before is not None else None,
                        "afterHash":hashlib.sha256(after).hexdigest() if after is not None else None})
        data[name]=after
    if op=="move-record-root":
        api["keys"](recipe,("operation","from","to"))
        require(recipe["from"]==legacy and recipe["to"]==current,"Unsupported record-root mapping")
        dest=project/current; safe(dest)
        require(not dest.exists(),"Destination records root already exists")
        records=inventory(legacy)
        for p in records:
            raw,*_=decode(p)
            old=p.relative_to(project).as_posix()
            new=current+"/"+p.relative_to(project/legacy).as_posix()
            require(not (project/new).exists(),"Directory migration collision")
            change(new,None,raw)
            change(old,raw,None)
        # Old generated trees and portals are deliberately untouched. Empty source
        # directories may remain; only one active copy of each canonical file.
    elif op=="rename-artifact-field":
        api["keys"](recipe,("operation","type","from","to"))
        allowed={("project-management.task","estimatedHours","estimateHours"),
                 ("requirement-engineering.requirement","needIDs","needIds")}
        typ=recipe["type"]; old=recipe["from"]; new=recipe["to"]
        require((typ,old,new) in allowed and typ.startswith(cid+"."),"Unsupported artifact field transform")
        require(at is not None,"Artifact migration requires explicit --migration-at UTC timestamp")
        effective=utc(at)
        require(effective<=datetime.now(timezone.utc),"Future migration timestamp")
        # A currently installed Publisher is an affected consumer. Until the
        # target artifact contract is declared compatible, block rather than infer.
        require(not (project/".framework/infrastructure/document-publishing").exists(),
                "Artifact schema transition with installed Publisher requires reviewed consumer compatibility")
        for p in inventory(current):
            raw,s,m,env,updated=decode(p)
            if env["type"]!=typ: continue
            md=env.get("metadata")
            require(isinstance(md,dict),"Missing artifact metadata")
            if old not in md: continue
            require(new not in md,"Conflicting artifact field")
            require(md.get("status") in ("draft","todo") and not md.get("approvals") and
                    not env.get("approvals"),"Only unapproved draft/todo artifacts may be transformed")
            require(effective>updated,"Migration timestamp must advance revision")
            value=md.pop(old)
            if new=="estimateHours":
                require(value is None or type(value) in (int,float) and math.isfinite(value) and value>=0,
                        "Invalid effort value")
            else:
                require(isinstance(value,list) and all(isinstance(x,str) and re.fullmatch(r"NED-[0-9]{3,}",x) for x in value) and len(value)==len(set(value)),"Invalid need IDs")
            # Preserve unknown-value meaning as well as the value. Only exact
            # field locators can be renamed; ambiguous compound locators block.
            gaps=md.get("gaps",[])
            require(isinstance(gaps,list),"Invalid gap inventory")
            for g in gaps:
                require(isinstance(g,dict) and isinstance(g.get("field"),str) and
                        isinstance(g.get("reason"),str) and bool(g["reason"].strip()),"Invalid gap")
                if g["field"] in (old,"metadata."+old):
                    g["field"]=new if g["field"]==old else "metadata."+new
                else:
                    require(old not in re.split(r"[^A-Za-z0-9_]+",g["field"]),"Ambiguous gap locator")
            if value is None:
                require(any(g["field"] in (new,"metadata."+new) for g in gaps),"Unknown migrated value requires explicit gap")
            md[new]=value
            require(definitions[typ][1]<=set(md),"Target required artifact metadata missing")
            evidence=md["evidence" if new=="estimateHours" else "sourceEvidence"]
            require(isinstance(evidence,list),"Invalid evidence list")
            for item in evidence:
                require(isinstance(item,dict) and {"source","locator","observedAt","note"}<=set(item) and
                        all(isinstance(item[k],str) for k in ("source","locator","note")),
                        "Invalid evidence entry")
                utc(item["observedAt"])
            require(md["priority"] in ("low","medium","high","critical"),"Invalid migrated priority")
            if new=="estimateHours":
                require(md["status"]=="todo","Only todo task alias migration supported")
                for k in ("actualHours","estimateDurationDays","estimateCost","actualCost"):
                    v=md[k]; require(v is None or type(v) in (int,float) and math.isfinite(v) and v>=0,"Invalid task numeric value: "+k)
            else:
                require(md["status"]=="draft" and md["category"] in ("functional","quality","constraint") and
                        md["disposition"] in ("active","deprecated","retired") and
                        isinstance(md["statement"],str) and bool(md["statement"].strip()),"Invalid requirement semantics")
                criteria=md["acceptanceCriteria"]
                require(isinstance(criteria,list),"Invalid acceptance criteria")
                keys=set()
                for c in criteria:
                    require(isinstance(c,dict) and all(isinstance(c.get(k),str) and c[k].strip() for k in ("key","condition","method","expected")) and
                            c["key"] not in keys,"Invalid or duplicate criterion")
                    keys.add(c["key"])
            env["revision"]+=1; env["updatedAt"]=at
            after=(s[:m.start(2)]+json.dumps(env,ensure_ascii=False,indent=2,allow_nan=False)+s[m.end(2):]).encode("utf-8")
            change(p.relative_to(project).as_posix(),raw,after)
        require(entries,"No matching artifacts to migrate")
    else: require(False,"Unsupported artifact migration operation")
    paths([e["path"] for e in entries])
    scope_after=dict(scope_before)
    for e in entries:
        if e["afterHash"] is None: scope_after.pop(e["path"],None)
        else: scope_after[e["path"]]=e["afterHash"]
    return {"id":descriptor["id"],"operation":op,"owner":cid,"fileChanges":entries,
            "scopeRoots":[legacy,current] if op=="move-record-root" else [current],
            "scopeBefore":scope_before,"scopeAfter":scope_after,"candidateBytes":data}
