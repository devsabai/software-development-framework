"""Integrated MFM source candidate, exact existing distribution, disposable roots only."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "candidates/mfm"), str(ROOT / "manager")]
import pilot
import layout_transaction as tx
import shared_workflow as work
from shared_installation import CONFIG
del sys.path[:2]
from test_context_trust import context_documents

PM, RE = "project-management", "requirement-engineering"
APPROVED = {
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
ANCHOR = APPROVED["historicalRegistrySha256"][0]


def git(project, *args):
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_TERMINAL_PROMPT="0", GIT_ALLOW_PROTOCOL="file")
    return subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull,
                           "-c", "commit.gpgsign=false", "-C", str(project), *args],
                          env=env, check=True, capture_output=True).stdout


@unittest.skipUnless(os.environ.get("AISDF_MFM_RELEASE_STORE"),
                     "Independent existing distribution fixture required")
class IntegratedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = Path(os.environ["AISDF_MFM_RELEASE_STORE"]).absolute()
        cls.raw = git(ROOT, "show", APPROVED["sourceCommit"] + ":releases/git_distribution.py")
        if hashlib.sha256(cls.raw).hexdigest() != APPROVED["verifierSha256"]:
            raise AssertionError("Verifier anchor mismatch")
        verifier = types.ModuleType("mfm_test_verifier")
        exec(compile(cls.raw, "<reviewed-verifier>", "exec"), verifier.__dict__)
        _, cls.payloads, _ = verifier.verify(
            cls.original / "repository", APPROVED["distributionCommit"],
            APPROVED["registrySha256"], APPROVED["catalogSha256"])
        api = pilot.trusted_helper("context_trust")
        bundle = api.trusted_bundle(pilot, [(cls.original, ANCHOR)], "0.3.0", ANCHOR)
        release = bundle["release"]
        pin = {"id": "core.project-context", "version": "0.1.0",
               "bundleSha256": bundle["bundleSha256"],
               "origin": {"coreVersion": "0.3.0", **{k: release[k] for k in
                           ("sourceCommit", "packageSha256", "registrySha256")}}}
        cls.context = context_documents(pin)

    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aisdf-mfm-integrated-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.project = self.base / "project"
        self.store = self.project / ".framework/manager/releases/fixture"
        shutil.copytree(self.original, self.store)
        home = self.project / ".framework/manager"
        for name, data in self.payloads["manager", "0.11.0"].items():
            p = home / "bin/0.11.0" / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        vp = home / "bin/release-verifier/0.11.0/git_distribution.py"
        vp.parent.mkdir(parents=True)
        vp.write_bytes(self.raw)
        shared = {"schemaVersion": "0.1.0", "installationStrategy": "tracked",
                  "manager": APPROVED,
                  "activationPolicy": {"scope": "workspace", "defaultEnabled": False,
                                       "allowPersonalActivation": True}}
        (self.project / ".framework/project-config.json").write_bytes(pilot.canonical(shared))
        ctx = self.project / "project-context"
        ctx.mkdir()
        for name, data in zip(("README.md", "context.json", "project.md"), self.context):
            (ctx / name).write_bytes(data)
        self.opts = {"approved": APPROVED, "store": self.store}

    def selection(self, *domains):
        return {cid: {"version": ver, "registrySha256": ANCHOR}
                for cid, ver in [("core", "0.3.0"), *((cid, "0.1.2") for cid in domains)]}

    def install(self, *domains):
        p = tx.plan(self.project, **self.opts, selection=self.selection(*domains))
        result = tx.apply(self.project, p, approved_digest=p["planDigest"])
        self.assertIn(result["result"], {"committed", "no-op"})
        return p

    def personal(self, selected=None, profile="custom", project=None, store=None):
        project = project or self.project
        p = work.personal_plan(project, approved=APPROVED, store=store or self.store,
                               selected=selected, profile=profile)
        return work.apply_personal(project, p, approved_digest=p["planDigest"])

    def test_fresh_additive_noop_and_personal_gate(self):
        self.install(PM)
        ready = work.readiness(self.project, **self.opts)
        self.assertEqual(ready["context"], "pass")
        self.assertEqual(ready["activation"]["state"], "setup-required")
        self.assertFalse((self.project / CONFIG).exists())
        self.personal([PM])
        self.install(PM, RE)
        ready = work.readiness(self.project, **self.opts)
        self.assertEqual(ready["activation"]["enabled"], [PM])
        self.assertEqual(ready["activation"]["disabled"], [RE])
        selected = work.domain_session(self.project, **self.opts, requested=[PM], authorized=True)
        self.assertEqual(selected["entryPoints"], {PM: ".framework/installed/modules/" + PM + "/AI.md"})
        with self.assertRaises(ValueError):
            work.domain_session(self.project, **self.opts, requested=[RE], authorized=True)
        with self.assertRaises(ValueError):
            work.domain_session(self.project, **self.opts, requested=[PM], authorized=False)
        p = self.install(PM, RE)
        self.assertEqual(p["action"], "no-op")
        with self.assertRaises(pilot.PilotError):
            tx.plan(self.project, **self.opts, selection=self.selection(RE))

    def test_interrupted_additive_rolls_back(self):
        self.install(PM)
        before = tx._tree(self.project / ".framework/installed")
        p = tx.plan(self.project, **self.opts, selection=self.selection(PM, RE))
        original = tx._rename
        def interrupted(src, dst):
            if dst == self.project / ".framework/installed":
                raise OSError("fixture interruption before candidate publication")
            return original(src, dst)
        with patch.object(tx, "_rename", side_effect=interrupted):
            with self.assertRaises(OSError):
                tx.apply(self.project, p, approved_digest=p["planDigest"])
        with self.assertRaises(pilot.PilotError):
            work.readiness(self.project, **self.opts)
        q = tx.recover_plan(self.project, **self.opts)
        with self.assertRaises(pilot.PilotError):
            tx.recover(self.project, q, **self.opts, approved_digest="invalid")
        result = tx.recover(self.project, q, **self.opts, approved_digest=q["recoveryDigest"])
        self.assertEqual(result["result"], "rolled-back")
        self.assertEqual(tx._tree(self.project / ".framework/installed"), before)
        self.assertEqual(work.readiness(self.project, **self.opts)["recovery"], "none-observed")

    def test_interrupted_fresh_after_publication_rolls_back(self):
        p = tx.plan(self.project, **self.opts, selection=self.selection(PM))
        original = tx._write
        def interrupted(path, journal, phase):
            if phase == "committed":
                raise OSError("fixture interruption after publication")
            return original(path, journal, phase)
        with patch.object(tx, "_write", side_effect=interrupted):
            with self.assertRaises(OSError):
                tx.apply(self.project, p, approved_digest=p["planDigest"])
        self.assertTrue((self.project / ".framework/installed").is_dir())
        q = tx.recover_plan(self.project, **self.opts)
        self.assertEqual(q["live"], p["after"])
        result = tx.recover(self.project, q, **self.opts, approved_digest=q["recoveryDigest"])
        self.assertEqual(result["result"], "rolled-back")
        self.assertFalse((self.project / ".framework/installed").exists())
        self.assertTrue((tx._root(self.project) / q["operationId"] / "discarded").is_dir())
        self.install(PM)

    def test_interrupted_staging_aborts_without_live_writes(self):
        p = tx.plan(self.project, **self.opts, selection=self.selection(PM))
        def interrupted(path, comps, payloads):
            path.mkdir()
            (path / "partial.txt").write_bytes(b"partial fixture")
            raise OSError("fixture staging interruption")
        with patch.object(tx, "_stage", side_effect=interrupted):
            with self.assertRaises(OSError):
                tx.apply(self.project, p, approved_digest=p["planDigest"])
        self.assertFalse((self.project / ".framework/installed").exists())
        q = tx.recover_plan(self.project, **self.opts)
        result = tx.recover(self.project, q, **self.opts, approved_digest=q["recoveryDigest"])
        self.assertEqual(result["result"], "aborted")
        self.assertTrue((tx._root(self.project) / q["operationId"] / "candidate/partial.txt").is_file())
        self.install(PM)

    def test_stale_plan_context_and_profile(self):
        self.install(PM, RE)
        profiles = self.project / ".framework/team-profiles.json"
        profiles.write_bytes(pilot.canonical({"schemaVersion": "0.1.0",
            "profiles": {"manager": {"enabledModules": [PM]}}}))
        plan = work.personal_plan(self.project, **self.opts, profile="manager")
        profiles.write_bytes(pilot.canonical({"schemaVersion": "0.1.0",
            "profiles": {"manager": {"enabledModules": [RE]}}}))
        with self.assertRaises(pilot.PilotError):
            work.apply_personal(self.project, plan, approved_digest=plan["planDigest"])
        self.assertFalse((self.project / CONFIG).exists())
        self.personal(profile="manager")
        self.assertEqual(work.readiness(self.project, **self.opts)["activation"]["enabled"], [RE])
        ctx = self.project / "project-context/project.md"
        ctx.write_bytes(ctx.read_bytes() + b"\nChanged narrative\n")
        p = tx.plan(self.project, **self.opts, selection=self.selection(PM, RE))
        ctx.write_bytes(ctx.read_bytes() + b"\nChanged again\n")
        with self.assertRaises(pilot.PilotError):
            tx.apply(self.project, p, approved_digest=p["planDigest"])

    def test_disposable_git_clone_same_bytes_different_activation(self):
        self.install(PM, RE)
        git(self.project, "init", "-q")
        shutil.copyfile(ROOT / "candidates/mfm/shared_installation_gitignore.txt",
                        self.project / ".gitignore")
        (self.project / ".gitattributes").write_bytes(b".framework/** -text !eol\n")
        git(self.project, "add", ".")
        git(self.project, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "Disposable shared baseline")
        self.personal([PM])
        clone = self.base / "clone"
        git(self.base, "clone", "--no-local", str(self.project), str(clone))
        self.assertFalse((clone / CONFIG).exists())
        clone_store = clone / ".framework/manager/releases/fixture"
        shutil.copytree(self.original, clone_store)
        self.personal([RE], project=clone, store=clone_store)
        first = work.readiness(self.project, **self.opts)
        second = work.readiness(clone, approved=APPROVED, store=clone_store)
        self.assertEqual(first["lockSha256"], second["lockSha256"])
        self.assertEqual(first["manifestSha256"], second["manifestSha256"])
        self.assertEqual(first["activation"]["enabled"], [PM])
        self.assertEqual(second["activation"]["enabled"], [RE])
        self.assertEqual(git(self.project, "status", "--porcelain"), b"")
        self.assertEqual(git(clone, "status", "--porcelain"), b"")
        marker = self.base / "mfm-disposable.json"
        marker.write_bytes(pilot.canonical({"scope": "source-disposable-only", "project": "clone"}))
        trust = self.base / "independent-trust.json"
        trust.write_bytes(pilot.canonical(APPROVED))
        cli = [sys.executable, "-B", str(ROOT / "candidates/mfm/mfm_operator.py"),
               "--fixture-root", str(self.base), "--project", str(clone),
               "--trust-file", str(trust), "--trust-sha256", hashlib.sha256(trust.read_bytes()).hexdigest(),
               "--store", str(clone_store)]
        result = subprocess.run([*cli, "session", "--domain", RE, "--authorized"],
                                capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        self.assertEqual(json.loads(result.stdout)["selected"], [RE])
        denied = subprocess.run([*cli, "session", "--domain", PM, "--authorized"],
                                capture_output=True)
        self.assertNotEqual(denied.returncode, 0)
        marker.unlink()
        self.assertNotEqual(subprocess.run([*cli, "status"], capture_output=True).returncode, 0)
