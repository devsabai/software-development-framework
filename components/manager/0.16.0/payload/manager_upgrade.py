"""MUP source candidate: exact Linux Manager-only upgrade transaction.

Run via the independently authenticated V6 bootstrap only after acceptance.
Old and new release trust are explicit. No Git staging, commit, or Domain writes.
"""
import os
from pathlib import Path
import shutil
import stat
import sys

import pilot
import git_state
import windows_backup
import setup_backup
from platform_profile import flush_staged_file
from fresh_setup import _load_verified
from layout_transaction import _context, _git_policy, _identity
from manager_upgrade_contract import TARGET_VERSION, source_pin, validate_transition
from node_inventory import inventory, tree
from platform_operations import rename_noreplace
from shared_installation import verify_shared_baseline
from shared_workflow import readiness, shared_git_check, profiles

MARKER = ".project-context-operation"
INS_MARKER = ".framework/manager/plans/ins-in-progress.json"
HOME = ".framework/manager"
CONFIG = ".framework/project-config.json"
NEW_STORE = HOME + "/releases/upgrade-0.16.0"
SCOPE = "manager-only-v4-v5-v6-v7-to-v8-candidate"


def need(ok, message):
    pilot.require(ok, message)


def sha(data):
    return __import__("hashlib").sha256(data).hexdigest()


def private(path):
    return setup_backup.private(path)


def roles(project, control, backup, rehearsal, source_store, target_store, verifier):
    need(sys.platform in ("linux","win32"),"Controlled Linux/Windows only")
    project, control, backup, rehearsal, source_store, target_store, verifier = map(
        pilot.absolute, (project, control, backup, rehearsal, source_store, target_store, verifier))
    private(control)
    need(project.is_dir() and project.stat().st_dev == control.stat().st_dev,
         "Exact project and same-filesystem control required")
    external = (project, control, backup, rehearsal, target_store, verifier)
    for i, a in enumerate(external):
        for b in external[i+1:]:
            need(a != b and a not in b.parents and b not in a.parents, "Disjoint roles required")
    need(source_store.parent == project / HOME / "releases" and source_store.is_dir(),
         "Existing Project-local source store required")
    private(backup.parent)
    private(rehearsal.parent)
    return project, control, backup, rehearsal, source_store, target_store, verifier


def snapshot(project, *, marker=False):
    if os.name=="nt":
        raw=windows_backup.snapshot(project,skip=(MARKER,) if marker else ())
        return {n:{**r,"value":"directory" if r["type"]=="directory" else r["sha256"],
                   "security":{k:v for k,v in r["security"].items() if k!="daclHex"}}
                for n,r in raw.items()}
    data = inventory(project, marker=marker)
    return {n: {"value": v, "mode": stat.S_IMODE((project / n.rstrip("/")).lstat().st_mode)}
            for n, v in data.items()}


def stamp(path):
    pilot.safe_chain(path)
    if not path.exists():
        return None
    mode = stat.S_IMODE(path.stat().st_mode)
    if path.is_file():
        return {"file": pilot.file_hash(path), "mode": mode}
    need(path.is_dir(), "Unsupported affected path")
    return {"tree": pilot.digest({n: {"value": v, "mode": stat.S_IMODE(
        (path / n.rstrip("/")).lstat().st_mode)} for n, v in tree(path).items()}), "mode": mode}


def expected_tree(payload):
    entries = {}
    dmode=0o777 if os.name=="nt" else 0o700
    fmode=0o666 if os.name=="nt" else 0o600
    for n, raw in payload.items():
        for p in Path(n).parents:
            if p != Path("."):
                entries[p.as_posix()+"/"] = {"value": "directory", "mode": dmode}
        entries[n] = {"value": sha(raw), "mode": fmode}
    return {"tree": pilot.digest(entries), "mode": dmode}


