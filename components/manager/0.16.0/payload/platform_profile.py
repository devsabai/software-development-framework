"""CPA source-only platform admission primitives. Not a released operator.

Windows supports a narrow reviewed NTFS single-user profile. No POSIX mode
substitution for DACL checks, no reparse/hardlink traversal, no privilege
escalation. This is not a full backup, ACL restore or transaction engine.
"""
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import unicodedata

DEVICES = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"} | {
    p + n for p in ("COM", "LPT") for n in "123456789¹²³"
}


class AdmissionError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise AdmissionError(message)


def portable_name(name):
    require(isinstance(name, str) and bool(name), "Empty relative path")
    parts = name.split("/")
    for s in parts:
        require(s not in ("", ".", "..") and s[-1] not in (" ", ".") and
                not any(ord(c) < 32 or c in '<>:"\\|?*' for c in s) and
                s.split(".")[0].rstrip(" ").upper() not in DEVICES,
                "Unsafe portable path: " + name)
    require(parts[0].casefold() != ".git" or parts[0] == ".git",
            "Git metadata case alias")
    return "/".join(unicodedata.normalize("NFC", s).casefold() for s in parts)


def distinct_names(names):
    seen = {}
    for name in names:
        key = portable_name(name)
        require(key not in seen, "Portable path collision: " + name)
        seen[key] = name
    return seen


def safe_path(path, *, exists=True):
    raw = os.fspath(path)
    require(os.path.isabs(raw), "Absolute path required")
    p = Path(raw)
    require(".." not in p.parts, "Traversal forbidden")
    def check_chain(candidate):
        if os.name == "nt":
            require(len(candidate.drive) == 2 and candidate.drive[1] == ":" and
                    not str(candidate).startswith(("\\\\", "//")), "Local drive path required")
            for segment in candidate.parts[1:]:
                portable_name(segment)
        for item in reversed((candidate, *candidate.parents)):
            try:
                info = item.lstat()
            except FileNotFoundError:
                require(not exists, "Missing path: " + str(item))
                continue
            require(not stat.S_ISLNK(info.st_mode) and
                    not getattr(info, "st_file_attributes", 0) & 0x400,
                    "Reparse point/symlink forbidden: " + str(item))
            require(stat.S_ISDIR(info.st_mode) or
                    (stat.S_ISREG(info.st_mode) and info.st_nlink == 1),
                    "Unsupported node: " + str(item))
    # Inspect the lexical chain before canonicalizing; never normalize away
    # a reparse point. Windows Git may report the long spelling of a DOS
    # short-name path. Canonicalize both roles using native file identity.
    check_chain(p)
    if os.name == "nt":
        canonical = p.resolve(strict=exists)
        check_chain(canonical)
        if p.exists():
            require(p.samefile(canonical), "Canonical path identity differs")
        p = canonical
    return p


def disjoint(*paths):
    names = [safe_path(p, exists=False) for p in paths]
    for i, a in enumerate(names):
        for b in names[i+1:]:
            require(a != b and a not in b.parents and b not in a.parents,
                    "Overlapping roles")
    return names


def verify_acl(owner, current, aces, protected, *, directory, root):
    """Pure ACL policy; Win32 reader supplies exact SID/ACE fields."""
    require(owner == current and bool(aces), "Private role must be current-user owned, non-null ACL")
    require(not root or protected, "Private root DACL must disable inheritance")
    trusted = {current, "S-1-5-18", "S-1-5-32-544"}
    full = 0x1F01FF
    inheritance = 0x03
    require(all(a["type"] == 0 and a["sid"] in trusted and
                a["flags"] & ~0x1F == 0 for a in aces),
            "Unknown, deny, conditional or foreign ACL entry")
    require(any(a["sid"] == current and not a["flags"] & 0x08 and
                a["mask"] & full == full and
                (not directory or a["flags"] & inheritance == inheritance)
                and (not directory or not a["flags"] & 0x04)
                for a in aces), "Current user must have inheritable full access")
    return True


