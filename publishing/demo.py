"""Generate synthetic project documents in isolated .publishing-demo/documents."""
from pathlib import Path
import json
import argparse
from model import safe, read, require
from publish import publish, status, update_portal, location

ROOT=Path(__file__).resolve().parents[1]
SETTINGS=ROOT/"docs/architecture/examples/publishing"
DEMO=ROOT/".publishing-demo"/"documents"
OUTPUT=DEMO
FIXTURES={
    "project-management":{"PLN-001":"plans","MLS-001":"milestones","TSK-001":"tasks"},
    "requirement-engineering":{"CTX-001":"contexts","NED-001":"needs","SRS-001":"specifications","REQ-001":"requirements"},
}


def prepare(domain):
    records=safe(DEMO/"markdown"/domain/"records")
    for artifact,group in FIXTURES[domain].items():
        source=ROOT/"docs/modules"/domain/"examples"/(artifact+".md")
        target=safe(records/group/source.name)
        data=read(source)
        target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():
            require(read(target)==data,f"Demo source differs; preserve it and review manually: {target}")
        else:
            with target.open("xb") as f: f.write(data)
    return records


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--override',type=Path,help='Approved project override; omit to use Framework default')
    args=parser.parse_args()
    sample=safe(ROOT/".publishing-demo"/".framework"/"templates"/"style-override.json")
    sample.parent.mkdir(parents=True,exist_ok=True)
    if not sample.exists():
        with sample.open("xb") as f: f.write(read(ROOT/"publishing"/"styles"/"override.example.json"))
    # Sample is never implicitly activated or overwritten; --override selects it explicitly.
    style=(None,args.override)
    results=[]; checks={}
    for domain,root,recipes in [
        ("project-management","PLN-001",("pm-project-plan","pm-roadmap","pm-task-register")),
        ("requirement-engineering","SRS-001",("re-specification","re-requirement-register")),
    ]:
        records=prepare(domain)
        for recipe in recipes:
            args=(records,SETTINGS/"compositions.json",style,OUTPUT,recipe,root)
            m=publish(*args)
            check=status(*args)
            assert check["status"]==m["overallStatus"],check
            checks[(recipe,root)]=check
            results.append({"recipe":recipe,"status":check["status"],
                            "folder":str(location(OUTPUT,recipe,root)/m["generationFolder"]),
                            "files":{fmt:v["cellsChecked"] for fmt,v in m["outputs"].items()}})
    portal=update_portal(OUTPUT,checks,style)
    assert portal["status"]=="portal-refreshed" and not portal["blocked"],portal
    print(json.dumps({"documents":results,"portal":portal},ensure_ascii=True,indent=2))


if __name__=="__main__":
    main()
