"""DEC-071 exact historical-to-new layout transition candidate.

Run only from an independently verified prepared Manager 0.12 runtime.
The actual transition, backup scope and exact plan need separate Human
approval. This operator never stages or commits Git, never removes old trees,
never changes canonical records and does not silently waive T06/T07/T08.
All tests use disposable Projects; real release/adoption remains separate.
"""
import os
from pathlib import Path
import shutil
import tempfile

import pilot
from transition_rehearsal import _root_id, _tree, _rename, _record, legacy_status
from shared_installation import verify_shared_baseline
from shared_workflow import readiness
from layout_transaction import _context, _git_policy

EDIT = ("AGENTS.md", ".gitignore", ".gitattributes", "project-context/framework-profile.md")
MINIMUM = ("project-context/README.md", "project-context/context.json", "project-context/project.md")
MARKER = ".project-context-operation"
BEFORE = {"core": "0.3.0", "project-management": "0.1.2",
          "requirement-engineering": "0.1.2", "document-publishing": "0.11.1"}
AFTER = {"core": "0.3.1", "project-management": "0.1.3",
         "requirement-engineering": "0.1.3", "document-publishing": "0.11.2"}
BACKUP_POLICY = "full-project-except-volatile-workspace-retain-config-v1"


def _roots(project, prepared, backup, control, handoff):
    paths = list(map(pilot.absolute, (project, prepared, backup, control, handoff)))
    for i, a in enumerate(paths):
        pilot.require(a.is_dir(), "Existing exact role directory required")
        for b in paths[i+1:]:
            pilot.require(a != b and a not in b.parents and b not in a.parents,
                          "Transition role paths must be disjoint")
    pilot.require(paths[0].stat().st_dev == paths[3].stat().st_dev,
                  "Control root must support same-volume publication")
    return paths


def inventory(project, *, marker=False):
    """Exact backup scope; local workspace other than config is not moved.

    Backup policy must be separately approved for the actual host. This
    inventory rejects symlinks, hardlinks and unsupported file trees rather
    than following them into unreviewed data. No off-site backup claim.
    """
    project = pilot.absolute(project)
    skip = (".workspace", MARKER) if marker else (".workspace",)
    result = _tree(project, skip=skip)
    config = project / ".workspace/config"
    pilot.safe_chain(config)
    if config.exists():
        result[".workspace/config/"] = "directory"
        result.update({".workspace/config/" + n: h for n,h in _tree(config).items()})
    return result


def _preserved(snapshot):
    return {n:h for n,h in snapshot.items() if n not in EDIT and
            not n.startswith((".framework/", ".framework-manager/"))}


def _handoff(project, handoff, approved):
    table = _tree(handoff)
    files = {n:h for n,h in table.items() if not n.endswith("/")}
    pilot.require(set(files) == set(EDIT), "Exact four reviewed handoff files required")
    original = {n: pilot.file_hash(project / n) for n in EDIT}
    old_agent = pilot.bounded_bytes(project / "AGENTS.md", 2*1024*1024)
    new_agent = pilot.bounded_bytes(handoff / "AGENTS.md", 2*1024*1024)
    boundary = b"## Consuming-Project workflow (UP-07.05)"
    if boundary in old_agent:
        pilot.require(old_agent.count(boundary) == 1 and
                      new_agent.startswith(old_agent.split(boundary)[0]),
                      "Source-development instructions must be preserved")
    pilot.require(b".framework/installed/core/" in new_agent and
                  b"activation" in new_agent.lower(), "Missing new-layout Agent contract")
    profile = pilot.bounded_bytes(handoff / "project-context/framework-profile.md", 2*1024*1024)
    pilot.require(b"Pre-install proposal only" not in profile and
                  all(approved[k].encode() in profile for k in
                      ("sourceCommit", "distributionCommit", "registrySha256", "verifierSha256")),
                  "Handoff must bind final independently approved release identities")
    attrs = pilot.bounded_bytes(handoff / ".gitattributes", 65536)
    pilot.require(b".framework/** -text !eol" in attrs and b"documents/** -text !eol" in attrs,
                  "Missing exact shared Git byte policy")
    return original, files