def write_tree(root, payload):
    root.mkdir(mode=0o777 if os.name=="nt" else 0o700)
    for n, raw in sorted(payload.items()):
        pilot.relative_path(n)
        p = root / n
        for d in reversed(p.parents):
            if root in d.parents and not d.exists():
                d.mkdir(mode=0o777 if os.name=="nt" else 0o700)
        with p.open("xb") as f:
            if os.name!="nt":os.fchmod(f.fileno(),0o600)
            f.write(raw); f.flush(); os.fsync(f.fileno())
    sync_tree(root)


def sync_tree(root):
    for base, dirs, files in os.walk(root, topdown=False, followlinks=False):
        for name in files:
            p = Path(base)/name
            if not p.is_symlink():
                flush_staged_file(p)
        pilot.sync_directory(Path(base))


def clean(project):
    pilot.git_root(project, required=True)
    need((project/".git").is_dir(), "Standalone Git root required")
    for n in ("index.lock", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
              "rebase-apply", "rebase-merge", "sequencer"):
        need(not (project/".git"/n).exists(), "Pending Git operation")
    git_state.inspect(project)
    pilot.safe_chain(project/INS_MARKER)
    need(not (project/INS_MARKER).exists(), "Pending INS setup")


def verify_old(project, source, source_store):
    version = source_pin(source)
    clean(project)
    ready = readiness(project, approved=source, store=source_store)
    index = shared_git_check(project, approved=source, store=source_store)
    need(ready["managerVersion"] == version and ready["context"] == "pass" and
         ready["activation"]["state"] in ("setup-required", "configured"),
         "Unexpected source readiness or personal configuration")
    need(ready["recovery"] == "none-observed", "Source recovery is pending")
    return ready, index


def release_pair(project, source, source_store, target, target_store, verifier):
    version = source_pin(source)
    old_verifier = project / HOME / "bin/release-verifier" / version / "git_distribution.py"
    _, old_payloads, _ = _load_verified(old_verifier, source, source_store)
    raw, new_payloads, _ = _load_verified(verifier, target, target_store)
    review = validate_transition(source, target, old_payloads, new_payloads)
    return raw, new_payloads["manager", TARGET_VERSION], review


def copy_project(src, dst):
    if os.name=="nt":
        return windows_backup.copy_verified(src,dst,windows_backup.snapshot(src))
    def ignore(base, names):
        return {".workspace"} if Path(base) == src and ".workspace" in names else set()
    need(not dst.exists(), "Backup destination already exists")
    shutil.copytree(src, dst, symlinks=True, ignore=ignore)
    local = src/".workspace/config"
    if local.exists():
        pilot.safe_chain(local)
        (dst/".workspace").mkdir(mode=0o700)
        shutil.copytree(local, dst/".workspace/config", symlinks=False)
    sync_tree(dst)


def backup_project(project, control, backup, rehearsal, *, source, source_store,
                   target, target_store, verifier):
    project, control, backup, rehearsal, source_store, target_store, verifier = roles(
        project, control, backup, rehearsal, source_store, target_store, verifier)
    need(not any(control.iterdir()), "New empty control required")
    ready, _ = verify_old(project, source, source_store)
    release_pair(project, source, source_store, target, target_store, verifier)
    before = snapshot(project)
    need(not backup.exists() and not rehearsal.exists(), "New backup and rehearsal required")
    total = sum((project/n).stat().st_size for n, v in before.items()
                if isinstance(v["value"], str) and v["value"] != "directory")
    for p in {backup.parent, rehearsal.parent}:
        need(shutil.disk_usage(p).free > total*2 + 64*1024*1024, "Insufficient backup space")
    copy_project(project, backup)
    need(snapshot(backup) == before and snapshot(project) == before, "Backup inventory differs")
    copy_project(backup, rehearsal)
    need(snapshot(rehearsal) == before, "Restore rehearsal inventory differs")
    restored, _ = verify_old(rehearsal, source, rehearsal/source_store.relative_to(project))
    need(restored["lockSha256"] == ready["lockSha256"] and
         restored["activationSha256"] == ready["activationSha256"] and
         snapshot(project) == snapshot(backup) == snapshot(rehearsal) == before,
         "Restore rehearsal or source drift")
    return {"result": "backup-and-restore-rehearsal-verified", "scope": SCOPE,
            "filesAndDirectories": len(before), "inventoryDigest": pilot.digest(before),
            "physicalDiskIndependence": False, "backup": str(backup), "rehearsal": str(rehearsal)}


