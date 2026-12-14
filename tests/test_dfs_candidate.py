"""DFS source acceptance: static documents and disposable copy scenarios.

Tests are authoring evidence only. No consumer installer, executable gate,
live adoption, actual domain acceptance or independent AI session claim.
Python and Git used here are test tools, not consumer requirements.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "candidates/dfs/knowledge"
MAP = json.loads((KNOWLEDGE.parent / "SOURCE_MAP.json").read_bytes())
DOMAINS = ("project-management", "requirement-engineering")

# Previously verified inherited document hashes; archive is not a test input.
INHERITED = {'core/AGENT_WORK_RECORD.md': '49cc822a2080fea4ba01e7aaf946b65f70ec86cbece9a4ba8959c59a9247252a', 'modules/project-management/ARTIFACT_SPECIFICATION.md': '2a03084225582518a5bb3c767a2c8f6db395a32e8dee9c332f795994c1b1ac75', 'modules/project-management/CHANGELOG.md': '2d42bde3bfa6a5baaa26df507010d813f343354ce0018cd876e53e6dd007ba83', 'modules/project-management/PROCESS_SPECIFICATION.md': 'df73d18265342b99e1ed590a0f657ce30109fb79f107aa2510e414c3729b5187', 'modules/project-management/templates/README.md': '7446617bc02814b29dbafc94622aed30b2eef840027482365fa03b06aa333bd9', 'modules/project-management/templates/acceptance.template.md': '9a34692b5c18e3e33d5b8a41077fd850dfabbf6bf1b2e03fbc562023639959d4', 'modules/project-management/templates/agreement.template.md': 'ec059526b85419717e414cac1746b531ea98640483f9429b4170a88a2606c965', 'modules/project-management/templates/baseline.template.md': 'c364bca31f242c69f8780547a384680f061e15488e075ef4d16db7b51218f4bc', 'modules/project-management/templates/change.template.md': 'fc5573628a01ef06944eacc0a4dbe2e79e09c6a5f4fc99cba81a8ca60fe7d449', 'modules/project-management/templates/decision.template.md': '55d34c05a10eee9d74b21de1d983c07b1addafd5d89d0e96e7be89490c76dda3', 'modules/project-management/templates/issue.template.md': 'ca466717448e25f1293aca6a6d17c2aee9fe1cd5e3d2f778c12733573b32c321', 'modules/project-management/templates/meeting.template.md': '8c74d9d524002948f813aed6d095805667d4d18172b8cf8215d95550feaf885b', 'modules/project-management/templates/milestone.template.md': '2c273f1ea07e2a1d7838561623dd23273e9e3b71123e4ff42e02d8cf4ca67a20', 'modules/project-management/templates/objective.template.md': 'ce7a990487c4485b2a4f97e3f0c3dbb303dac3144a93cc89f68a725af84bc113', 'modules/project-management/templates/plan.template.md': '11bec71b5f9c1a0621654695ae66e958c4be9e5d7aac3cc98d1f4e452fe4f76d', 'modules/project-management/templates/progress.template.md': 'fe8867d343772ad38d255fc24c5c7fb06b0909d6f2919296eb31eb5f4d6efedf', 'modules/project-management/templates/review.template.md': '9cb7695f675ae805ec3d7e756e64aaff475ebb5c3a46b55ae242a2113e7657e1', 'modules/project-management/templates/risk.template.md': '9f033daecd90fece534110030ae0ea011726c43e29fc752829f7124d8499427d', 'modules/project-management/templates/task.template.md': 'b664b6ffc4bfb991cdfaa8967876332fd46e43df534636e5cc02db921ac2948f', 'modules/requirement-engineering/ARTIFACT_SPECIFICATION.md': '93080a30f274c7cf99d4a56cf20159787a7154cefd6ea9b5428ec9bef52c5774', 'modules/requirement-engineering/CHANGELOG.md': '2d42bde3bfa6a5baaa26df507010d813f343354ce0018cd876e53e6dd007ba83', 'modules/requirement-engineering/PROCESS_SPECIFICATION.md': '4d92640aba45f9cdef31d700a0697fe41fa13fdc3ed5f6cacd3df79494b2aed5', 'modules/requirement-engineering/templates/README.md': 'fed10b111513da513874ab0fe219b435e3a9a34f0f656ca071122c90bccdaada', 'modules/requirement-engineering/templates/baseline.template.md': '153866eb3624fac02515a4ff7f12b71d55c01c381c74588f7c027cbbcf02eab6', 'modules/requirement-engineering/templates/business-rule.template.md': 'e83bac4b3f97cc6528e8df48828123569957f36c76a1867d7f070468af5ecf05', 'modules/requirement-engineering/templates/change.template.md': '4389b50713bc7eadd038fce1fa0540031eb52411b9b777fabb8c489d4fab12fd', 'modules/requirement-engineering/templates/need.template.md': 'f1c8d154495adcc3dea6bf3bab73208b7d393c5e6b477e7c30fadaa42924d408', 'modules/requirement-engineering/templates/product-context.template.md': 'e2f40a18c51b0055d465493aab7ecaa8eb43345f2efa80adda4c677810f2bedb', 'modules/requirement-engineering/templates/requirement.template.md': '528c887fbb3e4d9e67a7ac253b30540e14b9f16ca1231c340b4057ea7845b5a2', 'modules/requirement-engineering/templates/review.template.md': '0da5898ffd1a29706e9762d46cb0f799a28e80a8d16066007c738fa31e753130', 'modules/requirement-engineering/templates/specification.template.md': 'c35cf894dd31896c63466154fdcb701bc1353009af76392569258169604a3577'}
VALIDATION_SUFFIX = {'project-management': '40722a3507604eedb9c616fc9f528527cd58fe4e1fac2b6f7288a7b1ee975077', 'requirement-engineering': '781a59c85a0a872fcbc221bd87599a2cc036f2d0c83641ce7a5231e9eab6cdec'}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*") if p.is_file()}


def json_block(raw):
    return json.loads(raw.decode("utf-8").split("```json\n", 1)[1].split("\n```", 1)[0])


def links(root):
    for p in root.rglob("*.md"):
        for href in re.findall(r"\]\(([^)]+)\)", p.read_text(encoding="utf-8")):
            if href.startswith(("#", "https://", "http://")):
                continue
            yield p, (p.parent / href.split("#")[0]).resolve()


def copy_fixture_knowledge(project, selected):
    # Simulates the documented manual copy step in a disposable test only.
    # Does not inspect or mutate any actual consumer.
    assert set(selected) <= set(DOMAINS), "Only available pilot modules can be copied"
    dest = project / ".aisdf"
    dest.mkdir()
    for name in ("VERSION.md", "ADOPTION.md"):
        shutil.copyfile(KNOWLEDGE / name, dest / name)
    shutil.copytree(KNOWLEDGE / "core", dest / "core")
    shutil.copytree(KNOWLEDGE / "roles", dest / "roles")
    for domain in selected:
        shutil.copytree(KNOWLEDGE / "modules" / domain, dest / "modules" / domain)


def fresh_fixture_context(project, selected):
    t = KNOWLEDGE / "core/templates"
    ctx = project / "project-context"
    ctx.mkdir()
    shutil.copyfile(t / "context-readme.md", ctx / "README.md")
    shutil.copyfile(t / "context.json", ctx / "context.json")
    identity = (t / "project.md").read_text().replace("<approved Project name>", "Disposable Example").replace("<approved-project-id>", "disposable-example")
    (ctx / "project.md").write_text(identity.split("\n\nReplace identity placeholders")[0] + "\n", encoding="utf-8")
    selection = (t / "aisdf-selection.md").read_text()
    for name, domain in zip(("Project Management", "Requirement Engineering"), DOMAINS):
        if domain in selected:
            selection = selection.replace(name + ": not selected", name + ": selected")
    selection = selection.replace("<actual selection decision and scope; do not invent approval>", "Synthetic fixture selection; no actual Project authority.")
    (ctx / "aisdf-selection.md").write_text(selection, encoding="utf-8")
    shutil.copyfile(t / "AGENTS.md", project / "AGENTS.md")


class DfsSourceTests(unittest.TestCase):
    def test_static_inventory_and_provenance(self):
        candidate = files(KNOWLEDGE)
        self.assertEqual(len(candidate), 79)
        self.assertEqual(set(candidate), set(MAP["files"]))
        self.assertNotIn("SOURCE_MAP.json", candidate)
        self.assertTrue(all(Path(n).suffix in (".md", ".json") for n in candidate))
        self.assertTrue(all(b.endswith(b"\n") and b"\r" not in b and not b.startswith(b"\xef\xbb\xbf") for b in candidate.values()))
        for n, entry in MAP["files"].items():
            self.assertEqual(sha(candidate[n]), entry["candidateSha256"], n)
            if entry["disposition"] == "retained":
                self.assertEqual(entry["sourceSha256"], INHERITED[n], n)
                self.assertEqual(sha(candidate[n]), INHERITED[n], n)
        self.assertEqual({n for n, r in MAP["files"].items() if r["disposition"] == "retained"}, set(INHERITED))

    def test_role_catalog_and_planned_module_boundaries(self):
        roles = sorted((KNOWLEDGE / "roles").glob("*.md"))
        self.assertEqual(len(roles), 13)
        catalog = (KNOWLEDGE / "core/MODULE_CATALOG.md").read_text()
        planned = sorted(p for p in (KNOWLEDGE / "modules").iterdir() if p.name not in DOMAINS)
        self.assertEqual(len(planned), 10)
        for p in planned:
            self.assertEqual({f.name for f in p.iterdir()}, {"README.md"})
            self.assertIn("planned-not-implemented", (p / "README.md").read_text())
            self.assertIn(p.name, catalog)
        policy = (KNOWLEDGE / "core/ROLE_POLICY.md").read_text()
        for phrase in ("Primary Role", "Supporting Roles", "Advisor + Executor", "without reinstalling", "does not", "independence"):
            self.assertIn(phrase, policy)
        self.assertIn("planned-not-implemented", catalog)
        self.assertIn("Notify Human", catalog)
        self.assertIn("Do not copy", (KNOWLEDGE / "ADOPTION.md").read_text())
        with tempfile.TemporaryDirectory(prefix="dfs invalid module ") as td:
            with self.assertRaises(AssertionError):
                copy_fixture_knowledge(Path(td), ("software-design",))
            self.assertFalse((Path(td) / ".aisdf").exists())
        tooling = KNOWLEDGE.parent / "tooling-drafts"
        self.assertEqual(len(list(tooling.glob("*.md"))), 6)
        for f in tooling.glob("*.md"):
            self.assertIn("planned-not-implemented", f.read_text())

    def test_preserve_domain_contracts_and_templates(self):
        for domain, count in zip(DOMAINS, (14, 8)):
            p = KNOWLEDGE / "modules" / domain
            for name in ("ARTIFACT_SPECIFICATION.md", "PROCESS_SPECIFICATION.md"):
                rel = (p / name).relative_to(KNOWLEDGE).as_posix()
                self.assertEqual(sha((p / name).read_bytes()), INHERITED[rel])
            for rel, raw in files(p / "templates").items():
                self.assertEqual(sha(raw), INHERITED[(p / "templates" / rel).relative_to(KNOWLEDGE).as_posix()])
            self.assertEqual(len(list((p / "templates").glob("*.template.md"))), count)
            for t in (p / "templates").glob("*.template.md"):
                record = json_block(t.read_bytes())
                self.assertTrue(record["type"].startswith(domain + "."))
                self.assertTrue({"id", "title", "revision", "metadata"} <= set(record))
            new = (p / "VALIDATION.md").read_text()
            self.assertEqual(sha(new[new.index("V-02 "):].encode()), VALIDATION_SUFFIX[domain])

    def test_selected_subsets_and_links_non_git(self):
        for selected in ((), (DOMAINS[0],), (DOMAINS[1],), DOMAINS):
            with self.subTest(selected=selected), tempfile.TemporaryDirectory(prefix="dfs fixture ") as td:
                p = Path(td)
                (p / "app.txt").write_bytes(b"original application\r\n")
                copy_fixture_knowledge(p, selected)
                fresh_fixture_context(p, selected)
                self.assertFalse((p / ".git").exists())
                self.assertFalse((p / ".framework").exists())
                self.assertFalse((p / ".aisdf/SOURCE_MAP.json").exists())
                self.assertFalse((p / ".workspace").exists())
                self.assertFalse((p / "documents").exists())
                self.assertEqual((p / "app.txt").read_bytes(), b"original application\r\n")
                ctx = json.loads((p / "project-context/context.json").read_bytes())
                self.assertEqual(ctx["schemaVersion"], "documentation-first-v1")
                self.assertNotIn("contract", ctx)
                self.assertEqual(json_block((p / "project-context/project.md").read_bytes())["projectId"], "disposable-example")
                for f, target in links(p / ".aisdf"):
                    self.assertTrue(target.exists(), (f, target))
                    self.assertTrue(target.is_relative_to(p / ".aisdf"), (f, target))
                for f, target in links(p / "project-context"):
                    self.assertTrue(target.exists(), (f, target))
                self.assertEqual(len(list((p / ".aisdf/roles").glob("*.md"))), 13)
                if selected == DOMAINS:
                    self.assertEqual(len(files(p / ".aisdf")), 69)
                for planned in (KNOWLEDGE / "modules").iterdir():
                    if planned.name not in DOMAINS:
                        self.assertFalse((p / ".aisdf/modules" / planned.name).exists())
                for domain in DOMAINS:
                    self.assertEqual((p / ".aisdf/modules" / domain).exists(), domain in selected)
                    if domain in selected:
                        self.assertIn("No Manager/runtime activation is required.", (p / ".aisdf/modules" / domain / "AI.md").read_text())

    def test_existing_context_and_legacy_files_preserved(self):
        with tempfile.TemporaryDirectory(prefix="dfs legacy ") as td:
            p = Path(td)
            (p / ".framework").mkdir()
            (p / ".framework/legacy.txt").write_bytes(b"synthetic legacy payload")
            ctx = p / "project-context"
            ctx.mkdir()
            # Exact historical structure copied only into disposable fixture;
            # this does not authorize conversion or certify compatibility.
            for name in ("README.md", "context.json", "project.md"):
                shutil.copyfile(ROOT / "project-context" / name, ctx / name)
            (p / "AGENTS.md").write_bytes(b"# Existing rules\r\n")
            (p / "documents").mkdir()
            (p / "documents/existing.md").write_bytes(b"existing canonical content")
            before = files(p)
            copy_fixture_knowledge(p, (DOMAINS[0],))
            self.assertEqual({n: (p / n).read_bytes() for n in before}, before)
            self.assertNotIn("project-context/aisdf-selection.md", files(p))
            # Explicit profile transition is deliberately not simulated by copy.
            self.assertIn("Existing managed installations", (p / ".aisdf/ADOPTION.md").read_text())

    def test_scoped_update_preserves_project_and_detects_drift(self):
        with tempfile.TemporaryDirectory(prefix="dfs update ") as td:
            p = Path(td)
            copy_fixture_knowledge(p, DOMAINS)
            fresh_fixture_context(p, DOMAINS)
            (p / "documents").mkdir()
            (p / "documents/record.md").write_bytes(b"retained record")
            (p / "app.txt").write_bytes(b"application")
            # An earlier preview may have left this inert file in a consumer.
            legacy_map = p / ".aisdf/SOURCE_MAP.json"
            legacy_map.write_bytes(b"opaque prior-preview metadata; do not parse\n")
            before = files(p)
            rel = ".aisdf/core/README.md"
            path = p / rel
            old = path.read_bytes()
            # Simulate one independently reviewed change, not a new release.
            reviewed = old + b"\nSynthetic review note.\n"
            self.assertEqual(path.read_bytes(), old)
            path.write_bytes(reviewed)
            self.assertEqual(set(files(p)), set(before))
            self.assertEqual({n: b for n, b in files(p).items() if n != rel}, {n: b for n, b in before.items() if n != rel})
            self.assertEqual(legacy_map.read_bytes(), before[".aisdf/SOURCE_MAP.json"])
            self.assertIn("Unrelated extra files remain untouched unless Human explicitly approves", (p / ".aisdf/ADOPTION.md").read_text())
            # Another writer changed a reviewed subject: do not overwrite.
            path.write_bytes(reviewed + b"local customization\n")
            self.assertNotEqual(path.read_bytes(), reviewed)
            self.assertIn("verify current bytes have not drifted", (p / ".aisdf/ADOPTION.md").read_text())

    @unittest.skipUnless(shutil.which("git"), "Git optional; source preservation fixture only")
    def test_unrelated_git_index_and_files_preserved(self):
        with tempfile.TemporaryDirectory(prefix="dfs dirty ") as td:
            p = Path(td)
            env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
            env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0")
            def git(*args):
                return subprocess.check_output(["git", "--no-optional-locks", "-c", "core.hooksPath=" + os.devnull, "-C", str(p), *args], env=env)
            git("init", "-q", "--template=")
            (p / "app.txt").write_bytes(b"initial")
            git("add", "--", "app.txt")
            git("-c", "user.name=DFS Fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
            (p / "app.txt").write_bytes(b"staged")
            git("add", "--", "app.txt")
            (p / "app.txt").write_bytes(b"working")
            (p / ".gitignore").write_bytes(b"/private/\r\n")
            (p / ".gitattributes").write_bytes(b"*.bin filter=lfs diff=lfs merge=lfs -text\r\n")
            (p / "private").mkdir()
            (p / "private/settings").write_bytes(b"local")
            (p / "untracked.txt").write_bytes(b"unrelated")
            before = files(p)
            copy_fixture_knowledge(p, DOMAINS)
            fresh_fixture_context(p, DOMAINS)
            self.assertEqual({n: (p / n).read_bytes() for n in before}, before)
            self.assertEqual((p / ".git/index").read_bytes(), before[".git/index"])

    def test_continuity_contract_and_project_records_independent(self):
        with tempfile.TemporaryDirectory(prefix="dfs continuity ") as td:
            p = Path(td)
            copy_fixture_knowledge(p, DOMAINS)
            fresh_fixture_context(p, DOMAINS)
            self.assertEqual(sha((p / ".aisdf/core/AGENT_WORK_RECORD.md").read_bytes()), INHERITED["core/AGENT_WORK_RECORD.md"])
            (p / "documents").mkdir()
            (p / "documents/record.md").write_bytes(b"canonical fixture")
            before = files(p)
            work = p / ".workspace/work"
            work.mkdir(parents=True)
            (work / "local-note.md").write_bytes(b"synthetic disposable note")
            shutil.rmtree(p / ".workspace")  # Test fixture only.
            self.assertEqual(files(p), before)
            self.assertIn("visible scoped plan", (p / ".aisdf/core/AGENT_WORKFLOW.md").read_text())

    def test_plan_first_and_evidence_based_advisory_policy(self):
        workflow = (KNOWLEDGE / "core/AGENT_WORKFLOW.md").read_text()
        core = (KNOWLEDGE / "core/README.md").read_text()
        workspace = (KNOWLEDGE / "core/AGENT_WORKSPACE.md").read_text()
        role = (KNOWLEDGE / "core/ROLE_POLICY.md").read_text()
        adoption = (KNOWLEDGE / "ADOPTION.md").read_text()
        for phrase in (
            "Every execution starts with a plan",
            "single reversible step",
            "Read-only inquiry",
            "Persist in-progress step",
            "Save checkpoint immediately after step and before the next one",
            "verify actual side effects",
            "never blindly repeat it",
            "cross-session recovery is not guaranteed",
            "stop affected",
        ):
            self.assertIn(phrase.lower(), workflow.lower())
        for phrase in (
            "Separate observed facts",
            "assumptions and uncertainty",
            "tradeoffs and recommendation",
            "say so respectfully",
            "Human chooses the direction",
            "does not make an unsupported factual claim true",
        ):
            self.assertIn(phrase, workflow)
        self.assertIn("For every execution, plan before substantive work", core)
        self.assertIn("every execution when available", workspace)
        self.assertIn("evidence-based recommendations and respectful disagreement", role)
        self.assertIn("Adoption is execution", adoption)
        self.assertIn("same plan-first/checkpoint workflow", adoption)
        self.assertNotIn("Small reversible tasks need no AWR", workflow)

    def test_simulated_interrupted_step_reconciles_before_retry(self):
        # Disposable manual checkpoint scenario, not an actual independent AI session.
        with tempfile.TemporaryDirectory(prefix="dfs checkpoint ") as td:
            p = Path(td)
            work = p / ".workspace/work"
            work.mkdir(parents=True)
            subject = p / "feature.txt"
            subject.write_bytes(b"original\n")
            original = subject.read_bytes()
            intended = original + b"reviewed change\n"
            record = work / "AWR-001.md"
            sample = (KNOWLEDGE / "core/AGENT_WORK_RECORD.md").read_text()
            plan = json.loads(sample.split("```json\n", 1)[1].split("\n```", 1)[0])
            meta = plan["metadata"]
            meta["status"] = "in-progress"
            meta["inputs"] = [{"path": "feature.txt", "sha256": sha(original)}]
            meta["steps"] = [
                {"id": "S1", "title": "Edit fixture", "status": "in-progress",
                 "acceptanceCriteria": ["fixture matches intended bytes"],
                 "result": None, "evidence": [], "changedPaths": []},
                {"id": "S2", "title": "Verify result", "status": "pending",
                 "acceptanceCriteria": ["record actual verification"],
                 "result": None, "evidence": [], "changedPaths": []},
            ]
            meta["nextAction"] = "Edit fixture"
            def encode(data):
                return ("# Fixture work\n\n```json\n" + json.dumps(data, indent=2)
                        + "\n```\n").encode("utf-8")
            record.write_bytes(encode(plan))
            checkpoint = record.read_bytes()
            # Simulate action succeeded but the result checkpoint was not written.
            subject.write_bytes(intended)
            self.assertEqual(record.read_bytes(), checkpoint)
            # Re-open from disk without trusting the old plan object or status.
            resumed = json.loads(record.read_text().split("```json\n", 1)[1].split("\n```", 1)[0])
            state = resumed["metadata"]
            self.assertEqual(state["steps"][0]["status"], "in-progress")
            self.assertNotEqual(sha(subject.read_bytes()), state["inputs"][0]["sha256"])
            self.assertEqual(subject.read_bytes(), intended)
            state["steps"][0].update(status="completed", result="Verified actual fixture bytes; no repeat",
                                     evidence=[sha(intended)], changedPaths=["feature.txt"])
            state["reconciliation"] = {"status": "current", "reason": "Actual side effect verified",
                                       "evidence": [sha(intended)]}
            state["nextAction"] = "Verify result"
            resumed["revision"] += 1
            resumed["updatedAt"] = "2026-12-14T09:00:01Z"  # Synthetic fixture time.
            self.assertEqual(record.read_bytes(), checkpoint)
            temporary = work / "checkpoint.tmp"
            temporary.write_bytes(encode(resumed))
            os.replace(temporary, record)
            saved = json.loads(record.read_text().split("```json\n", 1)[1].split("\n```", 1)[0])
            self.assertEqual(saved["metadata"]["nextAction"], "Verify result")
            self.assertEqual(saved["metadata"]["steps"][0]["status"], "completed")
            self.assertEqual(subject.read_bytes(), intended)
            # Subsequent drift invalidates previously recorded evidence.
            subject.write_bytes(intended + b"unreviewed change\n")
            self.assertNotEqual(sha(subject.read_bytes()), saved["metadata"]["steps"][0]["evidence"][0])
            self.assertEqual(saved["metadata"]["steps"][1]["status"], "pending")
