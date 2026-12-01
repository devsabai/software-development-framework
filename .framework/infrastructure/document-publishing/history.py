"""Offline publisher-version catalogue of retained, hash-checked generations.
Historical indexes are reconstructed from manifests, never rewritten documents.
"""
from collections import defaultdict
from datetime import datetime, timezone
from html import escape
import os
from pathlib import Path
import re
from urllib.parse import quote
import uuid

from model import FORMATS, ID, PublishError, require, safe, read, sha, parse
from portal import RECIPES, GROUPS, MARKER, owned
from theme import css, header, footer

SEMVER=re.compile(r"\d+\.\d+\.\d+\Z")
GEN=re.compile(r"(?:[0-9a-f]{32}|GEN-[0-9]{3,}_\d{4}-\d{2}-\d{2}_\d{6}Z)\Z")


def collect(out, legacy=None):
    """Scan only known recipe/root/generation paths in explicitly selected roots."""
    out=safe(out)
    roots=[(safe(out/"generated"),False)]
    if legacy is not None:
        legacy=safe(legacy)
        require(legacy!=out,"Legacy history root must differ")
        roots.append((legacy,True))
    groups=defaultdict(list); blocked=0
    for base,flat in roots:
        for recipe,(module,prefix,title,slug) in RECIPES.items():
            parent=safe(base/recipe if flat else base/module/slug)
            if not parent.exists(): continue
            require(parent.is_dir(),"Invalid history recipe folder")
            for dest in sorted(parent.iterdir()):
                if not ID.fullmatch(dest.name) or not dest.name.startswith(prefix+"-"): continue
                dest=safe(dest)
                if not dest.is_dir() or (dest/".publishing").exists():
                    blocked+=1; continue
                for folder in sorted(dest.iterdir()):
                    if not GEN.fullmatch(folder.name): continue
                    try:
                        folder=safe(folder)
                        mf=folder/"generation.json"
                        m=parse(read(mf).decode("utf-8"))
                        version=m["generatorVersion"]
                        require(isinstance(version,str) and SEMVER.fullmatch(version),"Invalid publisher version")
                        gid=m["generationId"]
                        require(isinstance(gid,str) and re.fullmatch(r"[0-9a-f]{32}",gid) and m.get("generationFolder",gid)==folder.name,"Generation identity mismatch")
                        require(m["moduleId"]==module and m["deliverableId"]==recipe and m["rootId"]==dest.name,"History manifest identity mismatch")
                        date=datetime.fromisoformat(m["generatedAt"].replace("Z","+00:00"))
                        require(date.tzinfo is not None,"Missing generation timezone")
                        revision=next(s["revision"] for s in m["sourceSelection"] if s["id"]==dest.name)
                        require(type(revision) is int and revision>=1,"Invalid revision")
                        require(set(m["outputs"])==set(FORMATS),"Invalid history formats")
                        files={}
                        for fmt in FORMATS:
                            v=m["outputs"][fmt]
                            require(v["path"]==recipe+"."+fmt,"Unexpected history path")
                            target=safe(folder/v["path"])
                            require(sha(read(target))==v["sha256"],"History output hash mismatch")
                            files[fmt]=target
                        require({x.name for x in folder.iterdir()}=={"generation.json",*[x.name for x in files.values()]},"Unexpected history files")
                        groups[version].append(dict(recipe=recipe,module=module,title=title,root=dest.name,
                            folder=folder.name,gid=gid,date=date,generated=m["generatedAt"],revision=revision,
                            status=m["overallStatus"],files=files))
                    except (PublishError,OSError,ValueError,KeyError,TypeError,AttributeError,StopIteration):
                        blocked+=1
    return groups,blocked


def link(page,target,label):
    href=quote(os.path.relpath(target,page.parent).replace(os.sep,"/"),safe="/.")
    return '<a href="'+escape(href,quote=True)+'">'+escape(label)+'</a>'


def page(p,title,subtitle,body):
    return (f'<!doctype html><html lang="{p["language"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">"
            '<title>'+escape(title)+'</title><style>'+css(p)+'</style></head><body><main>'+header(p,title,subtitle)+body+
            footer(p," · Historical catalogue; not an approval or a frozen project baseline.")+'</main></body></html>').encode("utf-8")


