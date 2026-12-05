"""DEC-071 output review in disposable Publishing fixture."""
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

if not all(importlib.util.find_spec(x) for x in ("openpyxl", "docx", "markdown_it", "PIL")):
    raise unittest.SkipTest("Isolated Publishing dependencies required")
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "candidates/mfm"), str(ROOT / "publishing"), str(ROOT / "manager")]
import publish
from model import PublishError
from shared_output_review import review_current, review_shared_tree, review_git_index


class SharedOutputReviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aisdf-mfm-output-")
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        records = base / "records"
        shutil.copytree(ROOT / "project-context/modules/project-management/examples", records)
        examples = ROOT / "project-context/architecture/examples/publishing"
        self.args = (records, examples / "compositions.json", examples / "style-profile.json",
                     base / "documents", "pm-task-register", "PLN-001")
        self.dest = publish.location(*self.args[3:])

    def test_valid_current_then_tampered_file(self):
        publish.publish(*self.args)
        result = review_current(*self.args)
        self.assertEqual(result["status"], "reviewable-verified-draft")
        self.assertEqual(len(result["files"]), 5)
        self.assertEqual(result["approval"], "not-assessed")
        html = next(name for name in result["files"] if name.endswith(".html"))
        (self.args[3] / html).write_bytes(b"edited")
        with self.assertRaises(PublishError):
            review_current(*self.args)

    def test_pending_marker_and_stale_inputs_block(self):
        publish.publish(*self.args)
        marker = self.dest / ".publishing"
        marker.write_text("pending")
        with self.assertRaises(PublishError):
            review_current(*self.args)
        marker.unlink()
        path = self.args[0] / "TSK-001.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nChanged source\n", encoding="utf-8")
        with self.assertRaises(PublishError):
            review_current(*self.args)

    def test_shared_tree_history_and_portal(self):
        publish.publish(*self.args)
        publish.publish(*self.args)
        out = self.args[3]
        jobs = [(*self.args[:3], *self.args[4:])]
        result = review_shared_tree(out, jobs)
        self.assertEqual(result["history"], "hash-verified")
        self.assertEqual(result["portal"], "link-and-marker-verified")
        self.assertIn("version.html", result["files"])
        self.assertTrue(any(n.startswith("versions/") for n in result["files"]))
        with self.assertRaises(PublishError):
            review_shared_tree(out, [])
        extra = self.dest / "unreviewed.txt"
        extra.write_text("unknown")
        with self.assertRaises(PublishError):
            review_shared_tree(out, jobs)
        extra.unlink()
        page = out / "index.html"
        page.write_bytes(page.read_bytes() + b"edited")
        with self.assertRaises(PublishError):
            review_shared_tree(out, jobs)

    def test_exact_git_index_review(self):
        project = self.args[3].parent
        mapping, style = project / "mapping.json", project / "style.json"
        shutil.copyfile(self.args[1], mapping)
        shutil.copyfile(self.args[2], style)
        args = (self.args[0], mapping, style, *self.args[3:])
        publish.publish(*args)
        review = review_shared_tree(args[3], [(*args[:3], *args[4:])])
        subprocess.run(["git", "-C", str(project), "init", "-q"], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(project), "add", "."], check=True, capture_output=True)
        self.assertEqual(review_git_index(project, args[3], review)["status"], "reviewed-index-matches")
        source = next(iter(review["sourceFiles"]))
        p = Path(source)
        p.write_bytes(p.read_bytes() + b"\nchanged")
        with self.assertRaises(PublishError):
            review_git_index(project, args[3], review)

    def test_missing_generation_blocks(self):
        with self.assertRaises(PublishError):
            review_current(*self.args)
