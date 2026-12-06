"""Shared managed transaction envelope over the existing payload journal.

Source candidate. The external envelope owns the common root marker
and lock; the inner Manager owns the payload backup and rollback. Recovery
never needs a valid Context to restore managed bytes.
"""
from pathlib import Path
import stat
import uuid


def read_outer(engine,v,ops,tx,project,store):
    engine.require(stat.S_ISDIR(v.safe_stat(tx).st_mode),"PC-E09: Unsafe envelope")
    j=engine.parse_strict(engine.bounded_bytes(tx/"journal.json",4*1024*1024))
    engine.keys(j,("formatVersion","kind","operationId","plan","phase","journalDigest"))
    p=j["plan"]
    engine.keys(p,("project","recoveryStore","managedPlan","planDigest"),("legacyRecovery",))
    inner=p["managedPlan"]
    engine.require(j["formatVersion"]=="0.1.0" and j["kind"]=="managed" and
        len(tx.name)==32 and all(c in "0123456789abcdef" for c in tx.name) and
        j["operationId"]==tx.name and j["phase"] in
        ("staging","applying","committed","rolled-back","aborted") and
        j["journalDigest"]==engine.digest({k:x for k,x in j.items() if k!="journalDigest"}) and
        p["planDigest"]==engine.digest({k:x for k,x in p.items() if k!="planDigest"}) and
        p["project"]==ops.root_id(v,project) and p["recoveryStore"]==str(store) and
        inner["project"]==str(project) and
        ((inner.get("rootIdentity")==p["project"] and inner.get("contextRecoveryStore")==str(store)
          and "legacyRecovery" not in p) or
         ("legacyRecovery" in p and "contextRecoveryStore" not in inner and
          p["legacyRecovery"]["operation"]==tx.name and
          p["legacyRecovery"]["project"]==str(project) and
          p["legacyRecovery"]["recoveryDigest"]==engine.digest(
              {k:x for k,x in p["legacyRecovery"].items() if k!="recoveryDigest"}))) and
        inner["action"] in
        ("install","update","portable-transition") and
        inner["planDigest"]==engine.digest({k:x for k,x in inner.items() if k!="planDigest"}),
        "PC-E09: Managed envelope identity mismatch")
    return j


class Coordination:
    def __init__(self,engine,v,ops,transaction,project,store,tx,journal):
        self.engine,self.v,self.ops,self.transaction=engine,v,ops,transaction
        self.project,self.store,self.tx,self.j=project,store,tx,journal
        self.operation=journal["operationId"]

    def check(self,project,store):
        e=self.engine
        e.require(project==self.project and store==self.store,
                  "PC-E09: Coordination root mismatch")
        actual=read_outer(e,self.v,self.ops,self.tx,project,store)
        e.require(actual==self.j and actual["phase"]=="applying" and
                  self.transaction.marker_state(e,self.v,self.ops,project,actual)==
                  {"marker":True,"temp":False},"PC-E09: Managed coordination lost")

    def bind(self,plan):
        self.engine.require(plan==self.j["plan"]["managedPlan"],
                            "PC-E07: Managed plan changed under coordination")

    def recheck(self,plan,comps,pkg,trust):
        self.check(self.project,self.store)
        self.bind(plan)
        e=self.engine
        e.require(self.ops.operator_identity(e)==plan["managerPayloadDigest"],
                  "PC-E07: Manager identity changed")
        if "contextGate" in plan:
            entry=plan["portableEntry"] if pkg["id"]=="core" else comps["core"]
            gate=e.trusted_helper("context_gate")
            trust_api=e.trusted_helper("context_trust")
            gate.recheck(e,self.v,self.ops,trust_api,self.project,entry,trust,plan["contextGate"])


def managed_plan(engine,project,source,store,trust=None,migration_at=None):
    return engine.make_plan(project,source,trust=trust,migration_at=migration_at,
                            context_recovery_store=store)[0]