def _check_historical_index(project, snapshot):
    pilot.git_root(project, required=True)
    index = pilot.git_records(project)
    managed = {n:h for n,h in snapshot.items() if n.startswith(".framework/") and
               not n.startswith(".framework/transactions/") and not n.endswith("/")}
    pilot.require({n for n in index if n.casefold().startswith(".framework/")} == set(managed),
                  "Historical managed index differs")
    for name,digest in managed.items():
        mode,oid = index[name]
        pilot.require(mode in ("100644", "100755") and
                      __import__("hashlib").sha256(pilot.git_bytes(project, "cat-file", "blob", oid)).hexdigest()
                      == digest, "Historical managed index bytes differ")
    pilot.check_git_attrs(project, sorted(managed))
    pilot.check_git_attrs(project, sorted(managed), cached=True)


def plan(project, prepared, backup, control, handoff, *, approved, store, backup_policy, under_lock=False):
    project, prepared, backup, control, handoff = _roots(project, prepared, backup, control, handoff)
    pilot.require(backup_policy == BACKUP_POLICY, "Explicit reviewed backup scope required")
    pilot.require({p.name for p in control.iterdir()} <= ({"writer.lock"} if under_lock else set()),
                  "New empty control scope required")
    pilot.require(not (project / MARKER).exists(), "Pending operation")
    old = legacy_status(project)
    pilot.require(old["components"] == BEFORE, "Unsupported historical component transition")
    new = readiness(prepared, approved=approved, store=store)
    pilot.require(new["components"] == AFTER and new["managerVersion"] == "0.12.0" and
                  new["activation"]["state"] == "setup-required", "Unexpected prepared release")
    pilot.require(all(pilot.file_hash(project / n) == pilot.file_hash(prepared / n)
                      for n in MINIMUM), "Context minimum must be preserved exactly")
    before = inventory(project)
    _check_historical_index(project, before)
    pilot.require(inventory(backup) == before, "Independent backup bytes or scope differ")
    original, replacement = _handoff(project, handoff, approved)
    candidate = _tree(prepared / ".framework")
    pilot.require(inventory(project) == before, "Project changed during planning")
    p = {"schema": "mfm-layout-transition-v1", "scope": "explicit-release-transition-candidate",
         "roots": {role:_root_id(path) for role,path in zip(
             ("project","prepared","backup","control","handoff"),
             (project,prepared,backup,control,handoff))},
         "operator": approved, "store": str(pilot.absolute(store)), "backupPolicy": backup_policy,
         "beforeState": old, "beforeInventory": before, "beforeFiles": original,
         "replacementFiles": replacement, "candidate": candidate,
         "afterComponents": AFTER, "gitHead": pilot.git_bytes(project,"rev-parse","HEAD").decode().strip(),
         "gitIndexAfter": "requires-explicit-staging-review"}
    return {**p, "planDigest": pilot.digest(p)}


def _marker(p):
    return pilot.canonical({"schema": "mfm-layout-transition-v1",
                            "planDigest": p["planDigest"],
                            "control": p["roots"]["control"]["path"]}) + b"\n"


def _publish_marker(project,p):
    path = project / MARKER
    pilot.safe_chain(path)
    if path.exists():
        pilot.require(pilot.bounded_bytes(path,65536) == _marker(p), "Foreign marker")
    else:
        with path.open("xb") as f:
            f.write(_marker(p));f.flush();os.fsync(f.fileno())
        pilot.sync_directory(project)


def _clear_marker(project,p):
    path = project / MARKER
    pilot.require(pilot.bounded_bytes(path,65536) == _marker(p), "Marker changed")
    path.unlink()
    pilot.sync_directory(project)


def _preserve(project,p):
    pilot.require(_preserved(inventory(project,marker=True)) == _preserved(p["beforeInventory"]),
                  "Project data or Git metadata changed; preserve manual changes")


def _before_tree(p,root):
    prefix = root + "/"
    return {n[len(prefix):]:h for n,h in p["beforeInventory"].items()
            if n.startswith(prefix) and n != prefix}