def make_plan(project, control, backup, rehearsal, *, source, source_store,
              target, target_store, verifier):
    project, control, backup, rehearsal, source_store, target_store, verifier = roles(
        project, control, backup, rehearsal, source_store, target_store, verifier)
    need(not any(control.iterdir()), "New empty control required")
    ready, index = verify_old(project, source, source_store)
    raw, manager, review = release_pair(project, source, source_store, target, target_store, verifier)
    before = snapshot(project)
    need(backup.is_dir() and rehearsal.is_dir() and
         snapshot(backup) == before == snapshot(rehearsal), "Backup or restore rehearsal differs")
    restored, _ = verify_old(rehearsal, source, rehearsal/source_store.relative_to(project))
    need(restored["lockSha256"] == ready["lockSha256"] and
         restored["activationSha256"] == ready["activationSha256"], "Restored state differs")
    old = source["version"]
    current = pilot.read_json(project/CONFIG)
    candidate = pilot.canonical({**current, "manager": target})
    actions = []
    def action(n, after):
        actions.append({"path": n, "before": stamp(project/n), "after": after})
    action(HOME+"/bin/"+old, None)
    action(HOME+"/bin/release-verifier/"+old, None)
    action(HOME+"/bin/"+TARGET_VERSION, expected_tree(manager))
    action(HOME+"/bin/release-verifier/"+TARGET_VERSION, expected_tree({"git_distribution.py": raw}))
    action(NEW_STORE, stamp(target_store))
    action(CONFIG, {"file": sha(candidate), "mode": stat.S_IMODE((project/CONFIG).stat().st_mode)})
    prospective=[HOME+"/bin/"+TARGET_VERSION+"/"+name for name in manager]
    prospective += [HOME+"/bin/release-verifier/"+TARGET_VERSION+"/git_distribution.py",CONFIG]
    pilot.check_git_attrs(project,prospective);pilot.check_git_attrs(project,prospective,cached=True)
    need(all(a["before"] is not None for a in actions[:2]+actions[-1:]) and
         all(a["before"] is None for a in actions[2:5]), "Affected path collision or missing source")
    need(snapshot(project) == before == snapshot(backup) == snapshot(rehearsal),
         "State changed during planning")
    plan = {"scope": SCOPE, "project": str(project), "control": str(control),
            "rootIdentity": _identity(project), "controlIdentity": _identity(control),
            "backup": str(backup), "rehearsal": str(rehearsal), "sourceStore": str(source_store),
            "targetStore": str(target_store), "verifier": str(verifier),
            "source": source, "target": target, "transition": review,
            "beforeDigest": pilot.digest(before), "sourceReady": ready, "sourceIndex": index,
            "actions": actions, "personal": "preserve", "stageShared": False,
            "gitState": git_state.inspect(project),
            "gitHead": pilot.git_bytes(project, "rev-parse", "HEAD").decode().strip()}
    return {**plan, "planDigest": pilot.digest(plan)}


def outside(data, actions):
    return {n:v for n,v in data.items() if not any(
        n.rstrip("/") == a["path"] or n.startswith(a["path"]+"/") for a in actions)}


def journal(control, plan, phase, **extra):
    j = {"plan": plan, "phase": phase, **extra}
    pilot.tx_json(control/"journal.json", {**j, "journalDigest": pilot.digest(j)})


