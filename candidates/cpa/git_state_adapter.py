"""CPA integration of filter-free observation with GSM preservation.

The reviewed paths may be proposed for adoption only for fresh setup; all
other protected paths remain hard conflicts. Review does not authorize writes.
"""
import pilot
from safe_git_state import observe

RESERVED=(".framework",".framework-manager",".workspace",".project-context-operation",
          "project-context","AGENTS.md",".gitignore",".gitattributes")
ADOPT=(".gitignore",".gitattributes","project-context")


def overlaps(name,roots):
    n=name.rstrip("/").casefold()
    return any(n==r.rstrip("/").casefold() or
               n.startswith(r.rstrip("/").casefold()+"/") or
               r.rstrip("/").casefold().startswith(n+"/") for r in roots)


def inspect(project,*,reserved=RESERVED,enforce=True,adoption=False):
    state=observe(project)
    conflicts=[];review=[]
    for n,xy in state["status"]:
        if overlaps(n,reserved) or n.split("/")[0].casefold().startswith(".pc-marker-"):
            if adoption and xy=="??" and (n in ADOPT[:2] or n.startswith("project-context/")):
                review.append([n,xy])
            else:conflicts.append([n,xy])
    if enforce:
        pilot.require(not conflicts,"Dirty protected scope: "+", ".join(n for n,_ in conflicts[:10]))
    return {**state,"conflicts":conflicts,"reviewableUntracked":review,
            "classification":"blocked" if conflicts else "review-required" if review else
            "verified-safe" if state["status"] else "clean"}


def outside(records,allowed):
    return {n:v for n,v in records.items() if not overlaps(n,allowed)}


def verify(project,before,*,allowed=(),staged=False):
    after=inspect(project,reserved=(),enforce=False)
    pilot.require(after["head"]==before["head"] and after["branch"]==before["branch"] and
                  after["filterConfigurationSha256"]==before["filterConfigurationSha256"],
                  "Git identity or filter configuration changed")
    pilot.require(outside(after["index"],allowed)==outside(before["index"],allowed),
                  "Unrelated Git index changed")
    pilot.require([r for r in after["status"] if not overlaps(r[0],allowed)]==
                  [r for r in before["status"] if not overlaps(r[0],allowed)],
                  "Unrelated Git status changed")
    pilot.require(outside(after["lfsEvidence"],allowed)==outside(before["lfsEvidence"],allowed),
                  "Unrelated LFS pointer/content/object evidence changed")
    if not staged:
        pilot.require(after["index"]==before["index"] and after["indexSha256"]==before["indexSha256"],
                      "Raw Git index changed")
    return after


def discovery(project):
    state=inspect(project,enforce=False,adoption=True)
    return {"classification":state["classification"],"head":state["head"],"branch":state["branch"],
            "changes":state["status"],"conflicts":state["conflicts"],
            "reviewableUntracked":state["reviewableUntracked"],
            "indexSha256":state["indexSha256"],"stagedOrTrackedEntries":len(state["index"]),
            "filterConfigurationSha256":state["filterConfigurationSha256"],
            "activeLfsPaths":sorted(state["lfsEvidence"]),
            "scope":"discovery only; route, context and backup gates remain"}