def windows_profile(path):
    """Read local NTFS volume, current token SID and DACL. No command execution."""
    require(os.name == "nt", "Native Windows only")
    import ctypes as c
    from ctypes import wintypes as w
    adv = c.WinDLL("advapi32", use_last_error=True)
    ker = c.WinDLL("kernel32", use_last_error=True)
    ptr = c.c_void_p
    def bind(lib, name, args, rest):
        fn = getattr(lib, name); fn.argtypes = args; fn.restype = rest
        return fn
    local_free = bind(ker,"LocalFree",[ptr],ptr)
    close = bind(ker,"CloseHandle",[w.HANDLE],w.BOOL)
    get_proc = bind(ker,"GetCurrentProcess",[],w.HANDLE)
    open_token = bind(adv,"OpenProcessToken",[w.HANDLE,w.DWORD,c.POINTER(w.HANDLE)],w.BOOL)
    get_token = bind(adv,"GetTokenInformation",[w.HANDLE,c.c_int,ptr,w.DWORD,c.POINTER(w.DWORD)],w.BOOL)
    sid_text = bind(adv,"ConvertSidToStringSidW",[ptr,c.POINTER(w.LPWSTR)],w.BOOL)
    get_sec = bind(adv,"GetNamedSecurityInfoW",[w.LPWSTR,c.c_int,w.DWORD,c.POINTER(ptr),c.POINTER(ptr),c.POINTER(ptr),c.POINTER(ptr),c.POINTER(ptr)],w.DWORD)
    get_control = bind(adv,"GetSecurityDescriptorControl",[ptr,c.POINTER(w.WORD),c.POINTER(w.DWORD)],w.BOOL)
    get_acl = bind(adv,"GetAclInformation",[ptr,ptr,w.DWORD,c.c_int],w.BOOL)
    get_ace = bind(adv,"GetAce",[ptr,w.DWORD,c.POINTER(ptr)],w.BOOL)
    get_drive_type = bind(ker,"GetDriveTypeW",[w.LPCWSTR],w.UINT)
    volume = bind(ker,"GetVolumeInformationW",[w.LPCWSTR,w.LPWSTR,w.DWORD,c.POINTER(w.DWORD),c.POINTER(w.DWORD),c.POINTER(w.DWORD),w.LPWSTR,w.DWORD],w.BOOL)
    def check(ok):
        if not ok:
            raise c.WinError(c.get_last_error())
    def sid(p):
        out = w.LPWSTR()
        check(sid_text(p,c.byref(out)))
        try:return out.value
        finally:local_free(c.cast(out,ptr))
    p=safe_path(path)
    fs=c.create_unicode_buffer(64); serial=w.DWORD();length=w.DWORD();flags=w.DWORD()
    require(get_drive_type(p.anchor)==3,"Fixed local Windows volume required")
    check(volume(p.anchor,None,0,c.byref(serial),c.byref(length),c.byref(flags),fs,len(fs)))
    require(fs.value.upper()=="NTFS" and flags.value & 8,"NTFS persistent ACL support required")
    token=w.HANDLE()
    check(open_token(get_proc(),8,c.byref(token)))
    try:
        size=w.DWORD()
        get_token(token,1,None,0,c.byref(size))
        require(0<size.value<65536,"Unexpected token size")
        buf=c.create_string_buffer(size.value)
        check(get_token(token,1,buf,size,c.byref(size)))
        current=sid(c.cast(buf,c.POINTER(ptr))[0])
    finally:close(token)
    owner,group,dacl,sd=ptr(),ptr(),ptr(),ptr()
    code=get_sec(str(p),1,0x7,c.byref(owner),c.byref(group),c.byref(dacl),None,c.byref(sd))
    if code:raise c.WinError(code)
    try:
        require(bool(owner) and bool(group) and bool(dacl),"Null owner/group/DACL forbidden")
        control=w.WORD();revision=w.DWORD()
        check(get_control(sd,c.byref(control),c.byref(revision)))
        info=(w.DWORD*3)()
        check(get_acl(dacl,info,c.sizeof(info),2))
        require(0<info[0]<=1024,"Unsupported ACL size")
        aces=[]
        for i in range(info[0]):
            a=ptr();check(get_ace(dacl,i,c.byref(a)))
            header=c.string_at(a,4);typ,fl=header[:2];size=int.from_bytes(header[2:],"little")
            require(typ==0 and size>=16,"Unsupported ACL ACE")
            mask=int.from_bytes(c.string_at(a.value+4,4),"little")
            aces.append({"type":typ,"flags":fl,"mask":mask,"sid":sid(ptr(a.value+8))})
        acl_size=int.from_bytes(c.string_at(dacl,4)[2:4],"little")
        require(8<=acl_size<=65535,"Invalid ACL byte size")
        return {"filesystem":"NTFS","volumeSerial":serial.value,"owner":sid(owner),
                "group":sid(group),"currentUser":current,"protected":bool(control.value & 0x1000),
                "aces":aces,"daclHex":c.string_at(dacl,acl_size).hex()}
    finally:local_free(sd)


def protected_role(path, *, root=True):
    p=safe_path(path)
    require(p.is_dir(),"Directory role required")
    if sys.platform=="linux":
        info=p.stat()
        require(info.st_uid==os.getuid() and stat.S_IMODE(info.st_mode)==0o700,
                "Owner-only mode 0700 required")
        return {"platform":"linux","device":info.st_dev}
    if os.name=="nt":
        profile=windows_profile(p)
        verify_acl(profile["owner"],profile["currentUser"],profile["aces"],
                   profile["protected"],directory=True,root=root)
        # SID and ACE contents stay local, not a discovery report.
        return {"platform":"windows","device":profile["volumeSerial"]}
    raise AdmissionError("Unsupported platform")

def flush_staged_file(path):
    """Flush a newly created private staging file; never use on live input.

    Windows CRT _commit requires a writable handle. A staged copy may
    inherit the read-only flag; restore the exact original flag afterwards.
    """
    p=safe_path(path)
    require(p.is_file(),"Staged regular file required")
    before=p.stat()
    if os.name!="nt":
        with p.open("rb") as stream:os.fsync(stream.fileno())
        return
    readonly=bool(before.st_file_attributes & 1)
    try:
        if readonly:os.chmod(p,stat.S_IWRITE|stat.S_IREAD)
        with p.open("r+b") as stream:os.fsync(stream.fileno())
    finally:
        if readonly:os.chmod(p,stat.S_IREAD)
    after=p.stat()
    require((before.st_size,before.st_ino,before.st_dev,before.st_file_attributes)==
            (after.st_size,after.st_ino,after.st_dev,after.st_file_attributes),
            "Staged file metadata changed during flush")

def windows_move(src,dst,*,replace=False):
    """Same-volume Win32 move with write-through; no copy fallback."""
    require(os.name=="nt","Native Windows only")
    src,dst=safe_path(src),safe_path(dst,exists=False)
    require(dst.parent.is_dir() and src.stat().st_dev==dst.parent.stat().st_dev,
            "Same-volume move required")
    import ctypes as c
    from ctypes import wintypes as w
    fn=c.WinDLL("kernel32",use_last_error=True).MoveFileExW
    fn.argtypes=[w.LPCWSTR,w.LPCWSTR,w.DWORD];fn.restype=w.BOOL
    if not fn(str(src),str(dst),8|(1 if replace else 0)):
        err=c.get_last_error()
        if err in (80,183):raise FileExistsError(str(dst))
        raise c.WinError(err)
