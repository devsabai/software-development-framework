"""Bounded one-approval installation candidate; not an admitted release CLI.

Run only from separately reviewed source with authenticated exact Manager
helpers. Existing fresh Project roots only. No migration, repair, deployment,
implicit Git staging, or privilege escalation. Retain interruption evidence.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat

import pilot
import node_inventory
import git_state
import setup_backup
import adoption_review
from platform_profile import flush_staged_file
import fresh_setup
from platform_operations import rename_noreplace
from layout_transaction import _admit, _stage, _identity, _git_policy
from shared_installation import verify_operator
from shared_workflow import readiness, personal_plan, apply_personal, shared_git_check

SCOPE = "existing-fresh-project-candidate-v1"
MARKER = ".project-context-operation"
PENDING = ".framework/manager/plans/ins-in-progress.json"
POLICIES = (".gitignore", ".gitattributes")
DOMAINS = {"project-management", "requirement-engineering"}
TARGETS = {"core": "0.3.1", "project-management": "0.1.3",
           "requirement-engineering": "0.1.3", "document-publishing": "0.12.0"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def regular(path):
    pilot.safe_chain(path)
    return pilot.bounded_bytes(path, 2 * 1024 * 1024) if path.exists() else None


def snapshot(project):
    # Strict regular-only inventory, with the already admitted narrow Node
    # exception. Unlike migration inventory, do not exclude workspace files.
    return node_inventory.tree(project, allow_node=True)


def roots(project, control, docs, store, verifier):
    project, control, docs, store, verifier = map(pilot.absolute,
                                                  (project, control, docs, store, verifier))
    pilot.require(project.is_dir() and control.is_dir(), "Existing target and empty control required")
    pilot.require(project != control and project not in control.parents and control not in project.parents,
                  "Disjoint external control required")
    for p in (docs, store, verifier):
        pilot.require(p != project and project not in p.parents and p not in project.parents and
                      p != control and control not in p.parents and p not in control.parents,
                      "External input roles must be disjoint from target and control")
    pilot.require(project.stat().st_dev == control.stat().st_dev, "Same-filesystem control required")
    pilot.require(not any(control.iterdir()), "Control contains pending evidence; stop")
    pilot.require(not (project / "candidates/mfm").exists(), "Development source target excluded")
    names = {n.name.casefold() for n in project.iterdir()}
    pilot.require(not names & {".framework", ".framework-manager", ".workspace",
                               MARKER, "agents.md"},
                  "Existing Framework, workspace, instructions or recovery requires separate review")
    pilot.require(not any(n.startswith(".pc-marker-") for n in names), "Pending Context operation")
    # Existing Git repositories must have a committed, verified-safe exact root.
    is_git = pilot.git_root(project)
    if is_git:
        pilot.require((project / ".git").is_dir(), "Worktree or external Git metadata requires review")
        git_state.inspect(project,adoption=True)
    return project, control, docs, store, verifier, is_git


def inputs(project, docs, mode, selection, enabled, approved, store, verifier, stage_policies=(), stage_context=()):
    pilot.require(mode in ("context-only", "framework"), "Explicit mode required")
    pilot.require(isinstance(enabled, list) and all(isinstance(x, str) for x in enabled)
                  and len(set(enabled)) == len(enabled), "Explicit unique personal selection required")
    if mode == "context-only":
        pilot.require(selection is None and enabled == [], "Context-only has no modules")
    else:
        pilot.require(isinstance(selection, dict) and "core" in selection and
                      set(selection) <= set(TARGETS), "Explicit compatible shared selection required")
        for cid, pin in selection.items():
            pilot.require(pin == {"version": TARGETS[cid], "registrySha256": approved["registrySha256"]},
                          "Only reviewed V4 component identities admitted")
        pilot.require(set(enabled) <= set(selection) & DOMAINS, "Personal modules must be installed Domains")
    raw, payloads, count = fresh_setup._load_verified(verifier, approved, store)
    documents = fresh_setup._documents(docs)
    context = project / "project-context"
    pilot.safe_chain(context)
    existing = context.exists()
    if existing:pilot.require(context.is_dir(),"Invalid Context root")
    validator = pilot.trusted_helper("context_validator")
    ops = pilot.trusted_helper("context_operations")
    api = pilot.trusted_helper("context_trust")
    snap = ops.validate_local_documents(validator, *[documents[n] for n in fresh_setup.CONTEXT_NAMES])
    trust = [(store, h) for h in [approved["registrySha256"], *approved["historicalRegistrySha256"]]]
    origin = snap["contract"]["origin"]
    comps = None
    if mode == "framework":
        comps = _admit({"trust": trust, "payloads": payloads}, selection)
        core = comps["core"]
        check = api.verify_context(pilot, snap, trust, core["version"], core["release"]["registrySha256"])
        pilot.require(check["targetCoreRelease"] == core["release"], "Context target identity differs")
    else:
        api.verify_context(pilot, snap, trust, origin["coreVersion"], origin["registrySha256"])
    additions={".gitignore":(fresh_setup.HERE/"shared_installation_gitignore.txt").read_bytes(),
               ".gitattributes":b".framework/** -text !eol\n"}
    state=git_state.inspect(project,adoption=True) if pilot.git_root(project) else None
    # snap was authenticated above, including Core origin/target release.
    review=adoption_review.review(project,documents=documents,additions=additions,
                validate_context=lambda candidate:candidate==documents,git_state=state,
                stage_policies=stage_policies,stage_context=stage_context)
    policy={name:adoption_review.policy_bytes(regular(project/name),addition)
            for name,addition in additions.items()}
    return raw,payloads,count,documents,comps,existing,policy,review


def plan(project, control, *, mode, approved, store, verifier, docs, selection, enabled, backup, rehearsal, stage_shared=False, stage_policies=(), stage_context=()):
    project, control, docs, store, verifier, is_git = roots(project, control, docs, store, verifier)
    pilot.require(type(stage_shared) is bool and (not stage_shared or is_git),
                  "Explicit Git staging choice required")
    pilot.require(stage_shared or not (stage_policies or stage_context),
                  "Policy/Context staging requires explicit shared staging")
    evidence = setup_backup.verify(project, control, backup, rehearsal)
    before = snapshot(project)
    modes = {n:stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode) for n in before}
    raw,payloads,count,documents,comps,existing,policy,review = inputs(
        project,docs,mode,selection,enabled,approved,store,verifier,stage_policies,stage_context)
    ver=approved["version"]
    managed=[".framework/manager/bin/"+ver+"/"+x for x in payloads["manager",ver]]
    managed+=[".framework/manager/bin/release-verifier/"+ver+"/git_distribution.py",
              ".framework/project-config.json"]
    if comps is not None:
        managed+=[".framework/installed/"+pilot.MANIFEST,".framework/installed/"+pilot.LOCK]
        for cid,entry in comps.items():
            root=pilot.payload_root(project/".framework/installed",cid).relative_to(project).as_posix()
            managed += [root+"/"+x for x in entry["files"]]
    planned=managed+list(POLICIES)+["project-context/"+x for x in documents]
    if comps is not None:planned.append("AGENTS.md")
    handoff={**policy,**{"project-context/"+n:b for n,b in documents.items()}}
    if comps is not None:handoff["AGENTS.md"]=fresh_setup.AGENT
    staging=list(stage_policies)+list(stage_context)+managed+(["AGENTS.md"] if comps is not None else [])
    setup_backup.check_policy_effect(rehearsal,policy,evidence["gitState"],
            planned=planned,staging=staging if stage_shared else [],handoff=handoff)
    p = {"schemaVersion":"0.1.0","scope":SCOPE,"rootIdentity":_identity(project),
         "controlIdentity":_identity(control),"project":str(project),"control":str(control),
         "mode":mode,"operator":approved,"store":str(store),"verifier":str(verifier),"docs":str(docs),
         "selection":selection,"enabledModules":sorted(enabled),"stageShared":stage_shared,
         "stagePolicies":sorted(stage_policies),"stageContext":sorted(stage_context),"adoptionReview":review,
         "git":is_git,"gitHead":pilot.git_bytes(project,"rev-parse","HEAD").decode().strip() if is_git else None,
         "backupEvidence":evidence,"before":before,"beforeModes":modes,"contextAction":"reuse" if existing else "create",
         "contextFiles":{n:sha(b) for n,b in documents.items()},
         "policyFiles":{n:sha(b) for n,b in policy.items()},"components":comps,
         "distributionFiles":count,"automaticCommit":False,"automaticPush":False}
    pilot.require(snapshot(project)==before, "Project changed during planning")
    return {**p,"planDigest":pilot.digest(p)}


def write(path, data):
    absent=[parent for parent in path.parents if not parent.exists()]
    path.parent.mkdir(parents=True,exist_ok=True)
    pilot.safe_chain(path)
    with path.open("xb") as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    if os.name=="nt":
        import windows_backup
        if absent:windows_backup.claim_created(absent[-1])
        else:windows_backup.claim_created(path)
    pilot.sync_directory(path.parent)


def journal(control, p, phase, **details):
    body={"plan":p,"phase":phase,**details}
    pilot.durable(control/"journal.json",pilot.canonical({**body,"journalDigest":pilot.digest(body)})+b"\n")


def apply(p, *, approved_digest):
    pilot.require(approved_digest == p["planDigest"] and
                  pilot.digest({k:v for k,v in p.items() if k!="planDigest"})==approved_digest,
                  "Exact bounded setup approval required")
    project,control=Path(p["project"]),Path(p["control"])
    options={k:p[k] for k in ("mode","store","verifier","docs","selection")}
    options.update(approved=p["operator"],enabled=p["enabledModules"],stage_shared=p["stageShared"],
                   backup=p["backupEvidence"]["backup"],rehearsal=p["backupEvidence"]["rehearsal"],
                   stage_policies=p["stagePolicies"],stage_context=p["stageContext"])
    pilot.require(plan(project,control,**options)==p, "Stale or changed setup plan")
    raw,payloads,_,docs,comps,existing,policy,review=inputs(project,Path(p["docs"]),p["mode"],
        p["selection"],p["enabledModules"],p["operator"],Path(p["store"]),Path(p["verifier"]),
        p["stagePolicies"],p["stageContext"])
    pilot.require(review==p["adoptionReview"],"Adoption review drift")
    # Exclusive external control lock; no other writer or hostile process is
    # supported. Retain all evidence on failure, never auto-delete/rollback.
    write(control/"writer.lock",b"one-approval setup\n")
    journal(control,p,"staging")
    shadow=control/"candidate";shadow.mkdir()
    home=shadow/".framework/manager";ver=p["operator"]["version"]
    for n,b in payloads["manager",ver].items():write(home/"bin"/ver/n,b)
    write(home/"bin/release-verifier"/ver/"git_distribution.py",raw)
    source=Path(p["store"]);store=home/"releases/fixture"
    shutil.copytree(source/"repository",store/"repository",symlinks=True)
    write(store/"git-pin.json",pilot.bounded_bytes(source/"git-pin.json",4096))
    config={"schemaVersion":"0.1.0","installationStrategy":"tracked","manager":p["operator"],
            "activationPolicy":{"scope":"workspace","defaultEnabled":False,"allowPersonalActivation":True}}
    write(shadow/".framework/project-config.json",pilot.canonical(config))
    for n,b in docs.items():write(shadow/"project-context"/n,b)
    for n,b in policy.items():
        write(shadow/n,b)
        old=regular(project/n)
        if old is not None:
            write(control/"before"/n,old)
            os.chmod(control/"before"/n,p["beforeModes"][n])
            pilot.require(sha((control/"before"/n).read_bytes())==p["before"][n],
                          "Affected policy backup differs")
    op=verify_operator(shadow,approved=p["operator"],store=store)
    if comps is not None:
        _stage(shadow/".framework/installed",comps,op["payloads"])
        write(shadow/"AGENTS.md",fresh_setup.AGENT)
        pilot.require(readiness(shadow,approved=p["operator"],store=store)["activation"]["state"]=="setup-required",
                      "Unexpected staged activation")
    for folder,_,files in os.walk(shadow,topdown=False,followlinks=False):
        for n in files:
            f=Path(folder)/n;pilot.safe_chain(f)
            flush_staged_file(f)
        pilot.sync_directory(Path(folder))
    pilot.require(snapshot(project)==p["before"] and _identity(project)==p["rootIdentity"] and
                  all(stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)==v for n,v in p["beforeModes"].items()),
                  "Target drift before mutation")
    pilot.require(all(sha(b)==p["policyFiles"][n] for n,b in policy.items()),"Policy drift")
    pilot.require(all(sha(b)==p["contextFiles"][n] for n,b in docs.items()),"Context drift")
    if p["git"]:
        pilot.require(git_state.inspect(project,adoption=True)==p["backupEvidence"]["gitState"], "Git state changed before mutation")
    if os.name=="nt":
        import windows_backup
        windows_backup.claim_created(shadow)
    # Stage the persistent gate before exposing managed bytes. The installed
    # operator refuses use while this marker exists; internal exact setup is
    # allowed to finish and removes it only after completed journal readback.
    write(shadow/PENDING,pilot.canonical({"planDigest":approved_digest,"control":str(control)}))
    journal(control,p,"prepared")
    write(project/MARKER,pilot.canonical({"scope":SCOPE,"planDigest":approved_digest,"control":str(control)}))
    journal(control,p,"applying")
    for n in [".framework", *([] if existing else ["project-context"]),
              *(["AGENTS.md"] if comps is not None else [])]:
        rename_noreplace(shadow/n,project/n);pilot.sync_directory(project)
    if existing:
        for name,r in review["context"].items():
            if r["action"]=="add":
                rename_noreplace(shadow/"project-context"/name,project/"project-context"/name)
                pilot.sync_directory(project/"project-context")
    for n,b in policy.items():
        old=regular(project/n)
        expected=p["before"].get(n)
        pilot.require((sha(old) if old is not None else None)==expected,"Git policy drift")
        if old is None:rename_noreplace(shadow/n,project/n)
        elif old!=b:
            # Set original permissions before atomic replacement.
            replacement=control/("replacement-"+n[1:])
            write(replacement,b);os.chmod(replacement,p["beforeModes"][n])
            setup_backup.preserve_policy_security(project/n,replacement)
            flush_staged_file(replacement)
            pilot.require(regular(project/n)==old,"Git policy drift")
            if os.name=="nt":
                from platform_profile import windows_move
                windows_move(replacement,project/n,replace=True)
            else:os.replace(replacement,project/n)
            pilot.sync_directory(project);pilot.sync_directory(control)
    live_store=project/".framework/manager/releases/fixture"
    verify_operator(project,approved=p["operator"],store=live_store)
    _git_policy(project)
    pilot.require(all(sha(regular(project/"project-context"/n))==h
                      for n,h in p["contextFiles"].items()),"Context readback differs")
    pilot.require(all(sha(regular(project/n))==h for n,h in p["policyFiles"].items()),
                  "Git policy readback differs")
    # The shared phase is verified before exposing the activation transaction.
    # The marker is ours and exact; never clear an unknown marker.
    marker=project/MARKER
    pilot.require(marker.read_bytes()==pilot.canonical({"scope":SCOPE,"planDigest":approved_digest,"control":str(control)}),
                  "Operation marker drift")
    current=snapshot(project)
    allowed={".framework/",MARKER,*POLICIES}
    if not existing:allowed.add("project-context/")
    else:allowed.update("project-context/"+n for n,r in review["context"].items() if r["action"]=="add")
    if comps is not None:allowed.add("AGENTS.md")
    def retained(inv):
        return {n:v for n,v in inv.items() if not any(n==a or (a.endswith("/") and n.startswith(a)) for a in allowed)}
    pilot.require(retained(current)==retained(p["before"]),"Unrelated Project bytes changed")
    journal(control,p,"shared-published")
    marker.unlink();pilot.sync_directory(project)
    ready=None;personal=None;git_check=None
    if comps is not None:
        ready=readiness(project,approved=p["operator"],store=live_store)
        pp=personal_plan(project,approved=p["operator"],store=live_store,selected=p["enabledModules"])
        write(control/"personal-plan.json",pilot.canonical(pp))
        personal=apply_personal(project,pp,approved_digest=pp["planDigest"])
        ready=readiness(project,approved=p["operator"],store=live_store)
        pilot.require(ready["activation"]["enabled"]==p["enabledModules"],"Personal readback differs")
    # Final non-Git data preservation check after personal activation.
    def final_retained(inv):
        return {n:v for n,v in retained(inv).items()
                if not n.startswith(".workspace/")}
    pilot.require(final_retained(snapshot(project))==final_retained(p["before"]),
                  "Unrelated bytes changed during personal setup")
    if p["stageShared"]:
        # Do not run user-configured clean filters or normalize shared bytes.
        managed=[n for n,v in snapshot(project).items()
                 if n.startswith(".framework/") and v!="directory"
                 and not n.startswith((".framework/manager/releases/",
                                        ".framework/manager/recovery/",
                                        ".framework/manager/plans/"))]
        pilot.check_git_attrs(project,sorted(managed))
        expected=sorted(n for n,v in snapshot(project).items() if v!="directory"
                        and (n in p["stagePolicies"] or n=="AGENTS.md" or n in p["stageContext"]))
        attrs=pilot.git_bytes(project,"check-attr","-z","filter","working-tree-encoding","ident","--",*expected).split(b"\0")
        pilot.require(attrs[-1]==b"" and len(attrs[:-1])==len(expected)*9 and
                      all(attrs[i] in (b"unspecified",b"unset") for i in range(2,len(attrs)-1,3)),
                      "Unsafe Git transformation on handoff files")
        # Explicit files only, never a broad directory add or ignored runtime.
        requested=sorted(set(managed+expected))
        git_state.verify(project,p["backupEvidence"]["gitState"],allowed=tuple(allowed)+(".workspace",),staged=False)
        pilot.git_bytes(project,"-c","core.hooksPath="+os.devnull,"add","--",*requested)
        checked_state=git_state.verify(project,p["backupEvidence"]["gitState"],allowed=tuple(set(requested)|allowed),staged=True)
        pilot.require({n:v for n,v in checked_state["index"].items() if n not in requested}==
                      {n:v for n,v in p["backupEvidence"]["gitState"]["index"].items() if n not in requested},
                      "Unapproved index entry changed")
        index=pilot.git_records(project)
        for n in requested:
            pilot.require(n in index and index[n][0] in ("100644","100755") and
                          sha(pilot.git_bytes(project,"cat-file","blob",index[n][1]))==pilot.file_hash(project/n),
                          "Staged file differs: "+n)
        if comps is None:
            git_check={"result":"context-only-index-verified","files":len(requested)}

        if comps is not None:git_check=shared_git_check(project,approved=p["operator"],store=live_store)
    if p["git"]:
        git_state.verify(project,p["backupEvidence"]["gitState"],allowed=tuple(set(requested)|allowed) if p["stageShared"] else tuple(allowed)+(".workspace",),staged=p["stageShared"])
        pilot.require(pilot.git_bytes(project,"rev-parse","HEAD").decode().strip()==p["gitHead"],
                      "Git HEAD changed")
    final=snapshot(project)
    if p["git"]:
        git_before={n:v for n,v in p["before"].items() if n.startswith(".git/") and n!=".git/index"}
        pilot.require(all(final.get(n)==v and
                      stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)==p["beforeModes"][n]
                      for n,v in git_before.items()),"Original Git metadata or LFS objects changed")
        new_meta={n for n in final if n.startswith(".git/") and n not in p["before"]}
        pilot.require(not new_meta or (p["stageShared"] and
                      all(n.startswith(".git/objects/") for n in new_meta)),
                      "Unexpected Git metadata added")
    def nongit(inv):
        return {n:v for n,v in final_retained(inv).items() if not n.startswith(".git/")}
    pilot.require(nongit(final)==nongit(p["before"]),"Unrelated Project data changed after staging")
    pilot.require(all(stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)==p["beforeModes"][n]
                      for n in nongit(p["before"])),"Preserved file mode changed")
    pilot.require(all(stat.S_IMODE((project/n).lstat().st_mode)==p["beforeModes"][n]
                      for n in POLICIES if n in p["beforeModes"]),"Policy mode changed")
    if os.name=="nt":
        import windows_backup
        windows_backup.claim_created(project/".framework")
        if (project/".workspace").exists():windows_backup.claim_created(project/".workspace")
    setup_backup.verify_retained_security(project,Path(p["backupEvidence"]["backup"]),
                       allowed=(".git/index",) if p["stageShared"] else ())
    journal(control,p,"completed",activation=personal,gitCheck=git_check)
    pending=project/PENDING
    pilot.require(regular(pending)==pilot.canonical({"planDigest":approved_digest,"control":str(control)}),
                  "Setup completion marker differs")
    pending.unlink();pilot.sync_directory(pending.parent)
    return {"result":"candidate-installation-verified","mode":p["mode"],"scope":SCOPE,
            "planDigest":approved_digest,"activation":None if ready is None else ready["activation"],
            "gitCheck":git_check,"gitStage":"staged" if p["stageShared"] else "not-requested",
            "commit":False,"push":False}
