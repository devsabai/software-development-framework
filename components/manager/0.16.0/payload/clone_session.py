"""Source-only clone onboarding. Exact V4 shared bytes; one personal grant.

A verified-safe committed Git clone is required. Hydrate only its ignored exact
release-store role if absent. No shared install, Git mutation or repair.
"""
import os
from pathlib import Path
import shutil
import stat
import git_state
import setup_backup

import pilot
import fresh_setup
from shared_installation import inspect_payload
from layout_transaction import _identity, _context, _git_policy, assert_idle
from shared_workflow import shared_git_check, personal_plan, apply_personal, readiness
from platform_operations import rename_noreplace
from install_session import snapshot, write, journal, sha, DOMAINS, PENDING, regular

SCOPE = "clone-personal-onboarding-candidate-v1"


def plan(project, control, *, approved, store, verifier, enabled, backup, rehearsal):
    project,control,store,verifier=map(pilot.absolute,(project,control,store,verifier))
    pilot.require(project.is_dir() and control.is_dir() and not any(control.iterdir()),
                  "Existing clone and new empty control required")
    pilot.require(all(a!=b and a not in b.parents and b not in a.parents
                      for a,b in ((project,control),(project,store),(project,verifier),
                                  (control,store),(control,verifier))),"Disjoint roles required")
    pilot.require(project.stat().st_dev==control.stat().st_dev,"Same-filesystem control required")
    pilot.require(not (project/"candidates/mfm").exists(),"Development source target excluded")
    pilot.git_root(project,required=True)
    git_state.inspect(project)
    pilot.require(not (project/".workspace").exists(),"Existing personal workspace requires separate setup review")
    assert_idle(project)
    pilot.safe_chain(project/PENDING)
    pilot.require(not (project/PENDING).exists(),"Pending INS setup requires review")
    _git_policy(project)
    evidence=setup_backup.verify(project,control,backup,rehearsal)
    before=snapshot(project)
    modes={n:stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode) for n in before}
    raw,payloads,count=fresh_setup._load_verified(verifier,approved,store)
    fw=project/".framework";ver=approved["version"]
    actual=fw/"manager/bin"/ver
    pilot.actual_tree(actual,{n:sha(b) for n,b in payloads["manager",ver].items()})
    pilot.actual_tree(fw/"manager/bin/release-verifier"/ver,{"git_distribution.py":sha(raw)})
    expected_config={"schemaVersion":"0.1.0","installationStrategy":"tracked","manager":approved,
                     "activationPolicy":{"scope":"workspace","defaultEnabled":False,"allowPersonalActivation":True}}
    pilot.require(pilot.parse_strict(pilot.bounded_bytes(fw/"project-config.json",65536))==expected_config,
                  "Shared configuration differs")
    comps,mh,lh=inspect_payload(fw/"installed")
    trust=[(store,h) for h in [approved["registrySha256"],*approved["historicalRegistrySha256"]]]
    pilot.trusted_components(comps,trust)
    _context(project,comps["core"],trust)
    pilot.require(isinstance(enabled,list) and all(isinstance(x,str) for x in enabled)
                  and len(set(enabled))==len(enabled) and set(enabled)<=set(comps)&DOMAINS,
                  "Personal modules must be explicitly selected installed Domains")
    # Admit only exact committed shared files; reject unexpected tracked roles.
    expected={".framework/project-config.json":sha(pilot.bounded_bytes(fw/"project-config.json",65536)),
              ".framework/installed/"+pilot.MANIFEST:mh,".framework/installed/"+pilot.LOCK:lh}
    for cid,entry in comps.items():
        for n,h in entry["files"].items():
            expected[(pilot.payload_root(fw/"installed",cid)/n).relative_to(project).as_posix()]=h
    for n,b in payloads["manager",ver].items():
        expected[(actual/n).relative_to(project).as_posix()]=sha(b)
    expected[".framework/manager/bin/release-verifier/"+ver+"/git_distribution.py"]=sha(raw)
    profiles=fw/"team-profiles.json"
    if profiles.exists():
        from shared_workflow import profiles as validate_profiles
        validate_profiles(project,sorted(set(comps)&DOMAINS))
        expected[".framework/team-profiles.json"]=pilot.file_hash(profiles)
    index=pilot.git_records(project)
    pilot.require({n for n in index if n.casefold().startswith(".framework/")}==set(expected),
                  "Shared index inventory differs")
    pilot.check_git_attrs(project,sorted(expected));pilot.check_git_attrs(project,sorted(expected),cached=True)
    for n,h in expected.items():
        mode,oid=index[n]
        pilot.require(mode in ("100644","100755") and sha(pilot.git_bytes(project,"cat-file","blob",oid))==h
                      and pilot.file_hash(project/n)==h,"Shared index bytes differ")
    releases=fw/"manager/releases";pilot.safe_chain(releases)
    local=releases/"fixture"
    if releases.exists():
        pilot.require(releases.is_dir() and {x.name for x in releases.iterdir()}<={"fixture"},
                      "Unknown local release store")
    if local.exists():
        shared_git_check(project,approved=approved,store=local)
    else:
        pilot.require(not local.is_symlink(),"Unsafe local store")
    p={"scope":SCOPE,"project":str(project),"control":str(control),"rootIdentity":_identity(project),
       "controlIdentity":_identity(control),"operator":approved,"store":str(store),"verifier":str(verifier),
       "enabledModules":sorted(enabled),"gitHead":pilot.git_bytes(project,"rev-parse","HEAD").decode().strip(),
       "backupEvidence":evidence,"before":before,"beforeModes":modes,"sharedFiles":expected,"lockSha256":lh,"hydrate":not local.exists(),
       "distributionFiles":count,"automaticCommit":False,"automaticPush":False}
    pilot.require(snapshot(project)==before,"Clone changed during plan")
    return {**p,"planDigest":pilot.digest(p)}


