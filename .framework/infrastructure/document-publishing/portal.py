"""Project-owned offline document portal. Inspect only explicitly selected export root."""
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import re
import uuid

from model import VERSION, ID, FORMATS, require, safe, sha, read, PublishError, digest, profile
from theme import css, header, footer

BACK_LINK = "../../../../../index.html"
BACK_LABEL = "Back to Document Portal"
RECIPES = {
    "pm-project-plan": ("project-management","PLN","Project Plan","project-plan"),
    "pm-roadmap": ("project-management","PLN","Roadmap","roadmap"),
    "pm-task-register": ("project-management","PLN","Task Register","task-register"),
    "re-specification": ("requirement-engineering","SRS","Requirements Specification","specification"),
    "re-requirement-register": ("requirement-engineering","SRS","Requirement Register","requirement-register"),
}
MARKER = b"<!-- AISDF document portal sha256:"
GROUPS = {"project-management":"Project Management","requirement-engineering":"Requirement Engineering"}


def layout_root(out):
    out=safe(out)
    # A document root contains separate markdown/ and generated/ siblings.
    # Reject both older layout shapes; their relative backlinks differ.
    old_names=set(RECIPES)|{v[0] for v in RECIPES.values()}
    require(not any((out/n).exists() or (out/n).is_symlink() for n in old_names),
            "Legacy export layout detected; choose a new document root or approved migration")
    generated=safe(out/"generated")
    require(not any((generated/n).exists() or (generated/n).is_symlink() for n in ("index.html","version.html","versions")),
            "Legacy generated portal layout detected; choose a new document root or approved migration")
    return out


def recipe_parent(out, recipe):
    require(recipe in RECIPES,"Unknown recipe")
    module,_,_,folder=RECIPES[recipe]
    return safe(layout_root(out)/"generated"/module/folder)


def entries(out, previous, source_checks=None, p=None):
    """Verified exported files only; no source discovery, cross-module execution or history scan."""
    out=layout_root(out); result=[]; checks=source_checks or {}
    for recipe,(module,prefix,title,folder_name) in RECIPES.items():
        parent=recipe_parent(out,recipe)
        if not parent.exists(): continue
        safe(parent)
        require(parent.is_dir(),"Expected recipe directory")
        for child in sorted(parent.iterdir(),key=lambda p:p.name):
            if not ID.fullmatch(child.name) or not child.name.startswith(prefix+"-"): continue
            item={"module":module,"title":title,"recipe":recipe,"root":child.name,"links":{}}
            try:
                dest=safe(child)
                require(dest.is_dir(),"Expected root directory")
                require(not (dest/".publishing").exists(),"Publication in progress or recovery required")
                m=previous(dest)
                require(m is not None,"No current generation")
                require(m["overallStatus"]=="data-verified-draft","Current generation is incomplete; regenerate explicitly")
                require(m["moduleId"]==module and m["deliverableId"]==recipe and m["rootId"]==child.name,
                        "Manifest identity mismatch")
                folder=m.get("generationFolder",m["generationId"])
                selection=m["sourceSelection"]
                root_revision=next(s["revision"] for s in selection if s["id"]==child.name)
                item.update(generation=folder,revision=root_revision,generatedAt=m["generatedAt"],
                            generatorVersion=m["generatorVersion"],publication=m["overallStatus"])
                check=checks.get((recipe,child.name))
                if m["generatorVersion"]!=VERSION:
                    item["freshness"]="stale — generator version differs"
                elif check and check.get("generationId")==m["generationId"]:
                    item["freshness"]=check["status"]+" (source checked at refresh)"
                elif check:
                    item["freshness"]="source check inconclusive or generation changed"
                else:
                    item["freshness"]="source not rechecked"
                if check and check.get("attemptStatus")=="incomplete-diagram":
                    item["freshness"]+=" · latest attempt incomplete; previous verified generation retained"
                if p is not None and m.get("profileHash")!=digest(p):
                    item["freshness"]+=" · style differs from portal; regenerate"
                # A failed source check never gets a verified/current label.
                item["links"]={fmt:f"generated/{module}/{folder_name}/{child.name}/{folder}/{m['outputs'][fmt]['path']}" for fmt in FORMATS}
            except (PublishError,OSError,ValueError,KeyError,TypeError,AttributeError,StopIteration):
                item["freshness"]="blocked — current export missing, busy or changed"
            result.append(item)
    return result