def inner_observation(engine,v,ops,project,j):
    """Exact linked journal; no search for a different transaction."""
    p=j["plan"]["managedPlan"]
    root=p.get("transactionRoot",".framework/transactions")
    engine.require(root in (".framework/transactions",".framework-manager/transactions"),
                   "PC-E09: Unsupported inner transaction root")
    tx=project/root/j["operationId"]
    marker=project/".framework"/engine.MARKER
    engine.safe_chain(tx)
    engine.safe_chain(marker)
    expected={"operation":j["operationId"],"planDigest":p["planDigest"]}
    present=marker.exists()
    if present:
        engine.require(engine.read_json(marker)==expected,"PC-E09: Foreign managed marker")
    journal=tx/"journal.json"
    engine.safe_chain(journal)
    if not journal.exists():
        engine.require(not present,"PC-E09: Missing inner journal")
        if tx.exists():
            engine.require(tx.is_dir() and all(x.name=="writer.lock" or
                (x.name.startswith(".txn-") and x.name.endswith(".tmp"))
                for x in tx.iterdir()),"PC-E09: Unrecognized inner staging")
        _,stamp=engine.state(project)
        engine.require(stamp==p["beforeStateDigest"],"PC-E09: State changed before inner journal")
        return {"phase":"absent","stateDigest":stamp,"marker":False},tx,None
    inner=engine.read_json(journal)
    engine.require(inner["operation"]==j["operationId"] and inner["plan"]==p and
        inner["journalDigest"]==engine.digest({k:x for k,x in inner.items() if k!="journalDigest"}),
        "PC-E09: Inner journal mismatch")
    phase=inner["phase"]
    engine.require(phase in ("staging","prepared","displacing","installing","migrating",
        "committing","verified","committed","rolling-back","rolled-back","aborted"),
        "PC-E09: Unknown managed phase")
    saved=tx/"marker.json"
    engine.safe_chain(saved)
    if saved.exists():
        engine.require(engine.read_json(saved)==expected,"PC-E09: Inner marker copy differs")
        if present:
            a,b=v.safe_stat(marker),v.safe_stat(saved)
            engine.require(a.st_nlink==b.st_nlink==1 and
                           (a.st_dev,a.st_ino)!=(b.st_dev,b.st_ino),
                           "PC-E09: Inner marker must be separate regular files")
    else:
        engine.require(not present and phase in ("staging","aborted"),"PC-E09: Missing inner marker copy")
    if phase in ("staging","aborted"):
        observed=engine.early_snapshot(project,tx,inner)
    else:
        observed=engine.recovery_snapshot(project,tx,inner)
        if phase=="committed":
            engine.require(all(observed["files"][n]==x["after"] for n,x in inner["files"].items())
                and observed["payload"]==("unchanged" if p["action"]=="portable-transition" else "after"),
                "PC-E09: Committed state conflict")
            stamp=engine.state(project,allow_marker=True)[1]
            if "afterStateDigest" in p:
                engine.require(stamp==p["afterStateDigest"],"PC-E09: Committed state digest mismatch")
        elif phase=="rolled-back":
            engine.require(all(observed["files"][n]==x["before"] for n,x in inner["files"].items())
                and engine.state(project,allow_marker=True)[1]==p["beforeStateDigest"],
                "PC-E09: Rolled-back state conflict")
    return {"phase":phase,"journalDigest":inner["journalDigest"],
            "marker":present,"observed":observed},tx,inner


def finish(engine,v,ops,transaction,project,store,outer,j):
    observed,_,_=inner_observation(engine,v,ops,project,j)
    phase=observed["phase"]
    engine.require(not observed["marker"] and phase in
                   ("committed","rolled-back","aborted","absent"),
                   "PC-E09: Managed recovery still pending")
    terminal="aborted" if phase=="absent" else phase
    transaction.checkpoint(engine,outer,j,terminal)
    transaction.cleanup_marker(engine,v,ops,project,j)
    return terminal


def transition_plan(engine,project,store,trust):
    return engine.metadata_transition_plan(project,trust,context_recovery_store=store)[0]


