"""DEC-071 source candidate: read-only review for a selected generated deliverable.

Does not approve publication, stage, commit or push.
Uses the existing Publishing semantic/status checks rather than a new truth source.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import os

from model import require, safe, read, sha, style_paths
from publish import location, previous, status
from portal import owned
from history import collect


def review_current(records, mapping, style, out, recipe, root):
    """Return exact shareable current files only after successful freshness/readback."""
    out = safe(out)
    require(not (out / ".portal-in-progress").exists(), "Portal operation in progress")
    dest = location(out, recipe, root)
    for item in dest.iterdir() if dest.exists() else ():
        require(not (item.name == ".publishing" or item.name.startswith((".stage-", ".pointer-"))),
                "Unfinished generated output; reconcile before sharing")
    result = status(records, mapping, style, out, recipe, root)
    require(result["status"] == "data-verified-draft",
            "Generated output is not a complete current verified draft: " + result["status"])
    manifest = previous(dest)
    require(manifest is not None and manifest["generationId"] == result["generationId"],
            "Current pointer changed")
    require(manifest.get("mode") == "current" and manifest.get("overallStatus") == "data-verified-draft",
            "Unsupported publication state")
    folder = safe(dest / manifest.get("generationFolder", manifest["generationId"]))
    selected = [safe(dest / "current.json"), safe(folder / "generation.json")]
    selected += [safe(folder / entry["path"]) for entry in manifest["outputs"].values()]
    hashes = {path.relative_to(out).as_posix(): sha(read(path)) for path in selected}
    require(status(records, mapping, style, out, recipe, root) == result,
            "Source or current output changed during review")
    require(all(sha(read(out / name)) == digest for name, digest in hashes.items()),
            "Output bytes changed during review")
    return {"status": "reviewable-verified-draft", "recipe": recipe, "rootId": root,
            "sourceDigest": manifest["sourceDigest"], "generationId": result["generationId"],
            "files": hashes, "approval": "not-assessed", "history": "not-assessed",
            "portal": "not-assessed"}


class _Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.extend(v for k, v in attrs if k == "href")


def _page_links(page, root):
    owned(page)
    parser = _Links()
    parser.feed(read(page).decode("utf-8"))
    result = set()
    for href in parser.links:
        require(isinstance(href, str), "Invalid portal link")
        u = urlsplit(href)
        require(not (u.scheme or u.netloc or u.query or u.fragment) and
                not u.path.startswith(("/", "\\")), "Nonlocal portal link")
        decoded = unquote(u.path)
        require("\\" not in decoded and not decoded.startswith("/") and "\x00" not in decoded,
                "Unsafe portal path")
        target = safe(Path(os.path.abspath(page.parent / decoded)))
        require(root in target.parents and target.is_file(), "Broken or external portal link")
        result.add(target.relative_to(root).as_posix())
    return result


def _inventory(base):
    result = {}
    if not base.exists():
        return result
    require(safe(base).is_dir(), "Invalid generated root")
    for directory, dirs, files in os.walk(base, followlinks=False):
        for name in dirs:
            require(safe(Path(directory) / name).is_dir(), "Unsafe generated directory")
        for name in files:
            p = safe(Path(directory) / name)
            require(p.is_file() and p.stat().st_nlink == 1, "Unsafe generated file")
            result[p] = sha(read(p))
    return result


def review_shared_tree(out, jobs):
    """Review every current output and retained history using explicit jobs.

    Each job is (records, mapping, style, recipe, root). Historical hashes
    do not establish historical source freshness or original approval.
    """
    out = safe(out)
    require(not (out / ".portal-in-progress").exists(), "Portal operation in progress")
    require(not any(p.name.startswith((".portal-", ".history-")) for p in out.iterdir()),
            "Unfinished portal/history output")
    jobs = list(jobs)
    expected = {}
    current_reviews = {}
    current_links = set()
    source_files = {}
    roots = set()
    for records, mapping, style, recipe, root in jobs:
        dest = location(out, recipe, root)
        require(dest not in roots, "Duplicate current-output review")
        roots.add(dest)
        r = review_current(records, mapping, style, out, recipe, root)
        current_reviews[dest] = r
        expected.update(r["files"])
        current_links |= {n for n in r["files"] if Path(n).suffix in (".html", ".xlsx", ".docx")}
        m = previous(dest)
        for entry in m["sourceSelection"]:
            p = safe(Path(records) / entry["path"])
            require(sha(read(p)) == entry["sha256"], "Canonical source changed")
            source_files[str(p)] = entry["sha256"]
        for p in (safe(mapping), *[p for p in style_paths(style) if p is not None]):
            source_files[str(p)] = sha(read(p))
    groups, blocked = collect(out)
    require(blocked == 0, "Invalid or unfinished retained generation")
    version_pages = set()
    for version, entries in groups.items():
        version_page = "versions/v" + version + "/index.html"
        version_pages.add(version_page)
        links = {"index.html", "version.html"}
        for item in entries:
            require(item["status"] == "data-verified-draft", "Unsupported history state")
            files = list(item["files"].values())
            generation = files[0].parent
            require(generation.parent in roots, "Missing explicit current review for retained history")
            for p in [*files, generation / "generation.json"]:
                name = p.relative_to(out).as_posix()
                expected[name] = sha(read(p))
            links |= {p.relative_to(out).as_posix() for p in files}
        require(_page_links(out / version_page, out) == links, "History version links differ")
        expected[version_page] = sha(read(out / version_page))
    require(_page_links(out / "index.html", out) == current_links | {"version.html"},
            "Current portal links differ")
    require(_page_links(out / "version.html", out) == version_pages | {"index.html"},
            "History catalogue links differ")
    for name in ("index.html", "version.html"):
        expected[name] = sha(read(out / name))
    inventory = {p.relative_to(out).as_posix(): h
                 for base in (out / "generated", out / "versions")
                 for p, h in _inventory(base).items()}
    inventory.update({n: sha(read(out / n)) for n in ("index.html", "version.html")})
    require(inventory == expected, "Unreviewed, missing or changed generated output")
    for records, mapping, style, recipe, root in jobs:
        dest = location(out, recipe, root)
        require(review_current(records, mapping, style, out, recipe, root) == current_reviews[dest],
                "Current generation changed during full review")
    require(all(sha(read(Path(p))) == h for p, h in source_files.items()),
            "Current source inputs changed during review")
    return {"status": "reviewable-verified-drafts", "files": expected,
            "sourceFiles": source_files, "history": "hash-verified",
            "portal": "link-and-marker-verified", "approval": "not-assessed"}


def _git(project, *args):
    import subprocess
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1",
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    result = subprocess.run(["git", "--no-replace-objects", "--no-optional-locks",
                             "-C", str(project), *args],
                            capture_output=True, env=env, timeout=30)
    require(result.returncode == 0, "Git review failed")
    return result.stdout


def _index(project):
    index, folded = {}, set()
    for item in _git(project, "ls-files", "--stage", "-z").split(b"\0"):
        if not item:
            continue
        header, name = item.split(b"\t", 1)
        mode, oid, stage = header.decode("ascii").split()
        name = name.decode("utf-8")
        require(stage == "0" and name.casefold() not in folded,
                "Unmerged or case-colliding Git index")
        folded.add(name.casefold())
        index[name] = (mode, oid)
    return index


def review_git_index(project, out, review):
    """Compare reviewed generated and source bytes with the complete Git index.

    No staging/commit/push. Confidentiality and approval remain separate.
    """
    project = safe(project)
    out = safe(out)
    require(out == project / "documents", "Expected Project documents root")
    require(safe(_git(project, "rev-parse", "--show-toplevel").decode("utf-8").strip()) == project,
            "Expected exact Project Git root")
    index = _index(project)
    forbidden = (".workspace/", ".framework-manager/", ".framework/manager/releases/",
                 ".framework/manager/packages/", ".framework/manager/staging/",
                 ".framework/manager/recovery/", ".framework/manager/plans/",
                 ".framework/manager/verification/")
    require(not any(any(n.casefold().startswith(p) or n.casefold() == p[:-1]
                        for p in forbidden) for n in index),
            "Tracked machine-local or personal data")
    prefixes = ("documents/generated/", "documents/versions/")
    names = {n for n in index if n.casefold().startswith(prefixes) or n.casefold() in
             ("documents/index.html", "documents/version.html")}
    wanted = {"documents/" + n: h for n, h in review["files"].items()}
    require(names == set(wanted), "Git index generated output inventory differs")
    for p, digest in review["sourceFiles"].items():
        p = safe(Path(p))
        require(project in p.parents, "Source input is outside Project")
        wanted[p.relative_to(project).as_posix()] = digest
    for name, digest in wanted.items():
        require(name in index and index[name][0] in ("100644", "100755"),
                "Expected reviewed regular file is not staged/tracked: " + name)
        require(sha(_git(project, "cat-file", "blob", index[name][1])) == digest,
                "Git index bytes differ: " + name)
        require(sha(read(safe(project / name))) == digest, "Working bytes changed: " + name)
    require(_index(project) == index, "Git index changed during review")
    return {"status": "reviewed-index-matches", "files": len(wanted),
            "approval": "not-assessed"}
