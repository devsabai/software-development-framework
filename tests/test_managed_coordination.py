"""Shared managed coordination with synthetic registry and disposable Projects."""
import importlib.util
import io
import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from test_context_trust import (ROOT,engine,trust_api,validator,
                                synthetic_store,context_documents)
from test_context_operations import ops
from test_context_transaction import tx

spec=importlib.util.spec_from_file_location("managed_coordination",ROOT/"manager/managed_coordination.py")
managed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(managed)


def synthetic_package(store,cid,version,kind,source,files):
    """Test-authored registry/archive, not a release build."""
    hashes={n:trust_api.sha(data) for n,data in files.items()}
    out=io.BytesIO()
    with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_STORED) as z:
        for name,data in sorted(files.items()):
            i=zipfile.ZipInfo(name)
            i.create_system=3
            i.external_attr=(stat.S_IFREG|0o644)<<16
            z.writestr(i,data)
    archive=out.getvalue()
    row={"id":cid,"version":version,"kind":kind,"commit":"c"*40,
         "tag":cid+"/v"+version,"payloadDigest":engine.digest(hashes),
         "archiveSha256":trust_api.sha(archive)}
    manifest={"schema":"local-release-manifest-v1","status":"local-pilot-candidate",
        **row,"source":source,"profile":"utf8-explicit-eol-v1",
        "files":hashes,"archive":"package.zip",
        "lfPaths":sorted(n for n,b in files.items() if b"\r\n" not in b)}
    raw=trust_api.canonical(manifest)
    row["manifestSha256"]=trust_api.sha(raw)
    registry=trust_api.canonical({"schema":"local-release-registry-v1",
        "status":"local-pilot-candidate","profile":"utf8-explicit-eol-v1",
        "components":[row]})
    root=store/cid/version
    root.mkdir(parents=True)
    (root/"release.json").write_bytes(raw)
    (root/"package.zip").write_bytes(archive)
    (store/"registry.json").write_bytes(registry)
    return trust_api.sha(registry)


class ManagedTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-managed-coordinate-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project,self.source,self.store,self.candidate=(
            self.base/n for n in ("project","source","recovery","candidate"))
        for p in (self.project,self.source,self.store,self.candidate):p.mkdir()
        registry=self.base/"registry"
        anchor,pin=synthetic_store(registry)
        self.trust=[(registry,anchor)]
        with zipfile.ZipFile(registry/"core/0.3.0/package.zip") as z:
            z.extractall(self.source)
        self.docs=dict(zip(validator.REQUIRED,context_documents(pin)))
        for name,data in self.docs.items():
            p=self.project/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
            c=self.candidate/name
            c.parent.mkdir(parents=True,exist_ok=True)
            c.write_bytes(data)
        (self.project/"app.txt").write_bytes(b"preserve")

    def plan(self):
        return managed.managed_plan(engine,self.project,self.source,self.store,self.trust)

    def apply(self,digest=None):
        return managed.apply(engine,validator,ops,tx,self.project,self.source,self.store,
                             self.trust,self.plan()["planDigest"] if digest is None else digest)

    def recover_plan(self):
        return managed.recover_plan(engine,validator,ops,tx,self.project,self.store)

    def recover(self):
        return managed.recover(engine,validator,ops,tx,self.project,self.store,
                               self.recover_plan()["recoveryDigest"])

    def interrupt(self,phase):
        original=engine.checkpoint
        def crash(folder,journal,point):
            original(folder,journal,point)
            if point==phase:raise KeyboardInterrupt("injected interruption")
        with patch.object(engine,"checkpoint",side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):self.apply()

    def test_required_install_then_noop(self):
        result=self.apply()
        self.assertEqual(result["result"],"payload-and-state-verified")
        self.assertEqual(engine.state(self.project)[0]["core"]["version"],"0.3.0")
        self.assertFalse((self.project/ops.MARKER).exists())
        self.assertEqual(self.apply()["result"],"no-op")
        for name,data in self.docs.items():self.assertEqual((self.project/name).read_bytes(),data)
        self.assertEqual((self.project/"app.txt").read_bytes(),b"preserve")

    def test_approval_mismatch(self):
        with self.assertRaises(engine.PilotError):self.apply("0"*64)
        self.assertFalse((self.project/".framework").exists())
        self.assertFalse(any(self.store.iterdir()))

    def test_context_drift_after_prepared_blocks_and_recovers(self):
        original=engine.checkpoint
        p=self.project/"project-context/project.md"
        changed=p.read_bytes()+b"\nHuman edit\n"
        def change(folder,journal,point):
            original(folder,journal,point)
            if point=="prepared":p.write_bytes(changed)
        with patch.object(engine,"checkpoint",side_effect=change):
            with self.assertRaises(engine.PilotError):self.apply()
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(engine.state(self.project)[0],{})
        self.assertEqual(p.read_bytes(),changed)

    def test_context_drift_after_verified_rolls_back(self):
        original=engine.checkpoint
        p=self.project/"project-context/project.md"
        changed=p.read_bytes()+b"\nHuman edit\n"
        def change(folder,journal,point):
            original(folder,journal,point)
            if point=="verified":p.write_bytes(changed)
        with patch.object(engine,"checkpoint",side_effect=change):
            with self.assertRaises(engine.PilotError):self.apply()
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(engine.state(self.project)[0],{})
        self.assertEqual(p.read_bytes(),changed)

    def test_prepared_interruption_with_missing_common_marker(self):
        self.interrupt("prepared")
        (self.project/ops.MARKER).unlink()
        with self.assertRaises((engine.PilotError,ValueError)):self.plan()
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(engine.state(self.project)[0],{})

    def test_committed_interruption_recovers_without_context(self):
        self.interrupt("committed")
        p=self.project/"project-context/project.md"
        p.unlink()
        self.assertEqual(self.recover()["result"],"committed")
        self.assertEqual(engine.state(self.project)[0]["core"]["version"],"0.3.0")
        self.assertFalse(p.exists())
        with self.assertRaises(ValueError):self.plan()

    def test_pending_managed_blocks_context_plan(self):
        self.interrupt("prepared")
        with self.assertRaises((engine.PilotError,ValueError)):
            ops.make_context_plan(engine,validator,trust_api,self.project,
                self.candidate,self.store,self.trust,"0.3.0")

    def test_context_operation_blocks_managed_plan(self):
        original=tx.checkpoint
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nUpdated context\n")
        plan,_=ops.make_context_plan(engine,validator,trust_api,self.project,
               self.candidate,self.store,self.trust,"0.3.0")
        def crash(e,t,j,phase):
            original(e,t,j,phase)
            if phase=="prepared":raise KeyboardInterrupt("context crash")
        with patch.object(tx,"checkpoint",side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):
                tx.apply_context(engine,validator,ops,trust_api,self.project,
                    self.candidate,self.store,self.trust,"0.3.0",plan["planDigest"])
        with self.assertRaises((ValueError,engine.PilotError)):self.plan()
        recovery=tx.recover_plan(engine,validator,ops,self.project,self.store)
        tx.recover_context(engine,validator,ops,self.project,self.store,recovery["recoveryDigest"])
        self.assertEqual(self.plan()["action"],"install")

    def test_terminal_managed_envelope_allows_context_update(self):
        self.apply()
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nNew context\n")
        plan,_=ops.make_context_plan(engine,validator,trust_api,self.project,
             self.candidate,self.store,self.trust,"0.3.0")
        tx.apply_context(engine,validator,ops,trust_api,self.project,
             self.candidate,self.store,self.trust,"0.3.0",plan["planDigest"])
        self.assertEqual(self.plan()["action"],"no-op")


    def legacy_source(self):
        root=self.base/"legacy-source"
        root.mkdir()
        # Read exact committed old source (not current candidate or a release).
        d=json.loads(subprocess.check_output(["git","show","8d7b1e1:core/core.json"],cwd=ROOT))
        files={n:subprocess.check_output(["git","show","8d7b1e1:core/"+n],cwd=ROOT)
               for n in d["payload"]}
        for name,data in files.items():
            p=root/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
        store=self.base/"legacy-registry"
        anchor=synthetic_package(store,"core","0.2.2","core","core",files)
        return root,[(store,anchor)]

    def test_legacy_install_and_metadata_transition_coordinated(self):
        source,trust=self.legacy_source()
        p=managed.managed_plan(engine,self.project,source,self.store)
        managed.apply(engine,validator,ops,tx,self.project,source,self.store,None,p["planDigest"])
        self.assertEqual(engine.portable_format(self.project),"0.1.0")
        p=managed.transition_plan(engine,self.project,self.store,trust)
        r=managed.apply_transition(engine,validator,ops,tx,self.project,self.store,
                                   trust,p["planDigest"])
        self.assertEqual(r["result"],"portable-state-verified")
        self.assertEqual(engine.portable_format(self.project),"0.3.0")
        self.assertFalse((self.project/ops.MARKER).exists())

    def test_legacy_interrupted_recovery_with_common_envelope(self):
        source,_=self.legacy_source()
        p=engine.make_plan(self.project,source)[0]
        original=engine.checkpoint
        def crash(folder,journal,point):
            original(folder,journal,point)
            if point=="prepared":raise KeyboardInterrupt("legacy crash")
        with patch.object(engine,"checkpoint",side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):
                engine.apply(self.project,source,p["planDigest"])
        recovery=self.recover_plan()
        self.assertIn("legacyRecovery",recovery)
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(engine.state(self.project)[0],{})
        self.assertFalse((self.project/ops.MARKER).exists())

    def test_metadata_transition_interruption_and_recovery(self):
        source,trust=self.legacy_source()
        p=managed.managed_plan(engine,self.project,source,self.store)
        managed.apply(engine,validator,ops,tx,self.project,source,self.store,None,p["planDigest"])
        p=managed.transition_plan(engine,self.project,self.store,trust)
        original=engine.checkpoint
        def crash(folder,journal,point):
            original(folder,journal,point)
            if point=="verified":raise KeyboardInterrupt("transition crash")
        with patch.object(engine,"checkpoint",side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):
                managed.apply_transition(engine,validator,ops,tx,self.project,self.store,trust,p["planDigest"])
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(engine.portable_format(self.project),"0.1.0")

    def test_outer_interruption_before_inner(self):
        original=tx.checkpoint
        def crash(e,t,j,phase):
            original(e,t,j,phase)
            if phase=="applying":raise KeyboardInterrupt("outer crash")
        with patch.object(tx,"checkpoint",side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):self.apply()
        self.assertEqual(self.recover_plan()["inner"]["phase"],"absent")
        self.assertEqual(self.recover()["result"],"aborted")
        self.assertFalse((self.project/".framework").exists())

    def test_both_markers_missing_still_recovers(self):
        self.interrupt("prepared")
        (self.project/ops.MARKER).unlink()
        (self.project/".framework"/engine.MARKER).unlink()
        with self.assertRaises((engine.PilotError,ValueError)):self.plan()
        self.assertEqual(self.recover()["result"],"rolled-back")

    def test_recovery_approval_drift(self):
        self.interrupt("prepared")
        approved=self.recover_plan()["recoveryDigest"]
        (self.project/ops.MARKER).unlink()
        with self.assertRaises(engine.PilotError):
            managed.recover(engine,validator,ops,tx,self.project,self.store,approved)
        self.assertEqual(self.recover()["result"],"rolled-back")

    def test_module_gate_after_required_core(self):
        self.apply()
        cid="project-management"
        d={"contractVersion":"0.1.0","id":cid,"name":"Fixture",
           "version":"0.1.2","description":"Synthetic bridge fixture",
           "classification":"test","capabilities":["example"],
           "documents":{"readme":"README.md","entryPoint":"README.md","changelog":"README.md",
                        "rules":["README.md"],"validation":"README.md"},
           "compatibility":{"core":">=0.2.2 <0.3.1"},
           "payload":["module.json","README.md"],"artifacts":[],
           "update":{"directFrom":["0.1.1"],"migrations":[]}}
        files={"module.json":trust_api.canonical(d),"README.md":b"# Fixture\n"}
        registry=self.base/"module-registry"
        anchor=synthetic_package(registry,cid,"0.1.2","module","modules/"+cid,files)
        source=self.base/"module-source"
        source.mkdir()
        for n,b in files.items():(source/n).write_bytes(b)
        trust=[(registry,anchor)]+self.trust
        p=managed.managed_plan(engine,self.project,source,self.store,trust)
        self.assertIn("contextGate",p)
        managed.apply(engine,validator,ops,tx,self.project,source,self.store,trust,p["planDigest"])
        self.assertEqual(set(engine.state(self.project)[0]),{"core",cid})
        (self.project/"project-context/project.md").unlink()
        with self.assertRaises(ValueError):
            managed.managed_plan(engine,self.project,source,self.store,trust)

    def test_actual_process_exit_managed_verified(self):
        approval=self.plan()["planDigest"]
        code=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from test_managed_coordination import engine,validator,ops,tx,managed
project,source,store,registry=map(Path,sys.argv[2:6])
anchor,approved=sys.argv[6:8]
original=engine.checkpoint
def crash(folder,journal,phase):
    original(folder,journal,phase)
    if phase=="verified":os._exit(79)
engine.checkpoint=crash
managed.apply(engine,validator,ops,tx,project,source,store,[(registry,anchor)],approved)
"""
        registry,anchor=self.trust[0]
        r=subprocess.run([sys.executable,"-B","-c",code,str(ROOT/"tests"),
            str(self.project),str(self.source),str(self.store),str(registry),anchor,approval],
            cwd=self.base,capture_output=True,text=True,encoding="utf-8",timeout=60)
        self.assertEqual(r.returncode,79,r.stderr+r.stdout)
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(engine.state(self.project)[0],{})

if __name__=="__main__":
    unittest.main()
