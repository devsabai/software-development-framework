"""DEC-071 Manager candidate for explicit verified execution scopes.

Use the independently authenticated launcher before executing tracked code.
Source execution remains disposable-only. A composed 0.12 operator supports
read-only installed status/Git/session and explicitly approved personal setup;
production shared mutation and recovery are still gated. No implicit adoption.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] if not (HERE / "pilot.py").is_file() else None
if SOURCE is not None:
    sys.path.insert(0, str(SOURCE / "manager"))
import pilot
import layout_transaction as layout
import shared_workflow as workflow


def _json(path, limit=4 * 1024 * 1024):
    return pilot.parse_strict(pilot.bounded_bytes(pilot.absolute(path), limit))


def _target(args):
    project = pilot.absolute(args.project)
    pilot.require(project.is_dir(), "Existing Project required")
    if args.installed_project:
        pilot.require(SOURCE is None, "Source operator cannot enter installed Project scope")
        pilot.require(not args.fixture_root, "Select exactly one execution scope")
    else:
        fixture = pilot.absolute(args.fixture_root)
        pilot.require(fixture.is_dir() and project.parent == fixture,
                      "Target must be a direct child of the designated disposable root")
        if SOURCE is not None:
            pilot.require(project != SOURCE and SOURCE not in project.parents and project not in SOURCE.parents,
                          "Source Project and its ancestor/descendant paths are excluded")
        pilot.require(not (project / "candidates/mfm").exists(),
                      "Development Project cannot be used as a disposable fixture")
        marker = _json(fixture / "mfm-disposable.json", 4096)
        pilot.require(marker == {"scope": "source-disposable-only", "project": project.name},
                      "Explicit disposable fixture marker required")
    trust_file = pilot.absolute(args.trust_file)
    pilot.require(project not in trust_file.parents, "Independent trust file must be outside target")
    raw = pilot.bounded_bytes(trust_file, 65536)
    pilot.require(hashlib.sha256(raw).hexdigest() == args.trust_sha256,
                  "Independent trust file digest mismatch")
    opts = {"approved": pilot.parse_strict(raw), "store": pilot.absolute(args.store)}
    if args.installed_project:
        # The independent launcher must authenticate code before execution;
        # repeat the exact tracked/active operator inventory check here.
        from shared_installation import verify_operator
        pilot.require(opts["approved"]["version"] == "0.15.0", "New release profile required")
        operator = verify_operator(project, **opts)
        payload = operator["payloads"]["manager", "0.15.0"]
        pilot.actual_tree(HERE, {n: hashlib.sha256(b).hexdigest() for n,b in payload.items()})
        from install_session import PENDING
        pilot.safe_chain(project/PENDING)
        pilot.require(not (project/PENDING).exists(), "Pending INS setup requires review")
        pilot.require(args.op in ("status", "git-check", "session", "personal-plan", "personal-apply"),
                      "Production shared install/recovery still requires separately reviewed operator")
    return project, opts


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for name in ("project", "trust-file", "trust-sha256", "store"):
        p.add_argument("--" + name, required=True)
    scope = p.add_mutually_exclusive_group(required=True)
    scope.add_argument("--fixture-root")
    scope.add_argument("--installed-project", action="store_true")
    commands = p.add_subparsers(dest="op", required=True)
    commands.add_parser("status")
    commands.add_parser("git-check")
    q = commands.add_parser("install-plan")
    q.add_argument("--selection", required=True, help="Explicit component/version/anchor JSON file")
    q = commands.add_parser("personal-plan")
    choice = q.add_mutually_exclusive_group(required=True)
    choice.add_argument("--profile")
    choice.add_argument("--enable", nargs="*", help="Explicit allowlist, empty is valid")
    q = commands.add_parser("session")
    q.add_argument("--domain", nargs="+", required=True)
    q.add_argument("--authorized", action="store_true")
    commands.add_parser("recover-plan")
    for op in ("install-apply", "personal-apply", "recover"):
        q = commands.add_parser(op)
        q.add_argument("--plan", required=True)
        q.add_argument("--approve", required=True)
    for op in ("transition-plan", "transition-apply", "transition-recover-plan", "transition-recover"):
        q = commands.add_parser(op, allow_abbrev=False)
        for name in ("legacy-project", "backup", "control", "handoff"):
            q.add_argument("--" + name, required=True)
        if op == "transition-plan":
            q.add_argument("--backup-policy", required=True)
        if op in ("transition-apply", "transition-recover"):
            q.add_argument("--plan", required=True)
            q.add_argument("--approve", required=True)
    a = p.parse_args(argv)
    project, opts = _target(a)
    if a.op.startswith("transition-"):
        pilot.require(a.installed_project, "Transition requires verified prepared Manager scope")
        import migration_operator as migration
        legacy = pilot.absolute(a.legacy_project)
        trust_file = pilot.absolute(a.trust_file)
        pilot.require(legacy not in trust_file.parents, "Trust file must be outside both Projects")
        roots = (legacy, project, a.backup, a.control, a.handoff)
        if a.op == "transition-plan":
            return migration.plan(*roots, **opts, backup_policy=a.backup_policy)
        if a.op == "transition-apply":
            return migration.apply(*roots, _json(a.plan, 32*1024*1024),
                                   **opts, approved_digest=a.approve)
        if a.op == "transition-recover-plan":
            return migration.recover_plan(*roots, approved=opts["approved"])
        return migration.recover(*roots, _json(a.plan, 32*1024*1024),
                                 approved=opts["approved"], approved_digest=a.approve)
    if a.op == "status":
        if not (project/".framework/installed").exists():
            from shared_installation import verify_operator
            from layout_transaction import assert_idle, _git_policy
            assert_idle(project)
            _git_policy(project)
            op=verify_operator(project,**opts)
            validator=pilot.trusted_helper("context_validator")
            operations=pilot.trusted_helper("context_operations")
            api=pilot.trusted_helper("context_trust")
            snapshot=operations.validate_local_minimum(validator,project)
            origin=snapshot["contract"]["origin"]
            api.verify_context(pilot,snapshot,op["trust"],origin["coreVersion"],origin["registrySha256"])
            pilot.require(not (project/"AGENTS.md").exists(),"Unexpected Context-only instructions")
            return {"mode":"context-only","context":"pass","managerVersion":"0.15.0",
                    "recovery":"none-observed","components":{}}
        return workflow.readiness(project, **opts)
    if a.op == "git-check":
        return workflow.shared_git_check(project, **opts)
    if a.op == "install-plan":
        return layout.plan(project, **opts, selection=_json(a.selection))
    if a.op == "personal-plan":
        return workflow.personal_plan(project, **opts, selected=a.enable,
                                      profile=a.profile or "custom")
    if a.op == "session":
        return workflow.domain_session(project, **opts, requested=a.domain,
                                       authorized=a.authorized)
    if a.op == "recover-plan":
        return layout.recover_plan(project, **opts)
    plan = _json(a.plan)
    if a.op == "recover":
        return layout.recover(project, plan, **opts, approved_digest=a.approve)
    pilot.require(plan["operator"] == opts["approved"] and plan["store"] == str(opts["store"]),
                  "Plan differs from independent trust inputs")
    if a.op == "install-apply":
        return layout.apply(project, plan, approved_digest=a.approve)
    return workflow.apply_personal(project, plan, approved_digest=a.approve)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, pilot.PilotError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