def write_owned(path,data):
    path=safe(path); owned(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    payload=MARKER+sha(data).encode("ascii")+b" -->\n"+data
    if path.exists() and read(path)==payload: return
    tmp=safe(path.parent/(".history-"+uuid.uuid4().hex+".tmp"))
    try:
        with tmp.open("xb") as f: f.write(payload)
        require(read(tmp)==payload,"History index read-back mismatch")
        owned(path); tmp.replace(path)
    finally:
        if tmp.exists(): tmp.unlink()


def refresh(out,p,legacy=None):
    out=safe(out); require(out.is_dir(),"History root must exist")
    catalog=safe(out/"version.html")
    groups,blocked=collect(out,legacy)
    versions=sorted(groups,key=lambda v:tuple(map(int,v.split("."))),reverse=True)
    pages={}
    cards=['<nav>'+link(catalog,out/"index.html","Current Document Portal")+'</nav>',
           '<p class="note">Versions are Document Publishing generator versions, not artifact revisions or project releases. Historical indexes are reconstructed from retained manifests and file hashes. Latest intact generation per recipe/root is selected within each version; these are not necessarily a synchronized snapshot. Historical source freshness and original promotion are not established. Older document backlinks may return to the current portal.</p>']
    if blocked: cards.append(f'<p class="warning">{blocked} inaccessible or invalid entries omitted.</p>')
    for version in versions:
        rows=groups[version]
        dest=safe(out/"versions"/("v"+version)/"index.html")
        by=defaultdict(list)
        for r in rows: by[(r["recipe"],r["root"])].append(r)
        cards.append('<article class="card"><h2>v'+version+'</h2><p class="meta">'+str(len(by))+
                     ' documents · '+str(len(rows))+' generations · '+escape(max(r["generated"] for r in rows))+
                     '</p><div class="links">'+link(catalog,dest,"Open version index")+'</div></article>')
        body=['<nav>'+link(dest,catalog,"All versions")+' '+link(dest,out/"index.html","Current Document Portal")+'</nav>',
              '<p class="note">Historical view. Original documents are unchanged. Hash-checked against each retained manifest, not current sources. Latest intact generation shown first; expand for earlier generations. Draft status is the original recorded status.</p>']
        for module,label in GROUPS.items():
            keys=[k for k in by if by[k][0]["module"]==module]
            if not keys: continue
            body.append('<h2>'+escape(label)+'</h2>')
            for key in sorted(keys):
                items=sorted(by[key],key=lambda r:(r["date"],r["gid"]),reverse=True)
                r=items[0]
                body.append('<article class="card"><h3>'+escape(r["title"]+" · "+r["root"])+'</h3>')
                def detail(row):
                    return ('<p class="meta">'+escape(row["folder"]+" · "+row["generated"]+" · Revision "+str(row["revision"]))+
                            '</p><p>'+escape(row["status"])+'</p><div class="links">'+
                            " ".join(link(dest,target,fmt.upper()) for fmt,target in row["files"].items())+'</div>')
                body.append(detail(r))
                if len(items)>1:
                    body.append('<details><summary>'+str(len(items)-1)+' earlier generations</summary>')
                    for row in items[1:]: body.append(detail(row))
                    body.append('</details>')
                body.append('</article>')
        pages[dest]=page(p,"Document Index v"+version,"Historical Document Publishing version","".join(body))
    if not versions: cards.append("<p>No retained verified generations.</p>")
    if legacy is not None:
        backup=safe(legacy/"index-legacy-v0.4.0.html")
        if backup.is_file():
            cards.append('<p class="meta">'+link(catalog,backup,"Original archived v0.4.0 portal")+'</p>')
    pages[catalog]=page(p,"Document Version History","สารบัญประวัติ Version","".join(cards))
    # Preflight all managed targets before replacing any page.
    for path in pages: owned(path)
    for path,data in pages.items(): write_owned(path,data)
    return {"status":"history-refreshed","versions":versions,"generations":sum(map(len,groups.values())),"blocked":blocked,"path":str(catalog)}
