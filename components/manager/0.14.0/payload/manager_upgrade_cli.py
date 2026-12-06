"""Authenticated V6 bootstrap subcommands for MUP. Source candidate only."""
import argparse
from pathlib import Path

import pilot
import manager_upgrade as engine
from manager_upgrade_contract import source_pin, TARGET_VERSION


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for n in ("project","control","store","verifier","trust-file","trust-sha256"):
        p.add_argument("--"+n, required=True)
    commands=p.add_subparsers(dest="op",required=True)
    for op in ("upgrade-backup","upgrade-plan","upgrade-apply",
               "upgrade-recover-plan","upgrade-recover"):
        q=commands.add_parser(op,allow_abbrev=False)
        for n in ("source-trust-file","source-trust-sha256","source-store","backup","rehearsal"):
            q.add_argument("--"+n,required=True)
        if op in ("upgrade-apply","upgrade-recover-plan","upgrade-recover"):
            q.add_argument("--plan",required=True)
        if op in ("upgrade-apply","upgrade-recover"):
            q.add_argument("--approve",required=True)
        if op=="upgrade-recover":
            q.add_argument("--recovery",required=True)
    a=p.parse_args(argv)
    project,control,store,verifier=map(pilot.absolute,(a.project,a.control,a.store,a.verifier))
    def external(path):
        path=pilot.absolute(path)
        pilot.require(all(path!=r and r not in path.parents and path not in r.parents
                          for r in (project,control)), "Independent external input required")
        return path
    def trusted(path,digest):
        raw=pilot.bounded_bytes(external(path),65536)
        pilot.require(engine.sha(raw)==digest,"Independent trust digest differs")
        return pilot.parse_strict(raw)
    source=trusted(a.source_trust_file,a.source_trust_sha256)
    target=trusted(a.trust_file,a.trust_sha256)
    source_pin(source)
    pilot.require(target["version"]==TARGET_VERSION and pilot.VERSION==TARGET_VERSION,
                  "Exact V6 runtime required")
    raw,payloads,_=engine._load_verified(verifier,target,store)
    pilot.actual_tree(Path(__file__).resolve().parent,
                      {n:engine.sha(b) for n,b in payloads["manager",TARGET_VERSION].items()})
    opts=dict(source=source,target=target,source_store=pilot.absolute(a.source_store),
              target_store=store,verifier=verifier)
    backup,rehearsal=map(pilot.absolute,(a.backup,a.rehearsal))
    engine.roles(project,control,backup,rehearsal,opts["source_store"],store,verifier)
    if a.op=="upgrade-backup":
        return engine.backup_project(project,control,backup,rehearsal,**opts)
    if a.op=="upgrade-plan":
        # An already accepted target is a read-only no-op, never a second upgrade.
        cfg=pilot.read_json(project/engine.CONFIG)
        if cfg["manager"]==target:
            engine.clean(project)
            ready=engine.readiness(project,approved=target,store=project/engine.NEW_STORE)
            index=engine.shared_git_check(project,approved=target,store=project/engine.NEW_STORE)
            return {"result":"no-op","managerVersion":ready["managerVersion"],
                    "gitCheck":index,"activation":ready["activation"]}
        return engine.make_plan(project,control,backup,rehearsal,**opts)
    def load(path):
        return pilot.parse_strict(pilot.bounded_bytes(external(path),32*1024*1024))
    plan=load(a.plan)
    expected=dict(scope=engine.SCOPE,project=str(project),control=str(control),backup=str(backup),
                  rehearsal=str(rehearsal),source=source,target=target,sourceStore=str(opts["source_store"]),
                  targetStore=str(store),verifier=str(verifier),personal="preserve",stageShared=False)
    pilot.require(all(plan.get(k)==v for k,v in expected.items()),"Plan roles or authority differ")
    pilot.require(plan["planDigest"]==pilot.digest({k:v for k,v in plan.items() if k!="planDigest"}),
                  "Plan digest differs")
    paths=[engine.HOME+"/bin/"+source["version"],engine.HOME+"/bin/release-verifier/"+source["version"],
           engine.HOME+"/bin/"+TARGET_VERSION,engine.HOME+"/bin/release-verifier/"+TARGET_VERSION,
           engine.NEW_STORE,engine.CONFIG]
    pilot.require([r["path"] for r in plan["actions"]]==paths,"Unexpected affected path scope")
    if a.op=="upgrade-apply":
        return engine.apply(plan,approved_digest=a.approve)
    pilot.require(engine.read_journal(control)["plan"]==plan,"Journal does not bind reviewed plan")
    if a.op=="upgrade-recover-plan":
        return engine.recovery_plan(control)
    recovery=load(a.recovery)
    pilot.require(recovery["control"]==str(control) and recovery["planDigest"]==plan["planDigest"],
                  "Recovery roles differ")
    return engine.rollback(recovery,approved_digest=a.approve)