def move(src, dst):
    pilot.safe_chain(src); pilot.safe_chain(dst)
    need(src.exists() and not dst.exists() and dst.parent.is_dir(), "Transaction path collision")
    rename_noreplace(src, dst)
    pilot.sync_directory(src.parent); pilot.sync_directory(dst.parent)


def marker_bytes(plan):
    return pilot.canonical({"scope": SCOPE, "planDigest": plan["planDigest"], "control": plan["control"]})


def check_marker(project, plan):
    need(pilot.bounded_bytes(project/MARKER, 65536) == marker_bytes(plan), "Foreign or invalid marker")


def stage(control, project, plan):
    raw, manager, _ = release_pair(project, plan["source"], Path(plan["sourceStore"]),
                                   plan["target"], Path(plan["targetStore"]), Path(plan["verifier"]))
    (control/"stage").mkdir(mode=0o777 if os.name=="nt" else 0o700)
    (control/"retired").mkdir(mode=0o777 if os.name=="nt" else 0o700)
    write_tree(control/"stage/2", manager)
    write_tree(control/"stage/3", {"git_distribution.py": raw})
    shutil.copytree(plan["targetStore"], control/"stage/4", symlinks=False)
    sync_tree(control/"stage/4")
    current = pilot.read_json(project/CONFIG)
    p = control/"stage/5"
    with p.open("xb") as f:
        if os.name!="nt":os.fchmod(f.fileno(),plan["actions"][5]["after"]["mode"])
        f.write(pilot.canonical({**current, "manager": plan["target"]}))
        f.flush(); os.fsync(f.fileno())
    if os.name=="nt":
        windows_backup.claim_created(control/"stage")
        setup_backup.preserve_policy_security(project/CONFIG,control/"stage/5")
    for i,a in enumerate(plan["actions"]):
        need(stamp(control/"stage"/str(i))==a["after"],"Staging bytes differ")
    pilot.sync_directory(control/"stage")


def verify_live(project, plan, *, old, marker):
    if marker:
        check_marker(project, plan)
    else:
        pilot.safe_chain(project/MARKER)
        need(not (project/MARKER).exists(), "Unexpected pending marker")
    before = snapshot(Path(plan["backup"]))
    need(pilot.digest(before) == plan["beforeDigest"] and
         snapshot(Path(plan["rehearsal"])) == before, "Backup evidence drift")
    current = snapshot(project, marker=marker)
    if os.name=="nt":
        if old:need(current==before,"Native rollback did not restore full original tree")
        else:
            for key in ("security","attributes","mode"):
                need(current[CONFIG][key]==before[CONFIG][key],"Shared config security/attributes changed")
    need(outside(current, plan["actions"]) == outside(before, plan["actions"]),
         "Unrelated Project bytes or modes changed")
    for a in plan["actions"]:
        need(stamp(project/a["path"]) == a["before" if old else "after"],
             "Actual affected-state mismatch")
    pin = plan["source" if old else "target"]
    store = Path(plan["sourceStore"]) if old else project/NEW_STORE
    snap = verify_shared_baseline(project, approved=pin, store=store)
    need(all(snap[k] == plan["sourceReady"][k] for k in (
        "components", "domains", "activation", "activationSha256", "manifestSha256", "lockSha256")),
        "Installed components or personal state changed")
    locked = pilot.read_json(project/".framework/installed"/pilot.LOCK)
    trust = [(store,a) for a in [pin["registrySha256"], *pin["historicalRegistrySha256"]]]
    need(_context(project, locked["components"]["core"], trust) == plan["sourceReady"]["contextGate"],
         "Project Context differs")
    git_state.verify(project,plan["gitState"],allowed=tuple(a["path"] for a in plan["actions"])+(MARKER,),staged=False)
    _git_policy(project)
    profiles(project, snap["domains"])
    return snap


