"""Public candidate CLI acceptance in synthetic disposable Projects only."""
import json
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile

from test_context_trust import ROOT,synthetic_store,context_documents,validator
from git_distribution_fixture import legacy_to_git_store


class ContextCLI(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-pc-cli-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project=self.base/"project"
        home=self.project/".framework-manager"
        self.source=home/"packages/core"
        self.candidate=home/"staging/context"
        self.recovery=home/"recovery"
        for p in (self.source,self.candidate,self.recovery):p.mkdir(parents=True)
        self.operator=home/"bin/0.10.0"
        shutil.copytree(ROOT/"manager",self.operator,ignore=shutil.ignore_patterns("__pycache__"))
        self.registry=home/"releases/registry"
        self.registry.parent.mkdir()
        legacy=self.base/"legacy-fixture"
        self.anchor,pin=synthetic_store(legacy)
        legacy_to_git_store(legacy,self.registry,self.anchor)
        self.docs=dict(zip(validator.REQUIRED,context_documents(pin)))
        for name,data in self.docs.items():
            p=self.candidate/name
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
        with zipfile.ZipFile(legacy/"core/0.3.0/package.zip") as z:
            z.extractall(self.source)
        self.context_args=["--candidate",str(self.candidate),"--core-version","0.3.0"]
        self.payload_args=["--package",str(self.source)]

    def cli(self,op,*args,store=True,trust=True,expected=0):
        cmd=[sys.executable,"-B",str(self.operator/"pilot.py"),op,
             "--project",str(self.project),*args]
        if store:cmd+=["--recovery-store",str(self.recovery)]
        if trust:cmd+=["--registry-store",str(self.registry),"--registry-sha256",self.anchor]
        p=subprocess.run(cmd,cwd=self.base,capture_output=True,text=True,encoding="utf-8",timeout=240)
        self.assertEqual(p.returncode,expected,p.stdout+p.stderr)
        return json.loads(p.stdout) if p.stdout.strip() else p.stderr

    def setup_context(self,repair=False):
        args=self.context_args+(["--repair"] if repair else [])
        plan=self.cli("context-plan",*args)
        return self.cli("context-apply",*args,"--approve",plan["planDigest"])

    def install(self):
        plan=self.cli("plan",*self.payload_args)
        return self.cli("apply",*self.payload_args,"--approve",plan["planDigest"])

    def test_two_modes_create_then_integrated_reuse(self):
        result=self.setup_context()
        self.assertEqual(result["result"],"context-verified")
        self.assertFalse((self.project/".framework").exists())
        self.assertFalse((self.project/"AGENTS.md").exists())
        self.assertEqual(self.cli("context-validate","--core-version","0.3.0",
                                  store=False)["trust"],"verified-local-release")
        self.assertEqual(self.setup_context()["result"],"context-no-op")
        result=self.install()
        self.assertEqual(result["status"]["readiness"],"ready")
        self.assertTrue((self.project/".framework-manager/transactions") in Path(result["journal"]).parents)
        self.assertFalse((self.project/".framework/transactions").exists())
        self.assertEqual(self.install()["result"],"no-op")
        for name,data in self.docs.items():
            self.assertEqual((self.project/name).read_bytes(),data)

    def test_external_paths_rejected_without_target_writes(self):
        outside=self.base/"outside"
        outside.mkdir()
        self.cli("context-plan","--candidate",str(outside),"--core-version","0.3.0",expected=1)
        self.cli("plan","--package",str(outside),expected=1)
        self.cli("status","--recovery-store",str(outside),store=False,expected=1)
        self.cli("status","--registry-store",str(outside),"--registry-sha256",self.anchor,
                 trust=False,expected=1)
        self.assertEqual(list(outside.iterdir()),[])
        self.assertFalse((self.project/"project-context").exists())
        self.assertFalse((self.project/".framework").exists())

    def test_management_data_cannot_be_context(self):
        def protected_entry():
            return {"id":"manager-journal","category":"operations","title":"Private operational data",
                    "mode":"referenced","source":{"kind":"repository-file",
                    "path":".framework-manager/recovery/journal.json"},
                    "loading":"on-demand","lifecycle":"current",
                    "verification":{"state":"unverified","reviewedAt":None,"note":"negative fixture"}}
        p=self.candidate/"project-context/context.json"
        original=p.read_bytes()
        index=json.loads(original)
        index["contexts"].append(protected_entry())
        p.write_bytes(json.dumps(index).encode()+b"\n")
        self.cli("context-plan",*self.context_args,expected=1)
        self.assertFalse((self.project/"project-context").exists())
        p.write_bytes(original)
        self.setup_context()
        self.install()
        (self.project/"project-context/context.json").write_bytes(json.dumps(index).encode()+b"\n")
        self.cli("context-validate","--core-version","0.3.0",expected=1)
        self.assertEqual(self.cli("status",expected=1)["readiness"],"context-blocked")

    def test_payload_install_without_context_rejected(self):
        self.cli("plan",*self.payload_args,expected=1)
        self.assertFalse((self.project/".framework").exists())

    def test_no_trust_and_no_store_cannot_apply(self):
        self.setup_context()
        self.cli("plan",*self.payload_args,trust=False,expected=1)
        plan=self.cli("plan",*self.payload_args)
        self.cli("apply",*self.payload_args,"--approve",plan["planDigest"],store=False,expected=1)
        self.assertFalse((self.project/".framework").exists())

    def test_ready_integrity_and_context_are_separate(self):
        self.setup_context()
        self.install()
        p=self.project/"project-context/project.md"
        p.unlink()
        status=self.cli("status",expected=1)
        self.assertEqual(status["managedIntegrity"],"verified")
        self.assertEqual(status["context"],"fail")
        self.assertEqual(status["readiness"],"context-blocked")
        self.assertEqual(self.setup_context(repair=True)["status"]["readiness"],"ready")

    def test_status_requires_trust_and_recovery_evidence_for_ready(self):
        self.setup_context()
        self.install()
        self.assertEqual(self.cli("status",store=False,expected=2)["context"],"pass")
        self.assertEqual(self.cli("status",trust=False,expected=2)["context"],"unverified")

    def test_pending_marker_blocks_status_and_plan(self):
        self.setup_context()
        (self.project/".project-context-operation").write_bytes(b"foreign")
        self.assertEqual(self.cli("status",expected=3)["recovery"],"required")
        self.cli("plan",*self.payload_args,expected=3)

    def test_context_repair_scope_and_approval(self):
        p=self.project/"project-context/project.md"
        p.parent.mkdir()
        p.write_bytes(b"")
        self.cli("context-plan",*self.context_args,expected=1)
        plan=self.cli("context-plan",*self.context_args,"--repair")
        self.assertIn("repair",plan)
        self.cli("context-apply",*self.context_args,"--repair","--approve","0"*64,expected=1)
        self.assertEqual(p.read_bytes(),b"")
        self.assertEqual(self.setup_context(repair=True)["result"],"context-verified")


if __name__=="__main__":
    unittest.main()
