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
    edit("platform_operations.py",'        os.rename(src, dst)',
         '        from platform_profile import windows_move\n        windows_move(src,dst)')
    n="install_session.py"
    edit(n,'''    path.parent.mkdir(parents=True, exist_ok=True)
    pilot.safe_chain(path)
    with path.open("xb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    pilot.sync_directory(path.parent)''',
         '''    absent=[parent for parent in path.parents if not parent.exists()]
    path.parent.mkdir(parents=True,exist_ok=True)
    pilot.safe_chain(path)
    with path.open("xb") as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    if os.name=="nt":
        import windows_backup
        if absent:windows_backup.claim_created(absent[-1])
        else:windows_backup.claim_created(path)
    pilot.sync_directory(path.parent)''')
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
    handoff={**policy,**{"project-context/"+n:b for n,b in documents.items()}}
    if comps is not None:handoff["AGENTS.md"]=fresh_setup.AGENT
    staging=list(stage_policies)+list(stage_context)+managed+(["AGENTS.md"] if comps is not None else [])
    setup_backup.check_policy_effect(rehearsal,policy,evidence["gitState"],
            planned=planned,staging=staging if stage_shared else [],handoff=handoff)''')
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
                       allowed=(".git/index",) if p["stageShared"] else ())
    journal(control,p,"completed",activation=personal,gitCheck=git_check)''')
    edit(n,'''    # Stage the persistent gate before exposing managed bytes.''',
         '''    if os.name=="nt":
        import windows_backup
        windows_backup.claim_created(shadow)
    # Stage the persistent gate before exposing managed bytes.''')
    edit(n,'''    setup_backup.verify_retained_security(project,Path(p["backupEvidence"]["backup"]),''',
         '''    if os.name=="nt":
        import windows_backup
        windows_backup.claim_created(project/".framework")
        if (project/".workspace").exists():windows_backup.claim_created(project/".workspace")
    setup_backup.verify_retained_security(project,Path(p["backupEvidence"]["backup"]),''')
    edit(n,'''    final=snapshot(project)
    def nongit(inv):''',
         '''    final=snapshot(project)
    if p["git"]:
        git_before={n:v for n,v in p["before"].items() if n.startswith(".git/") and n!=".git/index"}
        pilot.require(all(final.get(n)==v and
                      stat.S_IMODE((project/n.rstrip("/")).lstat().st_mode)==p["beforeModes"][n]
                      for n,v in git_before.items()),"Original Git metadata or LFS objects changed")
        new_meta={n for n in final if n.startswith(".git/") and n not in p["before"]}
        pilot.require(not new_meta or (p["stageShared"] and
                      all(n.startswith(".git/objects/") for n in new_meta)),
                      "Unexpected Git metadata added")
    def nongit(inv):''')
    edit(n,'''            os.replace(replacement,project/n)''',
         '''            if os.name=="nt":
                from platform_profile import windows_move
                windows_move(replacement,project/n,replace=True)
            else:os.replace(replacement,project/n)''')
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
    edit(n,'''        local.parent.mkdir(exist_ok=True)
        pilot.safe_chain(local.parent)''',
         '''        new_parent=not local.parent.exists()
        local.parent.mkdir(exist_ok=True)
        pilot.safe_chain(local.parent)
        if os.name=="nt" and new_parent:
            import windows_backup
            windows_backup.claim_created(local.parent)''')
    edit(n,'''        rename_noreplace(candidate,local);pilot.sync_directory(local.parent)''',
         '''        if os.name=="nt":
            import windows_backup
            windows_backup.claim_created(candidate)
        rename_noreplace(candidate,local);pilot.sync_directory(local.parent)''')
    edit(n,'''    checked=shared_git_check(project,approved=p["operator"],store=local)''',
         '''    checked=shared_git_check(project,approved=p["operator"],store=local)''')
    edit(n,'''    ready=readiness(project,approved=p["operator"],store=local)
    pilot.require(ready["activation"]["enabled"]''',
         '''    if os.name=="nt":
        import windows_backup
        windows_backup.claim_created(project/".workspace")
    ready=readiness(project,approved=p["operator"],store=local)
    pilot.require(ready["activation"]["enabled"]''')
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
    edit(n,"import git_state\n","import git_state\nimport windows_backup\nimport setup_backup\n")
    edit(n,'''    p = pilot.absolute(path)
    need(p.is_dir() and p.stat().st_uid == os.getuid() and
         stat.S_IMODE(p.stat().st_mode) == 0o700, "Protected owner-only directory required")
    return p''',
         '''    return setup_backup.private(path)''')
    # Python >=3.12.4 gives mkdir(mode=0700) a special OWNER RIGHTS
    # DACL on Windows. These directories are strictly inside the already
    # validated private control; inherit its explicit user-SID DACL instead.
    edit(n,'root.mkdir(mode=0o700)','root.mkdir(mode=0o777 if os.name=="nt" else 0o700)')
    edit(n,'d.mkdir(mode=0o700)','d.mkdir(mode=0o777 if os.name=="nt" else 0o700)')
    edit(n,'(control/"stage").mkdir(mode=0o700)','(control/"stage").mkdir(mode=0o777 if os.name=="nt" else 0o700)')
    edit(n,'(control/"retired").mkdir(mode=0o700)','(control/"retired").mkdir(mode=0o777 if os.name=="nt" else 0o700)')
    edit(n,'discarded.mkdir(mode=0o700,exist_ok=True)','discarded.mkdir(mode=0o777 if os.name=="nt" else 0o700,exist_ok=True)')
    edit(n,'    need(sys.platform == "linux", "Controlled Linux only")',
         '    need(sys.platform in ("linux","win32"),"Controlled Linux/Windows only")')
    edit(n,'manager-only-v4-v5-v6-v7-to-v8-linux-candidate','manager-only-v4-v5-v6-v7-to-v8-candidate')
    edit(n,'''    data = inventory(project, marker=marker)''',
         '''    if os.name=="nt":
        raw=windows_backup.snapshot(project,skip=(MARKER,) if marker else ())
        return {n:{**r,"value":"directory" if r["type"]=="directory" else r["sha256"],
                   "security":{k:v for k,v in r["security"].items() if k!="daclHex"}}
                for n,r in raw.items()}
    data = inventory(project, marker=marker)''')
    edit(n,'''    entries = {}
    for n, raw in payload.items():''',
         '''    entries = {}
    dmode=0o777 if os.name=="nt" else 0o700
    fmode=0o666 if os.name=="nt" else 0o600
    for n, raw in payload.items():''')
    edit(n,'{"value": "directory", "mode": 0o700}','{"value": "directory", "mode": dmode}')
    edit(n,'{"value": sha(raw), "mode": 0o600}','{"value": sha(raw), "mode": fmode}')
    edit(n,'return {"tree": pilot.digest(entries), "mode": 0o700}','return {"tree": pilot.digest(entries), "mode": dmode}')
    edit(n,'            os.fchmod(f.fileno(), 0o600)',
         '            if os.name!="nt":os.fchmod(f.fileno(),0o600)')
    edit(n,'''def copy_project(src, dst):
    def ignore''',
         '''def copy_project(src, dst):
    if os.name=="nt":
        return windows_backup.copy_verified(src,dst,windows_backup.snapshot(src))
    def ignore''')
    edit(n,'''        os.fchmod(f.fileno(), plan["actions"][5]["after"]["mode"])
        f.write''',
         '''        if os.name!="nt":os.fchmod(f.fileno(),plan["actions"][5]["after"]["mode"])
        f.write''')
    edit(n,'''    for i, a in enumerate(plan["actions"]):
        need(stamp(control/"stage"/str(i)) == a["after"], "Staging bytes differ")''',
         '''    if os.name=="nt":
        windows_backup.claim_created(control/"stage")
        setup_backup.preserve_policy_security(project/CONFIG,control/"stage/5")
    for i,a in enumerate(plan["actions"]):
        need(stamp(control/"stage"/str(i))==a["after"],"Staging bytes differ")''')
    edit(n,'''    current = snapshot(project, marker=marker)
    need(outside(current, plan["actions"]) == outside(before, plan["actions"]),''',
         '''    current = snapshot(project, marker=marker)
    if os.name=="nt":
        if old:need(current==before,"Native rollback did not restore full original tree")
        else:
            for key in ("security","attributes","mode"):
                need(current[CONFIG][key]==before[CONFIG][key],"Shared config security/attributes changed")
    need(outside(current, plan["actions"]) == outside(before, plan["actions"]),''')
    edit(n,'''    need(all(a["before"] is not None for a in actions[:2]+actions[-1:])''',
         '''    prospective=[HOME+"/bin/"+TARGET_VERSION+"/"+name for name in manager]
    prospective += [HOME+"/bin/release-verifier/"+TARGET_VERSION+"/git_distribution.py",CONFIG]
    pilot.check_git_attrs(project,prospective);pilot.check_git_attrs(project,prospective,cached=True)
    need(all(a["before"] is not None for a in actions[:2]+actions[-1:])''')
    edit(n,'''        states.append({"live":live,"retired":retired,"staged":staged,"discarded":discarded})''',
         '''        record={"live":live,"retired":retired,"staged":staged,"discarded":discarded}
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
        states.append(record)''')
    man["README.md"]+=b"\nCPA V8 source candidate: native Windows and Linux exact setup/clone and bounded Manager upgrade integration; release requires full acceptance.\n"
    return man
