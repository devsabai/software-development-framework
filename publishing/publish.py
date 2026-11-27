"""Local draft publisher. Run with explicit source, mapping, profile and output paths."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import uuid
from model import (VERSION, ID, SLUG, FORMATS, PublishError, require, safe,
                   sha, digest, read, json_file, compose, profile)
from render import matrices, html_render, xlsx_render, docx_render, verify
from narrative import make, restore, blocks, DIAGRAM_ENGINE

RENDER={"html":html_render,"xlsx":xlsx_render,"docx":docx_render}


def inputs(records,mapping,style,recipe,root):
    ir=compose(records,mapping,recipe,root)
    p=profile(style)
    return ir,p


def stamp(ir,p):
    return {"sourceDigest":ir["sourceDigest"],"mappingHash":ir["mappingHash"],
            "profileHash":digest(p),"generatorVersion":VERSION}


def write_json(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")


def location(out,recipe,root):
    require(isinstance(recipe,str) and SLUG.fullmatch(recipe) and ID.fullmatch(root),"Invalid output identity")
    return safe(out / recipe / root)


FOLDER = re.compile(r"GEN-([0-9]{3,})_\d{4}-\d{2}-\d{2}_\d{6}Z\Z")


def generation_folder(dest, now):
    # Called under the per-root publication marker. Legacy UUID folders stay intact.
    numbers = [int(m[1]) for p in dest.iterdir() if (m := FOLDER.fullmatch(p.name))]
    serial = max(numbers, default=0) + 1
    return f"GEN-{serial:03d}_{now.strftime('%Y-%m-%d_%H%M%SZ')}"


def previous(dest):
    pointer=safe(dest/"current.json")
    if not pointer.exists(): return None
    p=json_file(pointer)
    require(set(p) in ({"generationId","manifestHash"},{"generationId","generationFolder","manifestHash"}) and
            isinstance(p["generationId"],str) and re.fullmatch(r"[0-9a-f]{32}",p["generationId"]),"Invalid pointer")
    folder_name=p.get("generationFolder",p["generationId"])
    require(isinstance(folder_name,str) and
            (FOLDER.fullmatch(folder_name) if "generationFolder" in p else folder_name==p["generationId"]),
            "Invalid generation folder")
    folder=safe(dest/folder_name)
    mf=safe(folder/"generation.json")
    require(sha(read(mf))==p["manifestHash"],"Edited generation manifest")
    m=json_file(mf)
    require(m["generationId"]==p["generationId"] and m.get("generationFolder",m["generationId"])==folder_name,
            "Generation identity mismatch")
    expected={"generation.json"}
    require(set(m["outputs"])==set(FORMATS),"Invalid prior formats")
    for f,v in m["outputs"].items():
        require(v["path"]==f"{dest.parent.name}.{f}","Unexpected output path")
        path=safe(folder/v["path"]); expected.add(v["path"])
        require(sha(read(path))==v["sha256"],f"Manually edited output: {path}")
    require({x.name for x in folder.iterdir()}==expected,"Unexpected generation files")
    return m


def status(records,mapping,style,out,recipe,root):
    dest=location(out,recipe,root)
    if (dest/".publishing").exists():
        return {"status":"recovery-required","reason":"Operation marker exists"}
    try:
        old=previous(dest)
        if not old:
            if dest.exists() and any(dest.iterdir()):
                return {"status":"stale-or-conflict","reason":"Unrecognized output directory without current pointer"}
            return {"status":"not-generated"}
        ir,p=inputs(records,mapping,style,recipe,root)
        if old["inputStamp"]!=stamp(ir,p):
            return {"status":"stale","generationId":old["generationId"],"generationFolder":old.get("generationFolder",old["generationId"]),"reason":"Source, mapping, profile or generator changed"}
        tables=matrices(ir,{"generationId":old["generationId"],"state":old["state"]},p)
        folder_name=old.get("generationFolder",old["generationId"])
        view=restore(ir,old)
        for f,v in old["outputs"].items(): verify(dest/folder_name/v["path"],f,tables,view)
        return {"status":old["overallStatus"],"generationId":old["generationId"],"generationFolder":folder_name,
                "outputs":old["outputs"]}
    except (PublishError,OSError,ValueError,KeyError,TypeError) as e:
        return {"status":"stale-or-conflict","reason":str(e)}


def publish(records,mapping,style,out,recipe,root):
    records,mapping,style,out=map(safe,(records,mapping,style,out))
    require(out!=records and records not in out.parents and out not in records.parents,
            "Output root must be separate from record directory")
    require(out not in mapping.parents and out not in style.parents,"Output must not contain input settings")
    ir,p=inputs(records,mapping,style,recipe,root)
    dest=location(out,recipe,root)
    dest.mkdir(parents=True,exist_ok=True)
    marker=dest/".publishing"
    with marker.open("x",encoding="utf-8") as f: f.write("draft publication in progress\n")
    stage=None
    try:
        old=previous(dest)
        if old is None:
            require({x.name for x in dest.iterdir()}=={marker.name},"Unrecognized output directory")
        if old:
            prior={s["id"]:s for s in old["sourceSelection"]}
            for source in ir["sourceSelection"]:
                before=prior.get(source["id"])
                if before:
                    require(source["revision"] >= before["revision"], "Source revision regressed")
                    require(source["sha256"]==before["sha256"] or source["revision"]>before["revision"],
                            "Source changed without a revision increment: "+source["id"])
        gen=uuid.uuid4().hex
        now=datetime.now(timezone.utc)
        folder_name=generation_folder(dest,now)
        view=make(ir,p)
        pending=any(d["status"]!="rendered" for d in view["diagrams"])
        state="DRAFT — diagram rendering pending" if pending else "DRAFT — data checked"
        tables=matrices(ir,{"generationId":gen,"state":state},p)
        stage=Path(tempfile.mkdtemp(prefix=".stage-",dir=dest))
        outputs={}
        for f in FORMATS:
            name=ir["recipe"]["outputs"][f]
            path=stage/name
            RENDER[f](path,tables,p,recipe+" / "+root,view)
            count=verify(path,f,tables,view)
            outputs[f]={"path":name,"sha256":sha(read(path)),"semanticDigest":digest({"tables":tables,"narrative":view["blocks"],"diagrams":view["diagrams"]}),
                        "status":"data-verified","cellsChecked":count}
        final_ir,final_p=inputs(records,mapping,style,recipe,root)
        require(stamp(ir,p)==stamp(final_ir,final_p),"Inputs changed during generation")
        require(previous(dest)==old,"Prior publication changed during generation")
        manifest={"generationId":gen,"generationFolder":folder_name,"moduleId":ir["recipe"]["moduleId"],"deliverableId":recipe,
                  "rootId":root,"mappingVersion":ir["recipe"]["mappingVersion"],
                  "mappingHash":ir["mappingHash"],"generatorVersion":VERSION,"mode":"current",
                  "sourceSelection":ir["sourceSelection"],"sourceDigest":ir["sourceDigest"],
                  "profileId":p["profileId"],"profileVersion":p["profileVersion"],
                  "profileHash":digest(p),"inputStamp":stamp(ir,p),
                  "generatedAt":now.isoformat().replace("+00:00","Z"),
                  "requiredFormats":list(FORMATS),"outputs":outputs,"state":state,
                  "diagramEngine":DIAGRAM_ENGINE,"browserVersion":view["browserVersion"],"diagrams":view["diagrams"],
                  "checks":[{"id":"semantic-readback","status":"pass"},
                            {"id":"mermaid-render","status":"pending" if pending else "pass" if view["diagrams"] else "not-applicable"},
                            {"id":"visual-layout-and-font","status":"not-run"},
                            {"id":"approval","status":"not-applicable-draft-only"}],
                  "overallStatus":"incomplete-diagram" if pending else "data-verified-draft"}
        write_json(stage/"generation.json",manifest)
        final=safe(dest/folder_name); require(not final.exists(),"Generation collision")
        stage.rename(final); stage=None
        # Atomic pointer swap. Prior generation retained, never overwrite issued/edited files.
        pointer_tmp=dest/(".pointer-"+gen+".json")
        with pointer_tmp.open("x",encoding="utf-8") as f:
            json.dump({"generationId":gen,"generationFolder":folder_name,"manifestHash":sha(read(final/"generation.json"))},f)
        pointer_tmp.replace(dest/"current.json")
        return manifest
    finally:
        if stage is not None: shutil.rmtree(stage)
        marker.unlink()


def batch(records,mapping,style,out,root,operation):
    # Explicit root, no foreign Domain discovery. Each deliverable has its own atomic pointer.
    require(ID.fullmatch(root),"Invalid root ID")
    root_type={"PLN":"project-management.plan","SRS":"requirement-engineering.specification"}.get(root.split("-")[0])
    require(root_type,"Unsupported batch root type")
    recipes=[c["id"] for c in json_file(mapping)["compositions"] if c["rootType"]==root_type]
    require(recipes and len(set(recipes))==len(recipes),"Missing/duplicate batch recipes")
    results={}
    for recipe in recipes:
        try:
            value=(publish if operation=="publish-all" else status)(records,mapping,style,out,recipe,root)
            results[recipe]={"status":value.get("status",value.get("overallStatus")),
                             "generationId":value.get("generationId"),"generationFolder":value.get("generationFolder"),"reason":value.get("reason")}
        except (PublishError,OSError,ValueError,TypeError,KeyError,AttributeError) as e:
            results[recipe]={"status":"blocked","reason":str(e)}
    if operation=="publish-all":
        for recipe, result in results.items():
            if result["status"]!="blocked":
                final=status(records,mapping,style,out,recipe,root)
                result.update(status=final["status"],generationFolder=final.get("generationFolder"),reason=final.get("reason"))
    return {"status":"data-verified-draft" if all(x["status"]=="data-verified-draft" for x in results.values()) else "incomplete-batch",
            "rootId":root,"recipes":results}


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("operation",choices=("validate","publish","status","publish-all","status-all"))
    for name in ("records","mapping","profile","output"): a.add_argument("--"+name,required=True,type=Path)
    a.add_argument("--recipe"); a.add_argument("--root",required=True)
    args=a.parse_args()
    try:
        if args.operation in ("publish-all","status-all"):
            require(args.recipe is None,"Batch does not accept --recipe")
            result=batch(args.records,args.mapping,args.profile,args.output,args.root,args.operation)
        elif args.operation=="validate":
            require(args.recipe,"--recipe is required")
            ir,p=inputs(args.records,args.mapping,args.profile,args.recipe,args.root)
            result={"status":"source-validated-draft","sourceSelection":ir["sourceSelection"],
                    "inputStamp":stamp(ir,p),"diagramPending":any(b["kind"]=="diagram" for b in blocks(ir))}
        elif args.operation=="status":
            require(args.recipe,"--recipe is required")
            result=status(args.records,args.mapping,args.profile,args.output,args.recipe,args.root)
        else:
            require(args.recipe,"--recipe is required")
            result=publish(args.records,args.mapping,args.profile,args.output,args.recipe,args.root)
        print(json.dumps(result,ensure_ascii=True,indent=2))
        return 0 if result.get("status",result.get("overallStatus")) in (
            "data-verified-draft","source-validated-draft") else 2
    except (PublishError,OSError,ValueError,TypeError,KeyError,AttributeError) as e:
        print("Blocked/failed: "+str(e),file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())