def _readback(project,p,store):
    pilot.require(_tree(project / ".framework") == p["candidate"] and
                  not (project / ".framework-manager").exists(), "New live tree differs")
    pilot.require(all(pilot.file_hash(project / n) == h for n,h in p["replacementFiles"].items()),
                  "Handoff readback differs")
    _preserve(project,p)
    actual = verify_shared_baseline(project,approved=p["operator"],store=store)
    pilot.require(actual["components"] == p["afterComponents"] and
                  actual["activation"]["state"] == "setup-required", "New shared state differs")
    comps = pilot.parse_strict(pilot.bounded_bytes(project/".framework/installed"/pilot.LOCK,
                                                  4*1024*1024))["components"]
    trust = [(store,a) for a in [p["operator"]["registrySha256"],*p["operator"]["historicalRegistrySha256"]]]
    _context(project,comps["core"],trust)
    _git_policy(project)


def apply(project,prepared,backup,control,handoff,p,*,approved,store,approved_digest):
    project,prepared,backup,control,handoff = _roots(project,prepared,backup,control,handoff)
    opts = {"approved":approved,"store":store,"backup_policy":p["backupPolicy"]}
    pilot.require(approved_digest == p["planDigest"] and
                  plan(project,prepared,backup,control,handoff,**opts) == p,"Exact transition approval required")
    lock = control/"writer.lock"
    with lock.open("xb") as f:
        f.write(b"1");f.flush();os.fsync(f.fileno())
    pilot.sync_directory(control)
    with pilot.transaction_lock(control):
        pilot.require(plan(project,prepared,backup,control,handoff,under_lock=True,**opts)==p,
                      "Transition inputs changed under lock")
        j={"plan":p,"phase":"staging"}
        _record(control,j,"staging")
        stage=control/"candidate"
        shutil.copytree(prepared/".framework",stage)
        pilot.require(_tree(stage)==p["candidate"],"Candidate copy differs")
        shutil.copytree(handoff,control/"handoff")
        pilot.require(_tree(control/"handoff")==_tree(handoff),"Handoff copy differs")
        for folder,_,_ in os.walk(control,topdown=False):
            for name in os.listdir(folder):
                f=Path(folder)/name
                if f.is_file():
                    with f.open("rb") as s:os.fsync(s.fileno())
            pilot.sync_directory(Path(folder))
        pilot.require(inventory(project)==p["beforeInventory"] and
                      inventory(backup)==p["beforeInventory"],"Live or backup bytes changed")
        _record(control,j,"prepared")
        _publish_marker(project,p)
        pilot.require(inventory(project,marker=True)==p["beforeInventory"],"Live state changed before mutation")
        _record(control,j,"applying")
        _rename(project/".framework",control/"retired-framework")
        _rename(project/".framework-manager",control/"retired-manager")
        _rename(stage,project/".framework")
        for name,digest in p["replacementFiles"].items():
            data=pilot.bounded_bytes(control/"handoff"/name,2*1024*1024)
            pilot.require(__import__("hashlib").sha256(data).hexdigest()==digest,"Handoff drift")
            pilot.require(pilot.file_hash(project/name)==p["beforeFiles"][name],"Live handoff changed")
            pilot.durable(project/name,data,temp_root=control)
        final_store=project/".framework/manager/releases"/Path(p["store"]).name
        _readback(project,p,final_store)
        pilot.require(inventory(backup)==p["beforeInventory"],"Backup changed")
        _record(control,j,"committed")
        _clear_marker(project,p)
        result=readiness(project,approved=approved,store=final_store)
        return {"result":"transition-complete-pending-git-review","components":result["components"],
                "planDigest":p["planDigest"],"gitIndex":p["gitIndexAfter"]}


def _journal(project,prepared,backup,control,handoff,approved):
    j=pilot.parse_strict(pilot.bounded_bytes(control/"journal.json",32*1024*1024))
    p=j["plan"]
    pilot.require(j["journalDigest"]==pilot.digest({k:v for k,v in j.items() if k!="journalDigest"})
                  and p["planDigest"]==pilot.digest({k:v for k,v in p.items() if k!="planDigest"})
                  and p["operator"]==approved,"Journal, plan or independent trust differs")
    pilot.require(all(p["roots"][role]==_root_id(path) for role,path in zip(
        ("project","prepared","backup","control","handoff"),(project,prepared,backup,control,handoff))),
        "Transition root identity differs")
    pilot.require(j["phase"] in {"staging","prepared","applying","committed","rolling-back","rolled-back"},
                  "No recoverable transition")
    pilot.require({x.name for x in control.iterdir()} <= {"writer.lock","journal.json","candidate","handoff",
                   "retired-framework","retired-manager","discarded"},"Unknown recovery evidence; stop")
    return j


