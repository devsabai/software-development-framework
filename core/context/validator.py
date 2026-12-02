"""Bounded structural Project Context 0.1.0 validator (source development).

No trust verification, task-source resolution, write authority, or execution.
The Manager must independently verify the release and compose the gate.
"""
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import stat

CONTRACT = "core.project-context"
VERSION = "0.1.0"
MANIFEST_LIMIT = 2 * 1024 * 1024
MARKDOWN_LIMIT = 256 * 1024
REQUIRED = {
    "project-context/README.md": MARKDOWN_LIMIT,
    "project-context/context.json": MANIFEST_LIMIT,
    "project-context/project.md": MARKDOWN_LIMIT,
}
SLUG = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
SHA = re.compile(r"[a-f0-9]{64}")
STABLE = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
UTC = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z")
SEGMENT = re.compile(r"[A-Za-z0-9_. -]+")
ARTIFACT = re.compile(r"[A-Z]{3}-[0-9]{3,}")
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {
    f"{p}{i}" for p in ("COM", "LPT") for i in range(1, 10)
}
PROTECTED = {".framework", ".workspace", ".serena", ".git", "project-context",
             "generated", "credentials", "secrets", "keys"}
COMMON = {"id", "category", "title", "loading", "lifecycle", "verification", "mode"}


class ContextError(ValueError):
    """Stable category and static, content-free diagnostic."""

    def __init__(self, code, reason):
        self.code = code
        self.reason = reason
        super().__init__(f"{code}: {reason}")


def require(condition, reason, code="PC-E02"):
    if not condition:
        raise ContextError(code, reason)


def text_bytes(raw, limit):
    require(isinstance(raw, bytes) and 0 < len(raw) <= limit,
            "Missing or oversized document")
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeError:
        raise ContextError("PC-E02", "Invalid UTF-8") from None
    require(not text.startswith("\ufeff") and "\r" not in text
            and text.endswith("\n") and "\x00" not in text,
            "Expected UTF-8 without BOM, LF and final newline")
    require(all(ord(c) >= 32 or c in "\n\t" for c in text)
            and not any(127 <= ord(c) <= 159 for c in text),
            "Control character in document")
    return text


def check_depth(text):
    depth = 0
    in_string = escaped = False
    for c in text:
        if in_string:
            if escaped:
                escaped = False
            elif c == "\\":
                escaped = True
            elif c == '"':
                in_string = False
        elif c == '"':
            in_string = True
        elif c in "[{":
            depth += 1
            require(depth <= 32, "JSON nesting exceeds limit")
        elif c in "]}":
            depth -= 1
            require(depth >= 0, "Invalid JSON nesting")


def pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, "Duplicate JSON key")
        result[key] = value
    return result


def reject_constant(_):
    raise ContextError("PC-E02", "Nonfinite JSON number")


def strict_json(text):
    check_depth(text)
    try:
        value = json.loads(text, object_pairs_hook=pairs,
                           parse_constant=reject_constant)
    except ContextError:
        raise
    except (ValueError, RecursionError):
        raise ContextError("PC-E02", "Invalid JSON") from None
    return value


def keys(obj, expected):
    require(isinstance(obj, dict) and set(obj) == set(expected),
            "Unexpected or missing object fields")


def match(value, pattern, maximum=None):
    return (isinstance(value, str) and
            (maximum is None or len(value) <= maximum) and
            pattern.fullmatch(value) is not None)


def prose(value, single_line=False):
    require(isinstance(value, str) and 0 < len(value) <= 4096
            and bool(value.strip()), "Invalid text value")
    require(all((ord(c) >= 32 and not 127 <= ord(c) <= 159
                 and not 0xd800 <= ord(c) <= 0xdfff)
                or (not single_line and c in "\n\t") for c in value),
            "Invalid character in text")
    if single_line:
        require(value == value.strip() and len(value.splitlines()) == 1,
                "Identity name must be one trimmed line")


def utc(value):
    require(match(value, UTC), "Expected UTC timestamp")
    try:
        datetime.fromisoformat(value[:-1] + "+00:00")
    except ValueError:
        raise ContextError("PC-E02", "Invalid calendar timestamp") from None


def path_segments(value):
    require(isinstance(value, str) and 0 < len(value) <= 1024,
            "Invalid path", "PC-E04")
    parts = value.split("/")
    for part in parts:
        require(0 < len(part) <= 255 and SEGMENT.fullmatch(part)
                and part not in (".", "..") and part == part.strip()
                and not part.endswith(".")
                and part.split(".")[0].rstrip().upper() not in RESERVED,
                "Unsafe portable path", "PC-E04")
    return parts


def protected_path(parts):
    return any(p.casefold() in PROTECTED or
               p.casefold() == ".env" or p.casefold().startswith(".env.") or
               p.casefold().endswith((".pem", ".key", ".pfx", ".p12")) or
               p.casefold() in {"id_rsa", "id_ed25519", "credentials.json"}
               for p in parts)


