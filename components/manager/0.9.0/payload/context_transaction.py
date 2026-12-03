"""Standalone Context transaction prototype for disposable source tests.

External recovery store and exact approvals, shared marker with managed
operations. Never remove unrelated Project data.
"""
from contextlib import contextmanager
import os
from pathlib import Path
import re
import stat
import uuid


PHASES = {"staging", "prepared", "applying", "verified", "committed",
          "rolling-back", "rolled-back", "aborted"}
OP_ID = re.compile(r"[a-f0-9]{32}")


def create_file(engine, path, data):
    engine.safe_chain(path)
    with path.open("xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    engine.sync_directory(path.parent)
    engine.require(path.read_bytes() == data, "PC-E09: Exclusive write readback failed")


@contextmanager
def store_lock(engine, v, ops, project, store, create):
    slot = ops.project_store(engine, v, project, store)
    if create:
        try:
            slot.mkdir()
            engine.sync_directory(store)
        except FileExistsError:
            pass
    engine.require(stat.S_ISDIR(v.safe_stat(slot).st_mode), "PC-E09: Unsafe recovery slot")
    lock = slot/"writer.lock"
    if create:
        try:
            create_file(engine, lock, b"1")
        except FileExistsError:
            pass
    info = v.safe_stat(lock)
    engine.require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                   and info.st_size == 1 and lock.read_bytes() == b"1",
                   "PC-E09: Invalid recovery lock")
    with engine.transaction_lock(slot):
        yield slot


def checkpoint(engine, tx, journal, phase):
    engine.require(phase in PHASES, "PC-E09: Unknown Context phase")
    journal["phase"] = phase
    journal["journalDigest"] = engine.digest(
        {k:v for k,v in journal.items() if k!="journalDigest"})
    engine.tx_json(tx/"journal.json", journal)


def marker_bytes(engine, j):
    return engine.canonical({"formatVersion":"0.1.0", "operationId":j["operationId"],
                             "planDigest":j["plan"]["planDigest"],
                             "project":j["plan"]["project"],
                             "recoveryStore":j["plan"]["recoveryStore"]})+b"\n"


def marker_paths(ops, project, j):
    return project/ops.MARKER, project/(".pc-marker-"+j["operationId"]+".tmp")


def exact_marker(engine, v, path, expected):
    info = v.safe_stat(path)
    engine.require(stat.S_ISREG(info.st_mode) and info.st_size == len(expected)
                   and info.st_nlink in (1,2) and path.read_bytes() == expected,
                   "PC-E09: Context marker conflict")
    return info


def marker_state(engine, v, ops, project, j):
    marker, temp = marker_paths(ops,project,j)
    expected = marker_bytes(engine,j)
    a = exact_marker(engine,v,marker,expected) if ops.optional_child(v,project,marker.name) else None
    b = exact_marker(engine,v,temp,expected) if ops.optional_child(v,project,temp.name) else None
    if a is not None:
        engine.require(b is not None and a.st_dev==b.st_dev and a.st_ino==b.st_ino
                       and a.st_nlink==b.st_nlink==2,
                       "PC-E09: Marker ownership cannot be verified")
    elif b is not None:
        engine.require(b.st_nlink==1, "PC-E09: Marker temp has unexpected alias")
    return {"marker":a is not None,"temp":b is not None}


def publish_marker(engine, v, ops, project, j):
    marker,temp=marker_paths(ops,project,j)
    status=marker_state(engine,v,ops,project,j)
    if not status["temp"]:
        create_file(engine,temp,marker_bytes(engine,j))
    if not status["marker"]:
        os.link(temp,marker)  # exclusive, same filesystem; no unsafe fallback
        engine.sync_directory(project)
    engine.require(marker_state(engine,v,ops,project,j)=={"marker":True,"temp":True},
                   "PC-E09: Marker publication failed")


