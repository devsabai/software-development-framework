"""Check/normalize only tracked and non-ignored UTF-8 source text in this checkout."""
import argparse
from pathlib import Path
import stat
import subprocess
import sys

ROOT = Path(__file__).absolute().parents[1]
TEXT = {".md", ".json", ".sha256", ".py", ".js", ".mjs", ".ts", ".html", ".css",
        ".yaml", ".yml", ".txt", ".sh", ".ps1", ".toml", ".ini", ".xml", ".csv", ".svg",
        ".sql", ".bat", ".cmd"}
SPECIAL = {".gitignore", ".gitattributes", ".editorconfig"}
EXCLUDED = (".framework/", ".workspace/", "documents/", "releases/storage/")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--normalize", action="store_true", help="Explicitly normalize source text only")
    parser.add_argument("--allow-deleted", action="store_true",
                        help="For a reviewed move only: exclude tracked paths absent from working tree")
    args = parser.parse_args()
    names = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z", "--cached",
                                     "--others", "--exclude-standard"]).decode("utf-8").split("\0")
    deleted = set()
    if args.allow_deleted:
        deleted = set(subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z", "--deleted"]).decode("utf-8").split("\0")) - {""}
        print(f"Reviewed tracked deletions excluded: {len(deleted)}")
    checked, changes, errors = 0, [], []
    # Preflight all selected paths before any writes.
    for name in sorted(set(names)-{""}-deleted):
        if name.startswith(EXCLUDED):
            continue
        p = ROOT/name
        if p.suffix.lower() not in TEXT and p.name not in SPECIAL:
            continue
        try:
            for part in (p,*p.parents):
                info = part.lstat()
                if stat.S_ISLNK(info.st_mode) or getattr(info,"st_file_attributes",0)&0x400:
                    raise ValueError("symlink/reparse point")
            if not p.is_file():
                raise ValueError("not a regular file")
            raw=p.read_bytes()
            raw.decode("utf-8", errors="strict")
            normalized=raw.replace(b"\r\n",b"\n")
            if b"\r" in normalized or b"\0" in raw or raw.startswith(b"\xef\xbb\xbf"):
                raise ValueError("bare CR, NUL or UTF-8 BOM; manual review")
            expected=normalized.replace(b"\n",b"\r\n") if p.suffix.lower() in {".bat",".cmd"} else normalized
            checked+=1
            if raw!=expected:
                changes.append((p,raw,expected))
        except (OSError,ValueError) as e:
            errors.append(f"{name}: {e}")
    for message in errors:
        print(message,file=sys.stderr)
    if errors:
        return 1
    if args.normalize:
        for p,old,new in changes:
            if p.read_bytes()!=old:
                print(f"Source changed during normalization: {p}",file=sys.stderr)
                return 1
            p.write_bytes(new)
            if p.read_bytes()!=new:
                raise OSError(f"Normalization readback failed: {p}")
    else:
        for p,_,_ in changes:
            print(p.relative_to(ROOT).as_posix())
    print(f"Source text checked: {checked}; {'normalized' if args.normalize else 'nonconforming'}: {len(changes)}")
    return 0 if args.normalize or not changes else 1


if __name__=="__main__":
    sys.exit(main())
