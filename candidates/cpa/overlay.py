"""CPA V8 source overlay on exact authenticated V7 payload.

Source integration only. No historical bytes or installed Project edits.
"""
import json


def patch(raw,old,new,count=1):
    if isinstance(old,str):old=old.encode();new=new.encode()
    if raw.count(old)!=count:raise ValueError("Exact CPA overlay differs: "+repr(old))
    return raw.replace(old,new)


def compose(man,sources,old_trust):
    def edit(n,a,b,count=1):man[n]=patch(man[n],a,b,count)
    for n,c in (("pilot.py",1),("mfm_operator.py",3),("ins_operator.py",3)):
        edit(n,'"0.15.0"','"0.16.0"',c)
    edit("pilot.py",'"git-distribution-v6", "git-distribution-v7")',
         '"git-distribution-v6", "git-distribution-v7", "git-distribution-v8")')
    edit("pilot.py",'''    result = Path(os.path.abspath(path))
    safe_chain(result)
    return result''','''    from platform_profile import safe_path
    result = safe_path(Path(os.path.abspath(path)),exists=False)
    safe_chain(result)
    return result''')
    for n in ("platform_profile.py","filter_admission.py","lfs_evidence.py",
              "safe_git_state.py","windows_backup.py","adoption_review.py"):
        man[n]=sources[n]
    man["git_state.py"]=sources["git_state_adapter.py"]
    man["setup_backup.py"]=sources["setup_backup_adapter.py"]
    n="install_session.py"
    edit(n,"import setup_backup\n","import setup_backup\nfrom platform_profile import flush_staged_file\n")
    edit(n,'            with f.open("rb") as s:os.fsync(s.fileno())',
         '            flush_staged_file(f)')
    edit(n,'            with replacement.open("rb") as f:os.fsync(f.fileno())',
         '            flush_staged_file(replacement)')
    edit(n,"import setup_backup\n","import setup_backup\nimport adoption_review\n")
    edit(n,"        git_state.inspect(project)","        git_state.inspect(project,adoption=True)")
    edit(n,"enabled, approved, store, verifier):","enabled, approved, store, verifier, stage_policies=(), stage_context=()):")
    edit(n,'''    if existing:
        pilot.require(context.is_dir(), "Invalid Context root")
        pilot.require(all(regular(context / n) == b for n,b in documents.items()),
                      "Existing Context is incomplete or differs from reviewed minimum; repair requires approval")''',
         '''    if existing:pilot.require(context.is_dir(),"Invalid Context root")''')
    a=man[n].decode();start=a.index("    policy = {}\n");end=a.index("\n\ndef plan(",start)
    a=a[:start]+'''    additions={".gitignore":(fresh_setup.HERE/"shared_installation_gitignore.txt").read_bytes(),
               ".gitattributes":b".framework/** -text !eol\\n"}
    state=git_state.inspect(project,adoption=True) if pilot.git_root(project) else None
    # snap was authenticated above, including Core origin/target release.
    review=adoption_review.review(project,documents=documents,additions=additions,
                validate_context=lambda candidate:candidate==documents,git_state=state,
                stage_policies=stage_policies,stage_context=stage_context)
    policy={name:adoption_review.policy_bytes(regular(project/name),addition)
            for name,addition in additions.items()}
    return raw,payloads,count,documents,comps,existing,policy,review
'''+a[end:]
    man[n]=a.encode()
    edit(n,"enabled, backup, rehearsal, stage_shared=False):",
         "enabled, backup, rehearsal, stage_shared=False, stage_policies=(), stage_context=()):")
    edit(n,'''    evidence = setup_backup.verify(project, control, backup, rehearsal)''',
         '''    pilot.require(stage_shared or not (stage_policies or stage_context),
                  "Policy/Context staging requires explicit shared staging")
    evidence = setup_backup.verify(project, control, backup, rehearsal)''')
    edit(n,'''    raw,payloads,count,documents,comps,existing,policy = inputs(
        project, docs, mode, selection, enabled, approved, store, verifier)
    setup_backup.check_policy_effect(rehearsal, policy, evidence["gitState"])''',
         '''    raw,payloads,count,documents,comps,existing,policy,review = inputs(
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
    setup_backup.check_policy_effect(rehearsal,policy,evidence["gitState"],
            planned=planned,staging=(list(stage_policies)+list(stage_context)+managed) if stage_shared else [])''')
    edit(n,'''         "selection":selection,"enabledModules":sorted(enabled),"stageShared":stage_shared,''',
         '''         "selection":selection,"enabledModules":sorted(enabled),"stageShared":stage_shared,
         "stagePolicies":sorted(stage_policies),"stageContext":sorted(stage_context),"adoptionReview":review,''')
    edit(n,'''                   backup=p["backupEvidence"]["backup"],rehearsal=p["backupEvidence"]["rehearsal"])''',
         '''                   backup=p["backupEvidence"]["backup"],rehearsal=p["backupEvidence"]["rehearsal"],
                   stage_policies=p["stagePolicies"],stage_context=p["stageContext"])''')
    edit(n,'''    raw,payloads,_,docs,comps,existing,policy=inputs(project,Path(p["docs"]),p["mode"],
        p["selection"],p["enabledModules"],p["operator"],Path(p["store"]),Path(p["verifier"]))''',
         '''    raw,payloads,_,docs,comps,existing,policy,review=inputs(project,Path(p["docs"]),p["mode"],
        p["selection"],p["enabledModules"],p["operator"],Path(p["store"]),Path(p["verifier"]),
        p["stagePolicies"],p["stageContext"])
    pilot.require(review==p["adoptionReview"],"Adoption review drift")''')
    edit(n,'''        pilot.require(git_state.inspect(project)==p["backupEvidence"]["gitState"], "Git state changed before mutation")''',
         '''        pilot.require(git_state.inspect(project,adoption=True)==p["backupEvidence"]["gitState"], "Git state changed before mutation")''')
    edit(n,'''    for n,b in policy.items():
        old=regular(project/n)
        expected=p["before"].get(n)''',
         '''    if existing:
        for name,r in review["context"].items():
            if r["action"]=="add":
                rename_noreplace(shadow/"project-context"/name,project/"project-context"/name)
                pilot.sync_directory(project/"project-context")
    for n,b in policy.items():
        old=regular(project/n)
        expected=p["before"].get(n)''')
    edit(n,'''            flush_staged_file(replacement)
            pilot.require(regular(project/n)==old,"Git policy drift")''',
         '''            setup_backup.preserve_policy_security(project/n,replacement)
            flush_staged_file(replacement)
            pilot.require(regular(project/n)==old,"Git policy drift")''')
    edit(n,'''    if not existing:allowed.add("project-context/")''',
         '''    if not existing:allowed.add("project-context/")
    else:allowed.update("project-context/"+n for n,r in review["context"].items() if r["action"]=="add")''')
    edit(n,'''                        and (n in POLICIES or n=="AGENTS.md" or
                             (not existing and n.startswith("project-context/"))))''',
         '''                        and (n in p["stagePolicies"] or n=="AGENTS.md" or n in p["stageContext"]))''')
    edit(n,'''        git_state.verify(project,p["backupEvidence"]["gitState"],allowed=requested,staged=True)''',
         '''        checked_state=git_state.verify(project,p["backupEvidence"]["gitState"],allowed=tuple(set(requested)|allowed),staged=True)
        pilot.require({n:v for n,v in checked_state["index"].items() if n not in requested}==
                      {n:v for n,v in p["backupEvidence"]["gitState"]["index"].items() if n not in requested},
                      "Unapproved index entry changed")''')
    edit(n,'''allowed=requested if p["stageShared"] else tuple(allowed)+(".workspace",),staged=p["stageShared"]''',
         '''allowed=tuple(set(requested)|allowed) if p["stageShared"] else tuple(allowed)+(".workspace",),staged=p["stageShared"]''')
    edit(n,'''    journal(control,p,"completed",activation=personal,gitCheck=git_check)''',
         '''    setup_backup.verify_retained_security(project,Path(p["backupEvidence"]["backup"]),
                       allowed=(".git",) if p["stageShared"] else ())
    journal(control,p,"completed",activation=personal,gitCheck=git_check)''')
    # Policy replacement should retain exact metadata; setup backup rechecks
    # the original files even if their explicitly reviewed bytes changed.
    n="ins_operator.py"
    edit(n,'''            pilot.keys(grant,("mode","shared","personal","stageShared"))''',
         '''            pilot.keys(grant,("mode","shared","personal","stageShared","stagePolicies","stageContext"))
            pilot.require(isinstance(grant["stagePolicies"],list) and isinstance(grant["stageContext"],list),
                          "Explicit staging lists required")''')
    edit(n,'''selection=selection,enabled=grant["personal"],stage_shared=grant["stageShared"])''',
         '''selection=selection,enabled=grant["personal"],stage_shared=grant["stageShared"],
                                stage_policies=grant["stagePolicies"],stage_context=grant["stageContext"])''')
    n="clone_session.py"
    edit(n,'''    git_state.verify(project,p["backupEvidence"]["gitState"],staged=False)
    journal''',
         '''    git_state.verify(project,p["backupEvidence"]["gitState"],staged=False)
    setup_backup.verify_retained_security(project,Path(p["backupEvidence"]["backup"]))
    journal''')
    n="manager_upgrade_contract.py"
    edit(n,'SOURCE_VERSIONS = ("0.12.1", "0.13.0", "0.14.0")',
         'SOURCE_VERSIONS = ("0.12.1", "0.13.0", "0.14.0", "0.15.0")')
    edit(n,'TARGET_VERSION = "0.15.0"','TARGET_VERSION = "0.16.0"')
    pin={k:v for k,v in old_trust.items() if k not in ("version","registrySha256","historicalRegistrySha256")}
    edit(n,'}\nREGISTRY = ', '    "0.15.0": '+repr(pin)+',\n}\nREGISTRY = ')
    n="manager_upgrade.py"
    edit(n,"import git_state\n","import git_state\nfrom platform_profile import flush_staged_file\n")
    edit(n,'                with p.open("rb") as f:\n                    os.fsync(f.fileno())',
         '                flush_staged_file(p)')
    edit(n,'upgrade-0.15.0','upgrade-0.16.0')
    edit(n,'manager-only-v4-v5-v6-to-v7-linux','manager-only-v4-v5-v6-v7-to-v8-linux-candidate')
    # Keep the existing Linux upgrade gate until the full NTFS transaction
    # security/rollback contract is integrated and actually verified.
    man["README.md"]+=b"\nCPA V8 source candidate: Windows fresh/clone integration and filter-free adoption; Manager upgrade remains Linux-only at this checkpoint. No release authorization.\n"
    return man
