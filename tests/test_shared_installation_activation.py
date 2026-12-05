"""DEC-071 source candidate tests; no actual installation/migration/release."""
import hashlib
import importlib.util
import os
import types
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "candidates/mfm"), str(ROOT / "manager")]
import shared_installation as candidate
import pilot
del sys.path[:2]
a = candidate.activation
PM, RE = "project-management", "requirement-engineering"


def fixture(root):
    """Synthetic portable metadata from source descriptors; never trusted release evidence."""
    installed = root / ".framework/installed"
    comps = {}
    for cid, source in (("core", ROOT / "core"), (PM, ROOT / "modules" / PM),
                        (RE, ROOT / "modules" / RE)):
        pkg = pilot.package(source)
        dst = pilot.payload_root(installed, cid)
        for name in pkg["files"]:
            path = dst / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, path)
        comps[cid] = {k: pkg[k] for k in ("kind", "version", "files", "digest")}
        comps[cid]["release"] = {"sourceCommit": "1" * 40,
                                "componentTag": cid + "/v" + pkg["version"],
                                "packageSha256": "2" * 64,
                                "registrySha256": "3" * 64,
                                "releaseManifestSha256": "4" * 64}
    for name, raw in pilot.portable_metadata(comps).items():
        (installed / name).write_bytes(raw)


class ExactReleaseTests(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("AISDF_MFM_RELEASE_STORE"),
                         "Explicit approved 0.11 local distribution fixture required")
    def test_exact_tracked_manager_and_components(self):
        approved = {
            "version": "0.11.0", "sourceCommit": "881666e43bfd627de2f7bf3164b96b503d616df5",
            "distributionCommit": "e6bad6be9f5d2eb4cf9bd776d78d7c74ee08c2d2",
            "catalogSha256": "1d9c6d5d723edebef6e91b0aae5755c07d22bd37c7cd18d4f4abde000009d600",
            "registrySha256": "27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51",
            "historicalRegistrySha256": [
                "e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624",
                "07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0"],
            "manifestSha256": "ed8a1c6864192b70b9d1f08c7710706ee3dd69a6227eea6578fa043232490dbd",
            "payloadDigest": "0d18d385e7f0baad3438f658312fe493dac1be46ce826727b80c7f4086abb695",
            "verifierSha256": "f4f967bff7e1c1813edbb92785f4eabc8fa7009441bbea99f617c0714e1b1b12"}
        raw = subprocess.check_output(["git", "-C", str(ROOT), "show",
                                      approved["sourceCommit"] + ":releases/git_distribution.py"])
        self.assertEqual(hashlib.sha256(raw).hexdigest(), approved["verifierSha256"])
        verifier = types.ModuleType("verified_fixture_verifier")
        exec(compile(raw, "<reviewed-verifier>", "exec"), verifier.__dict__)
        original = Path(os.environ["AISDF_MFM_RELEASE_STORE"]).absolute()
        catalogue, payloads, _ = verifier.verify(
            original / "repository", approved["distributionCommit"],
            approved["registrySha256"], approved["catalogSha256"])
        with tempfile.TemporaryDirectory(prefix="aisdf-mfm-exact-") as temp:
            project = Path(temp) / "project"
            store = project / ".framework/manager/releases/fixture"
            shutil.copytree(original, store)
            home = project / ".framework/manager"
            installed = project / ".framework/installed"
            def write_payload(dst, payload):
                for name, data in payload.items():
                    path = dst / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
            write_payload(home / "bin/0.11.0", payloads["manager", "0.11.0"])
            vp = home / "bin/release-verifier/0.11.0/git_distribution.py"
            vp.parent.mkdir(parents=True)
            vp.write_bytes(raw)
            shared = {"schemaVersion": "0.1.0", "installationStrategy": "tracked",
                      "manager": approved,
                      "activationPolicy": {"scope": "workspace", "defaultEnabled": False,
                                           "allowPersonalActivation": True}}
            (project / ".framework/project-config.json").write_bytes(pilot.canonical(shared))
            historical = approved["historicalRegistrySha256"][0]
            comps = {}
            for cid, version in (("core", "0.3.0"), (PM, "0.1.2"), (RE, "0.1.2"),
                                 ("document-publishing", "0.11.1")):
                payload = payloads[cid, version]
                write_payload(pilot.payload_root(installed, cid), payload)
                row = pilot.trust_rows(store, historical)[cid, version]
                m = pilot.release_manifest(store, row)
                comps[cid] = pilot.trusted_entry(cid, {
                    "kind": row["kind"], "version": version, "digest": m["payloadDigest"],
                    "files": m["files"]}, [(store, historical)], anchor=historical)
            for name, data in pilot.portable_metadata(comps).items():
                (installed / name).write_bytes(data)
            verified = candidate.verify_shared_baseline(project, approved=approved, store=store)
            self.assertEqual(verified["provenance"], "verified-local-release")
            self.assertEqual(verified["distributionFiles"], 229)
            self.assertEqual(verified["readiness"], "not-assessed")
            # Same exact release data is insufficient if tracked operator bytes drift.
            (home / "bin/0.11.0/README.md").write_bytes(b"drift")
            with self.assertRaises(pilot.PilotError):
                candidate.verify_shared_baseline(project, approved=approved, store=store)


