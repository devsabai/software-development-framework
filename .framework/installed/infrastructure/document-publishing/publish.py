"""Local draft publisher. Run with explicit source, mapping, profile and output paths."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import time
import uuid
from model import (VERSION, ID, SLUG, FORMATS, PublishError, require, safe,
                   sha, digest, read, json_file, compose, profile, style_paths)
from render import matrices, html_render, xlsx_render, docx_render, verify
from narrative import make, restore, blocks
from renderer_service import provenance, select, RENDERERS
from portal import refresh as refresh_portal, recipe_parent, layout_root, RECIPES

RENDER={"html":html_render,"xlsx":xlsx_render,"docx":docx_render}


def inputs(records,mapping,style,recipe,root):
    ir=compose(records,mapping,recipe,root)
    p=profile(style)
    return ir,p


def stamp(ir,p):
    return {"sourceDigest":ir["sourceDigest"],"mappingHash":ir["mappingHash"],
            "profileHash":digest(p),"generatorVersion":VERSION,"rendererProvenance":provenance()}


def write_json(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")


def location(out,recipe,root):
    require(isinstance(recipe,str) and recipe in RECIPES and isinstance(root,str) and ID.fullmatch(root) and root.startswith(RECIPES[recipe][1]+"-"),"Invalid output identity")
    return safe(recipe_parent(out,recipe)/root)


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
    matches=[r for r,(module,prefix,title,folder) in RECIPES.items() if dest.parent.name==folder and dest.parent.parent.name==module and dest.name.startswith(prefix+"-")]
    require(len(matches)==1,"Invalid generation directory layout")
    recipe=matches[0]
    require(m["moduleId"]==RECIPES[recipe][0] and m["deliverableId"]==recipe and m["rootId"]==dest.name,"Manifest identity mismatch")
    expected={"generation.json"}
    require(set(m["outputs"])==set(FORMATS),"Invalid prior formats")
    for f,v in m["outputs"].items():
        require(v["path"]==f"{recipe}.{f}","Unexpected output path")
        path=safe(folder/v["path"]); expected.add(v["path"])
        require(sha(read(path))==v["sha256"],f"Manually edited output: {path}")
    require({x.name for x in folder.iterdir()}==expected,"Unexpected generation files")
    return m


def status(records,mapping,style,out,recipe,root):
    try:
        dest=location(out,recipe,root)
    except (PublishError,OSError,ValueError,TypeError) as e:
        return {"status":"stale-or-conflict","reason":str(e)}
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
        require(old.get("rendererProvenance")==provenance(),"Renderer provenance differs")
        view=restore(ir,old)
        for f,v in old["outputs"].items(): verify(dest/folder_name/v["path"],f,tables,view,p)
        return {"status":old["overallStatus"],"generationId":old["generationId"],"generationFolder":folder_name,
                "outputs":old["outputs"]}
    except (PublishError,OSError,ValueError,KeyError,TypeError) as e:
        return {"status":"stale-or-conflict","reason":str(e)}


def _publish(records,mapping,style,out,recipe,root):
    from runtime_check import python_checks
    checks=python_checks()
    require(all(c["status"]=="pass" for c in checks),"Incompatible publication runtime: "+", ".join(c["id"] for c in checks if c["status"]!="pass"))
    records,mapping,out=map(safe,(records,mapping,out))
    style=style_paths(style)
    layout_root(out)
    generated=safe(out/"generated")
    # Source may be inside documents/markdown, never inside a write target.
    require(records!=out and records not in out.parents and
            (out not in records.parents or safe(out/"markdown") in records.parents),
            "Records must be outside document root or beneath its markdown directory")
    managed=(generated,safe(out/"versions"),safe(out/"index.html"),safe(out/"version.html"),safe(out/".portal-in-progress"))
    for target in managed:
        for source in (records,mapping,*[x for x in style if x is not None]):
            require(source!=target and source not in target.parents and target not in source.parents,
                    "Managed output overlaps input path")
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
            RENDER[f](path,tables,p,ir["title"]+" / "+root,view)
            count=verify(path,f,tables,view,p)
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
                  "profileHash":digest(p),"profileLayers":p["profileLayers"],"inputStamp":stamp(ir,p),
                  "generatedAt":now.isoformat().replace("+00:00","Z"),
                  "requiredFormats":list(FORMATS),"outputs":outputs,"state":state,
                  "diagramEngine":view["rendererProvenance"]["engine"],"rendererProvenance":view["rendererProvenance"],
                  "browserVersion":view["browserVersion"],"diagrams":view["diagrams"],
                  "checks":[{"id":"semantic-readback","status":"pass"},{"id":"style-readback","status":"pass"},
                            {"id":"diagram-render","status":"pending" if pending else "pass" if view["diagrams"] else "not-applicable"},
                            {"id":"visual-layout-and-font","status":"not-run"},
                            {"id":"approval","status":"not-applicable-draft-only"}],
                  "overallStatus":"incomplete-diagram" if pending else "data-verified-draft"}
        if pending:
            # Required diagram validation did not pass. Return diagnostics only;
            # never retain an incomplete generation in the active/history tree.
            manifest["mode"]="not-promoted"
            manifest["outputs"]={}
            manifest["attemptedGenerationFolder"]=manifest.pop("generationFolder")
            manifest["reason"]="Required diagram rendering incomplete; previous current preserved"
            manifest["previousGenerationId"]=old["generationId"] if old else None
            return manifest
        write_json(stage/"generation.json",manifest)
        final=safe(dest/folder_name); require(not final.exists(),"Generation collision")
        # Windows may briefly lock newly closed office files. Bounded retry only,
        # never replace an existing generation directory.
        for attempt in range(4):
            require(not final.exists(),"Generation collision")
            try:
                stage.rename(final)
                break
            except PermissionError:
                if attempt==3: raise
                time.sleep(0.25*(attempt+1))
        stage=None
        final_ir,final_p=inputs(records,mapping,style,recipe,root)
        require(stamp(ir,p)==stamp(final_ir,final_p),"Inputs changed before promotion")
        require(previous(dest)==old,"Prior publication changed before promotion")
        # Atomic pointer swap. Prior generation retained, never overwrite issued/edited files.
        pointer_tmp=dest/(".pointer-"+gen+".json")
        with pointer_tmp.open("x",encoding="utf-8") as f:
            json.dump({"generationId":gen,"generationFolder":folder_name,"manifestHash":sha(read(final/"generation.json"))},f)
        pointer_tmp.replace(dest/"current.json")
        return manifest
    finally:
        if stage is not None: shutil.rmtree(stage)
        marker.unlink()


def update_portal(out,checks=None,style=None,legacy_history=None):
    try:
        return refresh_portal(out,previous,checks,profile(style),legacy_history)
    except (PublishError,OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        # A portal conflict must not misreport a successfully promoted generation.
        return {"status":"portal-blocked","reason":str(e)}


def publish(records,mapping,style,out,recipe,root,legacy_history=None):
    m=_publish(records,mapping,style,out,recipe,root)
    check=status(records,mapping,style,out,recipe,root) if m["mode"]=="not-promoted" else {"generationId":m["generationId"],"status":m["overallStatus"]}
    if m["mode"]=="not-promoted": check["attemptStatus"]=m["overallStatus"]
    m["portal"]=update_portal(out,{(recipe,root):check},style,legacy_history)
    return m


def batch(records,mapping,style,out,root,operation,legacy_history=None):
    # Explicit root, no foreign Domain discovery. Each deliverable has its own atomic pointer.
    require(ID.fullmatch(root),"Invalid root ID")
    root_type={"PLN":"project-management.plan","SRS":"requirement-engineering.specification"}.get(root.split("-")[0])
    require(root_type,"Unsupported batch root type")
    recipes=[c["id"] for c in json_file(mapping)["compositions"] if c["rootType"]==root_type]
    require(recipes and len(set(recipes))==len(recipes),"Missing/duplicate batch recipes")
    results={}
    for recipe in recipes:
        try:
            value=publish(records,mapping,style,out,recipe,root,legacy_history) if operation=="publish-all" else status(records,mapping,style,out,recipe,root)
            results[recipe]={"status":value.get("status",value.get("overallStatus")),
                             "generationId":value.get("generationId"),"generationFolder":value.get("generationFolder"),"reason":value.get("reason")}
        except (PublishError,OSError,ValueError,TypeError,KeyError,AttributeError) as e:
            results[recipe]={"status":"blocked","reason":str(e)}
    if operation=="publish-all":
        for recipe, result in results.items():
            if result["status"] not in ("blocked","incomplete-diagram"):
                final=status(records,mapping,style,out,recipe,root)
                result.update(status=final["status"],generationFolder=final.get("generationFolder"),reason=final.get("reason"))
    result={"status":"data-verified-draft" if all(x["status"]=="data-verified-draft" for x in results.values()) else "incomplete-batch",
            "rootId":root,"recipes":results}
    if operation=="publish-all":
        checks={}
        for recipe,value in results.items():
            if value["status"]=="incomplete-diagram":
                check=status(records,mapping,style,out,recipe,root)
                check["attemptStatus"]=value["status"]; checks[(recipe,root)]=check
            else: checks[(recipe,root)]=value
        result["portal"]=update_portal(out,checks,style,legacy_history)
    return result


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("operation",choices=("validate","publish","status","publish-all","status-all","index"))
    for name in ("records","mapping","profile"): a.add_argument("--"+name,type=Path)
    a.add_argument("--override",type=Path,help="Approved Project partial style override")
    a.add_argument("--legacy-history",type=Path,help="Explicitly authorized flat history root (read-only; publish/index only)")
    a.add_argument("--output",required=True,type=Path,help="Document root (e.g. documents), not its generated subdirectory")
    a.add_argument("--recipe"); a.add_argument("--root")
    a.add_argument("--diagram-renderer",choices=RENDERERS,default="python",help="Explicit optional backend; no fallback")
    args=a.parse_args()
    select(args.diagram_renderer)
    style=(args.profile,args.override)
    try:
        require(args.legacy_history is None or args.operation in ("index","publish","publish-all"),"Legacy history applies only to publish/index")
        if args.operation=="index":
            supplied=(args.records,args.mapping,args.root)
            require(not args.recipe and (all(supplied) or not any(supplied)),"Index: supply all source arguments or none")
            checks=None
            if all(supplied):
                result=batch(args.records,args.mapping,style,args.output,args.root,"status-all")
                checks={(recipe,args.root):value for recipe,value in result["recipes"].items()}
            result=update_portal(args.output,checks,style,args.legacy_history)
        elif args.operation in ("publish-all","status-all"):
            require(all((args.records,args.mapping,args.root)),"Source arguments and root required")
            require(args.recipe is None,"Batch does not accept --recipe")
            result=batch(args.records,args.mapping,style,args.output,args.root,args.operation,args.legacy_history)
        elif args.operation=="validate":
            require(all((args.records,args.mapping,args.root,args.recipe)),"Source arguments, root and recipe required")
            ir,p=inputs(args.records,args.mapping,style,args.recipe,args.root)
            result={"status":"source-validated-draft","sourceSelection":ir["sourceSelection"],
                    "inputStamp":stamp(ir,p),"diagramPending":any(b["kind"]=="diagram" for b in blocks(ir))}
        elif args.operation=="status":
            require(all((args.records,args.mapping,args.root,args.recipe)),"Source arguments, root and recipe required")
            result=status(args.records,args.mapping,style,args.output,args.recipe,args.root)
        else:
            require(all((args.records,args.mapping,args.root,args.recipe)),"Source arguments, root and recipe required")
            result=publish(args.records,args.mapping,style,args.output,args.recipe,args.root,args.legacy_history)
        print(json.dumps(result,ensure_ascii=True,indent=2))
        if result.get("portal",{}).get("status")=="portal-blocked": return 2
        return 0 if result.get("status",result.get("overallStatus")) in (
            "data-verified-draft","source-validated-draft","portal-refreshed") and not result.get("blocked") else 2
    except (PublishError,OSError,ValueError,TypeError,KeyError,AttributeError) as e:
        print("Blocked/failed: "+str(e),file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())
