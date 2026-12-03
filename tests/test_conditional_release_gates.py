"""Operator CLI gates: real migration is disabled until UP-08 evidence exists."""
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from legacy_source_fixture import stage_legacy
from project_local_fixture import prepare_operator

ROOT=Path(__file__).resolve().parents[1]
MANAGER=ROOT/"manager/pilot.py"


def hashes(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}


class ConditionalReleaseGateTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project=self.base/"project"
        self.project.mkdir()
        self.operator,self.recovery=prepare_operator(self.project,MANAGER)
        self.legacy=self.project/".framework-manager/packages/legacy"
        stage_legacy(self.legacy/"core","core")
        stage_legacy(self.legacy/"publishing","publishing")
        stage_legacy(self.legacy/"modules/project-management","project-management")
        self.install(self.legacy/"core")

    def cli(self,op,source=None,approval=None):
        args=[sys.executable,"-B",str(self.operator),op,"--project",str(self.project),"--recovery-store",str(self.recovery)]
        if source is not None: args+=["--package",str(source)]
        if approval is not None: args+=["--approve",approval]
        return subprocess.run(args,capture_output=True,text=True,encoding="utf-8",timeout=90)

    def install(self,source):
        r=self.cli("plan",source)
        self.assertEqual(r.returncode,0,r.stderr)
        p=json.loads(r.stdout)
        r=self.cli("apply",source,p["planDigest"])
        self.assertEqual(r.returncode,0,r.stderr)

    def candidate(self,source,name,operation,impact):
        dst=self.project/".framework-manager/packages"/name
        descriptor="publishing.json" if impact=="configuration" else "module.json"
        m=json.loads((source/descriptor).read_text(encoding="utf-8"))
        for n in m["payload"]:
            path=dst/n
            path.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(source/n,path)
        m["update"]={"directFrom":[],"migrations":[{"id":"candidate-migration","fromVersion":m["version"],
            "mode":"instructions","path":"migration.json","dataImpact":impact,"recovery":"backup-only"}]}
        m["version"]="0.12.0" if impact=="configuration" else "0.1.2"
        m["payload"].append("migration.json")
        (dst/descriptor).write_text(json.dumps(m),encoding="utf-8")
        (dst/"migration.json").write_text(json.dumps({"operation":operation}),encoding="utf-8")
        return dst

    def test_operator_blocks_all_unverified_migration_gates(self):
        pub=self.legacy/"publishing"; pm=self.legacy/"modules/project-management"
        self.install(pub); self.install(pm)
        for source,operation,impact,gate in [
                (pub,"rename-style-keys","configuration","UPG-T06"),
                (pm,"rename-artifact-field","artifacts","UPG-T07"),
                (pm,"move-record-root","artifacts","UPG-T08")]:
            with self.subTest(gate=gate):
                dst=self.candidate(source,gate,operation,impact)
                before=hashes(self.project)
                for op in ("plan","apply"):
                    r=self.cli(op,dst,"unused" if op=="apply" else None)
                    self.assertEqual(r.returncode,1,r.stdout+r.stderr)
                    self.assertIn("Conditional release gate "+gate,r.stderr)
                    self.assertEqual(hashes(self.project),before)

    def test_actual_direct_update_and_noop_remain_available(self):
        src=self.project/".framework-manager/packages/prior"
        archive=subprocess.check_output(["git","archive","--format=zip","e7015eb","modules/project-management"],cwd=ROOT)
        with zipfile.ZipFile(io.BytesIO(archive)) as z: z.extractall(src)
        self.install(src/"modules/project-management")
        self.install(self.legacy/"modules/project-management")
        r=self.cli("status")
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)["components"]["project-management"],"0.1.1")
        before=hashes(self.project)
        self.install(self.legacy/"modules/project-management")
        self.assertEqual(hashes(self.project),before)