def start_envelope(engine,v,ops,transaction,project,store,slot,plan,operation=None,legacy=None):
    operation=operation or uuid.uuid4().hex
    outer=slot/operation
    outer.mkdir()
    engine.sync_directory(slot)
    envelope={"project":ops.root_id(v,project),"recoveryStore":str(store),"managedPlan":plan}
    if legacy is not None:envelope["legacyRecovery"]=legacy
    envelope["planDigest"]=engine.digest(envelope)
    j={"formatVersion":"0.1.0","kind":"managed","operationId":operation,"plan":envelope}
    transaction.checkpoint(engine,outer,j,"staging")
    transaction.publish_marker(engine,v,ops,project,j)
    if legacy is None:
        engine.require(engine.state(project)[1]==plan["beforeStateDigest"],
                       "PC-E07: Managed state changed before inner transaction")
    transaction.checkpoint(engine,outer,j,"applying")
    return outer,j,Coordination(engine,v,ops,transaction,project,store,outer,j)


def execute(engine,v,ops,transaction,project,store,approved,plan_factory,apply_inner):
    plan=plan_factory()
    engine.require(plan["planDigest"]==approved,"PC-E07: Managed approval mismatch")
    if plan["action"]=="no-op":
        engine.require(plan_factory()==plan,"PC-E07: No-op inputs changed")
        return {"result":"no-op","plan":plan,"readiness":"not-assessed"}
    project,store=ops.directory(v,project),ops.directory(v,store)
    with transaction.store_lock(engine,v,ops,project,store,True) as slot:
        plan=plan_factory()
        engine.require(plan["planDigest"]==approved,"PC-E07: Managed plan drift")
        engine.capability_preflight(project)
        outer,j,coord=start_envelope(engine,v,ops,transaction,project,store,slot,plan)
        result=apply_inner(coord)
        engine.require(finish(engine,v,ops,transaction,project,store,outer,j)=="committed",
                       "PC-E09: Managed commit not confirmed")
        return {**result,"coordinationJournal":str(outer/"journal.json"),
                "readiness":"not-assessed"}


def apply(engine,v,ops,transaction,project,source,store,trust,approved,migration_at=None):
    return execute(engine,v,ops,transaction,project,store,approved,
        lambda:managed_plan(engine,project,source,store,trust,migration_at),
        lambda coord:engine.apply_update(project,source,approved,migration_at,trust,coordination=coord))


def apply_transition(engine,v,ops,transaction,project,store,trust,approved):
    return execute(engine,v,ops,transaction,project,store,approved,
        lambda:transition_plan(engine,project,store,trust),
        lambda coord:engine.apply_metadata_transition(project,trust,approved,coordination=coord))


def pending(engine,v,ops,transaction,project,store,slot,allow_none=False):
    matches=[]
    for outer in slot.iterdir() if slot.exists() else ():
        if outer.name=="writer.lock":continue
        raw=engine.parse_strict(engine.bounded_bytes(outer/"journal.json",4*1024*1024))
        if raw.get("kind")=="managed":
            j=read_outer(engine,v,ops,outer,project,store)
        else:
            j=transaction.read_journal(engine,v,ops,project,store,outer)
        _,temp=transaction.marker_paths(ops,project,j)
        marker=project/ops.MARKER
        owns_marker=(ops.optional_child(v,project,marker.name) is not None and
                     engine.bounded_bytes(marker,65536)==transaction.marker_bytes(engine,j))
        if j["phase"] not in ops.TERMINAL or owns_marker or ops.optional_child(v,project,temp.name):
            engine.require(j.get("kind")=="managed","PC-E09: Context recovery required instead")
            matches.append((outer,j))
    if allow_none and not matches:return None
    engine.require(len(matches)==1,"PC-E09: No unique managed envelope")
    return matches[0]


def recovery_snapshot(engine,v,ops,transaction,project,store,slot):
    outer,j=pending(engine,v,ops,transaction,project,store,slot)
    markers=transaction.marker_state(engine,v,ops,project,j)
    observed,inner,ij=inner_observation(engine,v,ops,project,j)
    result={"project":j["plan"]["project"],"recoveryStore":str(store),
        "operationId":j["operationId"],"journalDigest":j["journalDigest"],
        "markers":markers,"inner":observed}
    result["recoveryDigest"]=engine.digest(result)
    return result,outer,j,inner,ij


