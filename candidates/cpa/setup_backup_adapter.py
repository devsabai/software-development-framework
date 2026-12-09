"""CPA protected setup backup adapter for fresh and clone routes."""
import os
from pathlib import Path
import shutil
import stat
import tempfile

import pilot
import git_state
import node_inventory
import windows_backup
import platform_profile


def need(ok,msg):pilot.require(ok,msg)


def private(path):
    p=pilot.absolute(path);platform_profile.protected_role(p);return p


def roles(project,control,backup,rehearsal):
    project,control,backup,rehearsal=platform_profile.disjoint(
        *map(pilot.absolute,(project,control,backup,rehearsal)))
    cp=platform_profile.protected_role(control)
    bp=platform_profile.protected_role(backup.parent)
    rp=platform_profile.protected_role(rehearsal.parent)
    need(project.is_dir() and not any(control.iterdir()),"Existing target and empty control required")
    need(project.stat().st_dev==control.stat().st_dev,"Same-filesystem control required")
    need(not (project/".workspace").exists(),"Existing personal workspace requires review")
    return project,control,backup,rehearsal


def windows_inventory(project):
    return {n:{**r,"security":{k:v for k,v in r["security"].items() if k!="daclHex"}}
            for n,r in windows_backup.snapshot(project).items()}


def snapshot(project):
    if os.name=="nt":
        return windows_inventory(project)
    inv=node_inventory.tree(project,allow_node=True)
    return {n:{"value":v,"mode":stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)}
            for n,v in inv.items()}


def state(project):
    return git_state.inspect(project,adoption=True) if pilot.git_root(project) else None


def copy(src,dst):
    need(not dst.exists(),"New external copy required")
    if os.name=="nt":
        return windows_backup.copy_verified(src,dst,windows_backup.snapshot(src))
    shutil.copytree(src,dst,symlinks=True)
    for base,dirs,files in os.walk(dst,topdown=False,followlinks=False):
        for n in files:
            p=Path(base)/n
            if not p.is_symlink():
                with p.open("rb") as f:os.fsync(f.fileno())
        pilot.sync_directory(Path(base))
    pilot.sync_directory(dst.parent)


def backup(project,control,backup,rehearsal):
    project,control,backup,rehearsal=roles(project,control,backup,rehearsal)
    before=snapshot(project);git=state(project)
    need(not backup.exists() and not rehearsal.exists(),"New backup/rehearsal required")
    if os.name=="nt":
        windows_backup.backup_rehearse(project,backup,rehearsal)
    else:
        total=sum((project/n).stat().st_size for n,v in before.items()
                  if isinstance(v["value"],str) and v["value"]!="directory")
        for parent in {backup.parent,rehearsal.parent}:
            need(shutil.disk_usage(parent).free>total*3+64*1024*1024,"Insufficient backup space")
        copy(project,backup)
        need(snapshot(backup)==before and state(backup)==git,"Backup differs")
        copy(backup,rehearsal)
    return verify(project,control,backup,rehearsal)


def verify(project,control,backup,rehearsal):
    project,control,backup,rehearsal=roles(project,control,backup,rehearsal)
    need(backup.is_dir() and rehearsal.is_dir(),"Verified backup and rehearsal required")
    before=snapshot(project);git=state(project)
    need(snapshot(backup)==before==snapshot(rehearsal) and
         state(backup)==git==state(rehearsal) and snapshot(project)==before,
         "Protected backup/rehearsal or source drift")
    return {"backup":str(backup),"rehearsal":str(rehearsal),"inventoryDigest":pilot.digest(before),
            "filesAndDirectories":len(before),"gitState":git,"physicalDiskIndependence":False}


def check_policy_effect(rehearsal,policy,before,*,planned=(),staging=(),handoff=None):
    if before is None:return
    rehearsal=pilot.absolute(rehearsal);private(rehearsal.parent)
    with tempfile.TemporaryDirectory(prefix="cpa-policy-",dir=rehearsal.parent) as td:
        shadow=Path(td)/"project"
        # For the policy-only probe use a disposable regular tree. The actual
        # protected backup/rehearsal above has already verified native ACLs.
        shutil.copytree(rehearsal,shadow,symlinks=True)
        need(state(shadow)==before,"Policy rehearsal source differs")
        for name,raw in policy.items():
            path=shadow/name;pilot.safe_chain(path);path.write_bytes(raw)
        git_state.verify(shadow,before,allowed=tuple(policy),staged=False)
        from filter_admission import audit
        result=audit(shadow,planned)
        need(not result["managedTransforms"] and not result["unknownFilterPaths"],
             "Prospective managed Git transformation")
        managed=sorted(n for n in planned if n.startswith(".framework/"))
        if managed:pilot.check_git_attrs(shadow,managed)
        # Before any live mutation, also check the cached attrs that would
        # govern the explicitly selected staged shared paths.
        handoff=handoff or {}
        selected=sorted(set(staging)&set(handoff))
        for n in selected:
            path=shadow/n;pilot.safe_chain(path)
            path.parent.mkdir(parents=True,exist_ok=True)
            if path.exists():need(path.read_bytes()==handoff[n],"Handoff rehearsal data differs")
            else:path.write_bytes(handoff[n])
        if selected:
            pilot.git_bytes(shadow,"-c","core.hooksPath="+os.devnull,"add","--",*selected)
            index=pilot.git_records(shadow)
            for n in selected:
                need(n in index and pilot.git_bytes(shadow,"cat-file","blob",index[n][1])==handoff[n],
                     "Explicit handoff staging would normalize bytes: "+n)
            git_state.verify(shadow,before,allowed=tuple(set(policy)|set(selected)),staged=True)
        if staging and managed:pilot.check_git_attrs(shadow,managed,cached=True)


def preserve_policy_security(original,replacement):
    if os.name=="nt":
        sec=windows_backup.security(original,directory=False)
        windows_backup.set_security(replacement,sec)
        windows_backup.set_attributes(replacement,original.stat().st_file_attributes)


def verify_retained_security(project,backup,allowed=()):
    if os.name!="nt":return
    baseline=windows_backup.snapshot(backup)
    for n,r in baseline.items():
        if n!="." and any(n==a or n.startswith(a.rstrip("/")+"/") for a in allowed):continue
        p=project if n=="." else project/n
        sec=windows_backup.security(p,directory=r["type"]=="directory")
        need(all(sec[k]==r["security"][k] for k in ("owner","group","protected","aces")),
             "Retained ACL differs: "+n)
        need(p.stat().st_file_attributes==r["attributes"],"Retained NTFS attributes differ: "+n)
