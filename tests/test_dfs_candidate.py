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
CANDIDATES = ("software-design", "user-experience")
SELECTABLE = DOMAINS + CANDIDATES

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


def copy_fixture_knowledge(project, selected, acknowledged_candidates=()):
    # Simulates the documented manual copy step in a disposable test only.
    # Does not inspect or mutate any actual consumer.
    assert set(selected) <= set(SELECTABLE), "Only implemented modules can be copied"
    assert (set(selected) & set(CANDIDATES)) <= set(acknowledged_candidates), "Candidate selection requires acknowledgment"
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
    for name, domain in zip(("Project Management", "Requirement Engineering", "Software Design", "User Experience"), SELECTABLE):
        if domain in selected:
            selection = selection.replace(name + ": not selected", name + ": selected")
    selection = selection.replace("<actual selection decision and scope; do not invent approval>", "Synthetic fixture selection; no actual Project authority.")
    (ctx / "aisdf-selection.md").write_text(selection, encoding="utf-8")
    shutil.copyfile(t / "AGENTS.md", project / "AGENTS.md")


def flow_errors(metadata):
    """Authoring-only structural checks; not a consumer validator or semantic approval."""
    errors = []
    nodes = metadata.get("nodes", [])
    edges = metadata.get("edges", [])
    entries = metadata.get("entryNodes", [])
    terminals = metadata.get("endStates", [])
    keys = [n.get("key") for n in nodes]
    def nonblank(v):
        return isinstance(v, str) and bool(v.strip())
    if not keys or not all(nonblank(x) for x in keys) or len(keys) != len(set(keys)):
        return ["invalid-node-keys"]
    actors = {n["key"]: n.get("actor") for n in nodes}
    if not all(nonblank(a) for a in actors.values()):
        errors.append("missing-actor")
    starts = [e.get("key") for e in entries]
    ends = [e.get("key") for e in terminals]
    if not starts or len(starts) != len(set(starts)) or not set(starts) <= set(keys) or not all(nonblank(e.get("trigger")) for e in entries):
        errors.append("invalid-entry")
    if not ends or len(ends) != len(set(ends)) or not set(ends) <= set(keys) or not all(nonblank(e.get("outcome")) for e in terminals):
        errors.append("invalid-terminal")
    for edge in edges:
        u, v = edge.get("from"), edge.get("to")
        if u not in actors or v not in actors:
            errors.append("unknown-endpoint")
            continue
        if edge.get("kind") not in ("normal", "alternate", "error") or not nonblank(edge.get("condition")):
            errors.append("invalid-edge")
        if "handoff" not in edge:
            errors.append("missing-handoff-field")
        h = edge.get("handoff")
        if actors[u] != actors[v]:
            if not isinstance(h, dict) or h.get("fromActor") != actors[u] or h.get("toActor") != actors[v] or not nonblank(h.get("trigger")) or not nonblank(h.get("authorization")):
                errors.append("invalid-actor-handoff")
        elif h is not None:
            errors.append("unexpected-handoff")
    if any(x in errors for x in ("invalid-entry", "invalid-terminal", "unknown-endpoint")):
        return errors
    reachable = set(starts)
    can_end = set(ends)
    for _ in keys:
        reachable.update(e["to"] for e in edges if e["from"] in reachable)
        can_end.update(e["from"] for e in edges if e["to"] in can_end)
    if set(keys) - reachable:
        errors.append("unreachable-node")
    if set(keys) - can_end:
        errors.append("no-terminal-path")
    if any(e["from"] in ends for e in edges):
        errors.append("terminal-outgoing")
    if any(n not in ends and not any(e["from"] == n for e in edges) for n in keys):
        errors.append("nonterminal-dead-end")
    return errors