def apply(plan, *, approved_digest):
    need(plan["scope"] == SCOPE and plan["planDigest"] == approved_digest ==
         pilot.digest({k:v for k,v in plan.items() if k!="planDigest"}), "Exact approval digest required")
    project, control = map(Path, (plan["project"], plan["control"]))
    opts = {k:plan[k] for k in ("source","target","verifier")}
    opts.update(source_store=plan["sourceStore"], target_store=plan["targetStore"])
    need(make_plan(project,control,plan["backup"],plan["rehearsal"],**opts) == plan, "Stale plan")
    # Quiescent Project required; external lock and marker block cooperating operators.
    with (control/"writer.lock").open("xb") as f:
        f.write(b"1"); f.flush(); os.fsync(f.fileno())
    with pilot.transaction_lock(control):
        journal(control, plan, "staging")
        stage(control,project,plan)
        need(pilot.digest(snapshot(project)) == plan["beforeDigest"], "Source changed before mutation")
        need(all(stamp(project/a["path"]) == a["before"] for a in plan["actions"]),
             "Affected state changed before mutation")
        with (project/MARKER).open("xb") as f:
            f.write(marker_bytes(plan)); f.flush(); os.fsync(f.fileno())
        pilot.sync_directory(project)
        for i,a in enumerate(plan["actions"]):
            check_marker(project,plan)
            journal(control,plan,"applying",step=i)
            path=project/a["path"]
            need(stamp(path)==a["before"],"Affected path drift")
            if a["before"] is not None:
                move(path,control/"retired"/str(i))
            if a["after"] is not None:
                move(control/"stage"/str(i),path)
            need(stamp(path)==a["after"],"Affected path readback differs")
            journal(control,plan,"applied-step",step=i)
        verify_live(project,plan,old=False,marker=True)
        journal(control,plan,"verified")
        check_marker(project,plan)
        (project/MARKER).unlink();pilot.sync_directory(project)
        ready=readiness(project,approved=plan["target"],store=project/NEW_STORE)
        journal(control,plan,"completed")
        return {"result":"manager-upgrade-verified", "managerVersion":ready["managerVersion"],
                "activation":ready["activation"], "lockSha256":ready["lockSha256"],
                "store":str(project/NEW_STORE), "gitIndex":"separate-staging-required"}


def read_journal(control):
    j=pilot.read_json(control/"journal.json")
    need(j["journalDigest"]==pilot.digest({k:v for k,v in j.items() if k!="journalDigest"}),
         "Journal digest differs")
    p=j["plan"]
    need(p["scope"]==SCOPE and p["planDigest"]==pilot.digest({k:v for k,v in p.items() if k!="planDigest"}),
         "Journal plan digest differs")
    need(p["control"]==str(control) and _identity(control)==p["controlIdentity"] and
         _identity(Path(p["project"]))==p["rootIdentity"], "Journal roles differ")
    return j