def cleanup_marker(engine, v, ops, project, j):
    engine.require(j["phase"] in ops.TERMINAL,"PC-E09: Nonterminal marker cleanup")
    marker,temp=marker_paths(ops,project,j)
    status=marker_state(engine,v,ops,project,j)
    if status["marker"]:
        marker.unlink()
        engine.sync_directory(project)
    if status["temp"]:
        exact_marker(engine,v,temp,marker_bytes(engine,j))
        temp.unlink()
        engine.sync_directory(project)


def safe_rel(v, name):
    parts=v.path_segments(name)
    if parts[0]!="project-context" or len(parts)<2 or v.protected_path(parts[1:]):
        raise ValueError("PC-E09: Journal path outside Context scope")
    if name not in v.REQUIRED and not name.endswith(".md"):
        raise ValueError("PC-E09: Unsupported journal file path")


def digest_or_absent(v,ops,project,name):
    raw,_=ops.read_optional(v,project,name,v.REQUIRED.get(name,2*1024*1024))
    return ops.sha(raw) if raw is not None else None


def read_slot(engine,v,ops,tx,folder,entry,key):
    expected=entry[key]
    if expected is None:
        engine.require(not (tx/folder/entry["slot"]).exists(),
                       "PC-E09: Unexpected backup for absent file")
        return None
    raw=v.bounded_read(tx,folder+"/"+entry["slot"],2*1024*1024,
                       allow_empty=key=="before")
    engine.require(ops.sha(raw)==expected,"PC-E09: Backup/candidate hash mismatch")
    return raw


def temp_path(project, name, j, entry):
    return (project/name).parent/(".pc-"+j["operationId"]+"-"+entry["slot"]+".tmp")


def observe_file(engine,v,ops,project,name,j,entry):
    """Recognize only an explicitly journaled temporary alias of a file."""
    path=project/name
    tmp=temp_path(project,name,j,entry)
    # Parent may be absent during staging/rollback.
    engine.safe_chain(tmp)
    if not tmp.exists():
        return {"hash":digest_or_absent(v,ops,project,name),"temp":None,"linked":False}
    info=v.safe_stat(tmp)
    engine.require(stat.S_ISREG(info.st_mode) and 0<=info.st_size<=2*1024*1024,
                   "PC-E09: Unsafe transaction temp")
    raw=tmp.read_bytes()
    h=ops.sha(raw)
    engine.require(h in {entry["before"],entry["after"]},
                   "PC-E09: Transaction temp has conflicting bytes")
    if info.st_nlink==2:
        other=v.safe_stat(path)
        engine.require(stat.S_ISREG(other.st_mode) and
                       other.st_dev==info.st_dev and other.st_ino==info.st_ino and
                       other.st_nlink==2 and path.read_bytes()==raw,
                       "PC-E09: Unexpected temporary hardlink")
        return {"hash":h,"temp":h,"linked":True}
    engine.require(info.st_nlink==1,"PC-E09: Unexpected temporary aliases")
    return {"hash":digest_or_absent(v,ops,project,name),"temp":h,"linked":False}


def publish_file(engine,v,ops,project,name,j,entry,data,before):
    path=project/name
    tmp=temp_path(project,name,j,entry)
    engine.require(digest_or_absent(v,ops,project,name)==before,
                   "PC-E07: Context changed before write")
    create_file(engine,tmp,data)
    engine.require(digest_or_absent(v,ops,project,name)==before,
                   "PC-E07: Context changed before publication")
    if before is None:
        os.link(tmp,path)
        engine.sync_directory(path.parent)
        tmp.unlink()
    else:
        os.replace(tmp,path)
    engine.sync_directory(path.parent)
    engine.require(digest_or_absent(v,ops,project,name)==ops.sha(data),
                   "PC-E09: Context write readback failed")


def rehearsal(engine,v,ops,tx,j):
    # Independent restoration copy within approved external recovery storage.
    # No actual Project file is modified for this rehearsal.
    folder=tx/"restore-rehearsal"
    folder.mkdir()
    checked={}
    for name,entry in j["files"].items():
        before=read_slot(engine,v,ops,tx,"before",entry,"before")
        read_slot(engine,v,ops,tx,"after",entry,"after")
        if before is not None:
            create_file(engine,folder/entry["slot"],before)
            engine.require(ops.sha(v.bounded_read(tx,"restore-rehearsal/"+entry["slot"],
                                                 2*1024*1024,allow_empty=True))==entry["before"],
                           "PC-E09: Restore rehearsal mismatch")
        checked[name]=entry["before"]
    return {"status":"pass","beforeHashes":checked}