def recover_plan(project,prepared,backup,control,handoff,*,approved):
    project,prepared,backup,control,handoff=_roots(project,prepared,backup,control,handoff)
    j=_journal(project,prepared,backup,control,handoff,approved)
    p=j["plan"]
    pilot.require(inventory(backup)==p["beforeInventory"],"Independent backup drift")
    _preserve(project,p)
    marker=project/MARKER
    if marker.exists():
        pilot.require(pilot.bounded_bytes(marker,65536)==_marker(p),"Foreign marker")
    old_fw=_before_tree(p,".framework")
    old_mgr=_before_tree(p,".framework-manager")
    observed={}
    for label,path,allowed in (
        ("framework",project/".framework",(old_fw,p["candidate"])),
        ("manager",project/".framework-manager",(old_mgr,)),
        ("retiredFramework",control/"retired-framework",(old_fw,)),
        ("retiredManager",control/"retired-manager",(old_mgr,)),
        ("discarded",control/"discarded",(p["candidate"],))):
        pilot.safe_chain(path)
        tree=_tree(path) if path.exists() else None
        pilot.require(tree is None or tree in allowed,"Unknown observed payload; preserve manual changes")
        observed[label]=pilot.digest(tree) if tree is not None else None
    if (control/"candidate").exists() and j["phase"]!="staging":
        pilot.require(_tree(control/"candidate")==p["candidate"],"Staged tree drift")
    if j["phase"] in ("staging","rolled-back"):
        pilot.require(inventory(project,marker=True)==p["beforeInventory"],"Historical inventory differs")
    if j["phase"]=="rolled-back":
        pilot.require(marker.exists(), "Restoration is already complete")
    for name,before in p["beforeFiles"].items():
        observed[name]=pilot.file_hash(project/name)
        pilot.require(observed[name] in (before,p["replacementFiles"][name]),"Unknown live handoff change")
    q={"planDigest":p["planDigest"],"journalDigest":j["journalDigest"],"observed":observed,
       "marker":marker.exists(),"action":"restore-exact-historical-layout"}
    return {**q,"recoveryDigest":pilot.digest(q)}


def recover(project,prepared,backup,control,handoff,q,*,approved,approved_digest):
    project,prepared,backup,control,handoff=_roots(project,prepared,backup,control,handoff)
    pilot.require(approved_digest==q["recoveryDigest"] and
                  recover_plan(project,prepared,backup,control,handoff,approved=approved)==q,
                  "Exact separate recovery approval required")
    with pilot.transaction_lock(control):
        pilot.require(recover_plan(project,prepared,backup,control,handoff,approved=approved)==q,
                      "Recovery state changed under lock")
        j=_journal(project,prepared,backup,control,handoff,approved)
        p=j["plan"]
        if j["phase"]=="rolled-back":
            pilot.require(inventory(project,marker=True)==p["beforeInventory"],"Restored inventory differs")
            _clear_marker(project,p)
            pilot.require(legacy_status(project)==p["beforeState"],"Historical readiness differs")
            return {"result":"historical-restoration-verified","planDigest":p["planDigest"]}
        if j["phase"]=="staging":
            # Incomplete staged evidence retained; live state never changed.
            _record(control,j,"aborted")
            return {"result":"aborted-before-live-mutation"}
        _publish_marker(project,p)
        _record(control,j,"rolling-back")
        live=project/".framework"
        if live.exists() and _tree(live)==p["candidate"]:
            _rename(live,control/"discarded")
        if not live.exists():
            _rename(control/"retired-framework",live)
        old_mgr=project/".framework-manager"
        if not old_mgr.exists():
            _rename(control/"retired-manager",old_mgr)
        for name in EDIT:
            if pilot.file_hash(project/name)!=p["beforeFiles"][name]:
                pilot.durable(project/name,pilot.bounded_bytes(backup/name,2*1024*1024),temp_root=control)
        pilot.require(inventory(project,marker=True)==p["beforeInventory"],"Restored inventory differs")
        _record(control,j,"rolled-back")
        _clear_marker(project,p)
        pilot.require(legacy_status(project)==p["beforeState"],"Historical readiness differs")
        return {"result":"historical-restoration-verified","planDigest":p["planDigest"]}