class DfsSourceTests(unittest.TestCase):
    def test_static_inventory_and_provenance(self):
        candidate = files(KNOWLEDGE)
        self.assertEqual(len(candidate), 124)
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
        planned = sorted(p for p in (KNOWLEDGE / "modules").iterdir() if p.name not in DOMAINS and p.name not in ("software-design", "user-experience"))
        self.assertEqual(len(planned), 8)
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
                copy_fixture_knowledge(Path(td), ("verification-validation",))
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
        for selected in ((), (DOMAINS[0],), (DOMAINS[1],), DOMAINS, (CANDIDATES[0],), (CANDIDATES[1],), SELECTABLE):
            with self.subTest(selected=selected), tempfile.TemporaryDirectory(prefix="dfs fixture ") as td:
                p = Path(td)
                (p / "app.txt").write_bytes(b"original application\r\n")
                copy_fixture_knowledge(p, selected, acknowledged_candidates=CANDIDATES)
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
                    self.assertEqual(len(files(p / ".aisdf")), 85)
                if selected == SELECTABLE:
                    self.assertEqual(len(files(p / ".aisdf")), 116)
                for planned in (KNOWLEDGE / "modules").iterdir():
                    if planned.name not in SELECTABLE:
                        self.assertFalse((p / ".aisdf/modules" / planned.name).exists())
                for domain in SELECTABLE:
                    self.assertEqual((p / ".aisdf/modules" / domain).exists(), domain in selected)
                    if domain in selected and domain in DOMAINS:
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

    def test_sd_ux_contract_template_identity_and_gates(self):
        expected = {"software-design": {"SDS", "SDC", "SDI", "SDF", "SDD", "SDV", "SDX", "SDB"},
                    "user-experience": {"UXR", "UXJ", "UXS", "UXW", "UXF", "UXV", "UXH"}}
        used = set()
        for p in (KNOWLEDGE / "modules").glob("*/templates/*.template.md"):
            rec = json_block(p.read_bytes())
            prefix = rec["id"].split("-")[0]
            self.assertNotIn(prefix, used, p)
            used.add(prefix)
        for domain, prefixes in expected.items():
            with self.subTest(domain=domain):
                root = KNOWLEDGE / "modules" / domain
                for name in ("README.md", "AI.md", "RULES.md", "ARTIFACT_SPECIFICATION.md",
                             "PROCESS_SPECIFICATION.md", "VALIDATION.md", "CHANGELOG.md", "templates/README.md"):
                    self.assertTrue((root / name).is_file())
                self.assertIn("implemented-pending-pilot", (root / "README.md").read_text())
                contract = (root / "ARTIFACT_SPECIFICATION.md").read_text()
                templates = list((root / "templates").glob("*.template.md"))
                self.assertEqual(len(templates), len(prefixes))
                actual = set()
                for p in templates:
                    rec = json_block(p.read_bytes())
                    prefix = rec["id"].split("-")[0]
                    actual.add(prefix)
                    self.assertIn("| " + prefix + " | " + rec["type"] + " |", contract)
                    self.assertEqual(rec["revision"], 1)
                    self.assertEqual(rec["metadata"]["status"], "draft")
                    self.assertEqual(rec["metadata"]["approvals"], [])
                    for field in rec["metadata"]:
                        self.assertIn(field, contract)
                self.assertEqual(actual, prefixes)
                with tempfile.TemporaryDirectory(prefix="dfs candidate blocked ") as td:
                    with self.assertRaises(AssertionError):
                        copy_fixture_knowledge(Path(td), (domain,))
                    self.assertFalse((Path(td) / ".aisdf").exists())

    def test_combined_customer_package_and_candidate_trace_fixture(self):
        # Synthetic, authoring-only example. Never assert real customer approval.
        outline = (KNOWLEDGE / "core/templates/customer-confirmation-package.md").read_text()
        guide = (KNOWLEDGE / "core/CUSTOMER_CONFIRMATION.md").read_text()
        for number, title in enumerate(("Project Plan", "Requirement Overview", "Functional Design Overview",
                                         "Business & System Flow", "Screen Design & Screen Flow",
                                         "Traceability summary", "Review & Confirmation Record"), 1):
            self.assertIn("## " + str(number) + ". " + title, outline)
        self.assertIn("not yet received unless actual evidence", outline)
        self.assertIn("VV is planned-not-implemented", guide)
        self.assertIn("not a canonical artifact type", guide)
        def record(domain, template, identity):
            p = KNOWLEDGE / "modules" / domain / "templates" / (template + ".template.md")
            r = json_block(p.read_bytes())
            r.update(id=identity, title="Synthetic " + identity, createdAt="2026-12-14T00:00:00Z",
                     updatedAt="2026-12-14T00:00:00Z")
            return r
        req = record("requirement-engineering", "requirement", "REQ-001")
        req["metadata"]["statement"] = "Synthetic order input must reject invalid value."
        def ref(r, relation):
            return {"subject": r["id"], "revision": r["revision"], "evidence": "fixture:" + r["id"],
                    "relation": relation, "state": "resolved"}
        component = record("software-design", "component", "SDC-001")
        component["metadata"].update(requirementRefs=[ref(req, "satisfies")], responsibility="Validate order",
                                     behavior="Accept valid input; reject invalid", designLevel="detailed")
        flow = record("software-design", "system-flow", "SDF-001")
        flow["metadata"].update(requirementRefs=[ref(req, "satisfies")], designRefs=[ref(component, "uses")],
            entryNodes=[{"key":"start","trigger":"submit"}],
            nodes=[{"key":"start","actor":"system","action":"validate"}, {"key":"ok","actor":"system","action":"save"},
                   {"key":"error","actor":"system","action":"reject"}],
            edges=[{"from":"start","to":"ok","condition":"valid","kind":"normal","handoff":None},
                   {"from":"start","to":"error","condition":"invalid","kind":"error","handoff":None}],
            endStates=[{"key":"ok","outcome":"saved"},{"key":"error","outcome":"rejected"}])
        screen = record("user-experience", "screen-specification", "UXS-001")
        screen["metadata"].update(requirementRefs=[ref(req,"satisfies")],designRefs=[ref(flow,"reflects")],
                                 purpose="Order form",states=["empty","error","success"])
        spec = record("software-design", "design-specification", "SDS-001")
        spec["metadata"].update(requirementRefs=[ref(req,"satisfies")],componentIds=[component["id"]],
                                flowIds=[flow["id"]], gaps=[{"item":"test design","reason":"Not produced",
                                "impact":"construction gate open","owner":"Human","nextAction":"agree test mapping"}])
        records = {r["id"]:r for r in (req, component, flow, screen, spec)}
        def resolves(x):
            return x["subject"] in records and records[x["subject"]]["revision"] == x["revision"]
        for r in (component, flow, screen, spec):
            for field in ("requirementRefs","designRefs"):
                self.assertTrue(all(resolves(x) for x in r["metadata"].get(field, [])))
        self.assertFalse(resolves(dict(ref(req,"satisfies"), revision=2)))
        keys = {n["key"] for n in flow["metadata"]["nodes"]}
        self.assertTrue(all(e["from"] in keys and e["to"] in keys for e in flow["metadata"]["edges"]))
        self.assertEqual(flow_errors(flow["metadata"]), [])
        reachable = {"start"}
        for _ in keys:
            reachable.update(e["to"] for e in flow["metadata"]["edges"] if e["from"] in reachable)
        self.assertTrue(all(e["key"] in reachable for e in flow["metadata"]["endStates"]))
        self.assertEqual(spec["metadata"]["testDesignRefs"], [])
        self.assertEqual(spec["metadata"]["approvals"], [])
        self.assertEqual(spec["metadata"]["status"], "draft")
        # Disposable authoring fixture only, separate from ordinary adoption.
        with tempfile.TemporaryDirectory(prefix="dfs sd ux sample ") as td:
            p = Path(td)
            for rec in records.values():
                f = p / (rec["id"] + ".md")
                f.write_text("# "+rec["title"]+"\n\n```json\n"+json.dumps(rec,indent=2)+"\n```\n")
                self.assertEqual(json_block(f.read_bytes()), rec)
            self.assertEqual(len(list(p.glob("*.md"))), 5)

    def test_flow_contract_refinement(self):
        import copy
        graph = {"entryNodes":[{"key":"start","trigger":"submit"},{"key":"manager","trigger":"assigned work"}],
                 "nodes":[{"key":"start","actor":"requester"},{"key":"check","actor":"service"},
                          {"key":"manager","actor":"manager"},{"key":"end","actor":"service"}],
                 "edges":[{"from":"start","to":"check","condition":"submit","kind":"normal",
                           "handoff":{"fromActor":"requester","toActor":"service","trigger":"request","authorization":"authenticated requester"}},
                          {"from":"check","to":"check","condition":"retry","kind":"alternate","handoff":None},
                          {"from":"check","to":"end","condition":"valid","kind":"normal","handoff":None},
                          {"from":"manager","to":"end","condition":"decision","kind":"normal",
                           "handoff":{"fromActor":"manager","toActor":"service","trigger":"decision","authorization":"assigned manager"}}],
                 "endStates":[{"key":"end","outcome":"done"}]}
        self.assertEqual(flow_errors(graph), [])
        cases = [
            ("invalid-entry", lambda g:g.update(entryNodes=[])),
            ("invalid-entry", lambda g:g["entryNodes"][0].update(key="missing")),
            ("missing-actor", lambda g:g["nodes"][0].pop("actor")),
            ("unknown-endpoint", lambda g:g["edges"][0].update(to="missing")),
            ("missing-handoff-field", lambda g:g["edges"][0].pop("handoff")),
            ("invalid-actor-handoff", lambda g:g["edges"][0].update(handoff=None)),
            ("invalid-actor-handoff", lambda g:g["edges"][0]["handoff"].update(toActor="manager")),
            ("invalid-actor-handoff", lambda g:g["edges"][0]["handoff"].update(authorization="")),
            ("unexpected-handoff", lambda g:g["edges"][1].update(handoff={"trigger":"retry"})),
            ("invalid-terminal", lambda g:g.update(endStates=[])),
            ("terminal-outgoing", lambda g:g["edges"].append({"from":"end","to":"check","condition":"again","kind":"alternate","handoff":None})),
            ("unreachable-node", lambda g:g["entryNodes"].pop()),
            ("no-terminal-path", lambda g:g["edges"].pop(2)),
            ("nonterminal-dead-end", lambda g:g["edges"].pop()),
            ("invalid-edge", lambda g:g["edges"][0].update(kind="unknown")),
        ]
        for expected, mutate in cases:
            with self.subTest(expected=expected):
                bad = copy.deepcopy(graph)
                mutate(bad)
                self.assertIn(expected, flow_errors(bad))
        contracts = []
        for domain, template in (("software-design","system-flow"),("user-experience","screen-flow")):
            folder = KNOWLEDGE / "modules" / domain
            rec = json_block((folder/"templates"/(template+".template.md")).read_bytes())
            self.assertEqual(rec["metadata"]["entryNodes"], [])
            contract = (folder/"ARTIFACT_SPECIFICATION.md").read_text()
            contracts.append(contract.split("## Flow graph and actor boundaries",1)[1].split("\n## ",1)[0])
            self.assertIn("handoff", contract)
            self.assertIn("terminal", (folder/"VALIDATION.md").read_text())
        self.assertEqual(contracts[0], contracts[1])

    def test_mermaid_mm_alias_convention(self):
        def valid(keys, aliases):
            return (len(keys) == len(set(keys)) and set(aliases) == set(keys)
                    and len(set(aliases.values())) == len(aliases)
                    and all(isinstance(a, str) and re.fullmatch(r"MM-[0-9]{3,}", a)
                            and int(a[3:]) > 0 for a in aliases.values()))
        keys = ["start", "end", "o", "x", "customer"]
        mapping = dict(zip(keys, ["MM-001", "MM-002", "MM-003", "MM-004", "MM-1000"]))
        self.assertTrue(valid(keys, mapping))
        for invalid in ("mm_001", "MM-01", "MM-000", "MM_001", "MM-００１", "MM-001 ", "MM--001", "end"):
            with self.subTest(alias=invalid):
                self.assertFalse(valid(keys, dict(mapping, start=invalid)))
        self.assertFalse(valid(keys, dict(mapping, start="MM-002")))
        self.assertFalse(valid(keys, {k:v for k,v in mapping.items() if k != "end"}))
        self.assertFalse(valid(keys, dict(mapping, extra="MM-006")))
        self.assertFalse(valid(keys + ["start"], mapping))
        for domain in ("software-design", "user-experience"):
            folder = KNOWLEDGE / "modules" / domain
            contract = (folder / "ARTIFACT_SPECIFICATION.md").read_text()
            validation = (folder / "VALIDATION.md").read_text()
            self.assertIn("MM-001", contract)
            self.assertIn("^MM-[0-9]{3,}$", contract)
            self.assertIn("^MM-[0-9]{3,}$", validation)
            self.assertIn("one-to-one mapping", validation)
            self.assertNotIn("e.g. n_001", contract)

    def test_optional_tooling_guides_are_documentation_only(self):
        folder = KNOWLEDGE / "core/tooling"
        required = {"README.md", "CAPABILITY_DETECTION.md", "FALLBACK.md", "document-export.md",
                    "diagram-rendering/README.md", "diagram-rendering/MERMAID.md",
                    "diagram-rendering/OFFLINE.md", "diagram-rendering/TROUBLESHOOTING.md", "diagram-rendering/GANTT.md"}
        self.assertEqual(set(files(folder)), required)
        guide = (folder / "CAPABILITY_DETECTION.md").read_text()
        for state in ("available", "not-installed", "unverified", "failed", "not-required"):
            self.assertIn("| " + state + " |", guide)
        self.assertIn("explicit approval", guide)
        self.assertIn("actual execution host", guide)
        install = (folder / "diagram-rendering/MERMAID.md").read_text()
        for phrase in ("Windows", "Linux", "macOS", "REVIEWED_VERSION", "MM-001",
                       "not a fresh Mermaid CLI installation"):
            self.assertIn(phrase, install)
        self.assertIn("npm ci --offline", (folder / "diagram-rendering/OFFLINE.md").read_text())
        self.assertIn("No automatic installation", (KNOWLEDGE / "core/TOOLING.md").read_text())
        self.assertIn("Do not install or require Node.js", (KNOWLEDGE / "ADOPTION.md").read_text())
        with tempfile.TemporaryDirectory(prefix="dfs tooling guide ") as td:
            p = Path(td)
            copy_fixture_knowledge(p, DOMAINS)
            self.assertEqual(set(files(p / ".aisdf/core/tooling")), required)
            self.assertFalse((p / "node_modules").exists())
            self.assertFalse((p / ".aisdf/node_modules").exists())
            self.assertFalse((p / "package.json").exists())
            self.assertFalse((p / ".aisdf/modules/software-design").exists())
            self.assertFalse((p / ".aisdf/modules/user-experience").exists())
            for source, target in links(p / ".aisdf/core/tooling"):
                self.assertTrue(target.exists(), (source, target))


    def test_real_use_candidate_selection_and_feedback(self):
        catalog = (KNOWLEDGE / "core/MODULE_CATALOG.md").read_text()
        adoption = (KNOWLEDGE / "ADOPTION.md").read_text()
        role = (KNOWLEDGE / "roles/README.md").read_text()
        self.assertIn("selectable in actual Projects", catalog)
        self.assertIn("Real-use feedback (DEC-082)", adoption)
        self.assertIn("never send automatically", adoption)
        self.assertIn("draft-role-guidance", role)
        self.assertIn("revised-pending-pilot", role)
        for domain in CANDIDATES:
            with tempfile.TemporaryDirectory(prefix="dfs acknowledged candidate ") as td:
                p = Path(td)
                copy_fixture_knowledge(p, (domain,), acknowledged_candidates=(domain,))
                fresh_fixture_context(p, (domain,))
                self.assertTrue((p / ".aisdf/modules" / domain / "AI.md").is_file())
                self.assertFalse((p / ".aisdf/modules/verification-validation").exists())
                self.assertIn("implemented-pending-pilot", (p / ".aisdf/modules" / domain / "README.md").read_text())
        with tempfile.TemporaryDirectory(prefix="dfs planned blocked ") as td:
            with self.assertRaises(AssertionError):
                copy_fixture_knowledge(Path(td), ("verification-validation",), acknowledged_candidates=("verification-validation",))
            self.assertFalse((Path(td) / ".aisdf").exists())
        # Simulate an explicitly acknowledged scoped Update that adds SD/UX,
        # without overwriting existing PM/RE, application or record bytes.
        with tempfile.TemporaryDirectory(prefix="dfs candidate update ") as td:
            p = Path(td)
            copy_fixture_knowledge(p, DOMAINS)
            fresh_fixture_context(p, DOMAINS)
            (p / "documents").mkdir()
            (p / "documents/existing.md").write_bytes(b"retained requirement")
            (p / "app.txt").write_bytes(b"application")
            before = files(p)
            selected = DOMAINS + CANDIDATES
            acknowledged = set(CANDIDATES)
            for domain in selected:
                if domain in acknowledged:
                    dst = p / ".aisdf/modules" / domain
                    self.assertFalse(dst.exists())
                    shutil.copytree(KNOWLEDGE / "modules" / domain, dst)
            selection = p / "project-context/aisdf-selection.md"
            st = selection.read_text()
            for name in ("Software Design", "User Experience"):
                st = st.replace(name + ": not selected", name + ": selected")
            selection.write_text(st + "\nSynthetic acknowledgment: SD/UX implemented-pending-pilot; no actual approval.\n")
            for name, value in before.items():
                if name != "project-context/aisdf-selection.md":
                    self.assertEqual((p / name).read_bytes(), value)
            self.assertEqual(len(files(p / ".aisdf")), 116)
            self.assertFalse((p / ".aisdf/modules/verification-validation").exists())
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(readme.count("Knowledge revision:"), 2)
        self.assertNotIn("### SD/UX Controlled Pilot", readme)


    def test_dec083_outcome_delivery_policy(self):
        execution = (KNOWLEDGE / "core/PROJECT_EXECUTION.md").read_text()
        delivery = (KNOWLEDGE / "core/DELIVERY.md").read_text()
        for i in range(1, 10):
            self.assertIn(f"E{i:02}", execution)
        for phrase in ("No new role ID", "No repeated question", "Self-check is not independent", "Do not make an isolated missing input"):
            self.assertIn(phrase, execution)
        for phrase in ("full SRS", "same L2 content", "partial/blocked", "No separate truth", "old approval cannot transfer"):
            self.assertIn(phrase.lower(), delivery.lower())
        for d in SELECTABLE:
            self.assertIn("DEC-083", (KNOWLEDGE / "modules" / d / "AI.md").read_text())
        with tempfile.TemporaryDirectory(prefix="dfs dec083 copy ") as td:
            p = Path(td)
            copy_fixture_knowledge(p, DOMAINS)
            self.assertTrue((p / ".aisdf/core/DELIVERY.md").is_file())
            self.assertFalse((p / ".aisdf/modules/software-design").exists())
            self.assertFalse((p / "node_modules").exists())
            self.assertFalse((p / "package.json").exists())

    def test_dec083_draft_plan_and_readable_source_fixture(self):
        # Synthetic fixture only: actual contracts provide fields, not an executable consumer validator.
        def draft(domain, template, title, changes):
            x = json_block((KNOWLEDGE / "modules" / domain / "templates" / (template + ".template.md")).read_bytes())
            x["title"] = title
            x["id"] = x["id"].split("-")[0] + "-001"
            x["createdAt"] = x["updatedAt"] = "2026-12-01T00:00:00Z"
            x["metadata"].update(changes)
            return x
        obj = draft(DOMAINS[0], "objective", "Proposed objective", {"statement": "Review visit scope", "status": "draft"})
        mls = draft(DOMAINS[0], "milestone", "Proposed review", {"planId": "PLN-001", "objectiveIds": [obj["id"]], "completionCriteria": ["Review scoped requirements"], "status": None, "gaps": [{"field": "targetDate", "reason": "not agreed"}, {"field": "owner", "reason": "not assigned"}]})
        self.assertIsNone(mls["metadata"]["targetDate"])
        self.assertIsNone(mls["metadata"]["owner"])
        self.assertTrue(mls["metadata"]["completionCriteria"])
        req = draft(DOMAINS[1], "requirement", "Synthetic search", {"statement": "Search by authorized identifier", "status": "draft", "acceptanceCriteria": [{"key": "AC01", "condition": "Synthetic input", "method": "test", "expected": "Matching result"}]})
        srs = draft(DOMAINS[1], "specification", "Synthetic SRS", {"requirementIds": [req["id"]]})
        source = {req["id"]: req}
        rows = []
        for rid in srs["metadata"]["requirementIds"]:
            r = source[rid]
            rows.append(rid + " " + r["metadata"]["statement"])
            rows.extend(c["key"] + " " + c["condition"] + " " + c["expected"] for c in r["metadata"]["acceptanceCriteria"])
        md = "\n".join(rows)
        self.assertIn(req["metadata"]["statement"], md)
        self.assertIn("AC01 Synthetic input Matching result", md)
        self.assertEqual(req["metadata"]["approvals"], [])
        self.assertIsNone(req["metadata"]["priority"])
        task = draft(DOMAINS[0], "task", "Prepare review", {"milestoneId": mls["id"], "completionCriteria": ["Review packet composed"], "gaps": [{"field": "owner", "reason": "not assigned"}, {"field": "plannedStart", "reason": "not agreed"}, {"field": "estimateHours", "reason": "not estimated"}]})
        risk = draft(DOMAINS[0], "risk", "Unresolved scope", {"response": "Clarify before commitment", "gaps": [{"field": "probability", "reason": "not assessed"}, {"field": "owner", "reason": "not assigned"}]})
        plan = draft(DOMAINS[0], "plan", "Synthetic plan", {"objectiveIds": [obj["id"]], "milestoneIds": [mls["id"]], "taskIds": [task["id"]], "riskIds": [risk["id"]]})
        # Persist template-shaped examples and verify envelope and membership.
        # These deliberately incomplete proposals do not claim all domain checks pass.
        records = [obj, mls, task, risk, plan, req, srs]
        with tempfile.TemporaryDirectory(prefix="dfs dec083 record examples ") as td:
            p = Path(td)
            for r in records:
                f = p / (r["id"] + ".md")
                f.write_text("# " + r["title"] + "\n\n```json\n" + json.dumps(r, indent=2) + "\n```\n")
                self.assertEqual(json_block(f.read_bytes()), r)
                self.assertRegex(r["id"], r"^[A-Z]{3}-[0-9]{3,}$")
            self.assertEqual(len(set(r["id"] for r in records)), len(records))
            self.assertEqual(mls["metadata"]["planId"], plan["id"])
            self.assertEqual(task["metadata"]["milestoneId"], mls["id"])
            self.assertEqual(plan["metadata"]["taskIds"], [task["id"]])
            self.assertIsNone(task["metadata"]["estimateHours"])
            self.assertIsNone(risk["metadata"]["probability"])

    def test_dec083_stale_delivery_and_resume_fixture(self):
        # Model the proposed lifecycle with actual bytes. Not a consumer generator or independent session.
        with tempfile.TemporaryDirectory(prefix="dfs dec083 provenance ") as td:
            p = Path(td)
            source = p / "REQ-001.md"
            source.write_bytes(b"r1 draft")
            md = p / "srs.md"
            md.write_bytes(b"r1 readable draft")
            issued = p / "issued.md"
            issued.write_bytes(b"historical reviewed example")
            old = issued.read_bytes()
            manifest = {"revision": 1, "sourceSha256": sha(source.read_bytes()), "outputSha256": sha(md.read_bytes()), "approval": None}
            self.assertEqual(manifest["outputSha256"], sha(md.read_bytes()))
            source.write_bytes(b"r2 changed")
            self.assertNotEqual(manifest["sourceSha256"], sha(source.read_bytes()))
            self.assertIsNone(manifest["approval"])
            # Reconcile actual side effect before retry, regenerate only working output.
            md.write_bytes(b"r2 readable draft")
            new = {"revision": 2, "sourceSha256": sha(source.read_bytes()), "outputSha256": sha(md.read_bytes()), "approval": None}
            self.assertNotEqual(new["outputSha256"], manifest["outputSha256"])
            self.assertEqual(issued.read_bytes(), old)
            self.assertIsNone(new["approval"])


    def test_dec083_document_presentation(self):
        convention = (KNOWLEDGE / "core/DOCUMENT_CONVENTIONS.md").read_text()
        style = (KNOWLEDGE / "core/DOCUMENT_STYLE.md").read_text()
        for token in ("(Rev.1)", "FL-001", "MM-001", "AC01 (TEST)", "Flow Source:", "Q01"):
            self.assertIn(token, convention)
        for token in ("Sarabun", "A4 portrait", "2.54 cm", "1.15", "6 pt", "no silent fallback"):
            self.assertIn(token, style)
        def valid_flow(alias):
            return bool(re.fullmatch(r"FL-[0-9]{3,}", alias)) and int(alias[3:]) > 0
        for alias in ("FL-001", "FL-1000"):
            self.assertTrue(valid_flow(alias))
        for alias in ("FL-000", "FL-01", "F1", "Flow-001", "fl-001", "FL-００１"):
            self.assertFalse(valid_flow(alias))
        self.assertIn("DOCUMENT_STYLE.md", (KNOWLEDGE / "core/DELIVERY.md").read_text())
        self.assertIn("DOCUMENT_CONVENTIONS.md", (KNOWLEDGE / "core/DELIVERY.md").read_text())


    def test_dec084_schedule_policy_and_date_fixture(self):
        from datetime import date, timedelta
        pm = (KNOWLEDGE / "modules/project-management/SCHEDULE.md").read_text()
        gantt = (KNOWLEDGE / "core/tooling/diagram-rendering/GANTT.md").read_text()
        for phrase in ("Schedule Overview", "Project Timeline", "Activity Schedule", "Milestones", "Schedule Issues", "not mandays", "No invented dependencies"):
            self.assertIn(phrase, pm)
        for phrase in ("MM-001", "finish + one day", "no automatic excludes", "Schedule Source:"):
            self.assertIn(phrase, gantt)
        # Synthetic example; no consumer executable validator and no customer data.
        rows = [("1", "2027-01-04", "2027-01-08"), ("2", "2027-01-08", "2027-01-08"), ("3", "2027-01-09", "2027-01-08"), ("4", None, None), ("5", "2027-02-30", "2027-03-02"), ("6", "2026-12-31", "2027-01-01")]
        bars, gaps = {}, {}
        for key, a, b in rows:
            if not a or not b:
                gaps[key] = "TBD"; continue
            try:
                start, finish = date.fromisoformat(a), date.fromisoformat(b)
                if finish < start:
                    raise ValueError("reversed")
            except ValueError:
                gaps[key] = "invalid"; continue
            bars[key] = (start.isoformat(), (finish + timedelta(days=1)).isoformat())
        self.assertEqual(bars, {"1": ("2027-01-04", "2027-01-09"), "2": ("2027-01-08", "2027-01-09"), "6": ("2026-12-31", "2027-01-02")})
        self.assertEqual(gaps, {"3": "invalid", "4": "TBD", "5": "invalid"})
        self.assertEqual(set(bars) | set(gaps), {r[0] for r in rows})
        self.assertFalse(set(bars) & set(gaps))

    def test_dec084_schedule_overlap_and_dependency_fixture(self):
        # Synthetic policy illustration: overlap is a signal, not a dependency.
        rows = {"TSK-001": ("A", "2027-01-04", "2027-01-08"), "TSK-002": ("A", "2027-01-08", "2027-01-09"), "TSK-003": ("B", "2027-01-08", "2027-01-10")}
        overlaps = [(a,b) for a,x in rows.items() for b,y in rows.items() if a < b and x[0] == y[0] and max(x[1],y[1]) <= min(x[2],y[2])]
        self.assertEqual(overlaps, [("TSK-001","TSK-002")])
        dependencies = {"TSK-001": [], "TSK-002": ["TSK-001"], "TSK-003": ["TSK-999"]}
        self.assertEqual([(a,b) for a,ds in dependencies.items() for b in ds if b not in rows], [("TSK-003","TSK-999")])
        self.assertEqual([(a,b) for a,ds in dependencies.items() for b in ds if b in rows and rows[b][2] >= rows[a][1]], [("TSK-002","TSK-001")])
        self.assertNotIn("TSK-002", dependencies["TSK-001"])
        self.assertIn("no invented", (KNOWLEDGE / "core/DELIVERY.md").read_text())
