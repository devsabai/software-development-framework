"""Disposable read-only planning tests; not standalone apply acceptance."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

from test_context_trust import (ROOT, engine, trust_api, validator,
                                synthetic_store, context_documents)

spec = importlib.util.spec_from_file_location("pc_ops", ROOT/"manager/context_operations.py")
ops = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ops)


class PlanTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aisdf-pc-plan-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.project, self.candidate, self.recovery = (
            self.base/n for n in ("project", "candidate", "recovery"))
        for root in (self.project,self.candidate,self.recovery):
            root.mkdir()
        self.store = self.base/"store"
        self.anchor, self.pin = synthetic_store(self.store)
        self.trust = [(self.store,self.anchor)]
        self.files = dict(zip(validator.REQUIRED, context_documents(self.pin)))
        (self.project/"existing.txt").write_bytes(b"untouched")
        self.put(self.candidate, self.files)

    def put(self, root, files):
        for name,data in files.items():
            p=root/name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)

    def hashes(self, root):
        return {p.relative_to(root).as_posix(): p.read_bytes()
                for p in root.rglob("*") if p.is_file()}

    def plan(self, **kwargs):
        args = dict(project=self.project, candidate=self.candidate,
                    recovery_store=self.recovery, trust=self.trust,
                    target_version="0.3.0")
        args.update(kwargs)
        return ops.make_context_plan(engine,validator,trust_api,**args)

    def test_create_plan_deterministic_read_only(self):
        before = self.hashes(self.project)
        plan,data = self.plan()
        self.assertEqual(plan["operation"], "context-create")
        self.assertEqual(plan["createDirectories"], ["project-context"])
        self.assertEqual(set(data), set(self.files))
        self.assertTrue(all(x["beforeSha256"] is None for x in plan["fileChanges"].values()))
        self.assertEqual(plan["planDigest"], engine.digest({k:v for k,v in plan.items() if k!="planDigest"}))
        self.assertEqual(self.plan()[0], plan)
        self.assertEqual(self.hashes(self.project), before)
        self.assertFalse(any(self.recovery.iterdir()))
        self.assertFalse((self.project/".framework").exists())
        self.assertFalse((self.project/"AGENTS.md").exists())

    def test_existing_identical_context_no_op(self):
        self.put(self.project,self.files)
        before=self.hashes(self.project)
        plan,data=self.plan()
        self.assertEqual(plan["operation"],"context-no-op")
        self.assertEqual(data,{})
        self.assertEqual(plan["fileChanges"],{})
        self.assertEqual(plan["createDirectories"],[])
        self.assertEqual(self.hashes(self.project),before)

    def test_partial_update_uses_existing_minimum(self):
        self.put(self.project,self.files)
        for name in ("README.md","context.json"):
            (self.candidate/"project-context"/name).unlink()
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nAdditional evidence.\n")
        plan,data=self.plan()
        self.assertEqual(plan["operation"],"context-update")
        self.assertEqual(set(data),{"project-context/project.md"})
        self.assertIsNotNone(plan["fileChanges"]["project-context/project.md"]["beforeSha256"])
        self.assertEqual(plan["requiredFilesAfter"]["project-context/README.md"],
                         trust_api.sha(self.files["project-context/README.md"]))

    def test_new_indexed_optional_context(self):
        self.put(self.project,self.files)
        name="project-context/architecture/overview.md"
        self.put(self.candidate,{name:b"# Observed architecture\n"})
        plan,data=self.plan()
        self.assertEqual(set(data),{name})
        self.assertEqual(plan["createDirectories"],["project-context/architecture"])

    def test_candidate_and_project_drift_change_digest(self):
        p=self.candidate/"project-context/project.md"
        plan,_=self.plan()
        p.write_bytes(p.read_bytes()+b"\nCandidate change.\n")
        self.assertNotEqual(self.plan()[0]["planDigest"],plan["planDigest"])
        self.put(self.project,self.files)
        p0,_=self.plan()
        p1=self.project/"project-context/project.md"
        p1.write_bytes(p1.read_bytes()+b"\nHuman change.\n")
        self.assertNotEqual(self.plan()[0]["planDigest"],p0["planDigest"])

    def test_unindexed_candidate_blocked(self):
        self.put(self.candidate,{"project-context/hidden.md":b"# Unindexed\n"})
        with self.assertRaises(ValueError):
            self.plan()

    def test_candidate_outside_context_blocked(self):
        (self.candidate/"unrelated.txt").write_bytes(b"no")
        with self.assertRaises(ValueError):
            self.plan()

    def test_overlapping_roots_blocked(self):
        with self.assertRaises(ValueError):
            self.plan(recovery_store=self.candidate)
        with self.assertRaises(ValueError):
            self.plan(recovery_store=self.store)
        with self.assertRaises(ValueError):
            self.plan(candidate=self.project)

    def test_incomplete_existing_minimum_needs_repair(self):
        self.put(self.project,{"project-context/README.md":self.files["project-context/README.md"]})
        with self.assertRaises(ValueError):
            self.plan()

    def test_identity_change_blocked(self):
        self.put(self.project,self.files)
        p=self.candidate/"project-context/project.md"
        p.write_bytes(p.read_bytes().replace(b"example-project",b"other-project"))
        with self.assertRaises(ValueError):
            self.plan()

    def test_contract_rebind_blocked(self):
        self.put(self.project,self.files)
        store=self.base/"other"
        anchor,pin=synthetic_store(store,commit="b"*40)
        self.put(self.candidate,{"project-context/context.json":context_documents(pin)[1]})
        with self.assertRaises(ValueError):
            self.plan(trust=self.trust+[(store,anchor)])

    def test_marker_blocks(self):
        (self.project/ops.MARKER).write_bytes(b"unknown")
        with self.assertRaises(ValueError):
            self.plan()

    def test_missing_marker_pending_journal_blocks(self):
        plan,_=self.plan()
        slot=ops.project_store(engine,validator,self.project,self.recovery)/("a"*32)
        slot.mkdir(parents=True)
        j={"operationId":slot.name,"plan":plan,"phase":"prepared"}
        j["journalDigest"]=engine.digest(j)
        (slot/"journal.json").write_bytes(trust_api.canonical(j))
        with self.assertRaises(ValueError):
            self.plan()

    def test_terminal_journal_not_pending(self):
        plan,_=self.plan()
        slot=ops.project_store(engine,validator,self.project,self.recovery)/("a"*32)
        slot.mkdir(parents=True)
        j={"operationId":slot.name,"plan":plan,"phase":"aborted"}
        j["journalDigest"]=engine.digest(j)
        (slot/"journal.json").write_bytes(trust_api.canonical(j))
        self.assertEqual(self.plan()[0],plan)

    def test_no_trust_blocked(self):
        with self.assertRaises(ValueError):
            self.plan(trust=[])

    def test_wrong_case_destination_blocked(self):
        (self.project/"Project-Context").mkdir()
        with self.assertRaises(ValueError):
            self.plan()


if __name__ == "__main__":
    unittest.main()