def recovery_plan(control):
    control=private(control);j=read_journal(control);p=j["plan"];project=Path(p["project"])
    need(j["phase"] not in ("completed","rolled-back"),"Terminal transaction; no implicit downgrade")
    # If interrupted after the final marker removal, only reconcile a verified
    # final state. Never reinterpret a completed upgrade as a downgrade.
    pilot.safe_chain(project/MARKER)
    if not (project/MARKER).exists():
        need(j["phase"] in ("verified","rollback-verified"),
             "No owned marker and no verified final checkpoint")
        old=j["phase"]=="rollback-verified"
        verify_live(project,p,old=old,marker=False)
        ready=readiness(project,approved=p["source"] if old else p["target"],
                        store=Path(p["sourceStore"]) if old else project/NEW_STORE)
        if old:
            shared_git_check(project,approved=p["source"],store=Path(p["sourceStore"]))
        q={"scope":SCOPE,"control":str(control),"planDigest":p["planDigest"],
           "journalDigest":j["journalDigest"],"states":[],
           "action":"finalize-rollback" if old else "finalize-upgrade"}
        return {**q,"recoveryDigest":pilot.digest(q)}
    check_marker(project,p)
    before=snapshot(Path(p["backup"]))
    need(pilot.digest(before)==p["beforeDigest"] and snapshot(Path(p["rehearsal"]))==before,
         "Backup evidence drift")
    need(outside(snapshot(project,marker=True),p["actions"])==outside(before,p["actions"]),
         "Unrelated Project state drift")
    states=[]
    for i,a in enumerate(p["actions"]):
        live=stamp(project/a["path"]);retired=stamp(control/"retired"/str(i));staged=stamp(control/"stage"/str(i))
        discarded=stamp(control/"discarded"/str(i))
        # Each forward and reverse rename has an exact recognized checkpoint.
        possibilities=[(a["before"],None,a["after"],None),
                       (None,a["before"],a["after"],None),
                       (a["after"],a["before"],None,None),
                       (None,a["before"],None,a["after"]),
                       (a["before"],None,None,a["after"])]
        if a["after"] is None:
            possibilities.append((a["before"],None,None,None))
        need((live,retired,staged,discarded) in possibilities,
             "Unknown affected state; preserve evidence")
        record={"live":live,"retired":retired,"staged":staged,"discarded":discarded}
        if os.name=="nt":
            paths={"live":project/a["path"],"retired":control/"retired"/str(i),
                   "staged":control/"stage"/str(i),"discarded":control/"discarded"/str(i)}
            original=windows_backup.native_stamp(Path(p["backup"])/a["path"])
            record["nativeSecurity"]={}
            for label,path in paths.items():
                native=windows_backup.native_stamp(path)
                if record[label]==a["before"] and a["before"] is not None:
                    need(native==original,"Retained original native security differs")
                record["nativeSecurity"][label]=pilot.digest(native)
        states.append(record)
    q={"scope":SCOPE,"control":str(control),"planDigest":p["planDigest"],
       "journalDigest":j["journalDigest"],"states":states,"action":"rollback"}
    return {**q,"recoveryDigest":pilot.digest(q)}


def rollback(q, *, approved_digest):
    control=private(q["control"])
    need(q["recoveryDigest"]==approved_digest and recovery_plan(control)==q,"Stale recovery approval")
    with pilot.transaction_lock(control):
        need(recovery_plan(control)==q,"Recovery state changed")
        j=read_journal(control);p=j["plan"];project=Path(p["project"])
        if q["action"] in ("finalize-rollback","finalize-upgrade"):
            old=q["action"]=="finalize-rollback"
            journal(control,p,"rolled-back" if old else "completed")
            return {"result":q["action"]+"-verified",
                    "managerVersion":(p["source"] if old else p["target"])["version"]}
        need(q["action"]=="rollback","Unsupported recovery action")
        discarded=control/"discarded"
        discarded.mkdir(mode=0o777 if os.name=="nt" else 0o700,exist_ok=True)
        for i in reversed(range(len(p["actions"]))):
            a=p["actions"][i];live=project/a["path"];retired=control/"retired"/str(i)
            journal(control,p,"rolling-back",step=i)
            if stamp(live)==a["after"] and a["after"] is not None and a["after"]!=a["before"]:
                move(live,discarded/str(i))
            if stamp(retired)==a["before"] and a["before"] is not None:
                move(retired,live)
            need(stamp(live)==a["before"],"Rollback state differs")
        verify_live(project,p,old=True,marker=True)
        journal(control,p,"rollback-verified")
        check_marker(project,p)
        (project/MARKER).unlink();pilot.sync_directory(project)
        ready=readiness(project,approved=p["source"],store=Path(p["sourceStore"]))
        shared_git_check(project,approved=p["source"],store=Path(p["sourceStore"]))
        journal(control,p,"rolled-back")
        return {"result":"manager-upgrade-rolled-back","managerVersion":ready["managerVersion"]}