def apply_context(engine,v,ops,trust_api,project,candidate,store,trust,version,approved,repair=False):
    plan,_=ops.make_context_plan(engine,v,trust_api,project,candidate,store,trust,version,repair=repair)
    engine.require(plan["planDigest"]==approved,"PC-E07: Context plan approval mismatch")
    if plan["operation"]=="context-no-op":
        return {"result":"context-no-op","plan":plan,"readiness":"not-assessed"}
    project,store=ops.directory(v,project),ops.directory(v,store)
    with store_lock(engine,v,ops,project,store,True) as slot:
        plan,staged=ops.make_context_plan(engine,v,trust_api,project,candidate,store,trust,version,repair=repair)
        engine.require(plan["planDigest"]==approved,"PC-E07: Context plan changed under lock")
        candidate_before=ops.inventory(v,ops.directory(v,candidate))
        engine.require(all(candidate_before.get(n)==data for n,data in staged.items()) and
                       all(digest_or_absent(v,ops,project,n)==ops.sha(data)
                           for n,data in candidate_before.items() if n not in staged),
                       "PC-E07: Candidate changed before journaling")
        operation=uuid.uuid4().hex
        tx=slot/operation
        tx.mkdir()
        engine.sync_directory(slot)
        files={n:{"slot":str(i),"before":e["beforeSha256"],"after":e["afterSha256"]}
               for i,(n,e) in enumerate(sorted(plan["fileChanges"].items()))}
        j={"formatVersion":"0.1.0","operationId":operation,"plan":plan,
           "files":files,"createdDirectories":[],"directoryIdentities":{},
           "creatingDirectory":None,"restoreRehearsal":None}
        checkpoint(engine,tx,j,"staging")
        # A marker remains after exceptions; never auto-approve recovery.
        publish_marker(engine,v,ops,project,j)
        engine.state(project)
        for folder in ("before","after"):
            (tx/folder).mkdir()
        for name,entry in files.items():
            old,_=ops.read_optional(v,project,name,v.REQUIRED.get(name,2*1024*1024))
            engine.require((ops.sha(old) if old is not None else None)==entry["before"],
                           "PC-E07: Context input changed")
            if old is not None:create_file(engine,tx/"before"/entry["slot"],old)
            engine.require(ops.sha(staged[name])==entry["after"],"PC-E07: Candidate changed")
            create_file(engine,tx/"after"/entry["slot"],staged[name])
        j["restoreRehearsal"]=rehearsal(engine,v,ops,tx,j)
        engine.require(ops.root_id(v,project)==plan["project"],"PC-E07: Project root changed")
        # Recheck the approved source and all required inputs, including the
        # unchanged minimum files, after the restore rehearsal.
        current_candidate=ops.inventory(v,ops.directory(v,candidate))
        engine.require(current_candidate==candidate_before and
            all(digest_or_absent(v,ops,project,n)==ops.sha(data)
                for n,data in current_candidate.items() if n not in files) and
            ops.operator_identity(engine)==plan["operatorIdentity"],
            "PC-E07: Candidate or operator changed during rehearsal")
        for name in v.REQUIRED:
            before=files[name]["before"] if name in files else plan["requiredFilesAfter"][name]
            engine.require(digest_or_absent(v,ops,project,name)==before,
                           "PC-E07: Required Context changed during rehearsal")
        approved_snapshot=ops.validate_local_documents(v,*(current_candidate[n] if n in current_candidate
            else ops.read_optional(v,project,n,v.REQUIRED[n])[0] for n in v.REQUIRED))
        trusted=trust_api.verify_context(engine,approved_snapshot,trust,version,trust[0][1])
        engine.require(trusted["requiredFiles"]==plan["requiredFilesAfter"] and
                       trusted["targetCoreRelease"]==plan["targetCoreRelease"],
                       "PC-E07: Context trust changed during rehearsal")
        for name,entry in files.items():
            engine.require(digest_or_absent(v,ops,project,name)==entry["before"],
                           "PC-E07: Context changed during rehearsal")
        checkpoint(engine,tx,j,"prepared")
        checkpoint(engine,tx,j,"applying")
        for rel in plan["createDirectories"]:
            path=project/rel
            j["creatingDirectory"]=rel
            checkpoint(engine,tx,j,"applying")
            engine.safe_chain(path)
            engine.require(ops.optional_child(v,path.parent,path.name) is None,
                           "PC-E07: Directory ownership changed")
            path.mkdir()
            engine.sync_directory(path.parent)
            j["createdDirectories"].append(rel)
            j["directoryIdentities"][rel]=ops.root_id(v,path)
            j["creatingDirectory"]=None
            checkpoint(engine,tx,j,"applying")
        for name,entry in files.items():
            data=read_slot(engine,v,ops,tx,"after",entry,"after")
            publish_file(engine,v,ops,project,name,j,entry,data,entry["before"])
        verified=ops.validate_local_minimum(v,project)
        verified=trust_api.verify_context(engine,verified,trust,version,trust[0][1])
        engine.require(verified["requiredFiles"]==plan["requiredFilesAfter"] and
                       verified["projectId"]==plan["projectId"] and
                       verified["targetCoreRelease"]==plan["targetCoreRelease"] and
                       ops.root_id(v,project)==plan["project"] and
                       all(digest_or_absent(v,ops,project,n)==e["after"]
                           for n,e in files.items()),"PC-E07: Context verification drift")
        checkpoint(engine,tx,j,"verified")
        checkpoint(engine,tx,j,"committed")
        cleanup_marker(engine,v,ops,project,j)
        return {"result":"context-verified","plan":plan,
                "journal":str(tx/"journal.json"),"readiness":"not-assessed"}