class ActivationTests(unittest.TestCase):
    def test_missing_empty_and_full(self):
        self.assertEqual(a.evaluate(None, [PM, RE])["state"], "setup-required")
        self.assertEqual(a.evaluate(a.candidate([PM, RE], []), [PM, RE])["disabled"], [PM, RE])
        self.assertEqual(a.evaluate(a.candidate([PM, RE], [RE, PM]), [PM, RE])["enabled"], [PM, RE])

    def test_invalid_config_fails_closed(self):
        bad = [b'{', b'{"schemaVersion":"0.1.0","schemaVersion":"0.1.0"}',
               b'{"schemaVersion":"0.1.0","profile":"custom","enabledModules":["core"]}',
               b'{"schemaVersion":"0.1.0","profile":"custom","enabledModules":["project-management","project-management"]}',
               b'{"schemaVersion":"0.1.0","profile":"custom","enabledModules":["software-architecture"]}',
               b'{"schemaVersion":"0.2.0","profile":"custom","enabledModules":[]}',
               b'{"schemaVersion":"0.1.0","profile":"custom","enabledModules":[],"extra":true}',
               b'{"schemaVersion":"0.1.0","profile":"custom","enabledModules":[NaN]}',
               b'\xff', b' ' * (a.MAX_BYTES + 1)]
        for raw in bad:
            with self.subTest(raw=raw[:100]):
                result = a.evaluate(raw, [PM, RE])
                self.assertEqual(result["state"], "invalid")
                self.assertEqual(result["enabled"], [])

    def test_new_domain_never_auto_enabled_and_removed_domain_requires_reconcile(self):
        raw = a.candidate([PM], [PM])
        self.assertEqual(a.evaluate(raw, [PM, RE])["disabled"], [RE])
        self.assertEqual(a.evaluate(raw, [RE])["state"], "invalid")

    def test_session_requires_readiness_scope_and_enabled_domain(self):
        raw = a.candidate([PM, RE], [PM])
        self.assertEqual(a.session_selection(raw, [PM, RE], [PM],
                                             trusted_ready=True, authorized=True), [PM])
        for selected, ready, auth in [([RE], True, True), ([PM], False, True),
                                      ([PM], True, False), ([PM, RE], True, True)]:
            with self.assertRaises(a.ActivationError):
                a.session_selection(raw, [PM, RE], selected,
                                    trusted_ready=ready, authorized=auth)

    def test_profile_does_not_grant_authority(self):
        raw = a.candidate([PM, RE], [], "project-manager")
        self.assertEqual(a.evaluate(raw, [PM, RE])["enabled"], [])
        with self.assertRaises(a.ActivationError):
            a.session_selection(raw, [PM, RE], [PM], trusted_ready=True, authorized=True)


class LayoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aisdf-mfm-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.project = self.base / "project"
        fixture(self.project)

    def configure_fixture(self, root, selected):
        path = root / candidate.CONFIG
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(a.candidate([PM, RE], selected))

    def test_two_workspaces_same_baseline_different_activation(self):
        other = self.base / "other"
        shutil.copytree(self.project, other)
        self.configure_fixture(self.project, [PM])
        self.configure_fixture(other, [RE])
        first, second = candidate.inspect(self.project), candidate.inspect(other)
        for key in ("components", "manifestSha256", "lockSha256"):
            self.assertEqual(first[key], second[key])
        self.assertEqual(first["activation"]["enabled"], [PM])
        self.assertEqual(second["activation"]["enabled"], [RE])
        self.assertEqual(first["readiness"], "not-assessed")
        shutil.rmtree(self.project / ".workspace")
        after = candidate.inspect(self.project)
        self.assertEqual(after["lockSha256"], first["lockSha256"])
        self.assertEqual(after["activation"]["state"], "setup-required")

    def test_plan_is_read_only_and_bound_to_snapshot(self):
        first = candidate.inspect(self.project)
        plan = candidate.activation_plan(self.project, [PM])
        self.assertFalse(plan["applySupported"])
        self.assertEqual(plan["lockSha256"], first["lockSha256"])
        self.assertFalse((self.project / ".workspace").exists())
        self.configure_fixture(self.project, [PM])
        self.assertEqual(candidate.activation_plan(self.project, [PM])["action"], "no-op")

    def test_personal_setup_persistence_and_stale_plan(self):
        # Fixture preflight is not trusted real-project readiness.
        def fixture_preflight(root):
            self.assertEqual(root, self.project)
            self.assertEqual(candidate.inspect(root)["readiness"], "not-assessed")

        plan = candidate.activation_plan(self.project, [PM])
        result = candidate._persist_personal_selection(self.project, plan, preflight=fixture_preflight)
        self.assertEqual(result["activation"]["enabled"], [PM])
        self.assertEqual(candidate.inspect(self.project)["lockSha256"], plan["lockSha256"])
        with self.assertRaises(pilot.PilotError):
            candidate._persist_personal_selection(self.project, plan, preflight=fixture_preflight)
        no_op = candidate.activation_plan(self.project, [PM])
        self.assertEqual(candidate._persist_personal_selection(
            self.project, no_op, preflight=fixture_preflight)["result"], "no-op")
        disabled = candidate.activation_plan(self.project, [])
        self.assertEqual(candidate._persist_personal_selection(
            self.project, disabled, preflight=fixture_preflight)["activation"]["enabled"], [])

    def test_git_workspace_protection_and_preflight(self):
        subprocess.run(["git", "init", "-q", str(self.project)], check=True, capture_output=True)
        plan = candidate.activation_plan(self.project, [PM])
        with self.assertRaises(pilot.PilotError):
            candidate._persist_personal_selection(self.project, plan, preflight=lambda root: None)
        self.assertFalse((self.project / ".workspace").exists())
        shutil.copyfile(ROOT / "candidates/mfm/shared_installation_gitignore.txt",
                        self.project / ".gitignore")
        def denied(root):
            raise pilot.PilotError("readiness blocked")
        with self.assertRaises(pilot.PilotError):
            candidate._persist_personal_selection(self.project, plan, preflight=denied)
        self.assertFalse((self.project / ".workspace").exists())
        result = candidate._persist_personal_selection(self.project, plan, preflight=lambda root: None)
        self.assertEqual(result["activation"]["enabled"], [PM])
        subprocess.run(["git", "-C", str(self.project), "add", "-f", "--", str(candidate.CONFIG)],
                       check=True, capture_output=True)
        with self.assertRaises(pilot.PilotError):
            candidate._persist_personal_selection(
                self.project, candidate.activation_plan(self.project, [RE]), preflight=lambda root: None)

    def test_drift_even_if_disabled(self):
        self.configure_fixture(self.project, [PM])
        (self.project / ".framework/installed/modules" / RE / "AI.md").write_text("drift")
        with self.assertRaises(pilot.PilotError):
            candidate.inspect(self.project)

    def test_metadata_mismatch_and_historical_layout(self):
        path = self.project / ".framework/installed/manifest.json"
        original = path.read_bytes()
        path.write_bytes(b"{}")
        with self.assertRaises(pilot.PilotError):
            candidate.inspect(self.project)
        path.write_bytes(original)
        (self.project / ".framework/core").mkdir()
        with self.assertRaises(pilot.PilotError):
            candidate.inspect(self.project)

    def test_unexpected_file_rejected(self):
        (self.project / ".framework/installed/core/extra.txt").write_text("unexpected")
        with self.assertRaises(pilot.PilotError):
            candidate.inspect(self.project)

    def test_config_link_rejected(self):
        path = self.project / candidate.CONFIG
        path.parent.mkdir(parents=True)
        other = self.base / "other.json"
        other.write_bytes(a.candidate([PM, RE], [PM]))
        try:
            path.symlink_to(other)
        except (OSError, NotImplementedError):
            self.skipTest("Host does not allow symlinks")
        with self.assertRaises(pilot.PilotError):
            candidate.inspect(self.project)

    def test_prospective_git_policy(self):
        subprocess.run(["git", "init", "-q", str(self.project)], check=True, capture_output=True)
        shutil.copyfile(ROOT / "candidates/mfm/shared_installation_gitignore.txt",
                        self.project / ".gitignore")
        tracked = [".framework/installed/core/README.md", ".framework/project-config.json",
                   ".framework/manager/bin/0.12.0/pilot.py",
                   "documents/markdown/task.md", "documents/generated/pm/root/GEN-001/doc.html",
                   "documents/versions/index.html", "documents/index.html", "documents/version.html"]
        ignored = [".workspace/config/framework.json", ".framework/manager/releases/a/repository/HEAD",
                   ".framework/manager/recovery/journal.json", ".framework/manager/plans/plan.json",
                   ".framework-manager/recovery/journal.json",
                   "documents/generated/pm/root/.publishing",
                   "documents/generated/pm/root/.stage-123/file.docx",
                   "documents/generated/pm/root/.pointer-123.json",
                   "documents/.portal-in-progress", "documents/.portal-123.tmp",
                   "documents/versions/.history-123.tmp"]
        for path, code in [(p, 1) for p in tracked] + [(p, 0) for p in ignored]:
            with self.subTest(path=path):
                p = subprocess.run(["git", "-C", str(self.project), "check-ignore", "-q", path],
                                   capture_output=True)
                self.assertEqual(p.returncode, code, p.stderr)
