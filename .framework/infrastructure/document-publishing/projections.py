"""Reviewed document-specific presentation contracts; all facts come from selected records."""
from datetime import date
import json

TITLES={
    "plan-with-schedule":"Project Plan",
    "milestone-task-timeline":"Project Roadmap",
    "task-table":"Task Register",
    "requirements-specification":"Software Requirements Specification",
    "requirement-table":"Requirement Register",
}
PRIMARY={
    "plan-with-schedule":"Plan Overview",
    "milestone-task-timeline":"Schedule",
    "task-table":"Tasks",
    "requirements-specification":"Product Context",
    "requirement-table":"Requirements",
}
FILTERABLE={"Tasks","Requirements"}
DATE_HEADERS={"Planned start","Planned finish","Target date","Actual start","Actual finish","Actual date","Review date"}
# Explicit source fields, never inferred approvals or dates.
def val(v):
    if isinstance(v,(dict,list)):
        return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(",",":"))
    return v

def table(name,headers,rows):
    return {"name":name,"headers":headers,"rows":rows}

def fields(name,e,spec):
    return table(name,["Field","Value"],[[label,val(e.get(k))] for label,k in spec])

def records(name,items,spec):
    return table(name,["ID","Title",*[label for label,k in spec]],
        [[e["id"],e["title"],*[val(e["metadata"].get(k)) for label,k in spec]] for e in items])