def html(items, refreshed, p):
    def e(v): return escape(str(v),quote=True)
    count=sum(len(i["links"]) for i in items)
    parts=[f'<!doctype html><html lang="{p["language"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
           "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">",
           '<title>Project Document Portal</title><style>'+css(p)+'</style></head><body><main>',
           header(p,"Project Document Portal","สารบัญเอกสารโครงการ · Draft exports"),
           '<nav><a href="version.html">Version History</a></nav>',
           f'<p class="meta">{len(items)} document entries · {count} file links · Refreshed {e(refreshed)} UTC</p>',
           '<p class="note">Links point to the generation selected by the current pointer when this index was refreshed. File and manifest hashes were checked. This is a static snapshot, not live source monitoring. Source freshness is only checked for explicitly supplied records; refresh after source or export changes. Draft verification is not approval. Keep the whole export directory together.</p>']
    for module,label in GROUPS.items():
        group=[i for i in items if i["module"]==module]
        if not group: continue
        parts.append(f"<h2>{e(label)}</h2>")
        for i in group:
            parts.append(f'<article class="card"><h3>{e(i["title"])} · {e(i["root"])}</h3>')
            if i["links"]:
                parts.append(f'<p class="meta">Root revision {e(i["revision"])} · {e(i["generation"])} · Generated {e(i["generatedAt"])} · Publisher {e(i["generatorVersion"])}</p>')
                parts.append(f'<p>{e(i["publication"])} · {e(i["freshness"])}</p><div class="links">')
                for fmt,href in i["links"].items():
                    parts.append(f'<a href="{e(href)}">{fmt.upper()}</a>')
                parts.append('</div>')
            else: parts.append(f'<p class="warning">{e(i["freshness"])}</p>')
            parts.append("</article>")
    if not items: parts.append("<p>No published documents found.</p>")
    parts.append(footer(p," · Generated index; do not edit manually. Office links may require local trust.")+"</main></body></html>")
    return "".join(parts).encode("utf-8")


def owned(path):
    if not path.exists(): return
    data=read(path)
    header,sep,body=data.partition(b"\n")
    require(sep and header==MARKER+sha(body).encode("ascii")+b" -->",
            "index.html is not an unmodified generated portal; preserve it and resolve manually")


def refresh(out, previous, source_checks=None, p=None, legacy_history=None):
    p=profile() if p is None else p
    out=layout_root(out); require(out.is_dir(),"Export root must exist")
    index=safe(out/"index.html")
    lock=safe(out/".portal-in-progress")
    with lock.open("x",encoding="utf-8") as f: f.write("portal refresh in progress\n")
    tmp=None
    try:
        owned(index)
        from history import refresh as refresh_history
        history=refresh_history(out,p,legacy_history)
        items=entries(out,previous,source_checks,p)
        data=html(items,datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),p)
        payload=MARKER+sha(data).encode("ascii")+b" -->\n"+data
        tmp=safe(out/(".portal-"+uuid.uuid4().hex+".tmp"))
        with tmp.open("xb") as f: f.write(payload)
        require(read(tmp)==payload,"Portal read-back mismatch")
        owned(index)
        tmp.replace(index); tmp=None
        return {"status":"portal-refreshed","path":str(index),"documents":len(items),
                "links":sum(len(i["links"]) for i in items),
                "blocked":sum(not i["links"] for i in items),"history":history}
    finally:
        if tmp is not None and tmp.exists(): tmp.unlink()
        lock.unlink()
