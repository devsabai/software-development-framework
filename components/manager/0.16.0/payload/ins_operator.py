"""Exact released INS entry point, invoked through the independent launcher.

Explicit bounded Linux fresh/clone setup only; recovery inspection is read-only.
The caller approves a plan digest after reviewing target and full effect.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import pilot
import fresh_setup
import git_state
import setup_backup
import install_session as install
import clone_session as clone

HERE = Path(__file__).resolve().parent


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) > 12 and argv[12] in ('upgrade-backup', 'upgrade-plan', 'upgrade-apply', 'upgrade-recover-plan', 'upgrade-recover'):
        from manager_upgrade_cli import main as upgrade_main
        return upgrade_main(argv)
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    for name in ("project","control","store","verifier","trust-file","trust-sha256"):
        p.add_argument("--"+name,required=True)
    q=p.add_subparsers(dest="op",required=True)
    q.add_parser("git-discover",allow_abbrev=False)
    a=q.add_parser("setup-backup",allow_abbrev=False)
    a.add_argument("--backup",required=True)
    a.add_argument("--rehearsal",required=True)
    a=q.add_parser("fresh-plan",allow_abbrev=False)
    a.add_argument("--docs",required=True)
    a.add_argument("--grant",required=True)
    a.add_argument("--backup",required=True)
    a.add_argument("--rehearsal",required=True)
    a=q.add_parser("clone-plan",allow_abbrev=False)
    a.add_argument("--grant",required=True)
    a.add_argument("--backup",required=True)
    a.add_argument("--rehearsal",required=True)
    for name in ("fresh-apply","clone-apply"):
        a=q.add_parser(name,allow_abbrev=False)
        a.add_argument("--plan",required=True)
        a.add_argument("--approve",required=True)
    q.add_parser("inspect-interruption",allow_abbrev=False)
    a=p.parse_args(argv)
    project,control,store,verifier,trust_file=map(pilot.absolute,
        (a.project,a.control,a.store,a.verifier,a.trust_file))
    def external(path):
        path=pilot.absolute(path)
        pilot.require(path!=project and project not in path.parents and path!=control
                      and control not in path.parents,"Independent external input required")
        return path
    raw=pilot.bounded_bytes(external(trust_file),65536)
    pilot.require(hashlib.sha256(raw).hexdigest()==a.trust_sha256,"Independent trust digest differs")
    approved=pilot.parse_strict(raw)
    pilot.require(approved["version"]=="0.16.0" and pilot.VERSION=="0.16.0",
                  "Exact INS Manager release required")
    _,payloads,_=fresh_setup._load_verified(verifier,approved,store)
    pilot.actual_tree(HERE,{n:hashlib.sha256(b).hexdigest() for n,b in payloads["manager","0.16.0"].items()})
    opts=dict(approved=approved,store=store,verifier=verifier)
    if a.op=="git-discover":
        return git_state.discovery(project) if pilot.git_root(project) else {"classification":"non-git"}
    if a.op=="setup-backup":
        return setup_backup.backup(project,control,external(a.backup),external(a.rehearsal))
    if a.op.endswith("-plan"):
        opts.update(backup=external(a.backup),rehearsal=external(a.rehearsal))
        grant=pilot.parse_strict(pilot.bounded_bytes(external(a.grant),65536))
        if a.op=="fresh-plan":
            pilot.keys(grant,("mode","shared","personal","stageShared","stagePolicies","stageContext"))
            pilot.require(isinstance(grant["stagePolicies"],list) and isinstance(grant["stageContext"],list),
                          "Explicit staging lists required")
            shared=grant["shared"]
            pilot.require(isinstance(shared,list) and all(isinstance(x,str) for x in shared)
                          and len(shared)==len(set(shared)) and set(shared)<=set(install.TARGETS),
                          "Invalid explicit shared selection")
            selection={cid:{"version":install.TARGETS[cid],
                            "registrySha256":approved["registrySha256"]} for cid in shared}
            if grant["mode"]=="context-only":
                pilot.require(not selection,"Context-only has no shared selection")
                selection=None
            return install.plan(project,control,**opts,docs=external(a.docs),mode=grant["mode"],
                                selection=selection,enabled=grant["personal"],stage_shared=grant["stageShared"],
                                stage_policies=grant["stagePolicies"],stage_context=grant["stageContext"])
        pilot.keys(grant,("personal",))
        return clone.plan(project,control,**opts,enabled=grant["personal"])
    if a.op=="inspect-interruption":
        journal=pilot.parse_strict(pilot.bounded_bytes(control/"journal.json",32*1024*1024))
        pilot.require(journal["journalDigest"]==pilot.digest({k:v for k,v in journal.items() if k!="journalDigest"}),
                      "Journal digest differs")
        plan=journal["plan"]
    else:
        plan=pilot.parse_strict(pilot.bounded_bytes(external(a.plan),32*1024*1024))
    pilot.require(plan["project"]==str(project) and plan["control"]==str(control) and
                  plan["operator"]==approved and plan["store"]==str(store) and plan["verifier"]==str(verifier),
                  "Plan differs from independently supplied roles")
    pilot.require(plan["planDigest"]==pilot.digest({k:v for k,v in plan.items() if k!="planDigest"}),
                  "Plan digest differs")
    if a.op=="inspect-interruption":
        from layout_transaction import _identity
        pilot.require(_identity(project)==plan["rootIdentity"] and
                      _identity(control)==plan["controlIdentity"],"Journal root identity differs")
        return {"result":"inspection-only","phase":journal["phase"],"planDigest":plan["planDigest"],
                "scope":plan["scope"],"project":str(project),"control":str(control),
                "markerPresent":(project/install.MARKER).exists(),
                "recovery":"separate-reviewed-recovery-required" if journal["phase"]!="completed" else "completed",
                "mutated":False}
    route=install if a.op=="fresh-apply" else clone
    pilot.require(plan["scope"]==route.SCOPE,"Plan route differs")
    return route.apply(plan,approved_digest=a.approve)


if __name__=="__main__":
    try:
        print(json.dumps(main(),ensure_ascii=False,indent=2,allow_nan=False))
    except (OSError,ValueError,KeyError,TypeError,pilot.PilotError) as exc:
        print("INS blocked: "+str(exc),file=sys.stderr)
        sys.exit(1)
