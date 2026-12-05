"""Read-only required-Core plan admission; activation intentionally blocked."""
import importlib.util
import json
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile

from test_context_trust import (ROOT, engine, trust_api, validator,
                                synthetic_store, context_documents)
from test_context_operations import ops

spec=importlib.util.spec_from_file_location("pc_gate",ROOT/"manager/context_gate.py")
gate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


class GateTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory(prefix="aisdf-pc-gate-")
        self.addCleanup(temp.cleanup)
        self.base=Path(temp.name)
        self.project,self.source,self.recovery=(
            self.base/n for n in ("project","source","recovery"))
        for p in (self.project,self.source,self.recovery):p.mkdir()
        self.store=self.base/"trust"
        self.anchor,self.pin=synthetic_store(self.store)
        self.trust=[(self.store,self.anchor)]
        with zipfile.ZipFile(self.store/"core/0.3.0/package.zip") as archive:
            # Synthetic, test-authored archive only.
            archive.extractall(self.source)
        self.docs=dict(zip(validator.REQUIRED,context_documents(self.pin)))

    def context(self):
        for name,data in self.docs.items():
            p=self.project/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)

    def plan(self,trust=None,store=None):
        return engine.make_plan(self.project,self.source,
            trust=self.trust if trust is None else trust,
            context_recovery_store=self.recovery if store is None else store)[0]

    def seed_required_fixture(self):
        # Construct a disposable state fixture; not an operator installation.
        pkg=engine.package(self.source)
        admitted=engine.trusted_entry("core",pkg,self.trust,self.anchor)
        fw=self.project/".framework"
        for name in pkg["files"]:
            p=fw/"core"/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes((self.source/name).read_bytes())
        for name,data in engine.portable_metadata({"core":admitted}).items():
            (fw/name).write_bytes(data)
        return admitted

    def test_working_manager_identity_binds_all_context_helpers(self):
        self.assertEqual(engine.manager_identity(),ops.operator_identity(engine))
        self.assertIn("context_transaction.py",ops.OPERATOR_FILES)
        self.assertIn("context_validator.py",ops.OPERATOR_FILES)
        self.assertIn("context_gate.py",ops.OPERATOR_FILES)

    def test_gate_requires_minimum_before_plan(self):
        with self.assertRaises(ValueError):self.plan()
        self.assertFalse((self.project/".framework").exists())

    def test_gate_requires_trust_even_with_valid_context(self):
        self.context()
        with self.assertRaises(engine.PilotError):self.plan(trust=[])

    def test_gate_requires_explicit_recovery_store(self):
        self.context()
        with self.assertRaises(engine.PilotError):
            engine.make_plan(self.project,self.source,trust=self.trust)

    def test_exact_plan_binds_required_context(self):
        self.context()
        plan=self.plan()
        self.assertEqual(plan["contextGate"]["profile"],"context-required-v1")
        self.assertEqual(plan["contextGate"]["projectId"],"example-project")
        self.assertEqual(plan["contextGate"]["requiredFiles"],
                         {n:trust_api.sha(d) for n,d in self.docs.items()})
        self.assertEqual(plan["activationStatus"],"coordinated-source-only")
        self.assertEqual(plan["planDigest"],engine.digest(
            {k:v for k,v in plan.items() if k!="planDigest"}))
        self.assertFalse((self.project/".framework").exists())

    def test_required_file_drift_changes_plan(self):
        self.context()
        before=self.plan()
        p=self.project/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nChanged narrative\n")
        self.assertNotEqual(self.plan()["planDigest"],before["planDigest"])

    def test_checkpoint_snapshot_rejects_drift(self):
        self.context()
        entry=engine.trusted_entry("core",engine.package(self.source),self.trust,self.anchor)
        approved=gate.snapshot(engine,validator,ops,trust_api,self.project,entry,self.trust)
        p=self.project/"project-context/project.md"
        p.write_bytes(p.read_bytes()+b"\nDrift\n")
        with self.assertRaises(engine.PilotError):
            gate.recheck(engine,validator,ops,trust_api,self.project,entry,self.trust,approved)

    def test_valid_gate_does_not_enable_unsupported_apply(self):
        self.context()
        plan=self.plan()
        for apply in (engine.apply,engine.apply_update):
            with self.assertRaises(engine.PilotError):
                apply(self.project,self.source,plan["planDigest"],trust=self.trust)
        self.assertFalse((self.project/".framework").exists())

    def test_stripped_profile_rejected_by_new_reader(self):
        p=self.source/"core.json"
        d=json.loads(p.read_bytes())
        del d["projectContext"]
        p.write_bytes(trust_api.canonical(d))
        with self.assertRaises(engine.PilotError):engine.package(self.source)

    def test_old_manager_rejects_new_descriptor(self):
        old=self.base/"old-manager.py"
        old.write_bytes(subprocess.check_output(
            ["git","show","a06e147:manager/pilot.py"],cwd=ROOT))
        spec=importlib.util.spec_from_file_location("legacy_manager",old)
        legacy=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(legacy)
        with self.assertRaises(legacy.PilotError):legacy.package(self.source)

    def test_noop_revalidates_context_and_state_read_still_works(self):
        self.context()
        self.seed_required_fixture()
        self.assertEqual(self.plan()["action"],"no-op")
        (self.project/"project-context/project.md").unlink()
        with self.assertRaises(ValueError):self.plan()
        self.assertEqual(engine.state(self.project)[0]["core"]["version"],"0.3.0")

    def test_required_core_blocks_later_module_without_coordination(self):
        self.context()
        self.seed_required_fixture()
        module=self.base/"module"
        module.mkdir()
        descriptor={"contractVersion":"0.1.0","id":"example-a","name":"Example",
          "version":"0.1.0","description":"Fixture","classification":"test",
          "capabilities":["test"],"documents":{"readme":"README.md","entryPoint":"README.md",
           "changelog":"README.md","rules":["README.md"],"validation":"README.md"},
          "compatibility":{"core":"0.3.0"},"payload":["module.json","README.md"],
          "artifacts":[],"update":{"directFrom":[],"migrations":[]}}
        (module/"README.md").write_bytes(b"# Test\n")
        (module/"module.json").write_bytes(trust_api.canonical(descriptor))
        with self.assertRaises(engine.PilotError):
            engine.make_plan(self.project,module,trust=self.trust)
        self.assertTrue(gate.required(engine,engine.package(module),
                                      engine.state(self.project)[0]))

    def test_status_never_reports_required_fixture_ready(self):
        self.context()
        self.seed_required_fixture()
        operator=self.project/".framework-manager/bin/0.11.0"
        shutil.copytree(ROOT/"manager",operator,ignore=shutil.ignore_patterns("__pycache__"))
        r=subprocess.run([sys.executable,"-B",str(operator/"pilot.py"),"status",
                          "--project",str(self.project)],capture_output=True,text=True,encoding="utf-8")
        self.assertEqual(r.returncode,2,r.stderr)
        self.assertEqual(json.loads(r.stdout)["readiness"],"unverified")
        self.assertEqual(json.loads(r.stdout)["managedIntegrity"],"verified")

    def test_common_marker_blocks_managed_plan(self):
        self.context()
        (self.project/ops.MARKER).write_bytes(b"pending")
        with self.assertRaises(engine.PilotError):self.plan()


if __name__=="__main__":
    unittest.main()
