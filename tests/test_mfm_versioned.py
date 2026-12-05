"""Versioned MFM candidate and fresh setup in independent disposable roots."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from mfm_v3_fixture import ROOT, build, git
from test_context_trust import context_documents

VERSIONS = {"core": "0.3.1", "project-management": "0.1.3",
            "requirement-engineering": "0.1.3", "document-publishing": "0.11.2"}


@unittest.skipUnless(os.environ.get("AISDF_MFM_RELEASE_STORE"),
                     "Independently reviewed existing V2 fixture required")
class VersionedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory(prefix="aisdf-mfm-v3-")
        cls.addClassCleanup(temp.cleanup)
        cls.base = Path(temp.name)
        if os.environ.get("AISDF_MFM_CONTROLLED_DIR"):
            from mfm_v3_fixture import load_controlled
            cls.source, cls.verifier, cls.store, cls.approved, cls.inventory, cls.count = load_controlled(
                cls.base, Path(os.environ["AISDF_MFM_CONTROLLED_DIR"]),
                os.environ["AISDF_MFM_CONTROLLED_TRUST_SHA256"],
                os.environ["AISDF_MFM_CONTROLLED_LAUNCHER_SHA256"])
        else:
            cls.source, cls.verifier, cls.store, cls.approved, cls.inventory, cls.count = build(
                cls.base, Path(os.environ["AISDF_MFM_RELEASE_STORE"]))
        cls.trust = cls.base / "independent-trust.json"
        cls.trust.write_text(json.dumps(cls.approved), encoding="utf-8")
        cls.docs = cls.base / "context"
        cls.docs.mkdir()
        pin = json.loads((ROOT / "project-context/context.json").read_bytes())["contract"]
        for name, data in zip(("README.md", "context.json", "project.md"), context_documents(pin)):
            (cls.docs / name).write_bytes(data)
        cls.selection = {cid: {"version": version, "registrySha256": cls.approved["registrySha256"]}
                         for cid, version in VERSIONS.items()}

    def setup_fresh(self, mode, label=None):
        parent = self.base / ("fixture-" + (label or mode))
        parent.mkdir()
        target = parent / "project"
        (parent / "mfm-disposable.json").write_text(
            json.dumps({"scope": "source-disposable-only", "project": "project"}), encoding="utf-8")
        args = {"mode": mode, "approved": self.approved, "store": str(self.store),
                "verifier": str(self.verifier), "docs": str(self.docs),
                "selection": self.selection if mode == "framework" else None}
        script = ("import sys,json; from pathlib import Path; "
                  "sys.path.insert(0,sys.argv[1]); import fresh_setup as f; "
                  "p=f.plan(sys.argv[2],sys.argv[3],**json.loads(sys.argv[4])); "
                  "assert not Path(sys.argv[3]).exists(); "
                  "r=f.apply(sys.argv[2],sys.argv[3],p,approved_digest=p['planDigest']); "
                  "print(json.dumps(r))")
        result = subprocess.run([sys.executable, "-B", "-c", script,
                                 str(self.source / "manager"), str(parent), str(target),
                                 json.dumps(args)], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        self.assertEqual(json.loads(result.stdout)["result"], "fresh-setup-verified")
        return parent, target

    def test_context_only_and_full_setup(self):
        _, ctx = self.setup_fresh("context-only")
        self.assertTrue((ctx / "project-context/context.json").is_file())
        self.assertFalse((ctx / ".framework/installed").exists())
        self.assertFalse((ctx / "AGENTS.md").exists())
        self.assertFalse((ctx / ".workspace").exists())
        parent, project = self.setup_fresh("framework")
        self.assertTrue((project / "AGENTS.md").is_file())
        self.assertFalse((project / ".workspace").exists())
        operator = project / ".framework/manager/bin/0.12.0/mfm_operator.py"
        local_store = project / ".framework/manager/releases/fixture"
        cli = [sys.executable, "-B", str(operator), "--fixture-root", str(parent),
               "--project", str(project), "--store", str(local_store),
               "--trust-file", str(self.trust),
               "--trust-sha256", hashlib.sha256(self.trust.read_bytes()).hexdigest()]
        def run(*args):
            result = subprocess.run([*cli, *args], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
            return json.loads(result.stdout)
        ready = run("status")
        self.assertEqual(ready["components"], VERSIONS)
        self.assertEqual(ready["context"], "pass")
        self.assertEqual(ready["activation"]["state"], "setup-required")
        self.assertEqual(ready["managerVersion"], "0.12.0")
        profile = project / ".framework/team-profiles.json"
        profile.write_text(json.dumps({"schemaVersion": "0.1.0",
                                      "profiles": {"pm": {"enabledModules": ["project-management"]}}}))
        plan = run("personal-plan", "--profile", "pm")
        file = parent / "personal-plan.json"
        file.write_text(json.dumps(plan), encoding="utf-8")
        run("personal-apply", "--plan", str(file), "--approve", plan["planDigest"])
        selected = run("session", "--domain", "project-management", "--authorized")
        self.assertEqual(selected["selected"], ["project-management"])
        denied = subprocess.run([*cli, "session", "--domain", "requirement-engineering",
                                 "--authorized"], capture_output=True)
        self.assertNotEqual(denied.returncode, 0)
        # The new Manager must not expose the historical mutating CLI.
        old = subprocess.run([sys.executable, "-B", str(operator.with_name("pilot.py")), "status"],
                             capture_output=True)
        self.assertNotEqual(old.returncode, 0)
        self.assertIn(b"Legacy CLI disabled", old.stderr)
        # Shared tracked payload is new versioned bytes, personal state excluded.
        git(project, "init", "-q", "--template=")
        git(project, "add", ".")
        self.assertNotIn(b".workspace/", git(project, "ls-files", "-z"))
        self.assertIn(b".framework/manager/bin/0.12.0/mfm_operator.py", git(project, "ls-files", "-z"))
        self.assertIn(b".framework/installed/core/module_activation.py", git(project, "ls-files", "-z"))
        self.assertNotIn(b".framework/manager/releases/", git(project, "ls-files", "-z"))
        # Independent launch of authenticated bytes (installed-project scope,
        # exercised only on this disposable target).
        launcher = self.base / "prepared-distribution/trusted_launch.py"
        launch = [sys.executable, "-I", "-B", str(launcher), "--project", str(project),
                  "--store", str(local_store), "--trust-file", str(self.trust),
                  "--trust-sha256", hashlib.sha256(self.trust.read_bytes()).hexdigest()]
        def verified(*args):
            result = subprocess.run([*launch, *args], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
            return json.loads(result.stdout)
        self.assertEqual(verified("status")["managerVersion"], "0.12.0")
        self.assertEqual(verified("git-check")["result"], "shared-index-verified")
        self.assertEqual(verified("session", "--domain", "project-management", "--authorized")["selected"],
                         ["project-management"])
        self.assertNotEqual(subprocess.run([*launch, "recover-plan"],
                                           capture_output=True).returncode, 0)
        personal = verified("personal-plan", "--enable", "requirement-engineering")
        local_plan = parent / "installed-personal-plan.json"
        local_plan.write_text(json.dumps(personal), encoding="utf-8")
        rejected = subprocess.run([*launch, "personal-apply", "--plan", str(local_plan),
                                   "--approve", "0"*64], capture_output=True)
        self.assertNotEqual(rejected.returncode, 0)
        verified("personal-apply", "--plan", str(local_plan), "--approve", personal["planDigest"])
        self.assertEqual(verified("session", "--domain", "requirement-engineering", "--authorized")["selected"],
                         ["requirement-engineering"])
        self.assertNotEqual(subprocess.run([*launch, "session", "--domain", "project-management",
                                           "--authorized"], capture_output=True).returncode, 0)
        # Staged managed bytes must match live trusted bytes.
        staged = project / ".framework/installed/core/README.md"
        original = staged.read_bytes()
        staged.write_bytes(original + b"\nstaged drift\n")
        git(project, "add", str(staged.relative_to(project)))
        staged.write_bytes(original)
        self.assertNotEqual(subprocess.run([*launch, "git-check"], capture_output=True).returncode, 0)
        git(project, "add", str(staged.relative_to(project)))
        self.assertEqual(verified("git-check")["result"], "shared-index-verified")
        # No unverified tracked code may run even when its main file is changed.
        marker = parent / "untrusted-executed"
        raw = operator.read_bytes()
        operator.write_bytes(("from pathlib import Path\nPath("+repr(str(marker))+").touch()\n").encode())
        result = subprocess.run([*launch, "status"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(marker.exists())
        operator.write_bytes(raw)
        self.assertEqual(verified("status")["activation"]["enabled"], ["requirement-engineering"])

    def test_legacy_layout_transition_and_rollback_rehearsal(self):
        parent, prepared = self.setup_fresh("framework", "transition")
        project = parent / "legacy"
        project.mkdir()
        # Exact current historical installed bytes, copied into a disposable root.
        shutil.copytree(ROOT / ".framework", project / ".framework")
        home = project / ".framework-manager"
        shutil.copytree(ROOT / ".framework-manager/bin", home / "bin")
        shutil.copytree(Path(os.environ["AISDF_MFM_RELEASE_STORE"]), home / "releases/011")
        (home / "recovery").mkdir()
        shutil.copytree(self.docs, project / "project-context")
        for name in ("AGENTS.md", ".gitignore", ".gitattributes"):
            shutil.copyfile(ROOT / name, project / name)
        records = project / "documents/markdown"
        shutil.copytree(ROOT / "documents/markdown", records)
        (project / "app.py").write_bytes(b"# preserved fixture application\\n")
        marker = {"scope": "source-disposable-only", "project": "legacy", "prepared": "project"}
        (parent / "mfm-transition-fixture.json").write_text(json.dumps(marker), encoding="utf-8")
        script = ("import sys,json; sys.path[:0]=sys.argv[1:3]; import transition_rehearsal as t; "
                  "parent,project,prepared=sys.argv[3:6]; approved=json.loads(sys.argv[6]); "
                  "p=t.plan(parent,project,prepared,approved=approved); "
                  "r=t.apply(parent,project,prepared,p,approved_digest=p['planDigest']); "
                  "assert r['result']=='rehearsal-verified'; "
                  "q=t.rollback_plan(parent,project,prepared); "
                  "b=t.rollback(parent,project,prepared,q,approved_digest=q['recoveryDigest']); "
                  "print(json.dumps({'forward':r,'rollback':b}))")
        result = subprocess.run([sys.executable, "-B", "-c", script,
                                 str(self.source / "manager"), str(ROOT / "candidates/mfm"),
                                 str(parent), str(project), str(prepared), json.dumps(self.approved)],
                                capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        output = json.loads(result.stdout)
        self.assertEqual(output["forward"]["state"], VERSIONS)
        self.assertEqual(output["rollback"]["result"], "historical-restoration-verified")
        self.assertTrue((project / ".framework/core/core.json").is_file())
        self.assertTrue((project / ".framework-manager/bin/0.11.0/pilot.py").is_file())
        self.assertEqual((project / "app.py").read_bytes(), b"# preserved fixture application\\n")

    def test_exact_migration_operator_backup_and_recovery(self):
        parent, prepared = self.setup_fresh("framework", "exact-transition")
        legacy = parent / "legacy"
        legacy.mkdir()
        shutil.copytree(ROOT / ".framework", legacy / ".framework")
        home = legacy / ".framework-manager"
        shutil.copytree(ROOT / ".framework-manager/bin", home / "bin")
        shutil.copytree(Path(os.environ["AISDF_MFM_RELEASE_STORE"]), home / "releases/011")
        (home / "recovery").mkdir()
        shutil.copytree(self.docs, legacy / "project-context")
        shutil.copyfile(ROOT / "project-context/framework-profile.md",
                        legacy / "project-context/framework-profile.md")
        for name in ("AGENTS.md", ".gitignore", ".gitattributes"):
            shutil.copyfile(ROOT / name, legacy / name)
        shutil.copytree(ROOT / "documents/markdown", legacy / "documents/markdown")
        (legacy / "app.py").write_bytes(b"# preserved application\n")
        config = legacy / ".workspace/config/preferences.json"
        config.parent.mkdir(parents=True)
        config.write_bytes(b'{"fixture":true}\n')
        git(legacy, "init", "-q", "--template=")
        git(legacy, "add", ".")
        git(legacy, "commit", "-qm", "Disposable historical baseline")
        (legacy / "app.py").write_bytes(b"# preserved dirty application\n")
        backup = parent / "backup"
        shutil.copytree(legacy, backup)
        handoff = parent / "handoff"
        handoff.mkdir()
        script = ("import sys,json; from pathlib import Path; "
                  "sys.path.insert(0,sys.argv[1]); import adoption_review as a; "
                  "before,after=a.propose(Path(sys.argv[2])); "
                  "out=Path(sys.argv[3]); approved=json.loads(sys.argv[4]); "
                  "after['project-context/framework-profile.md']=after['project-context/framework-profile.md'].replace("
                  "b'Pre-install proposal only',b'Disposable approved fixture')+"
                  "('\\nFixture exact anchors: '+json.dumps(approved)+'\\n').encode(); "
                  "[( (out/n).parent.mkdir(parents=True,exist_ok=True), (out/n).write_bytes(b)) for n,b in after.items()]")
        result = subprocess.run([sys.executable, "-B", "-c", script,
                                 str(ROOT / "candidates/mfm"), str(legacy), str(handoff),
                                 json.dumps(self.approved)], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        control = parent / "control"
        control.mkdir()
        store = prepared / ".framework/manager/releases/fixture"
        cli = [sys.executable, "-I", "-B", str(self.base / "prepared-distribution/trusted_launch.py"),
               "--project", str(prepared), "--store", str(store), "--trust-file", str(self.trust),
               "--trust-sha256", hashlib.sha256(self.trust.read_bytes()).hexdigest()]
        roots = ["--legacy-project", str(legacy), "--backup", str(backup),
                 "--control", str(control), "--handoff", str(handoff)]
        def run(op, *args):
            result = subprocess.run([*cli, op, *roots, *args], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
            return json.loads(result.stdout)
        policy = "full-project-except-volatile-workspace-retain-config-v1"
        p = run("transition-plan", "--backup-policy", policy)
        self.assertEqual(p["afterComponents"], VERSIONS)
        pf = parent / "transition-plan.json"
        pf.write_text(json.dumps(p), encoding="utf-8")
        bad = subprocess.run([*cli, "transition-apply", *roots, "--plan", str(pf),
                              "--approve", "0"*64], capture_output=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertFalse(any(control.iterdir()))
        self.assertTrue((legacy / ".framework/core/core.json").is_file())
        result = run("transition-apply", "--plan", str(pf), "--approve", p["planDigest"])
        self.assertEqual(result["result"], "transition-complete-pending-git-review")
        self.assertFalse((legacy / ".framework-manager").exists())
        self.assertTrue((legacy / ".framework/installed/core/core.json").is_file())
        self.assertEqual((legacy / "app.py").read_bytes(), b"# preserved dirty application\n")
        self.assertEqual(config.read_bytes(), b'{"fixture":true}\n')
        q = run("transition-recover-plan")
        rf = parent / "transition-recovery.json"
        rf.write_text(json.dumps(q), encoding="utf-8")
        self.assertEqual(run("transition-recover", "--plan", str(rf),
                             "--approve", q["recoveryDigest"])["result"],
                         "historical-restoration-verified")
        self.assertTrue((legacy / ".framework/core/core.json").is_file())
        self.assertTrue((legacy / ".framework-manager/bin/0.11.0/pilot.py").is_file())
        self.assertFalse((legacy / ".project-context-operation").exists())
        self.assertEqual((legacy / "app.py").read_bytes(), b"# preserved dirty application\n")
        # Independent backup drift must block before any live mutation.
        control2 = parent / "control-interruption"
        control2.mkdir()
        roots[roots.index("--control")+1] = str(control2)
        original = (backup / "app.py").read_bytes()
        (backup / "app.py").write_bytes(b"unreviewed backup change\n")
        denied = subprocess.run([*cli, "transition-plan", *roots, "--backup-policy", policy],
                                capture_output=True)
        self.assertNotEqual(denied.returncode, 0)
        self.assertFalse(any(control2.iterdir()))
        (backup / "app.py").write_bytes(original)
        p2 = run("transition-plan", "--backup-policy", policy)
        # Inject one failure into the exact composed candidate after displacing
        # the historical Framework. Recovery runs through the verified CLI.
        pf2 = parent / "interruption-plan.json"
        pf2.write_text(json.dumps(p2), encoding="utf-8")
        inject = ("import sys,json; from pathlib import Path; "
                  "sys.path.insert(0,sys.argv[1]); import migration_operator as m; "
                  "from unittest.mock import patch; "
                  "p=json.loads(Path(sys.argv[2]).read_bytes()); "
                  "roots=[p['roots'][n]['path'] for n in ('project','prepared','backup','control','handoff')]; "
                  "original=m._rename; "
                  "exec(\"def interrupted(src,dst):\\n if dst.name=='retired-manager': raise OSError('injected interruption')\\n return original(src,dst)\"); "
                  "patcher=patch.object(m,'_rename',side_effect=interrupted); patcher.start(); "
                  "m.apply(*roots,p,approved=p['operator'],store=p['store'],approved_digest=p['planDigest'])")
        failed = subprocess.run([sys.executable,"-B","-c",inject,
                                 str(self.source / "manager"),str(pf2)],capture_output=True)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn(b"injected interruption", failed.stderr)
        self.assertFalse((legacy / ".framework").exists())
        self.assertTrue((legacy / ".project-context-operation").is_file())
        r2 = run("transition-recover-plan")
        rf2 = parent / "interruption-recovery.json"
        rf2.write_text(json.dumps(r2), encoding="utf-8")
        self.assertEqual(run("transition-recover", "--plan", str(rf2),
                             "--approve", r2["recoveryDigest"])["result"],
                         "historical-restoration-verified")
        self.assertTrue((legacy / ".framework/core/core.json").is_file())
        self.assertFalse((legacy / ".project-context-operation").exists())
        self.assertEqual((legacy / "app.py").read_bytes(), b"# preserved dirty application\n")

    def test_versioned_publishing_and_shared_index(self):
        project = self.base / "publisher"
        project.mkdir()
        records = project / "documents/markdown/project-management"
        shutil.copytree(ROOT / "project-context/modules/project-management/examples", records)
        source = self.source / "publishing"
        mapping = project / "mapping.json"
        style = project / "style.json"
        shutil.copyfile(source / "mappings/compositions.json", mapping)
        shutil.copyfile(source / "styles/default.json", style)
        git(project, "init", "-q", "--template=")
        script = ("import sys,json; from pathlib import Path; sys.path.insert(0,sys.argv[1]); "
                  "import publish,shared_output_review as review,model,subprocess; "
                  "root=Path(sys.argv[2]); records=root/'documents/markdown/project-management'; "
                  "mapping=root/'mapping.json'; style=root/'style.json'; out=root/'documents'; "
                  "m=publish.publish(records,mapping,style,out,'pm-task-register','PLN-001'); "
                  "assert m['generatorVersion']=='0.11.2'; "
                  "r=review.review_shared_tree(out,[(records,mapping,style,'pm-task-register','PLN-001')]); "
                  "subprocess.run(['git','-C',str(root),'add','.'],check=True); "
                  "g=review.review_git_index(root,out,r); print(json.dumps(g))")
        result = subprocess.run([sys.executable, "-B", "-c", script, str(source), str(project)],
                                capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        self.assertEqual(json.loads(result.stdout)["status"], "reviewed-index-matches")

    def test_independent_component_composition(self):
        self.assertGreater(self.count, 229)
        self.assertEqual(self.inventory["components"]["manager"]["version"], "0.12.0")
        core = self.source / "core"
        desc = json.loads((core / "core.json").read_bytes())
        self.assertEqual(desc["version"], "0.3.1")
        self.assertEqual(desc["moduleActivation"]["scope"], "workspace")
        self.assertEqual((core / "context/bundle.json").read_bytes(),
                         (ROOT / "core/context/bundle.json").read_bytes())
        for cid in ("project-management", "requirement-engineering"):
            desc = json.loads((self.source / "modules" / cid / "module.json").read_bytes())
            self.assertEqual(desc["compatibility"]["core"], ">=0.3.1 <0.3.2")
            self.assertEqual(desc["update"]["directFrom"], ["0.1.2"])
        self.assertEqual(json.loads((ROOT / "core/core.json").read_bytes())["version"], "0.3.0")
