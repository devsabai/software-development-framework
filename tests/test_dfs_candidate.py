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
MAP = json.loads((KNOWLEDGE / "SOURCE_MAP.json").read_bytes())
DOMAINS = ("project-management", "requirement-engineering")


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
    dest = project / ".aisdf"
    dest.mkdir()
    for name in ("VERSION.md", "ADOPTION.md", "SOURCE_MAP.json"):
        shutil.copyfile(KNOWLEDGE / name, dest / name)
    shutil.copytree(KNOWLEDGE / "core", dest / "core")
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
        self.assertEqual(len(candidate), 53)
        self.assertEqual(set(candidate), set(MAP["files"]) | {"SOURCE_MAP.json"})
        self.assertTrue(all(Path(n).suffix in (".md", ".json") for n in candidate))
        self.assertTrue(all(b.endswith(b"\n") and b"\r" not in b and not b.startswith(b"\xef\xbb\xbf") for b in candidate.values()))
        for n, entry in MAP["files"].items():
            self.assertEqual(sha(candidate[n]), entry["candidateSha256"], n)
            if entry["source"] is not None:
                old = (ROOT / entry["source"]).read_bytes()
                self.assertEqual(sha(old), entry["sourceSha256"], n)
                if entry["disposition"] == "retained":
                    self.assertEqual(candidate[n], old, n)
        self.assertEqual(sum(r["disposition"] == "retained" for r in MAP["files"].values()), 31)

    def test_preserve_domain_contracts_and_templates(self):
        for domain, count in zip(DOMAINS, (14, 8)):
            p = KNOWLEDGE / "modules" / domain
            source = ROOT / ".framework/installed/modules" / domain
            for name in ("ARTIFACT_SPECIFICATION.md", "PROCESS_SPECIFICATION.md"):
                self.assertEqual((p / name).read_bytes(), (source / name).read_bytes())
            self.assertEqual(files(p / "templates"), files(source / "templates"))
            self.assertEqual(len(list((p / "templates").glob("*.template.md"))), count)
            for t in (p / "templates").glob("*.template.md"):
                record = json_block(t.read_bytes())
                self.assertTrue(record["type"].startswith(domain + "."))
                self.assertTrue({"id", "title", "revision", "metadata"} <= set(record))
            old = (source / "VALIDATION.md").read_text()
            new = (p / "VALIDATION.md").read_text()
            self.assertEqual(old[old.index("V-02 "):], new[new.index("V-02 "):])

    def test_selected_subsets_and_links_non_git(self):
        for selected in ((), (DOMAINS[0],), (DOMAINS[1],), DOMAINS):
            with self.subTest(selected=selected), tempfile.TemporaryDirectory(prefix="dfs fixture ") as td:
                p = Path(td)
                (p / "app.txt").write_bytes(b"original application\r\n")
                copy_fixture_knowledge(p, selected)
                fresh_fixture_context(p, selected)
                self.assertFalse((p / ".git").exists())
                self.assertFalse((p / ".framework").exists())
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
            self.assertEqual((p / ".aisdf/core/AGENT_WORK_RECORD.md").read_bytes(), (ROOT / ".framework/installed/core/AGENT_WORK_RECORD.md").read_bytes())
            (p / "documents").mkdir()
            (p / "documents/record.md").write_bytes(b"canonical fixture")
            before = files(p)
            work = p / ".workspace/work"
            work.mkdir(parents=True)
            (work / "local-note.md").write_bytes(b"synthetic disposable note")
            shutil.rmtree(p / ".workspace")  # Test fixture only.
            self.assertEqual(files(p), before)
            self.assertIn("visible scoped plan", (p / ".aisdf/core/AGENT_WORKFLOW.md").read_text())