def read_journal(engine,v,ops,project,store,tx):
    engine.require(OP_ID.fullmatch(tx.name) is not None,"PC-E09: Invalid operation ID")
    engine.require(stat.S_ISDIR(v.safe_stat(tx).st_mode),"PC-E09: Unsafe journal directory")
    j=engine.parse_strict(engine.bounded_bytes(tx/"journal.json",4*1024*1024))
    engine.keys(j,("formatVersion","operationId","plan","files","createdDirectories",
                   "directoryIdentities","creatingDirectory","restoreRehearsal","phase","journalDigest"))
    engine.require(j["formatVersion"]=="0.1.0" and j["operationId"]==tx.name
                   and j["phase"] in PHASES and j["journalDigest"]==engine.digest(
                       {k:v for k,v in j.items() if k!="journalDigest"}),
                   "PC-E09: Context journal integrity mismatch")
    p=j["plan"]
    engine.keys(p,("formatVersion","operation","project","candidate","recoveryStore",
                   "operatorIdentity","targetCoreRelease","contextContract","projectId",
                   "fileChanges","requiredFilesAfter","createDirectories","trust","planDigest"),("repair",))
    engine.require(p["project"]==ops.root_id(v,project) and p["recoveryStore"]==str(store)
                   and p["operation"] in ("context-create","context-update")
                   and p["planDigest"]==engine.digest({k:v for k,v in p.items() if k!="planDigest"}),
                   "PC-E09: Context journal scope mismatch")
    engine.require(isinstance(j["files"],dict) and 0<len(j["files"])<=ops.MAX_FILES
                   and set(j["files"])==set(p["fileChanges"]),
                   "PC-E09: Invalid journal file inventory")
    for i,(name,entry) in enumerate(sorted(j["files"].items())):
        safe_rel(v,name)
        engine.keys(entry,("slot","before","after"))
        engine.require(entry["slot"]==str(i) and p["fileChanges"][name]==
                       {"beforeSha256":entry["before"],"afterSha256":entry["after"]},
                       "PC-E09: Invalid journal file identity")
        if entry["before"] is not None:engine.checked_hash(entry["before"])
        engine.checked_hash(entry["after"])
    if "repair" in p:
        engine.keys(p["repair"],("priorProjectId","priorContract","priorRequiredFiles"))
        prior=p["repair"]["priorRequiredFiles"]
        engine.require(p["operation"]=="context-update" and set(prior)==set(v.REQUIRED)
                       and all(prior[n]==(j["files"][n]["before"] if n in j["files"]
                               else p["requiredFilesAfter"][n]) for n in prior),
                       "PC-E09: Repair before-state mismatch")
    dirs=p["createDirectories"]
    engine.require(isinstance(dirs,list) and len(dirs)==len(set(dirs))
                   and isinstance(j["createdDirectories"],list)
                   and dirs[:len(j["createdDirectories"])]==j["createdDirectories"],
                   "PC-E09: Invalid directory ownership")
    engine.require(isinstance(j["directoryIdentities"],dict) and
                   set(j["directoryIdentities"])==set(j["createdDirectories"]),
                   "PC-E09: Directory identity inventory mismatch")
    for name in dirs:
        parts=v.path_segments(name)
        engine.require(parts[0]=="project-context" and
                       not v.protected_path(parts[1:]) and
                       any(n.startswith(name+"/") for n in j["files"]),
                       "PC-E09: Unsafe journal directory")
    creating=j["creatingDirectory"]
    engine.require(creating is None or
                   (len(j["createdDirectories"])<len(dirs) and
                    creating==dirs[len(j["createdDirectories"])]),
                   "PC-E09: Unknown pending directory creation")
    if j["phase"] not in ("staging","aborted"):
        engine.require(j["restoreRehearsal"]=={"status":"pass","beforeHashes":
                       {n:e["before"] for n,e in j["files"].items()}},
                       "PC-E09: Restore rehearsal evidence missing")
    return j


