"""Independent launcher for a reviewed V3 Manager, using only stdlib initially.

Run a separately reviewed copy of this launcher from outside the target.
The caller supplies independent SHA-256 anchors; a tracked configuration alone
is not authority. No tracked Manager Python executes until its exact inventory
and the exact verifier have been authenticated. Verified copies execute in an
isolated Python process; this is not a sandbox against arbitrary host writers.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import types


def require(ok, message):
    if not ok:
        raise ValueError(message)


import types as _platform_types
_platform=_platform_types.ModuleType('verified_cpa_platform')
exec(compile(b'"""CPA source-only platform admission primitives. Not a released operator.\n\nWindows supports a narrow reviewed NTFS single-user profile. No POSIX mode\nsubstitution for DACL checks, no reparse/hardlink traversal, no privilege\nescalation. This is not a full backup, ACL restore or transaction engine.\n"""\nimport os\nfrom pathlib import Path, PurePosixPath\nimport stat\nimport sys\nimport unicodedata\n\nDEVICES = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"} | {\n    p + n for p in ("COM", "LPT") for n in "123456789\xc2\xb9\xc2\xb2\xc2\xb3"\n}\n\n\nclass AdmissionError(ValueError):\n    pass\n\n\ndef require(ok, message):\n    if not ok:\n        raise AdmissionError(message)\n\n\ndef portable_name(name):\n    require(isinstance(name, str) and bool(name), "Empty relative path")\n    parts = name.split("/")\n    for s in parts:\n        require(s not in ("", ".", "..") and s[-1] not in (" ", ".") and\n                not any(ord(c) < 32 or c in \'<>:"\\\\|?*\' for c in s) and\n                s.split(".")[0].rstrip(" ").upper() not in DEVICES,\n                "Unsafe portable path: " + name)\n    require(parts[0].casefold() != ".git" or parts[0] == ".git",\n            "Git metadata case alias")\n    return "/".join(unicodedata.normalize("NFC", s).casefold() for s in parts)\n\n\ndef distinct_names(names):\n    seen = {}\n    for name in names:\n        key = portable_name(name)\n        require(key not in seen, "Portable path collision: " + name)\n        seen[key] = name\n    return seen\n\n\ndef safe_path(path, *, exists=True):\n    raw = os.fspath(path)\n    require(os.path.isabs(raw), "Absolute path required")\n    p = Path(raw)\n    require(".." not in p.parts, "Traversal forbidden")\n    def check_chain(candidate):\n        if os.name == "nt":\n            require(len(candidate.drive) == 2 and candidate.drive[1] == ":" and\n                    not str(candidate).startswith(("\\\\\\\\", "//")), "Local drive path required")\n            for segment in candidate.parts[1:]:\n                portable_name(segment)\n        for item in reversed((candidate, *candidate.parents)):\n            try:\n                info = item.lstat()\n            except FileNotFoundError:\n                require(not exists, "Missing path: " + str(item))\n                continue\n            require(not stat.S_ISLNK(info.st_mode) and\n                    not getattr(info, "st_file_attributes", 0) & 0x400,\n                    "Reparse point/symlink forbidden: " + str(item))\n            require(stat.S_ISDIR(info.st_mode) or\n                    (stat.S_ISREG(info.st_mode) and info.st_nlink == 1),\n                    "Unsupported node: " + str(item))\n    # Inspect the lexical chain before canonicalizing; never normalize away\n    # a reparse point. Windows Git may report the long spelling of a DOS\n    # short-name path. Canonicalize both roles using native file identity.\n    check_chain(p)\n    if os.name == "nt":\n        canonical = p.resolve(strict=exists)\n        check_chain(canonical)\n        if p.exists():\n            require(p.samefile(canonical), "Canonical path identity differs")\n        p = canonical\n    return p\n\n\ndef disjoint(*paths):\n    names = [safe_path(p, exists=False) for p in paths]\n    for i, a in enumerate(names):\n        for b in names[i+1:]:\n            require(a != b and a not in b.parents and b not in a.parents,\n                    "Overlapping roles")\n    return names\n\n\ndef verify_acl(owner, current, aces, protected, *, directory, root):\n    """Pure ACL policy; Win32 reader supplies exact SID/ACE fields."""\n    require(owner == current and bool(aces), "Private role must be current-user owned, non-null ACL")\n    require(not root or protected, "Private root DACL must disable inheritance")\n    trusted = {current, "S-1-5-18", "S-1-5-32-544"}\n    full = 0x1F01FF\n    inheritance = 0x03\n    require(all(a["type"] == 0 and a["sid"] in trusted and\n                a["flags"] & ~0x1F == 0 for a in aces),\n            "Unknown, deny, conditional or foreign ACL entry")\n    require(any(a["sid"] == current and not a["flags"] & 0x08 and\n                a["mask"] & full == full and\n                (not directory or a["flags"] & inheritance == inheritance)\n                and (not directory or not a["flags"] & 0x04)\n                for a in aces), "Current user must have inheritable full access")\n    return True\n\n\ndef windows_profile(path):\n    """Read local NTFS volume, current token SID and DACL. No command execution."""\n    require(os.name == "nt", "Native Windows only")\n    import ctypes as c\n    from ctypes import wintypes as w\n    adv = c.WinDLL("advapi32", use_last_error=True)\n    ker = c.WinDLL("kernel32", use_last_error=True)\n    ptr = c.c_void_p\n    def bind(lib, name, args, rest):\n        fn = getattr(lib, name); fn.argtypes = args; fn.restype = rest\n        return fn\n    local_free = bind(ker,"LocalFree",[ptr],ptr)\n    close = bind(ker,"CloseHandle",[w.HANDLE],w.BOOL)\n    get_proc = bind(ker,"GetCurrentProcess",[],w.HANDLE)\n    open_token = bind(adv,"OpenProcessToken",[w.HANDLE,w.DWORD,c.POINTER(w.HANDLE)],w.BOOL)\n    get_token = bind(adv,"GetTokenInformation",[w.HANDLE,c.c_int,ptr,w.DWORD,c.POINTER(w.DWORD)],w.BOOL)\n    sid_text = bind(adv,"ConvertSidToStringSidW",[ptr,c.POINTER(w.LPWSTR)],w.BOOL)\n    get_sec = bind(adv,"GetNamedSecurityInfoW",[w.LPWSTR,c.c_int,w.DWORD,c.POINTER(ptr),c.POINTER(ptr),c.POINTER(ptr),c.POINTER(ptr),c.POINTER(ptr)],w.DWORD)\n    get_control = bind(adv,"GetSecurityDescriptorControl",[ptr,c.POINTER(w.WORD),c.POINTER(w.DWORD)],w.BOOL)\n    get_acl = bind(adv,"GetAclInformation",[ptr,ptr,w.DWORD,c.c_int],w.BOOL)\n    get_ace = bind(adv,"GetAce",[ptr,w.DWORD,c.POINTER(ptr)],w.BOOL)\n    get_drive_type = bind(ker,"GetDriveTypeW",[w.LPCWSTR],w.UINT)\n    volume = bind(ker,"GetVolumeInformationW",[w.LPCWSTR,w.LPWSTR,w.DWORD,c.POINTER(w.DWORD),c.POINTER(w.DWORD),c.POINTER(w.DWORD),w.LPWSTR,w.DWORD],w.BOOL)\n    def check(ok):\n        if not ok:\n            raise c.WinError(c.get_last_error())\n    def sid(p):\n        out = w.LPWSTR()\n        check(sid_text(p,c.byref(out)))\n        try:return out.value\n        finally:local_free(c.cast(out,ptr))\n    p=safe_path(path)\n    fs=c.create_unicode_buffer(64); serial=w.DWORD();length=w.DWORD();flags=w.DWORD()\n    require(get_drive_type(p.anchor)==3,"Fixed local Windows volume required")\n    check(volume(p.anchor,None,0,c.byref(serial),c.byref(length),c.byref(flags),fs,len(fs)))\n    require(fs.value.upper()=="NTFS" and flags.value & 8,"NTFS persistent ACL support required")\n    token=w.HANDLE()\n    check(open_token(get_proc(),8,c.byref(token)))\n    try:\n        size=w.DWORD()\n        get_token(token,1,None,0,c.byref(size))\n        require(0<size.value<65536,"Unexpected token size")\n        buf=c.create_string_buffer(size.value)\n        check(get_token(token,1,buf,size,c.byref(size)))\n        current=sid(c.cast(buf,c.POINTER(ptr))[0])\n    finally:close(token)\n    owner,group,dacl,sd=ptr(),ptr(),ptr(),ptr()\n    code=get_sec(str(p),1,0x7,c.byref(owner),c.byref(group),c.byref(dacl),None,c.byref(sd))\n    if code:raise c.WinError(code)\n    try:\n        require(bool(owner) and bool(group) and bool(dacl),"Null owner/group/DACL forbidden")\n        control=w.WORD();revision=w.DWORD()\n        check(get_control(sd,c.byref(control),c.byref(revision)))\n        info=(w.DWORD*3)()\n        check(get_acl(dacl,info,c.sizeof(info),2))\n        require(0<info[0]<=1024,"Unsupported ACL size")\n        aces=[]\n        for i in range(info[0]):\n            a=ptr();check(get_ace(dacl,i,c.byref(a)))\n            header=c.string_at(a,4);typ,fl=header[:2];size=int.from_bytes(header[2:],"little")\n            require(typ==0 and size>=16,"Unsupported ACL ACE")\n            mask=int.from_bytes(c.string_at(a.value+4,4),"little")\n            aces.append({"type":typ,"flags":fl,"mask":mask,"sid":sid(ptr(a.value+8))})\n        acl_size=int.from_bytes(c.string_at(dacl,4)[2:4],"little")\n        require(8<=acl_size<=65535,"Invalid ACL byte size")\n        return {"filesystem":"NTFS","volumeSerial":serial.value,"owner":sid(owner),\n                "group":sid(group),"currentUser":current,"protected":bool(control.value & 0x1000),\n                "aces":aces,"daclHex":c.string_at(dacl,acl_size).hex()}\n    finally:local_free(sd)\n\n\ndef protected_role(path, *, root=True):\n    p=safe_path(path)\n    require(p.is_dir(),"Directory role required")\n    if sys.platform=="linux":\n        info=p.stat()\n        require(info.st_uid==os.getuid() and stat.S_IMODE(info.st_mode)==0o700,\n                "Owner-only mode 0700 required")\n        return {"platform":"linux","device":info.st_dev}\n    if os.name=="nt":\n        profile=windows_profile(p)\n        verify_acl(profile["owner"],profile["currentUser"],profile["aces"],\n                   profile["protected"],directory=True,root=root)\n        # SID and ACE contents stay local, not a discovery report.\n        return {"platform":"windows","device":profile["volumeSerial"]}\n    raise AdmissionError("Unsupported platform")\n\ndef flush_staged_file(path):\n    """Flush a newly created private staging file; never use on live input.\n\n    Windows CRT _commit requires a writable handle. A staged copy may\n    inherit the read-only flag; restore the exact original flag afterwards.\n    """\n    p=safe_path(path)\n    require(p.is_file(),"Staged regular file required")\n    before=p.stat()\n    if os.name!="nt":\n        with p.open("rb") as stream:os.fsync(stream.fileno())\n        return\n    readonly=bool(before.st_file_attributes & 1)\n    try:\n        if readonly:os.chmod(p,stat.S_IWRITE|stat.S_IREAD)\n        with p.open("r+b") as stream:os.fsync(stream.fileno())\n    finally:\n        if readonly:os.chmod(p,stat.S_IREAD)\n    after=p.stat()\n    require((before.st_size,before.st_ino,before.st_dev,before.st_file_attributes)==\n            (after.st_size,after.st_ino,after.st_dev,after.st_file_attributes),\n            "Staged file metadata changed during flush")\n\ndef windows_move(src,dst,*,replace=False):\n    """Same-volume Win32 move with write-through; no copy fallback."""\n    require(os.name=="nt","Native Windows only")\n    src,dst=safe_path(src),safe_path(dst,exists=False)\n    require(dst.parent.is_dir() and src.stat().st_dev==dst.parent.stat().st_dev,\n            "Same-volume move required")\n    import ctypes as c\n    from ctypes import wintypes as w\n    fn=c.WinDLL("kernel32",use_last_error=True).MoveFileExW\n    fn.argtypes=[w.LPCWSTR,w.LPCWSTR,w.DWORD];fn.restype=w.BOOL\n    if not fn(str(src),str(dst),8|(1 if replace else 0)):\n        err=c.get_last_error()\n        if err in (80,183):raise FileExistsError(str(dst))\n        raise c.WinError(err)\n','<verified-cpa-platform>','exec'),_platform.__dict__)

def absolute(path):
    return _platform.safe_path(Path(os.path.abspath(path)),exists=False)

def read(path, limit):
    p = absolute(path)
    info = p.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size <= limit,
            "Expected bounded single-link regular file")
    raw = p.read_bytes()
    require(len(raw) == info.st_size and len(raw) <= limit, "File changed during read")
    return raw


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pairs(items):
    d = {}
    for k, v in items:
        require(k not in d, "Duplicate trust field")
        d[k] = v
    return d


def parse(raw):
    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                      parse_constant=lambda v: (_ for _ in ()).throw(ValueError("Invalid constant")))


def trust_file(project, path, digest):
    path = absolute(path)
    require(project not in path.parents, "Independent trust input must be outside Project")
    raw = read(path, 65536)
    require(sha(raw) == digest, "Independent trust file digest differs")
    approved = parse(raw)
    require(isinstance(approved, dict) and set(approved) == {
        "version", "sourceCommit", "manifestSha256", "payloadDigest", "verifierSha256",
        "distributionCommit", "registrySha256", "catalogSha256", "historicalRegistrySha256"},
        "Unexpected trust profile")
    require(approved["version"] == "0.16.0", "Only the new Manager profile is supported")
    return approved


def verify(project, store, approved):
    project, store = absolute(project), absolute(store)
    home = project / ".framework/manager"
    require(store.parent == home / "releases" and store.is_dir(), "Unexpected release-store role")
    require(parse(read(store / "git-pin.json", 4096)) == {"commit": approved["distributionCommit"]},
            "Distribution pin differs")
    ver = approved["version"]
    verifier = home / "bin/release-verifier" / ver / "git_distribution.py"
    require({p.name for p in verifier.parent.iterdir()} == {"git_distribution.py"},
            "Verifier inventory differs")
    raw = read(verifier, 2 * 1024 * 1024)
    require(sha(raw) == approved["verifierSha256"], "Verifier digest differs")
    mod = types.ModuleType("mfm_independently_verified_distribution")
    mod.__file__ = str(verifier)
    exec(compile(raw, str(verifier), "exec"), mod.__dict__)
    cat, payloads, _ = mod.verify(store / "repository", approved["distributionCommit"],
                                 approved["registrySha256"], approved["catalogSha256"])
    require(cat["schema"] == "git-distribution-v8" and
            cat["manager"] == {"id": "manager", **{k: approved[k] for k in
                              ("version", "sourceCommit", "manifestSha256", "payloadDigest")}} and
            cat["historicalRegistrySha256"] == approved["historicalRegistrySha256"],
            "Approved V3 identity differs")
    expected = payloads["manager", ver]
    actual = home / "bin" / ver
    seen = set()
    require(actual.is_dir(), "Tracked Manager missing")
    for folder, dirs, files in os.walk(actual, followlinks=False):
        base = absolute(folder)
        for n in dirs:
            d = absolute(base / n)
            require(d.is_dir() and any(k.startswith(d.relative_to(actual).as_posix() + "/")
                                       for k in expected), "Unexpected Manager directory")
        for n in files:
            p = base / n
            key = p.relative_to(actual).as_posix()
            require(key in expected and read(p, 2 * 1024 * 1024) == expected[key],
                    "Tracked Manager byte drift: " + key)
            seen.add(key)
    require(seen == set(expected), "Tracked Manager inventory differs")
    return expected


def launch(project, store, trust, digest, args, *, fixture_root=None):
    project = absolute(project)
    require(project.is_dir(), "Existing Project required")
    trust = absolute(trust)
    approved = trust_file(project, trust, digest)
    payload = verify(project, store, approved)
    # Only explicit subcommand arguments; trust/target options cannot be
    # substituted by an extra occurrence in the forwarded argument vector.
    require(args and args[0] in {"status", "git-check", "install-plan", "install-apply",
                "personal-plan", "personal-apply", "session", "recover-plan", "recover",
                "status", "git-check"},
            "Unsupported operation")
    forbidden = ("--project", "--store", "--trust-file", "--trust-sha256", "--fixture-root",
                 "--installed-project")
    require(not any(any(a == f or a.startswith(f + "=") for f in forbidden) for a in args),
            "Forwarded target/trust substitution forbidden")
    if fixture_root is None:
        # Actual adoption is a separate gate; these operations are valid only
        # after the new installed layout and independent release are approved.
        scope = ["--installed-project"]
    else:
        scope = ["--fixture-root", str(absolute(fixture_root))]
    with tempfile.TemporaryDirectory(prefix="mfm-verified-operator-") as tmp:
        root = absolute(tmp)
        require(project not in root.parents and root not in project.parents,
                "Verified runtime must be outside Project")
        for name, data in payload.items():
            p = root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open("xb") as f:
                f.write(data)
        require(all(read(root / n, 2 * 1024 * 1024) == b for n, b in payload.items()),
                "Verified copy differs")
        # Recheck actual tracked payload and independent trust immediately
        # before running the verified copy. The operator checks again.
        require(trust_file(project, trust, digest) == approved and verify(project, store, approved) == payload,
                "Trust or tracked payload changed before launch")
        script = ("import sys,runpy; root=sys.argv.pop(1); sys.path.insert(0,root); "
                  "sys.argv[0]=root+'/mfm_operator.py'; "
                  "runpy.run_path(sys.argv[0],run_name='__main__')")
        cmd = [sys.executable, "-I", "-B", "-X", "utf8", "-c", script, str(root),
               "--project", str(project), "--store", str(absolute(store)),
               "--trust-file", str(trust), "--trust-sha256", digest, *scope, *args]
        return subprocess.run(cmd, cwd=root, check=False).returncode


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for n in ("project", "store", "trust-file", "trust-sha256"):
        p.add_argument("--" + n, required=True)
    p.add_argument("--fixture-root")
    p.add_argument("operation", nargs=argparse.REMAINDER)
    a = p.parse_args()
    try:
        sys.exit(launch(a.project, a.store, a.trust_file, a.trust_sha256, a.operation,
                        fixture_root=a.fixture_root))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("Verified launch blocked: " + str(exc), file=sys.stderr)
        sys.exit(1)
