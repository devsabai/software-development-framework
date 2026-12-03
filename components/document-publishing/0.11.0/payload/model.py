"""Validated draft-source snapshot and format-neutral tables for Publishing 0.1.0."""
from datetime import datetime, date
from pathlib import Path
import hashlib
import json
import math
import re
import stat

VERSION = "0.11.0"
DEFAULT_STYLE = Path(__file__).parent / "styles" / "default.json"
WEB_COLORS = {"background":"#F4F6FA","surface":"#FFFFFF","muted":"#475569","link":"#17457E"}
ID = re.compile(r"[A-Z]{3}-[0-9]{3,}\Z")
SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
FORMATS = ("html", "xlsx", "docx")


class PublishError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise PublishError(message)


def safe(path):
    path = Path(path)
    require('..' not in path.parts, 'Parent traversal not allowed')
    path = path.absolute()
    for part in reversed((path, *path.parents)):
        try:
            s = part.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(s.st_mode) and not
                (getattr(s, "st_file_attributes", 0) & 0x400), f"Unsafe path: {part}")
    return path


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(value):
    return sha(canonical(value).encode("utf-8"))


def pairs(items):
    out = {}
    for k, v in items:
        require(k not in out, f"Duplicate JSON key: {k}")
        out[k] = v
    return out


def parse(raw):
    return json.loads(raw, object_pairs_hook=pairs,
                      parse_constant=lambda v: require(False, f"Nonfinite number: {v}"))


def read(path):
    return safe(path).read_bytes()


def json_file(path):
    return parse(read(path).decode("utf-8"))


def keys(value, required, optional=()):
    require(isinstance(value, dict), "Expected object")
    require(set(required) <= set(value) <= set(required) | set(optional),
            f"Unexpected/missing keys: {sorted(set(value)^set(required))}")


