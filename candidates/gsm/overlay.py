"""Exact reviewed V6 -> V7 source composition. Never edits installed files."""
import json


def patch(raw, old, new, count=1):
    if isinstance(old,str):
        old=old.encode();new=new.encode()
    if raw.count(old)!=count:
        raise ValueError("Expected exact overlay: "+repr(old))
    return raw.replace(old,new)


def compose(man, sources, source_trust):
    def edit(name,old,new,count=1):
        man[name]=patch(man[name],old,new,count)
    for n,c in (("pilot.py",1),("mfm_operator.py",3),("ins_operator.py",3)):
        edit(n,'"0.14.0"','"0.15.0"',c)
    edit("pilot.py",'"git-distribution-v5", "git-distribution-v6")',
         '"git-distribution-v5", "git-distribution-v6", "git-distribution-v7")')
    for n in ("git_state.py","setup_backup.py"):
        man[n]=sources[n]
    # Fresh operation: bind full backup evidence and Git semantics to exact plan.
    n="install_session.py"
    edit(n,"import node_inventory\n","import node_inventory\nimport git_state\nimport setup_backup\n")
    edit(n,'    # Existing Git repositories must be clean, have a commit, and be exact roots.','    # Existing Git repositories must have a committed, verified-safe exact root.')
    edit(n,'        pilot.require(not pilot.git_bytes(project, "--no-optional-locks", "status", "--porcelain"),\n                      "Existing Git changes require review")','        git_state.inspect(project)')
    edit(n,"enabled, stage_shared=False):","enabled, backup, rehearsal, stage_shared=False):")
    edit(n,'    before = snapshot(project)\n    modes =','    evidence = setup_backup.verify(project, control, backup, rehearsal)\n    before = snapshot(project)\n    modes =')
    edit(n,'    p = {"schemaVersion"','    setup_backup.check_policy_effect(rehearsal, policy, evidence["gitState"])\n    p = {"schemaVersion"')
    edit(n,'         "before":before,"beforeModes":modes,','         "backupEvidence":evidence,"before":before,"beforeModes":modes,')
    edit(n,'enabled=p["enabledModules"],stage_shared=p["stageShared"])','enabled=p["enabledModules"],stage_shared=p["stageShared"],\n                   backup=p["backupEvidence"]["backup"],rehearsal=p["backupEvidence"]["rehearsal"])')
    edit(n,'    # Stage the persistent gate before exposing managed bytes.','    if p["git"]:\n        pilot.require(git_state.inspect(project)==p["backupEvidence"]["gitState"], "Git state changed before mutation")\n    # Stage the persistent gate before exposing managed bytes.')
    edit(n,'        pilot.git_bytes(project,"add","--",*requested)\n        staged=set(pilot.git_bytes(project,"diff","--cached","--no-renames","--name-only","-z").decode().strip("\\0").split("\\0"))-{""}\n        pilot.require(staged<=set(requested),"Unexpected staged paths")',
        '        git_state.verify(project,p["backupEvidence"]["gitState"],allowed=tuple(allowed)+(".workspace",),staged=False)\n        pilot.git_bytes(project,"-c","core.hooksPath="+os.devnull,"add","--",*requested)\n        git_state.verify(project,p["backupEvidence"]["gitState"],allowed=requested,staged=True)')
    edit(n,'    if p["git"]:\n        pilot.require(pilot.git_bytes(project,"rev-parse","HEAD")','    if p["git"]:\n        git_state.verify(project,p["backupEvidence"]["gitState"],allowed=requested if p["stageShared"] else tuple(allowed)+(".workspace",),staged=p["stageShared"])\n        pilot.require(pilot.git_bytes(project,"rev-parse","HEAD")')
    # Clone: all shared files remain exact; local hydrate/personal only.
    n="clone_session.py"
    edit(n,'A clean committed Git clone is required.','A verified-safe committed Git clone is required.')
    edit(n,"import shutil\n","import shutil\nimport stat\nimport git_state\nimport setup_backup\n")
    edit(n,"approved, store, verifier, enabled):","approved, store, verifier, enabled, backup, rehearsal):")
    edit(n,'    pilot.require((project/".git").is_dir() and\n                  not pilot.git_bytes(project,"status","--porcelain"),"Clean committed clone required")',
         '    git_state.inspect(project)')
    edit(n,'    before=snapshot(project)\n','    evidence=setup_backup.verify(project,control,backup,rehearsal)\n    before=snapshot(project)\n    modes={n:stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode) for n in before}\n')
    edit(n,'       "before":before,"sharedFiles":expected,','       "backupEvidence":evidence,"before":before,"beforeModes":modes,"sharedFiles":expected,')
    edit(n,'verifier=p["verifier"],enabled=p["enabledModules"])','verifier=p["verifier"],enabled=p["enabledModules"],\n              backup=p["backupEvidence"]["backup"],rehearsal=p["backupEvidence"]["rehearsal"])')
    edit(n,'    pilot.require(not pilot.git_bytes(project,"status","--porcelain"),"Unexpected Git changes")',
         '    pilot.require(all(stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)==p["beforeModes"][n]\n                      for n in retained(p["before"])), "Preserved clone mode changed")\n    git_state.verify(project,p["backupEvidence"]["gitState"],staged=False)')
    # Exact upgrade from all prior reviewed releases, no other Component changes.
    n="manager_upgrade_contract.py"
    edit(n,'SOURCE_VERSIONS = ("0.12.1", "0.13.0")','SOURCE_VERSIONS = ("0.12.1", "0.13.0", "0.14.0")')
    edit(n,'TARGET_VERSION = "0.14.0"','TARGET_VERSION = "0.15.0"')
    pin={k:v for k,v in source_trust.items() if k not in ("version","registrySha256","historicalRegistrySha256")}
    edit(n,'}\nREGISTRY = ', '    "0.14.0": '+repr(pin)+',\n}\nREGISTRY = ')
    edit(n,'Both historical Manager identities must be retained','All historical Manager identities must be retained')
    n="manager_upgrade.py"
    edit(n,"import pilot\n","import pilot\nimport git_state\n")
    edit(n,'upgrade-0.14.0','upgrade-0.15.0')
    edit(n,'manager-only-v4-v5-to-v6-linux','manager-only-v4-v5-v6-to-v7-linux')
    edit(n,'    need(not pilot.git_bytes(project, "status", "--porcelain=v1", "--untracked-files=all"),\n         "Clean committed Git Project required")','    git_state.inspect(project)')
    edit(n,'            "gitHead": pilot.git_bytes(project, "rev-parse", "HEAD").decode().strip()}','            "gitState": git_state.inspect(project),\n            "gitHead": pilot.git_bytes(project, "rev-parse", "HEAD").decode().strip()}')
    edit(n,'    _git_policy(project)\n    profiles(project, snap["domains"])','    git_state.verify(project,plan["gitState"],allowed=tuple(a["path"] for a in plan["actions"])+(MARKER,),staged=False)\n    _git_policy(project)\n    profiles(project, snap["domains"])')
    # External authenticated bootstrap owns discovery and backup operations.
    n="ins_operator.py"
    edit(n,"import fresh_setup\n","import fresh_setup\nimport git_state\nimport setup_backup\n")
    edit(n,'    a=q.add_parser("fresh-plan",allow_abbrev=False)','    q.add_parser("git-discover",allow_abbrev=False)\n    a=q.add_parser("setup-backup",allow_abbrev=False)\n    a.add_argument("--backup",required=True)\n    a.add_argument("--rehearsal",required=True)\n    a=q.add_parser("fresh-plan",allow_abbrev=False)')
    edit(n,'    a.add_argument("--docs",required=True)\n    a.add_argument("--grant",required=True)','    a.add_argument("--docs",required=True)\n    a.add_argument("--grant",required=True)\n    a.add_argument("--backup",required=True)\n    a.add_argument("--rehearsal",required=True)')
    edit(n,'    a=q.add_parser("clone-plan",allow_abbrev=False)\n    a.add_argument("--grant",required=True)','    a=q.add_parser("clone-plan",allow_abbrev=False)\n    a.add_argument("--grant",required=True)\n    a.add_argument("--backup",required=True)\n    a.add_argument("--rehearsal",required=True)')
    edit(n,'    if a.op.endswith("-plan"):','    if a.op=="git-discover":\n        return git_state.discovery(project) if pilot.git_root(project) else {"classification":"non-git"}\n    if a.op=="setup-backup":\n        return setup_backup.backup(project,control,external(a.backup),external(a.rehearsal))\n    if a.op.endswith("-plan"):\n        opts.update(backup=external(a.backup),rehearsal=external(a.rehearsal))')
    man["README.md"]+=b"\nGSM Manager 0.15.0: verified-safe Git state, unrelated staged/unstaged/untracked preservation, full protected backup and rehearsal, exact V4/V5/V6 Manager transitions. See reviewed V7 guide. No generic migration or automatic Git actions.\n"
    return man
