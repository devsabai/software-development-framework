"""Safe Markdown presentation and locally rendered Mermaid images.
Raw source is retained in Details; rich blocks are a derived, independently checked view.
"""
import base64
from io import BytesIO
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

from markdown_it import MarkdownIt
from PIL import Image
from model import require, sha, PublishError
from runtime_check import diagram_runtime

MD = MarkdownIt("commonmark", {"html":False,"linkify":False}).enable("table")
RUNTIME = Path(__file__).parent / "diagram-runtime"
# Narrow pilot Mermaid subset. Disallow configuration, HTML, links, icons and interactions.
FLOW = re.compile(r"^(?:flowchart|graph) (?:TD|TB|BT|LR|RL)$")
NODE = r"[A-Za-z][A-Za-z0-9_]*(?:\[[^\[\]{}()<>\"'&#\\]{1,120}\]|\{[^\[\]{}()<>\"'&#\\]{1,120}\})?"
EDGE = re.compile(NODE+r"(?:\s*-->\s*(?:\|[^|<>\"'&#\\]{1,80}\|\s*)?"+NODE+r")?")
DIAGRAM_ENGINE = "mermaid@12.3.0 / puppeteer-core@25.19.0"


def inline(token):
    runs=[]; marks=[]; urls=[]
    for t in token.children or []:
        if t.type in ("strong_open","em_open"):
            marks.append(t.type.split("_")[0])
        elif t.type in ("strong_close","em_close"):
            if marks: marks.pop()
        elif t.type=="link_open":
            urls.append(t.attrGet("href") or "")
        elif t.type=="link_close":
            if urls: runs.append({"text":" ("+urls.pop()+")","marks":[]})
        elif t.type=="image":
            runs.append({"text":"[Image reference: "+t.content+" ("+(t.attrGet("src") or "")+")]","marks":[]})
        else:
            s="\n" if t.type in ("softbreak","hardbreak") else t.content
            if s: runs.append({"text":s,"marks":list(marks)+(["code"] if t.type=="code_inline" else [])})
    return runs


def text_of(runs):
    return "".join(r["text"] for r in runs)


def blocks(ir):
    result=[]
    def emit(kind, **kwargs):
        result.append({"id":f"b{len(result)+1:04d}","kind":kind,**kwargs})
    for table in ir["tables"]:
        if table["name"]!="Details": continue
        titles={artifact:json.loads(value) for artifact,field,value in table["rows"] if field=="title"}
        for artifact,field,body in table["rows"]:
            if field!="Markdown narrative (source)" or body=="(empty)" or artifact not in ir["narrativeIds"]: continue
            emit("artifact",text=artifact+" — "+titles.get(artifact,artifact))
            tokens=MD.parse(body); stack=[]; ordered=[]; table_rows=None; row=None; cell=None
            for t in tokens:
                if t.type=="table_open": table_rows=[]
                elif t.type=="table_close":
                    if table_rows: emit("table",rows=table_rows)
                    table_rows=None
                elif t.type=="tr_open": row=[]
                elif t.type=="tr_close":
                    table_rows.append(row); row=None
                elif t.type in ("th_open","td_open"): cell=""
                elif t.type in ("th_close","td_close"): row.append(cell); cell=None
                elif t.type in ("bullet_list_open","ordered_list_open"):
                    ordered.append(None if t.type=="bullet_list_open" else int(t.attrGet("start") or 1))
                elif t.type in ("bullet_list_close","ordered_list_close"):
                    ordered.pop()
                elif t.type in ("heading_open","paragraph_open","blockquote_open","list_item_open"):
                    stack.append(t.tag)
                elif t.type in ("heading_close","paragraph_close","blockquote_close","list_item_close"):
                    if stack: stack.pop()
                elif t.type=="inline":
                    r=inline(t); text=text_of(r)
                    if cell is not None: cell+=text; continue
                    kind="paragraph"
                    if stack and re.fullmatch(r"h[1-6]",stack[-1]): kind="heading"
                    elif "li" in stack and ordered:
                        kind="list"
                        mark="• " if ordered[-1] is None else f"{ordered[-1]}. "
                        if ordered[-1] is not None: ordered[-1]+=1
                        r=[{"text":"  "*(len(ordered)-1)+mark,"marks":[]},*r]; text=text_of(r)
                    elif "blockquote" in stack: kind="quote"
                    emit(kind,text=text,runs=r)
                elif t.type in ("fence","code_block"):
                    if t.type=="fence" and t.info.strip()=="mermaid":
                        emit("diagram",source=t.content,text="Mermaid diagram")
                    else: emit("code",text=t.content.rstrip("\n"))
                elif t.type=="hr": emit("rule",text="—")
    return result