def legacy_plan(engine,v,ops,project,store):
    ops.assert_external_idle(engine,v,project,store)
    inner=engine.recovery_plan(project)
    _,j=engine.read_transaction(project)
    engine.require("contextRecoveryStore" not in j["plan"],
                   "PC-E09: Coordinated transaction requires original external journal")
    result={"project":ops.root_id(v,project),"recoveryStore":str(store),
            "legacyRecovery":inner,"managedPlanDigest":j["plan"]["planDigest"]}
    result["recoveryDigest"]=engine.digest(result)
    return result


def recover_plan(engine,v,ops,transaction,project,store):
    project,store=ops.directory(v,project),ops.directory(v,store)
    ops.operation_roots(project,store,Path(__file__).resolve().parent.parent)
    slot=ops.project_store(engine,v,project,store)
    if not slot.exists():return legacy_plan(engine,v,ops,project,store)
    with transaction.store_lock(engine,v,ops,project,store,False) as slot:
        if pending(engine,v,ops,transaction,project,store,slot,allow_none=True) is None:
            return legacy_plan(engine,v,ops,project,store)
        return recovery_snapshot(engine,v,ops,transaction,project,store,slot)[0]


def recover(engine,v,ops,transaction,project,store,approved):
    project,store=ops.directory(v,project),ops.directory(v,store)
    ops.operation_roots(project,store,Path(__file__).resolve().parent.parent)
    approved_plan=recover_plan(engine,v,ops,transaction,project,store)
    engine.require(approved_plan["recoveryDigest"]==approved,"PC-E07: Managed recovery approval mismatch")
    with transaction.store_lock(engine,v,ops,project,store,"legacyRecovery" in approved_plan) as slot:
        if "legacyRecovery" in approved_plan:
            current=legacy_plan(engine,v,ops,project,store)
            engine.require(current==approved_plan,"PC-E07: Legacy recovery drift")
            _,inner=engine.read_transaction(project)
            outer,j,coord=start_envelope(engine,v,ops,transaction,project,store,slot,
                inner["plan"],inner["operation"],current["legacyRecovery"])
            engine.recover(project,current["legacyRecovery"]["recoveryDigest"],coordination=coord)
            terminal=finish(engine,v,ops,transaction,project,store,outer,j)
            return {"result":terminal,"journal":str(outer/"journal.json"),"readiness":"not-assessed"}
        snapshot,outer,j,inner,ij=recovery_snapshot(engine,v,ops,transaction,project,store,slot)
        engine.require(snapshot["recoveryDigest"]==approved,"PC-E07: Managed recovery approval mismatch")
        transaction.publish_marker(engine,v,ops,project,j)
        if ij is not None:
            with engine.transaction_lock(inner):
                observed,_,actual=inner_observation(engine,v,ops,project,j)
                engine.require(observed==snapshot["inner"],"PC-E07: Managed recovery changed")
                phase=actual["phase"]
                marker=project/".framework"/engine.MARKER
                if phase not in ("committed","rolled-back","aborted") or observed["marker"]:
                    if phase=="rolled-back":
                        marker.unlink()
                        engine.sync_directory(marker.parent)
                    elif phase=="staging" and not (inner/"marker.json").exists():
                        engine.checkpoint(inner,actual,"aborted")
                    else:
                        if not marker.exists():
                            engine.publish_regular_copy(inner/"marker.json",marker)
                            engine.sync_directory(marker.parent)
                        engine.restore_transaction(project,inner,actual)
        terminal=finish(engine,v,ops,transaction,project,store,outer,j)
        return {"result":terminal,"journal":str(outer/"journal.json"),
                "readiness":"not-assessed"}

