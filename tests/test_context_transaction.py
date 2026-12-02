"""Standalone transaction failure injection in isolated temporary Projects."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from test_context_trust import (ROOT, engine, trust_api, validator,
                                synthetic_store, context_documents)
from test_context_operations import ops

spec=importlib.util.spec_from_file_location("pc_tx",ROOT/"manager/context_transaction.py")
tx=importlib.util.module_from_spec(spec)
spec.loader.exec_module(tx)


class TransactionTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-pc-tx-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project,self.candidate,self.store=(
            self.base/n for n in ("project","candidate","recovery"))
        for p in (self.project,self.candidate,self.store):p.mkdir()
        trust_store=self.base/"trust"
        anchor,pin=synthetic_store(trust_store)
        self.trust=[(trust_store,anchor)]
        self.files=dict(zip(validator.REQUIRED,context_documents(pin)))
        self.put(self.candidate,self.files)
        (self.project/"unrelated.txt").write_bytes(b"keep")

    def put(self,root,files):
        for name,data in files.items():
            p=root/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)

    def plan(self):
        return ops.make_context_plan(engine,validator,trust_api,self.project,
            self.candidate,self.store,self.trust,"0.3.0")[0]

    def apply(self,digest=None):
        return tx.apply_context(engine,validator,ops,trust_api,self.project,
            self.candidate,self.store,self.trust,"0.3.0",
            self.plan()["planDigest"] if digest is None else digest)

    def recover_plan(self):
        return tx.recover_plan(engine,validator,ops,self.project,self.store)

    def recover(self,digest=None):
        return tx.recover_context(engine,validator,ops,self.project,self.store,
            self.recover_plan()["recoveryDigest"] if digest is None else digest)

    def root_files(self):
        return {p.relative_to(self.project).as_posix():p.read_bytes()
                for p in self.project.rglob("*") if p.is_file()}

    def assert_clean_original(self):
        self.assertEqual(self.root_files(),{"unrelated.txt":b"keep"})
        self.assertFalse((self.project/"project-context").exists())

    def interrupt_at(self,phase):
        actual=tx.checkpoint
        def interrupted(e,t,j,p):
            actual(e,t,j,p)
            if p==phase:raise RuntimeError("injected checkpoint interruption")
        with patch.object(tx,"checkpoint",side_effect=interrupted):
            with self.assertRaises(RuntimeError):self.apply()

    def test_create_then_noop(self):
        result=self.apply()
        self.assertEqual(result["result"],"context-verified")
        self.assertEqual(self.root_files(),{"unrelated.txt":b"keep",**self.files})
        self.assertFalse((self.project/".framework").exists())
        self.assertFalse((self.project/"AGENTS.md").exists())
        before=self.root_files()
        self.assertEqual(self.apply()["result"],"context-no-op")
        self.assertEqual(self.root_files(),before)

    def test_wrong_approval_never_writes(self):
        with self.assertRaises(engine.PilotError):self.apply("0"*64)
        self.assert_clean_original()
        self.assertFalse(any(self.store.iterdir()))

    def test_candidate_drift(self):
        approved=self.plan()["planDigest"]
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nchanged\n")
        with self.assertRaises(engine.PilotError):self.apply(approved)
        self.assert_clean_original()

    def test_approved_update_preserves_unrelated(self):
        self.apply()
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nNew evidence\n")
        result=self.apply()
        self.assertEqual(result["plan"]["operation"],"context-update")
        self.assertEqual((self.project/"project-context/project.md").read_bytes(),p.read_bytes())
        self.assertEqual((self.project/"unrelated.txt").read_bytes(),b"keep")

    def test_interrupt_after_staging(self):
        self.interrupt_at("staging")
        self.assertEqual(self.recover_plan()["phase"],"staging")
        self.assertEqual(self.recover()["result"],"aborted")
        self.assert_clean_original()

    def test_interrupt_prepared_rollback(self):
        self.interrupt_at("prepared")
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assert_clean_original()

    def test_interrupt_after_first_file(self):
        actual=tx.publish_file
        def interrupted(*args):
            actual(*args)
            raise RuntimeError("injected after file publication")
        with patch.object(tx,"publish_file",side_effect=interrupted):
            with self.assertRaises(RuntimeError):self.apply()
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assert_clean_original()

    def test_interrupt_verified_rollback(self):
        self.interrupt_at("verified")
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assert_clean_original()

    def test_interrupt_committed_finalize(self):
        self.interrupt_at("committed")
        self.assertEqual(self.recover_plan()["action"],"finalize")
        self.assertEqual(self.recover()["result"],"committed")
        self.assertEqual(self.root_files(),{"unrelated.txt":b"keep",**self.files})

    def test_missing_marker_pending_journal(self):
        self.interrupt_at("prepared")
        (self.project/ops.MARKER).unlink()
        with self.assertRaises(ValueError):self.plan()
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assert_clean_original()

    def test_human_conflict_is_preserved(self):
        self.interrupt_at("verified")
        p=self.project/"project-context/project.md"
        p.write_bytes(b"# Human edit\n")
        with self.assertRaises(engine.PilotError):self.recover_plan()
        self.assertEqual(p.read_bytes(),b"# Human edit\n")
        self.assertTrue((self.project/ops.MARKER).exists())

    def test_recovery_digest_required(self):
        self.interrupt_at("prepared")
        with self.assertRaises(engine.PilotError):self.recover("0"*64)
        self.assertTrue((self.project/ops.MARKER).exists())

    def test_corrupted_backup_blocks(self):
        self.apply()
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nchange\n")
        self.interrupt_at("verified")
        slot=ops.project_store(engine,validator,self.project,self.store)
        current=[d for d in slot.iterdir() if d.is_dir()
                 and (d/"before"/"0").exists()]
        self.assertEqual(len(current),1)
        (current[0]/"before"/"0").write_bytes(b"bad backup")
        with self.assertRaises(engine.PilotError):self.recover_plan()

    def test_update_recovery_restores_original(self):
        self.apply()
        before=self.root_files()
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nchange\n")
        self.interrupt_at("verified")
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(self.root_files(),before)

    def test_candidate_drift_during_rehearsal_blocks_before_writes(self):
        actual=tx.rehearsal
        def change(*args):
            result=actual(*args)
            p=self.candidate/"project-context/project.md"
            p.write_bytes(p.read_bytes()+b"\nDrift\n")
            return result
        with patch.object(tx,"rehearsal",side_effect=change):
            with self.assertRaises(engine.PilotError):self.apply()
        self.assertFalse((self.project/"project-context").exists())
        self.assertEqual(self.recover()["result"],"aborted")
        self.assert_clean_original()

    def test_unrelated_new_file_blocks_before_recovery(self):
        self.interrupt_at("verified")
        p=self.project/"project-context/new-human-file.txt"
        p.write_bytes(b"keep")
        before=self.root_files()
        with self.assertRaises(engine.PilotError):self.recover_plan()
        self.assertEqual(self.root_files(),before)

    def test_replaced_created_directory_blocks(self):
        self.interrupt_at("verified")
        root=self.project/"project-context"
        root.rename(self.project/"original-context")
        root.mkdir()
        for name,data in self.files.items():
            path=self.project/name
            path.write_bytes(data)
        before=self.root_files()
        with self.assertRaises(engine.PilotError):self.recover_plan()
        self.assertEqual(self.root_files(),before)

    def crash_process(self, phase):
        approved=self.plan()["planDigest"]
        code=r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from test_context_transaction import tx,engine,validator,ops,trust_api
project,candidate,store,registry=map(Path,sys.argv[2:6])
anchor,approval,phase=sys.argv[6:9]
original=tx.checkpoint
def interrupted(e,t,j,p):
    original(e,t,j,p)
    if p==phase:os._exit(79)
tx.checkpoint=interrupted
tx.apply_context(engine,validator,ops,trust_api,project,candidate,store,
                 [(registry,anchor)],"0.3.0",approval)
"""
        registry,anchor=self.trust[0]
        result=subprocess.run([sys.executable,"-B","-c",code,
            str(ROOT/"tests"),str(self.project),str(self.candidate),str(self.store),
            str(registry),anchor,approved,phase],cwd=self.base,
            capture_output=True,text=True,encoding="utf-8",timeout=60)
        self.assertEqual(result.returncode,79,result.stderr+result.stdout)

    def test_process_exit_prepared_recovery(self):
        self.crash_process("prepared")
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assert_clean_original()

    def test_process_exit_verified_recovery(self):
        self.crash_process("verified")
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assert_clean_original()

    def test_process_exit_committed_finalize(self):
        self.crash_process("committed")
        self.assertEqual(self.recover()["result"],"committed")
        self.assertEqual(self.root_files(),{"unrelated.txt":b"keep",**self.files})

    def repair_plan(self):
        return ops.make_context_plan(engine,validator,trust_api,self.project,
            self.candidate,self.store,self.trust,"0.3.0",repair=True)[0]

    def repair_apply(self):
        plan=self.repair_plan()
        return tx.apply_context(engine,validator,ops,trust_api,self.project,
            self.candidate,self.store,self.trust,"0.3.0",plan["planDigest"],repair=True)

    def test_explicit_repair_empty_identity_and_missing_index(self):
        self.put(self.project,{"project-context/project.md":b"",
                               "project-context/README.md":self.files["project-context/README.md"]})
        with self.assertRaises(ValueError):self.plan()
        plan=self.repair_plan()
        self.assertIsNone(plan["repair"]["priorProjectId"])
        self.assertIsNone(plan["repair"]["priorRequiredFiles"]["project-context/context.json"])
        self.assertEqual(plan["repair"]["priorRequiredFiles"]["project-context/project.md"],
                         trust_api.sha(b""))
        self.assertEqual(self.repair_apply()["result"],"context-verified")
        for name,data in self.files.items():self.assertEqual((self.project/name).read_bytes(),data)

    def test_repair_rollback_restores_empty_original(self):
        self.put(self.project,{"project-context/project.md":b""})
        before=self.root_files()
        actual=tx.checkpoint
        def crash(e,t,j,p):
            actual(e,t,j,p)
            if p=="verified":raise KeyboardInterrupt("repair crash")
        with patch.object(tx,"checkpoint",side_effect=crash):
            with self.assertRaises(KeyboardInterrupt):self.repair_apply()
        self.assertEqual(self.recover()["result"],"rolled-back")
        self.assertEqual(self.root_files(),before)

    def test_repair_preserves_valid_identity(self):
        self.put(self.project,{"project-context/project.md":self.files["project-context/project.md"]})
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes().replace(b"example-project",b"other-project"))
        with self.assertRaises(ValueError):self.repair_plan()

    def test_repair_requires_complete_proposed_minimum(self):
        self.put(self.project,{"project-context/project.md":b"invalid"})
        (self.candidate/"project-context/README.md").unlink()
        with self.assertRaises(ValueError):self.repair_plan()

    def test_active_lock_blocks_recovery(self):
        self.interrupt_at("prepared")
        with tx.store_lock(engine,validator,ops,self.project,self.store,False):
            with self.assertRaises((engine.PilotError,OSError)):
                self.recover_plan()


if __name__=="__main__":
    unittest.main()