def project(primary,selected,root_id,summary):
    root=selected[root_id]["envelope"]
    m=root["metadata"]
    groups={}
    for r in selected.values():
        e=r["envelope"]
        groups.setdefault(e["type"].split(".")[-1],[]).append(e)
    def get(kind): return groups.get(kind,[])
    def rec(name,kind,spec): return records(name,get(kind),spec)
    def field(name,e,spec): return fields(name,e,spec)
    tasks=get("task"); milestones=get("milestone")
    if primary=="plan-with-schedule":
        overview=table("Plan Overview",["Field","Value"],[
            ["Plan ID",root_id],["Title",root["title"]],["Working status",m["status"]],
            ["Agreement ID",m["agreementId"]],["Development approach",m["methodology"]]])
        agreement=get("agreement")
        a=agreement[0]["metadata"] if agreement else {}
        schedule=table("Milestones",["ID","Title","Target date","Actual date","Status","Task count"],
            [[e["id"],e["title"],e["metadata"]["targetDate"],e["metadata"]["actualDate"],e["metadata"]["status"],
              sum(t["metadata"]["milestoneId"]==e["id"] for t in tasks)] for e in milestones])
        return [overview,
          field("Scope and Deliverables",a,[("Customer","customer"),("Agreement status","status"),("Scope in","scopeIn"),("Scope out","scopeOut"),("Deliverables","deliverables")]),
          rec("Objectives","objective",[("Statement","statement"),("Measure","measure"),("Target","target"),("Status","status")]),
          field("Roles and Resources",m,[("Roles","roles"),("Resources","resources")]),
          schedule,
          table("Work Estimates",["ID","Title","Estimate hours","Estimate days","Estimate cost","Currency"],
                [[e["id"],e["title"],e["metadata"]["estimateHours"],e["metadata"]["estimateDurationDays"],e["metadata"]["estimateCost"],e["metadata"]["currency"]] for e in tasks]),
          rec("Risks","risk",[("Status","status"),("Probability","probability"),("Impact","impact"),("Owner","owner"),("Response","response"),("Review date","reviewDate")]),
          field("Quality and Version Control",m,[("Quality strategy","qualityStrategy"),("Version control","versionControl")]),
          field("Delivery and Approval",m,[("Delivery instructions","deliveryInstructions"),("Approvals","approvals"),("Known gaps","gaps")]),
          table("Summary",["Metric","Value"],summary)]
    if primary=="milestone-task-timeline":
        rows=[]
        for e in milestones:
            d=e["metadata"]
            rows.append([e["id"],e["title"],"Milestone",None,d["targetDate"],None,d["actualDate"],d["status"],None,None])
        for e in tasks:
            d=e["metadata"]
            rows.append([e["id"],e["title"],"Task",d["plannedStart"],d["plannedFinish"],d["actualStart"],d["actualFinish"],d["status"],d["milestoneId"],val(d["dependsOn"])])
        return [table("Schedule",["ID","Title","Type","Planned start","Planned finish","Actual start","Actual finish","Status","Milestone","Dependencies"],rows),
                table("Summary",["Metric","Value"],summary)]
    if primary=="task-table":
        return [rec("Tasks","task",[("Milestone","milestoneId"),("Owner","owner"),("Status","status"),("Priority","priority"),("Planned start","plannedStart"),("Planned finish","plannedFinish"),("Actual start","actualStart"),("Actual finish","actualFinish"),("Estimate hours","estimateHours"),("Actual hours","actualHours"),("Dependencies","dependsOn"),("Completion criteria","completionCriteria"),("Blocker","blocker"),("Evidence","evidence")]),
                table("Summary",["Metric","Value"],summary)]
    if primary=="requirements-specification":
        ctx=get("product-context")
        d=ctx[0]["metadata"] if ctx else {}
        req=get("requirement")
        sections=[field("Product Context",d,[("Purpose","purpose"),("Scope in","scopeIn"),("Scope out","scopeOut"),("Stakeholders","stakeholders"),("Constraints","constraints"),("Assumptions","assumptions")]),
                  rec("Stakeholder Needs","need",[("Statement","statement"),("Stakeholder","stakeholder"),("Status","status"),("Rationale","rationale"),("Questions","questions")])]
        spec=[("Statement","statement"),("Status","status"),("Priority","priority"),("Disposition","disposition"),("Rationale","rationale"),("Constraints","constraints"),("Assumptions","assumptions")]
        for category,name in [("functional","Functional Requirements"),("quality","Quality Requirements"),("constraint","Requirement Constraints")]:
            sections.append(records(name,[e for e in req if e["metadata"]["category"]==category],spec+([("Quality attribute","qualityAttribute")] if category=="quality" else [])))
        sections.extend([rec("Business Rules","business-rule",[("Statement","statement"),("Status","status"),("Rationale","rationale")]),
            table("Acceptance Criteria",["Requirement","Key","Condition","Method","Expected"],[[e["id"],c["key"],c["condition"],c["method"],c["expected"]] for e in req for c in e["metadata"]["acceptanceCriteria"]]),
            table("Traceability",["Requirement","Need IDs","Business rule IDs"],[[e["id"],val(e["metadata"]["needIds"]),val(e["metadata"]["businessRuleIds"])] for e in req]),
            field("Review and Approval",m,[("Specification status","status"),("Approvals","approvals")]),
            table("Summary",["Metric","Value"],summary)])
        return sections
    if primary=="requirement-table":
        return [rec("Requirements","requirement",[("Category","category"),("Status","status"),("Disposition","disposition"),("Priority","priority"),("Statement","statement"),("Need IDs","needIds"),("Business rule IDs","businessRuleIds"),("Acceptance criteria","acceptanceCriteria"),("Questions","questions")]),
                table("Summary",["Metric","Value"],summary)]
    raise ValueError("Unknown document projection")

def narrative_ids(primary,selected):
    # Raw content stays in the audit appendix for every selected record.
    types={
        "plan-with-schedule":{"plan","agreement","objective","risk"},
        "milestone-task-timeline":set(),
        "task-table":{"task"},
        "requirements-specification":{"specification","product-context","need","requirement","business-rule"},
        "requirement-table":{"requirement"},
    }[primary]
    return [k for k,r in selected.items() if r["envelope"]["type"].split(".")[-1] in types]

def timeline(schedule):
    """Compute only known schedule facts. Milestone is a point, never an inferred duration."""
    rows=[]
    for r in schedule["rows"]:
        key,title,kind,start,end,_,_,status,_,_=r
        if kind=="Milestone" and end: start=end
        if start and end:
            rows.append((key,title,kind,date.fromisoformat(start),date.fromisoformat(end),status))
    return rows