def status(engine,v,ops,trust_api,project,store=None,trust=None):
    """Separate managed integrity, release provenance, Context and recovery.

    A legacy inspection is not new-profile readiness. A valid Context without
    installed Core is likewise not Framework readiness.
    """
    result={"result":"managed-state-inspected","components":{},"stateDigest":None,
            "managedIntegrity":"unverified","provenance":"unverified","gitReleaseIntegrity":"unverified",
            "context":"not-checked","recovery":"unverified","readiness":"unverified",
            "domainCriteria":"not-run",
            "transactionCapability":"not-assessed"}
    try:
        project=ops.directory(v,project)
        if any(p.name.casefold()==ops.MARKER or
               p.name.casefold().startswith(".pc-marker-") for p in project.iterdir()):
            result.update(recovery="required",readiness="recovery-required")
            return result,3
        if (project/".framework"/engine.MARKER).exists() or engine.pending_transactions(project):
            result.update(recovery="required",readiness="recovery-required")
            return result,3
        if store is not None:
            store=ops.directory(v,store)
            ops.operation_roots(project,store,Path(__file__).resolve().parent.parent)
            for tr,_ in trust or []:ops.operation_roots(project,store,tr)
            try:
                ops.assert_external_idle(engine,v,project,store)
            except (ValueError,OSError,engine.PilotError,KeyError,TypeError):
                result.update(recovery="required",readiness="recovery-required")
                return result,3
            result["recovery"]="none-observed"
        comps,stamp=engine.state(project)
        result.update(components={k:x["version"] for k,x in comps.items()},stateDigest=stamp,
                      managedIntegrity="verified",integrity="verified",
                      agentEntryPoint=engine.agent_status(project))
    except (ValueError,OSError,engine.PilotError,KeyError,TypeError):
        result.update(managedIntegrity="fail",gitReleaseIntegrity="blocked-by-managed-state",
                      readiness="managed-state-blocked")
        return result,1
    if not comps:
        result.update(result="not-installed",context="not-applicable",
                      provenance="not-applicable",readiness="not-installed")
        return result,0
    required=comps["core"]["version"]=="0.3.0"
    result["result"]="verified-managed-state"
    if engine.portable_format(project)==engine.PORTABLE_STATE:
        result["stateFormat"]=engine.PORTABLE_STATE
        if trust:
            try:
                admitted=engine.trusted_components(comps,trust)
                result["provenance"]="verified-local-release"
                stores={a:s for s,a in trust}
                result["gitReleaseIntegrity"]=("verified" if all(
                    engine.git_release_pin(stores[e["release"]["registrySha256"]])
                    for e in admitted.values()) else "historical-archive")
            except (ValueError,OSError,engine.PilotError,KeyError,TypeError):
                result.update(readiness="unverified",gitReleaseIntegrity="failed-or-unverified")
                return result,2
    elif required:
        result.update(context="fail",readiness="context-blocked")
        return result,1
    if not required:
        result.update(context="not-applicable",readiness="legacy-installation")
        if store is None or (result.get("stateFormat")==engine.PORTABLE_STATE and
                             result["provenance"]!="verified-local-release"):
            return result,2
        return result,0
    try:
        structural=ops.validate_local_minimum(v,project)
    except (v.ContextError,OSError):
        result.update(context="fail",readiness="context-blocked")
        return result,1
    if result["provenance"]!="verified-local-release":
        result.update(context="unverified",readiness="unverified")
        return result,2
    try:
        checked=engine.trusted_helper("context_gate").snapshot(
            engine,v,ops,trust_api,project,comps["core"],trust)
        if store is not None:ops.assert_idle(engine,v,project,store)
        engine.require(engine.state(project)[1]==stamp,"PC-E07: Managed state changed")
        engine.require(checked["requiredFiles"]==structural["requiredFiles"],
                       "PC-E07: Context changed during status")
    except (ValueError,OSError,engine.PilotError,KeyError,TypeError):
        result.update(context="unverified",readiness="unverified")
        return result,2
    result.update(context="pass",contextGate=checked)
    if store is None:return result,2
    result.update(readiness="ready")
    return result,0
