"""UP-06.5/07.1 released-package walkthrough; not real AI workflow acceptance."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
EXPECTED=json.loads((ROOT/"project-context/planning/UPGRADE_REMEDIATION_EVIDENCE.json").read_text(encoding="utf-8"))["finalPackages"]


EXPECTED["core"]={"version":"0.2.2","digest":"9820fcba6fc80785efe2f2b24b559efe1190275c21d83a253580e408f59c4061"}

def inventory(project):
    return {p.relative_to(project).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in project.rglob("*") if p.is_file() and ".framework" not in p.relative_to(project).parts}


class ExternalPilotGuideTests(unittest.TestCase):
    def run_cli(self,script,args,cwd,env=None):
        result=subprocess.run([sys.executable,"-B",str(script),*args],cwd=cwd,env=env,
                              capture_output=True,text=True,encoding="utf-8",timeout=150)
        self.assertEqual(result.returncode,0,result.stderr+result.stdout)
        return json.loads(result.stdout)

    def test_fresh_install_walkthrough_and_installed_publication(self):
        with tempfile.TemporaryDirectory(prefix="aisdf-external-guide-") as folder:
            project=Path(folder)/"pilot-copy"; project.mkdir()
            # Simulated existing project. Never access a user project.
            (project/"app.py").write_bytes(b"# Existing application\n")
            (project/"docs").mkdir()
            (project/"docs"/"existing.md").write_bytes(b"# Existing documentation\n")
            (project/".gitignore").write_bytes(b"local-settings.json\n")
            (project/"local-settings.json").write_bytes(b'{"local":true}')
            before=inventory(project)
            # Consume immutable local release bytes, not the current working checkout.
            release_tool=ROOT/"releases/local_release.py"
            anchor=(ROOT/"releases/LOCAL_PILOT_UP06_5_REGISTRY.sha256").read_text(encoding="utf-8").strip()
            external=os.environ.get("AISDF_TEST_UP065_RELEASE_STORE")
            store=Path(external).absolute() if external else Path(folder)/"release-store"
            if not external:
                built=self.run_cli(release_tool,["build","--repo",str(ROOT),"--spec",
                    str(ROOT/"releases/LOCAL_PILOT_UP06_5_INPUT.json"),"--store",str(store)],ROOT)
                self.assertEqual(built["registrySha256"],anchor)
            common=["--store",str(store),"--registry-sha256",anchor]
            self.assertEqual(self.run_cli(release_tool,["verify",*common],ROOT)["result"],"verified-local-candidates")
            staging=Path(folder)/"extracted"; staging.mkdir()
            def release(cid,version):
                destination=staging/cid
                self.run_cli(release_tool,["extract",*common,"--component",cid,"--version",version,
                                           "--destination",str(destination)],ROOT)
                return destination
            mgr=release("manager","0.6.0")/"pilot.py"
            def cli(op,*args): return self.run_cli(mgr,[op,"--project",str(project),*args],project)
            self.assertEqual(cli("status")["result"],"not-installed")
            selected={}
            for rel,cid in [("core","core"),("modules/project-management","project-management"),
                            ("modules/requirement-engineering","requirement-engineering"),("publishing","document-publishing")]:
                source=release(cid,EXPECTED[rel]["version"])
                args=["--package",str(source)]
                plan=cli("plan",*args)
                self.assertEqual(plan["managerVersion"],"0.6.0")
                self.assertEqual(plan["action"],"install")
                self.assertIsNone(plan["migration"])
                self.assertEqual(plan["sourceDigest"],EXPECTED[rel]["digest"])
                self.assertEqual(plan["toVersion"],EXPECTED[rel]["version"])
                # This disposable test harness approves only its own fixture plans.
                result=cli("apply",*args,"--approve",plan["planDigest"])
                selected[cid]=EXPECTED[rel]["version"]
                state=cli("status")
                self.assertEqual(state["result"],"verified-managed-state")
                self.assertEqual(state["components"],selected)
                if cid=="core":
                    template=subprocess.check_output(["git","show","8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8:docs/architecture/examples/agent/AGENTS.template.md"],cwd=ROOT)
                    self.assertEqual((project/"AGENTS.md").read_bytes(),template)
                    self.assertEqual(plan["agentEntryPoint"]["action"],"create")
                    self.assertEqual(plan["agentEntryPoint"]["afterHash"],hashlib.sha256(template).hexdigest())
                    before["AGENTS.md"]=hashlib.sha256(template).hexdigest()
                else:
                    self.assertNotIn("agentEntryPoint",plan)
                self.assertEqual(state["agentEntryPoint"]["status"],"present")
                self.assertEqual(inventory(project),before)
                self.assertFalse((project/"documents").exists())
                self.assertFalse((project/".workspace").exists())
            self.assertFalse((project/".framework/manager").exists())
            for name in ("AGENT_WORKFLOW.md","AGENT_WORK_RECORD.md","AGENT_WORKSPACE.md"):
                self.assertTrue((project/".framework/core"/name).is_file())
            journals=list((project/".framework/transactions").rglob("journal.json"))
            self.assertEqual(len(journals),4)
            for journal in journals:
                self.assertEqual(json.loads(journal.read_text(encoding="utf-8"))["restoreRehearsal"]["status"],"pass")
            for cid in ("project-management","requirement-engineering"):
                self.assertTrue((project/".framework/modules"/cid/"AI.md").is_file())
            # Explicit test-only fixture selection, not real adoption or a live AI workflow.
            records=project/"documents/markdown/project-management/records"
            shutil.copytree(ROOT/"project-context/modules/project-management/examples",records)
            fixture_before=inventory(project)
            pub=project/".framework/infrastructure/document-publishing"
            # Working source is LF, historical package bytes are not. Use the extracted
            # runtime files; this fixture does not require Node/browser provisioning.
            env=dict(os.environ,AISDF_DIAGRAM_RUNTIME=str(staging/"document-publishing/diagram-runtime"))
            runtime=self.run_cli(pub/"runtime_check.py",[],project,env)
            self.assertEqual(runtime["status"],"python-dependencies-present")
            args=["--records",str(records),"--mapping",str(pub/"mappings/compositions.json"),
                  "--output",str(project/"documents"),"--recipe","pm-project-plan","--root","PLN-001"]
            for op in ("validate","publish","status"):
                self.run_cli(pub/"publish.py",[op,*args],project,env)
            self.assertEqual(len(list((project/"documents/generated").rglob("generation.json"))),1)
            self.assertTrue((project/"documents/index.html").is_file())
            self.assertTrue((project/"documents/version.html").is_file())
            after=inventory(project)
            self.assertTrue(all(after.get(p)==h for p,h in fixture_before.items()))
            self.assertEqual(cli("status")["components"],selected)
            print("Released Manager + 4 extracted component installs, 4 rehearsal journals, Project-owned AGENTS.md, 1 draft recipe (3 formats), prior files preserved")