def allowed(source):
    if len(source)>20000: return False
    lines=[s.strip() for s in source.splitlines() if s.strip()]
    # No directives, classes, styles, semicolons, links, subgraphs or arbitrary diagram types.
    return bool(lines and FLOW.fullmatch(lines[0]) and 1<len(lines)<=100
                and all(EDGE.fullmatch(s) for s in lines[1:]))


def browser_path():
    # Use installed Chrome/Edge, not executable paths taken from documents/profile.
    for env,rel in (("ProgramFiles","Google/Chrome/Application/chrome.exe"),
                    ("ProgramFiles(x86)","Microsoft/Edge/Application/msedge.exe"),
                    ("LOCALAPPDATA","Google/Chrome/Application/chrome.exe")):
        if os.environ.get(env):
            p=Path(os.environ[env])/rel
            if p.is_file(): return str(p)
    return shutil.which("chromium") or shutil.which("google-chrome")


def check_png(data):
    require(len(data)<=12_000_000,"PNG exceeds pilot size")
    with Image.open(BytesIO(data)) as im:
        require(im.format=="PNG" and 20<=im.width<=4400 and 20<=im.height<=5200,
                "Invalid diagram PNG")
        size=im.size
        im.verify()
    return size


def make(ir,p):
    content=blocks(ir)
    diagrams={b["id"]:{"id":b["id"],"sourceHash":sha(b["source"].encode("utf-8")),
                         "status":"pending","reason":"Unsupported or unsafe Mermaid syntax"}
              for b in content if b["kind"]=="diagram"}
    eligible=[{"id":b["id"],"source":b["source"]} for b in content
              if b["kind"]=="diagram" and allowed(b["source"])]
    images={}
    browser_version=None
    if eligible:
        browser=browser_path(); node=shutil.which("node")
        reason="Local Mermaid runtime or browser unavailable"
        if browser and node:
            try:
                runtime=diagram_runtime(RUNTIME)
                node_version=subprocess.run([node,"--version"],capture_output=True,text=True,check=True,timeout=10).stdout.strip()
                require(re.fullmatch(r"v24\.\d+\.\d+",node_version),"Incompatible Node runtime")
                require((runtime/"node_modules/mermaid/dist/mermaid.min.js").is_file(),"Missing Mermaid bundle")
                call=subprocess.run([node,str(runtime/"render.mjs")],
                    input=json.dumps({"browser":browser,"font":p["typography"]["fontFamily"],"items":eligible}),
                    capture_output=True,encoding="utf-8",timeout=90,check=True)
                response=json.loads(call.stdout)
                browser_version=response.get("browserVersion")
                for entry in response["results"]:
                    key=entry["id"]
                    if key not in diagrams or key in images: continue
                    if "png" not in entry:
                        diagrams[key]["reason"]=entry.get("error","Renderer error"); continue
                    data=base64.b64decode(entry["png"],validate=True)
                    width,height=check_png(data)
                    diagrams[key].update(status="rendered",reason=None,imageHash=sha(data),width=width,height=height)
                    images[key]=data
                reason="No image returned by renderer"
            except (OSError,ValueError,subprocess.SubprocessError,RuntimeError,PublishError) as e:
                reason=f"Renderer unavailable/failed: {type(e).__name__}"
        for item in eligible:
            d=diagrams[item["id"]]
            if d["status"]!="rendered" and d["reason"]=="Unsupported or unsafe Mermaid syntax": d["reason"]=reason
    return {"blocks":content,"diagrams":list(diagrams.values()),"images":images,"browserVersion":browser_version}


def restore(ir, manifest):
    # Read-back validation uses manifest image digests; no new rendering needed.
    content=blocks(ir)
    diagrams=manifest.get("diagrams",[])
    expected={b["id"]:sha(b["source"].encode("utf-8")) for b in content if b["kind"]=="diagram"}
    require(len(diagrams)==len(expected) and {d["id"]:d["sourceHash"] for d in diagrams}==expected,
            "Diagram source manifest mismatch")
    for d in diagrams:
        require(d["status"] in ("rendered","pending"),"Invalid diagram status")
        if d["status"]=="rendered":
            require(re.fullmatch(r"[0-9a-f]{64}",d["imageHash"]) is not None,"Missing image digest")
    return {"blocks":content,"diagrams":diagrams,"images":{}}


def rows(view):
    result=[]
    states={d["id"]:d for d in view["diagrams"]}
    for b in view["blocks"]:
        if b["kind"]=="table":
            for row in b["rows"]: result.append([b["id"],"table-row"," | ".join(row)])
        elif b["kind"]=="diagram":
            d=states[b["id"]]
            result.append([b["id"],"diagram",caption(d)])
        else: result.append([b["id"],b["kind"],b["text"]])
    return result


def caption(d):
    return "Mermaid diagram — "+("rendered" if d["status"]=="rendered" else "pending: "+d["reason"])


def expected_images(view):
    return [(d["id"],d["imageHash"]) for d in view["diagrams"] if d["status"]=="rendered"]