def source_key(source):
    require(isinstance(source, dict), "Invalid source")
    kind = source.get("kind")
    if kind == "repository-file":
        keys(source, {"kind", "path"})
        parts = path_segments(source["path"])
        require(not protected_path(parts), "Protected reference path", "PC-E04")
        return kind, "/".join(parts).casefold()
    require(kind == "artifact-id", "Unsupported source kind")
    keys(source, {"kind", "artifactId"})
    require(match(source["artifactId"], ARTIFACT), "Invalid artifact reference")
    return kind, source["artifactId"]


def verify_pin(pin):
    keys(pin, {"id", "version", "bundleSha256", "origin"})
    require(pin["id"] == CONTRACT and pin["version"] == VERSION
            and match(pin["bundleSha256"], SHA), "Invalid contract pin")
    origin = pin["origin"]
    keys(origin, {"coreVersion", "sourceCommit", "registrySha256", "packageSha256"})
    require(match(origin["coreVersion"], STABLE)
            and match(origin["sourceCommit"], re.compile(r"[a-f0-9]{40}"))
            and match(origin["registrySha256"], SHA)
            and match(origin["packageSha256"], SHA), "Invalid origin pin")
    # Shape only: even all-zero hashes do not establish trust.


def verify_entry(entry):
    require(isinstance(entry, dict), "Invalid context entry")
    mode = entry.get("mode")
    require(mode in ("native", "referenced", "derived"), "Invalid context mode")
    extra = {"native": {"path"}, "referenced": {"source"},
             "derived": {"path", "sources"}}[mode]
    keys(entry, COMMON | extra)
    require(match(entry["id"], SLUG, 100) and match(entry["category"], SLUG, 100),
            "Invalid context identifier", "PC-E04")
    prose(entry["title"])
    require(entry["loading"] in ("always", "on-demand", "explicit")
            and entry["lifecycle"] in ("draft", "current", "archived"),
            "Invalid loading or lifecycle")
    review = entry["verification"]
    keys(review, {"state", "reviewedAt", "note"})
    require(review["state"] in ("unverified", "verified", "stale", "conflict"),
            "Invalid verification state")
    if review["reviewedAt"] is not None or review["state"] == "verified":
        utc(review["reviewedAt"])
    prose(review["note"])
    if mode != "referenced":
        parts = path_segments(entry["path"])
        require(parts[-1].endswith(".md")
                and entry["path"].casefold() not in ("readme.md", "context.json")
                and not protected_path(parts), "Invalid native context path", "PC-E04")
    if mode == "referenced":
        source_key(entry["source"])
    if mode == "derived":
        sources = entry["sources"]
        require(isinstance(sources, list) and 1 <= len(sources) <= 100,
                "Invalid source count")
        seen = set()
        for obs in sources:
            keys(obs, {"source", "observedSha256", "observedAt"})
            key = source_key(obs["source"])
            require(key not in seen, "Duplicate source identity", "PC-E04")
            seen.add(key)
            h, t = obs["observedSha256"], obs["observedAt"]
            if h is None:
                require(t is None and review["state"] != "verified",
                        "Unobserved source cannot be verified")
            else:
                require(match(h, SHA), "Invalid observation hash")
                utc(t)


def validate_index(index):
    keys(index, {"schemaVersion", "contract", "entryPoint", "contexts"})
    require(index["schemaVersion"] == VERSION and index["entryPoint"] == "README.md",
            "Unsupported context schema or entry point")
    verify_pin(index["contract"])
    entries = index["contexts"]
    require(isinstance(entries, list) and 1 <= len(entries) <= 1000,
            "Invalid context entry count")
    ids, destinations, prefixes = set(), set(), {}
    required = False
    for entry in entries:
        verify_entry(entry)
        identifier = entry["id"]
        require(identifier not in ids, "Duplicate context ID", "PC-E04")
        ids.add(identifier)
        if identifier == "project-identity":
            require(entry["category"] == "identity" and entry["mode"] == "native"
                    and entry.get("path") == "project.md" and entry["loading"] == "always"
                    and entry["lifecycle"] in ("draft", "current"),
                    "Invalid mandatory identity entry", "PC-E05")
            required = True
        if "path" in entry:
            p = entry["path"]
            require(p.casefold() != "project.md" or identifier == "project-identity",
                    "Identity path reserved", "PC-E04")
            require(p.casefold() not in destinations, "Duplicate context path", "PC-E04")
            destinations.add(p.casefold())
            parts = p.split("/")
            for i in range(1, len(parts) + 1):
                prefix = "/".join(parts[:i])
                prior = prefixes.setdefault(prefix.casefold(), prefix)
                require(prior == prefix, "Case-colliding path", "PC-E04")
    require(required, "Missing mandatory identity entry", "PC-E05")
    for p in destinations:
        parts = p.split("/")
        require(not any("/".join(parts[:i]) in destinations for i in range(1, len(parts))),
                "File/directory path collision", "PC-E04")


def heading(text):
    line = next((line for line in text.split("\n") if line.strip()), "")
    require(line.startswith("# ") and bool(line[2:].strip()), "Missing H1", "PC-E05")
    return line[2:]