def find_pending(engine,v,ops,project,store,slot):
    pending=[]
    for tx in sorted(slot.iterdir()):
        if tx.name=="writer.lock":continue
        raw=engine.parse_strict(engine.bounded_bytes(tx/"journal.json",4*1024*1024))
        if raw.get("kind")=="managed":
            j=engine.trusted_helper("managed_coordination").read_outer(engine,v,ops,tx,project,store)
        else:
            j=read_journal(engine,v,ops,project,store,tx)
        _,temp=marker_paths(ops,project,j)
        # The shared marker may belong to another operation. Only inspect its
        # contents after finding the unique pending journal.
        if j["phase"] not in ops.TERMINAL or ops.optional_child(v,project,temp.name):
            engine.require(j.get("kind")!="managed","PC-E09: Managed recovery required instead")
            pending.append((tx,j))
    engine.require(len(pending)==1,"PC-E09: No unique pending Context journal")
    return pending[0]


def recovery_snapshot(engine,v,ops,project,store,slot):
    tx,j=find_pending(engine,v,ops,project,store,slot)
    engine.state(project)  # no managed transaction overlap
    markers=marker_state(engine,v,ops,project,j)
    creating=j["creatingDirectory"]
    if creating:
        engine.safe_chain(project/creating)
        engine.require(not (project/creating).exists(),
                       "PC-E09: Interrupted directory ownership uncertain")
    observed={}
    for name,entry in j["files"].items():
        observation=observe_file(engine,v,ops,project,name,j,entry)
        h=observation["hash"]
        if j["phase"] in ("staging","aborted","rolled-back"):
            engine.require(h==entry["before"] and observation["temp"] is None,
                           "PC-E09: Original Context or temporary file conflict")
        elif j["phase"]=="committed":
            engine.require(h==entry["after"],"PC-E09: Committed Context drift")
        else:
            engine.require(h in (entry["before"],entry["after"]),
                           "PC-E09: Context conflict; preserve manual changes")
        if j["phase"] not in ("staging","aborted"):
            read_slot(engine,v,ops,tx,"before",entry,"before")
            read_slot(engine,v,ops,tx,"after",entry,"after")
        observed[name]=observation
    directory_observations={}
    planned_files=set(j["files"])
    owned_directories=set(j["createdDirectories"])
    planned_temps={temp_path(project,n,j,e).relative_to(project).as_posix()
                   for n,e in j["files"].items()}
    for rel in j["createdDirectories"]:
        path=project/rel
        engine.safe_chain(path)
        if path.exists():
            engine.require(ops.root_id(v,path)==j["directoryIdentities"][rel],
                           "PC-E09: Created directory ownership conflict")
            children=sorted(p.relative_to(project).as_posix() for p in path.iterdir())
            if j["phase"]!="committed":
                engine.require(set(children)<=planned_files|owned_directories|planned_temps,
                               "PC-E09: New directory contains unrelated data")
            directory_observations[rel]=children
        else:
            directory_observations[rel]=None
    result={"project":j["plan"]["project"],"recoveryStore":str(store),
            "operationId":j["operationId"],"phase":j["phase"],
            "journalDigest":j["journalDigest"],"markers":markers,"files":observed,
            "directories":directory_observations,
            "action":"finalize" if j["phase"] in ops.TERMINAL else "rollback"}
    result["recoveryDigest"]=engine.digest(result)
    return result,tx,j


