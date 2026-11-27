"""Generate all five recipes from repository-owned synthetic fixtures, not real projects."""
from pathlib import Path
import json
from publish import publish, status

ROOT=Path(__file__).resolve().parents[1]
SETTINGS=ROOT/"docs/architecture/examples/publishing"


def main():
    results=[]
    for domain,root,recipes in [
        ("project-management","PLN-001",("pm-project-plan","pm-roadmap","pm-task-register")),
        ("requirement-engineering","SRS-001",("re-specification","re-requirement-register")),
    ]:
        for recipe in recipes:
            args=(ROOT/"docs/modules"/domain/"examples",SETTINGS/"compositions.json",
                  SETTINGS/"style-profile.json",ROOT/".publishing-demo",recipe,root)
            m=publish(*args)
            check=status(*args)
            assert check["status"]==m["overallStatus"], check
            results.append({"recipe":recipe,"status":check["status"],
                            "folder":str(ROOT/".publishing-demo"/recipe/root/m["generationFolder"]),
                            "files":{fmt:v["cellsChecked"] for fmt,v in m["outputs"].items()}})
    print(json.dumps(results,ensure_ascii=True,indent=2))


if __name__=="__main__":
    main()