def utc(s):
    require(isinstance(s, str) and re.fullmatch(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z", s), f"Invalid UTC timestamp: {s}")
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def ids(v):
    require(isinstance(v, list) and all(isinstance(x, str) and ID.fullmatch(x) for x in v),
            "Invalid ID list")
    require(len(set(v)) == len(v), "Duplicate reference")
    return v


# Scope: first five recipes. Other approved catalog types are not implemented yet.
DEFS = {
    "project-management.agreement": ("AGR", "status customer projectManager objectives scopeIn scopeOut deliverables approvals sourceEvidence"),
    "project-management.plan": ("PLN", "status agreementId methodology objectiveIds milestoneIds taskIds riskIds roles resources qualityStrategy versionControl deliveryInstructions approvals"),
    "project-management.objective": ("OBJ", "statement measure target status sourceEvidence"),
    "project-management.milestone": ("MLS", "planId objectiveIds targetDate actualDate status completionCriteria owner"),
    "project-management.task": ("TSK", "milestoneId status priority owner plannedStart plannedFinish actualStart actualFinish estimateHours actualHours estimateDurationDays estimateCost actualCost currency resourceNames dependsOn completionCriteria evidence"),
    "project-management.risk": ("RSK", "status probability impact owner response reviewDate sourceEvidence"),
    "requirement-engineering.product-context": ("CTX", "purpose scopeIn scopeOut stakeholders constraints assumptions sourceEvidence"),
    "requirement-engineering.need": ("NED", "status statement stakeholder sourceEvidence rationale questions"),
    "requirement-engineering.specification": ("SRS", "status contextId needIds requirementIds approvals"),
    "requirement-engineering.requirement": ("REQ", "status disposition category statement rationale priority needIds sourceEvidence acceptanceCriteria constraints assumptions businessRuleIds questions approvals"),
    "requirement-engineering.business-rule": ("BRL", "status statement sourceEvidence rationale"),
}
LISTS = set("objectives scopeIn scopeOut deliverables approvals sourceEvidence objectiveIds milestoneIds taskIds riskIds roles resources deliveryInstructions completionCriteria resourceNames dependsOn evidence stakeholders constraints assumptions questions needIds requirementIds acceptanceCriteria businessRuleIds".split())
STATES = {
    "agreement": {"draft", "in-review"}, "plan": {"draft", "in-review"},
    "task": {"todo", "in-progress", "blocked", "done", "cancelled"},
    "milestone": {"planned", "in-progress", "achieved", "cancelled"},
    "objective": {"draft", "planned", "in-progress", "achieved", "done", "cancelled"},
    "risk": {"open", "monitoring", "mitigated", "accepted", "closed"},
    "need": {"draft", "clarified", "confirmed", "rejected"},
    "specification": {"draft", "in-review"},
    "requirement": {"draft", "in-review"},
    "business-rule": {"draft", "in-review"},
}


def record(path, root):
    raw = read(path)
    source = raw.decode("utf-8").replace("\r\n", "\n")
    m = re.fullmatch(r"# ([^\n]+)\n\s*\x60\x60\x60json[ \t]*\n([\s\S]*?)\n\x60\x60\x60[ \t]*(?:\n([\s\S]*))?", source)
    require(m is not None, f"Invalid Markdown envelope: {path}")
    e = parse(m[2])
    keys(e, ("id", "type", "title", "revision", "createdAt", "updatedAt", "metadata"), ("references",))
    require(isinstance(e["id"], str) and ID.fullmatch(e["id"]) and path.stem == e["id"], "Invalid ID/filename")
    require(e["type"] in DEFS, f"Unsupported type: {e['type']}")
    prefix, fields = DEFS[e["type"]]
    require(e["id"].startswith(prefix+"-") and e["title"] == m[1], "ID/type/title mismatch")
    require(type(e["revision"]) is int and e["revision"] >= 1, "Invalid revision")
    require(utc(e["updatedAt"]) >= utc(e["createdAt"]), "Timestamp order")
    ids(e.get("references", []))
    d = e["metadata"]
    require(isinstance(d, dict) and set(fields.split()) <= set(d), f"Missing metadata: {e['id']}")
    for k, v in d.items():
        if k in LISTS:
            require(isinstance(v, list), f"{e['id']}.{k} must be array")
        if k.endswith("Ids") or k == "dependsOn":
            ids(v)
        if k.endswith("Id") and v is not None:
            require(isinstance(v, str) and ID.fullmatch(v), f"Invalid local ID {k}")
        if k.endswith("Date") or k in ("plannedStart","plannedFinish","actualStart","actualFinish"):
            if v is not None:
                require(isinstance(v,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}",v), f"Invalid date {k}")
                date.fromisoformat(v)
        if k in ("estimateHours","actualHours","estimateCost","actualCost","estimateDurationDays") and v is not None:
            require(type(v) in (int,float) and math.isfinite(v) and v >= 0, f"Invalid amount {k}")
    kind = e["type"].split(".")[-1]
    if kind in STATES:
        require(d.get("status") in STATES[kind], f"Unsupported status (approved/baselined publishing deferred): {e['id']}")
    require(not d.get("approvals"), "Approval evidence verification not implemented; draft-only publisher")
    if kind in ("task","requirement"):
        require(d["priority"] in ("low","medium","high","critical"), "Invalid priority")
    if kind == "task":
        for a,b in (("plannedStart","plannedFinish"),("actualStart","actualFinish")):
            require(not(d[a] and d[b]) or d[a] <= d[b], "Reversed task date range")
        require(d["status"] != "done" or bool(d["evidence"]), "Done requires evidence")
        require(not (d["estimateCost"] is not None or d["actualCost"] is not None)
                or isinstance(d["currency"],str) and re.fullmatch(r"[A-Z]{3}",d["currency"]), "Cost needs currency")
    if kind == "requirement":
        require(d["category"] in ("functional","quality","constraint") and
                d["disposition"] in ("active","deprecated","retired"), "Invalid requirement category/disposition")
        require(isinstance(d["statement"],str) and d["statement"].strip(), "Missing requirement statement")
        seen = set()
        for c in d["acceptanceCriteria"]:
            keys(c, ("key","condition","method","expected"))
            require(all(isinstance(v,str) and v.strip() for v in c.values()) and c["key"] not in seen,
                    "Invalid or duplicate acceptance criterion")
            seen.add(c["key"])
    body = (m[3] or "").strip("\n")
    return {"envelope":e, "body":body, "path":path.relative_to(root).as_posix(), "sha256":sha(raw)}


def catalog(root, module):
    root = safe(root)
    require(root.is_dir(), "Record directory does not exist")
    out = {}
    import os
    for base, dirs, files in os.walk(root, followlinks=False):
        for name in dirs:
            safe(Path(base)/name)
        for name in sorted(files):
            if not name.lower().endswith(".md"):
                continue
            r = record(Path(base)/name, root)
            e = r["envelope"]
            require(e["type"].startswith(module+"."), "Use a record directory for one Domain only")
            require(e["id"] not in out, "Duplicate artifact ID")
            out[e["id"]] = r
    return out


def compose(root, mapping, recipe_id, root_id):
    mapping_raw = read(mapping)
    bundle = parse(mapping_raw.decode('utf-8'))
    keys(bundle, ("status","compositions"))
    matches = [x for x in bundle["compositions"] if x["id"] == recipe_id]
    require(len(matches)==1, "Unknown/ambiguous recipe")
    c = matches[0]
    keys(c, ("id","mappingVersion","moduleId","rootType","selectors","sort","projections","requiredFormats","outputs"))
    require(c["moduleId"] in ("project-management","requirement-engineering") and
            c["mappingVersion"] == "0.2.0" and c["sort"] == "selection-order-then-id", "Unsupported recipe")
    require(c["requiredFormats"] == list(FORMATS) and c["outputs"] == {f:f"{recipe_id}.{f}" for f in FORMATS},
            "Unsupported output mapping")
    require(SLUG.fullmatch(recipe_id), "Invalid recipe ID")
    all_records = catalog(root, c["moduleId"])
    require(root_id in all_records and all_records[root_id]["envelope"]["type"] == c["rootType"], "Wrong or missing root")
    selected = {root_id:all_records[root_id]}
    for selector in c["selectors"]:
        keys(selector, ("field","type","many"), ("fromType",))
        require(type(selector["many"]) is bool and selector["type"].startswith(c["moduleId"]+"."), "Invalid selector")
        sources = [r for r in selected.values() if r["envelope"]["type"] == selector["fromType"]] if "fromType" in selector else [selected[root_id]]
        for r in sources:
            d = r["envelope"]["metadata"]
            require(selector["field"] in d, "Missing selector field")
            v = d[selector["field"]]
            items = ids(v) if selector["many"] else ([] if v is None else ids([v]))
            for key in items:
                require(key in all_records and all_records[key]["envelope"]["type"] == selector["type"],
                        f"Missing/wrong local selection: {key}")
                selected[key] = all_records[key]
    def local(key, kind):
        require(key in selected and selected[key]["envelope"]["type"].endswith("."+kind),
                f"Missing/wrong selected {kind}: {key}")
    tasks = {}
    for k,r in selected.items():
        e = r["envelope"]; d=e["metadata"]; kind=e["type"].split(".")[-1]
        if kind=="milestone":
            require(d["planId"]==root_id, "Milestone belongs to another plan")
            require(set(d["objectiveIds"]) <= set(selected[root_id]["envelope"]["metadata"]["objectiveIds"]), "Milestone objective outside plan")
        if kind=="task":
            if d["milestoneId"] is not None: local(d["milestoneId"],"milestone")
            for dep in d["dependsOn"]: local(dep,"task")
            require(set(d["resourceNames"]) <= {r["name"] for r in selected[root_id]["envelope"]["metadata"]["resources"]}, "Unknown plan resource")
            tasks[k]=d["dependsOn"]
        if kind=="requirement":
            for n in d["needIds"]: local(n,"need")
            for b in d["businessRuleIds"]: local(b,"business-rule")
    done=set()
    def visit(k, stack):
        require(k not in stack, "Task dependency cycle")
        if k in done: return
        for dep in tasks[k]: visit(dep, stack|{k})
        done.add(k)
    for k in tasks: visit(k,set())
    # Restrict semantics to reviewed projection vocabulary.
    primary = c["projections"]["primary"]
    expected_primary={"pm-project-plan":"plan-with-schedule","pm-roadmap":"milestone-task-timeline","pm-task-register":"task-table","re-specification":"requirements-specification","re-requirement-register":"requirement-table"}
    require(expected_primary.get(recipe_id)==primary, "Unsupported recipe/projection combination")
    require(c["projections"] == {"primary":primary,"details":"all-selected-envelope-metadata-and-narrative",
                                 "unknown":"explicit","diagramFallback":"source-and-pending"}, "Unsupported projection settings")
    from projections import project, narrative_ids, TITLES
    if c["moduleId"]=="project-management":
        active=[selected[k]["envelope"]["metadata"] for k in tasks if selected[k]["envelope"]["metadata"]["status"]!="cancelled"]
        completed=sum(d["status"]=="done" for d in active)
        summary=[["Task count (noncancelled)",len(active)],["Completed tasks",completed],
                 ["Task-count completion %",round(100*completed/len(active),2) if active else None]]
    else:
        summary=[["Selected requirements",sum(r["envelope"]["type"].endswith(".requirement") for r in selected.values())]]
    details=[]
    for k,r in selected.items():
        for name,val in r["envelope"].items():
            if name=="metadata":
                for field, value in sorted(val.items()):
                    details.append([k,"metadata."+field,canonical(value)])
            else: details.append([k,name,canonical(val)])
        details.append([k,"Markdown narrative (source)",r["body"] or "(empty)"])
    selection=[{"id":r["envelope"]["id"],"revision":r["envelope"]["revision"],"path":r["path"],"sha256":r["sha256"]} for r in selected.values()]
    narrative=narrative_ids(primary,selected)
    pending=any(re.search(r"(?m)^\s*\x60\x60\x60mermaid\b",selected[k]["body"]) for k in narrative)
    return {"recipe":c,"rootId":root_id,"sourceSelection":selection,"sourceDigest":digest(selection),
            "mappingHash":sha(mapping_raw),"diagramPending":pending,"narrativeIds":narrative,
            "title":TITLES[primary],
            "tables":project(primary,selected,root_id,summary)+[{"name":"Details","headers":["Artifact","Field","Value"],"rows":details}]}


def style_paths(style):
    # Existing callers may pass a full profile Path; layered callers pass a pair.
    paths=style if isinstance(style,tuple) else (style,None)
    require(len(paths)==2,"Invalid style selection")
    return safe(paths[0] or DEFAULT_STYLE), safe(paths[1]) if paths[1] is not None else None


def merge_style(base, override):
    require(isinstance(override,dict) and set(override)<=set(base),"Unknown override key")
    for k,v in override.items():
        if isinstance(base[k],dict):
            require(isinstance(v,dict),"Override object required: "+k)
            merge_style(base[k],v)
        else:
            require(not isinstance(v,dict),"Unexpected override object: "+k)
            base[k]=v
    return base


def profile(style=None):
    default,override=style_paths(style)
    raw=read(default); p=parse(raw.decode("utf-8"))
    validate_profile(p)
    layers=[{"role":"default","profileId":p["profileId"],"profileVersion":p["profileVersion"],"sha256":sha(raw)}]
    if override is not None:
        raw=read(override); patch=parse(raw.decode("utf-8"))
        require(isinstance(patch,dict) and {"profileId","profileVersion"}<=set(patch),"Override identity/version required")
        require(patch["profileId"]!=p["profileId"],"Override profile ID must differ from default")
        merge_style(p,patch)
        validate_profile(p)
        layers.append({"role":"project-override","profileId":patch["profileId"],"profileVersion":patch["profileVersion"],"sha256":sha(raw)})
    p["profileLayers"]=layers
    return p


def validate_profile(p):
    keys(p,("profileId","profileVersion","language","branding","page","typography","colors","table","formats"))
    require(isinstance(p["profileId"],str) and SLUG.fullmatch(p["profileId"]) and
            re.fullmatch(r"\d+\.\d+\.\d+",p["profileVersion"]) and p["language"] in ("th","en"),"Invalid profile identity")
    keys(p["branding"],("organization","header","footer"))
    require(all(isinstance(x,str) for x in p["branding"].values()),"Invalid branding")
    keys(p["page"],("size","orientation","marginsMm"))
    require(p["page"]["size"] in ("A4","Letter") and p["page"]["orientation"] in ("portrait","landscape"),"Invalid page")
    keys(p["page"]["marginsMm"],("top","bottom","left","right"))
    require(all(type(v) in (int,float) and math.isfinite(v) and 0<=v<=40 for v in p["page"]["marginsMm"].values()),"Invalid margins")
    keys(p["typography"],("fontFamily","bodySizePt","headingSizesPt","lineSpacing"))
    t=p["typography"]
    require(isinstance(t["fontFamily"],str) and re.fullmatch(r"[\w -]{1,80}",t["fontFamily"]), "Unsafe font")
    require(isinstance(t["headingSizesPt"],list) and len(t["headingSizesPt"])==3 and
            all(type(v) in (int,float) and math.isfinite(v) and 6<=v<=48 for v in [t["bodySizePt"],*t["headingSizesPt"]])
            and type(t["lineSpacing"]) in (int,float) and 1<=t["lineSpacing"]<=3,"Invalid typography")
    keys(p["colors"],("heading","tableHeader","tableHeaderText","text","alternateRow","border"),tuple(WEB_COLORS))
    for k,v in WEB_COLORS.items(): p["colors"].setdefault(k,v)
    require(all(isinstance(v,str) and re.fullmatch(r"#[0-9A-Fa-f]{6}",v) for v in p["colors"].values()),"Invalid color")
    keys(p["table"],("borderWidthPt","headerRepeat","alternateRows","dateFormat","numberFormat"))
    table=p["table"]
    require(type(table["borderWidthPt"]) in (int,float) and 0<=table["borderWidthPt"]<=3 and
            type(table["headerRepeat"]) is bool and type(table["alternateRows"]) is bool and
            table["dateFormat"]=="yyyy-mm-dd" and table["numberFormat"] in ("0.##","0.00","0"),"Unsupported table style")
    keys(p["formats"],FORMATS)
    for f,fields in {"html":("title","navigation","print"),"xlsx":("freezeHeader","filter"),"docx":("pageNumbering",)}.items():
        keys(p["formats"][f],fields)
        require(all(isinstance(v,str) if k=="title" else type(v) is bool for k,v in p["formats"][f].items()),"Invalid format style")
    return p