def recover_plan(engine,v,ops,project,store):
    project,store=ops.directory(v,project),ops.directory(v,store)
    ops.operation_roots(project,store,Path(__file__).resolve().parent.parent)
    with store_lock(engine,v,ops,project,store,False) as slot:
        return recovery_snapshot(engine,v,ops,project,store,slot)[0]


def recover_context(engine,v,ops,project,store,approved):
    project,store=ops.directory(v,project),ops.directory(v,store)
    ops.operation_roots(project,store,Path(__file__).resolve().parent.parent)
    with store_lock(engine,v,ops,project,store,False) as slot:
        observed,tx,j=recovery_snapshot(engine,v,ops,project,store,slot)
        engine.require(observed["recoveryDigest"]==approved,
                       "PC-E07: Recovery approval mismatch")
        publish_marker(engine,v,ops,project,j)
        engine.state(project)
        if j["phase"] not in ops.TERMINAL:
            if j["phase"]=="staging":
                checkpoint(engine,tx,j,"aborted")
            else:
                checkpoint(engine,tx,j,"rolling-back")
                for name,entry in reversed(list(j["files"].items())):
                    current=observe_file(engine,v,ops,project,name,j,entry)
                    engine.require(current==observed["files"][name],
                                   "PC-E07: Context changed since recovery approval")
                    if current["temp"] is not None:
                        tmp=temp_path(project,name,j,entry)
                        tmp.unlink()
                        engine.sync_directory(tmp.parent)
                    h=digest_or_absent(v,ops,project,name)
                    engine.require(h in (entry["before"],entry["after"]),
                                   "PC-E09: Context conflict")
                    if h==entry["before"]:continue
                    if entry["before"] is None:
                        (project/name).unlink()
                        engine.sync_directory((project/name).parent)
                    else:
                        original=read_slot(engine,v,ops,tx,"before",entry,"before")
                        publish_file(engine,v,ops,project,name,j,entry,original,h)
                for rel in reversed(j["createdDirectories"]):
                    p=project/rel
                    engine.safe_chain(p)
                    if p.exists():
                        engine.require(ops.root_id(v,p)==j["directoryIdentities"][rel],
                                       "PC-E09: Created directory ownership conflict")
                        # Never recursively remove a directory; preserve new data.
                        engine.require(not any(p.iterdir()),
                                       "PC-E09: New directory contains unrelated data")
                        p.rmdir()
                        engine.sync_directory(p.parent)
                engine.require(all(digest_or_absent(v,ops,project,n)==e["before"]
                                   for n,e in j["files"].items()),"PC-E09: Rollback mismatch")
                checkpoint(engine,tx,j,"rolled-back")
        cleanup_marker(engine,v,ops,project,j)
        return {"result":j["phase"],"journal":str(tx/"journal.json"),
                "readiness":"not-assessed"}