def validate_readme(text):
    heading(text)
    targets = set()
    fence = None
    for line in text.split("\n"):
        stripped = line.lstrip()
        marker = re.match(r"^(\x60{3,}|~{3,})", stripped)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and stripped == token:
                fence = None
            continue
        if fence is None and not line.startswith(("    ", "\t")):
            for target in re.findall(r"(?<!!)\[[^\]\n]+\]\((context\.json|project\.md)\)", line):
                targets.add(target)
    require(targets == {"context.json", "project.md"},
            "README missing required links", "PC-E05")


def validate_identity(text):
    title = heading(text)
    lines = text.split("\n")
    start = next((i for i, line in enumerate(lines)
                  if re.match(r"^\s*(?:\x60{3,}|~{3,})", line)), None)
    require(start is not None and lines[start] == "\x60\x60\x60json",
            "Missing first JSON metadata block", "PC-E05")
    end = next((i for i in range(start + 1, len(lines))
                if lines[i] == "\x60\x60\x60"), None)
    require(end is not None, "Unclosed JSON metadata block", "PC-E05")
    obj = strict_json("\n".join(lines[start+1:end]))
    keys(obj, {"projectId", "name", "purpose", "scope"})
    require(match(obj["projectId"], SLUG, 100), "Invalid project ID", "PC-E05")
    prose(obj["name"], single_line=True)
    require(title == obj["name"], "Identity H1 mismatch", "PC-E05")
    for field in ("purpose", "scope"):
        item = obj[field]
        keys(item, {"value", "gap"})
        if item["value"] is None:
            prose(item["gap"])
        else:
            prose(item["value"])
            require(item["gap"] is None, "Known value cannot have gap", "PC-E05")
    return obj["projectId"]


def validate_documents(readme, manifest, identity):
    """Pure structural check; optional target contents deliberately unopened."""
    validate_readme(text_bytes(readme, MARKDOWN_LIMIT))
    index = strict_json(text_bytes(manifest, MANIFEST_LIMIT))
    validate_index(index)
    project_id = validate_identity(text_bytes(identity, MARKDOWN_LIMIT))
    return {
        "structural": "pass",
        "trust": "not-checked",
        "projectId": project_id,
        "contract": index["contract"],
        "requiredFiles": {p: hashlib.sha256(b).hexdigest() for p, b in
                          zip(REQUIRED, (readme, manifest, identity))},
        "checked": ["required documents", "index structure", "path syntax"],
        "unchecked": ["release trust", "optional targets", "semantic facts", "authority"],
    }


def safe_stat(path):
    info = path.lstat()
    require(not stat.S_ISLNK(info.st_mode)
            and not (getattr(info, "st_file_attributes", 0) & 0x400),
            "Symlink or reparse point", "PC-E04")
    return info


def exact_child(parent, name):
    # Check actual case and aliases even on case-insensitive hosts.
    matches = [p.name for p in parent.iterdir() if p.name.casefold() == name.casefold()]
    require(matches == [name], "Missing or ambiguous path", "PC-E01" if not matches else "PC-E04")
    return parent / name


def bounded_read(root, relative, limit, allow_empty=False):
    path = root
    for part in path_segments(relative):
        path = exact_child(path, part)
        info = safe_stat(path)
        if path != root / relative:
            require(stat.S_ISDIR(info.st_mode), "Unsafe parent", "PC-E04")
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            "Nonregular or hardlinked required file", "PC-E04")
    require((0 if allow_empty else 1) <= info.st_size <= limit,
            "Missing or oversized required file")
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    # Windows stat and fstat may expose different ctime semantics. Compare
    # common identity across APIs, and ctime within each API independently.
    signature = lambda v: (v.st_dev, v.st_ino, v.st_size, v.st_mtime_ns, v.st_nlink)
    with os.fdopen(os.open(path, flags), "rb") as f:
        opened = os.fstat(f.fileno())
        require(stat.S_ISREG(opened.st_mode) and signature(opened) == signature(info),
                "File changed before read", "PC-E07")
        data = f.read(limit + 1)
        handle_after, path_after = os.fstat(f.fileno()), safe_stat(path)
        require(len(data) == info.st_size and len(data) <= limit
                and signature(handle_after) == signature(opened)
                and handle_after.st_ctime_ns == opened.st_ctime_ns
                and signature(path_after) == signature(info)
                and path_after.st_ctime_ns == info.st_ctime_ns,
                "File changed during read", "PC-E07")
    return data


def validate_minimum(project):
    """Read required files only; no trust or task readiness assertion."""
    root = Path(os.path.abspath(project))
    try:
        for part in reversed((root, *root.parents)):
            require(stat.S_ISDIR(safe_stat(part).st_mode), "Unsafe root", "PC-E04")
        files = [bounded_read(root, name, limit) for name, limit in REQUIRED.items()]
        return validate_documents(*files)
    except FileNotFoundError:
        raise ContextError("PC-E01", "Required path missing") from None
    except OSError:
        raise ContextError("PC-E08", "Required path inaccessible") from None