def apply(p, *, approved_digest):
    pilot.require(approved_digest==p["planDigest"] and
                  pilot.digest({k:v for k,v in p.items() if k!="planDigest"})==approved_digest,
                  "Exact clone setup approval required")
    project,control=Path(p["project"]),Path(p["control"])
    opts=dict(approved=p["operator"],store=p["store"],verifier=p["verifier"],enabled=p["enabledModules"],
              backup=p["backupEvidence"]["backup"],rehearsal=p["backupEvidence"]["rehearsal"])
    pilot.require(plan(project,control,**opts)==p,"Stale clone setup plan")
    write(control/"writer.lock",b"clone personal setup\n");journal(control,p,"staging")
    local=project/".framework/manager/releases/fixture"
    pending=project/PENDING
    marker=pilot.canonical({"planDigest":approved_digest,"control":str(control)})
    write(pending,marker)
    if p["hydrate"]:
        candidate=control/"release-store";candidate.mkdir()
        shutil.copytree(Path(p["store"])/"repository",candidate/"repository",symlinks=True)
        write(candidate/"git-pin.json",pilot.bounded_bytes(Path(p["store"])/"git-pin.json",4096))
        fresh_setup._load_verified(p["verifier"],p["operator"],candidate)
        current={n:v for n,v in snapshot(project).items() if n not in
                 (PENDING,".framework/manager/plans/")}
        baseline={n:v for n,v in p["before"].items() if n!=".framework/manager/plans/"}
        pilot.require(current==baseline,"Clone drift before hydration")
        journal(control,p,"hydrating")
        new_parent=not local.parent.exists()
        local.parent.mkdir(exist_ok=True)
        pilot.safe_chain(local.parent)
        if os.name=="nt" and new_parent:
            import windows_backup
            windows_backup.claim_created(local.parent)
        if os.name=="nt":
            import windows_backup
            windows_backup.claim_created(candidate)
        rename_noreplace(candidate,local);pilot.sync_directory(local.parent)
    checked=shared_git_check(project,approved=p["operator"],store=local)
    journal(control,p,"personal")
    pp=personal_plan(project,approved=p["operator"],store=local,selected=p["enabledModules"])
    write(control/"personal-plan.json",pilot.canonical(pp))
    apply_personal(project,pp,approved_digest=pp["planDigest"])
    if os.name=="nt":
        import windows_backup
        windows_backup.claim_created(project/".workspace")
    ready=readiness(project,approved=p["operator"],store=local)
    pilot.require(ready["activation"]["enabled"]==p["enabledModules"],"Personal readback differs")
    pilot.require(shared_git_check(project,approved=p["operator"],store=local)==checked,"Shared baseline drift")
    def retained(inv):
        return {n:v for n,v in inv.items() if not n.startswith((".workspace/",".framework/manager/releases/",
                                      ".framework/manager/recovery/",".framework/manager/plans/"))}
    pilot.require(retained(snapshot(project))==retained(p["before"]),"Unrelated clone bytes changed")
    pilot.require(all(stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)==p["beforeModes"][n]
                      for n in retained(p["before"])), "Preserved clone mode changed")
    git_state.verify(project,p["backupEvidence"]["gitState"],staged=False)
    setup_backup.verify_retained_security(project,Path(p["backupEvidence"]["backup"]))
    journal(control,p,"completed",activation=ready["activation"],gitCheck=checked)
    pilot.require(regular(pending)==marker,"Clone completion marker differs")
    pending.unlink();pilot.sync_directory(pending.parent)
    return {"result":"candidate-clone-onboarding-verified","planDigest":approved_digest,
            "activation":ready["activation"],"gitCheck":checked,"commit":False,"push":False}
