"""CPA controlled NTFS backup/rehearsal source candidate.

Admits a narrow current-user-owned, trusted-principal ACL profile. Alternate
streams, reparse points, hardlinks and unsupported file attributes block.
Preserves regular bytes, supported attributes, owner/group and DACL semantics.
No SACL, arbitrary ACL, cross-host or power-loss guarantee. No target writes.
"""
import hashlib
import os
from pathlib import Path
import shutil
import stat

from platform_profile import require,safe_path,distinct_names,disjoint,protected_role,windows_profile,verify_acl

SUPPORTED=0x01|0x02|0x04|0x10|0x20|0x80|0x2000
LIMIT=20000


def streams(path, *, directory):
    """Inspect native NTFS streams without opening/reading named stream data."""
    require(os.name=="nt","Native Windows only")
    import ctypes as c
    from ctypes import wintypes as w
    ker=c.WinDLL("kernel32",use_last_error=True)
    class StreamData(c.Structure):
        _fields_=[("size",c.c_longlong),("name",w.WCHAR*296)]
    first=ker.FindFirstStreamW;first.argtypes=[w.LPCWSTR,c.c_int,c.c_void_p,w.DWORD];first.restype=w.HANDLE
    nxt=ker.FindNextStreamW;nxt.argtypes=[w.HANDLE,c.c_void_p];nxt.restype=w.BOOL
    close=ker.FindClose;close.argtypes=[w.HANDLE];close.restype=w.BOOL
    data=StreamData();h=first(str(path),0,c.byref(data),0)
    invalid=c.c_void_p(-1).value
    if h==invalid:
        err=c.get_last_error()
        require(directory and err==38,"Unable to verify NTFS streams")
        return []
    found=[]
    try:
        while True:
            require(data.name=="::$DATA","Alternate NTFS stream requires review")
            found.append(data.name)
            require(len(found)<=1,"Unexpected duplicate default stream")
            if not nxt(h,c.byref(data)):
                if c.get_last_error()!=38:raise c.WinError(c.get_last_error())
                break
    finally:close(h)
    return found


def security(path,*,directory):
    p=windows_profile(path)
    verify_acl(p["owner"],p["currentUser"],p["aces"],p["protected"],
               directory=directory,root=False)
    # Current user's ownership and group must be reproduced by copy; no
    # privilege escalation or owner reassignment. DACL bytes remain local.
    return {k:p[k] for k in ("owner","group","protected","aces","daclHex")}


def set_security(path,profile):
    """Apply only a previously admitted DACL on an external copy."""
    require(os.name=="nt","Native Windows only")
    import ctypes as c
    from ctypes import wintypes as w
    target=safe_path(path)
    current=windows_profile(target)
    require(profile["owner"]==current["currentUser"] and
            current["owner"] in (current["currentUser"],"S-1-5-32-544") and
            current["group"]==profile["group"],"Owner/group cannot be reproduced")
    # An elevated runner may create new nodes with Administrators as default
    # owner. This is an external copy only. Set ownership solely to our own
    # token SID, using existing WRITE_OWNER access; never acquire privileges.
    verify_acl(current["currentUser"],current["currentUser"],current["aces"],
               current["protected"],directory=target.is_dir(),root=False)
    verify_acl(profile["owner"],current["currentUser"],profile["aces"],profile["protected"],
               directory=target.is_dir(),root=False)
    raw=bytes.fromhex(profile["daclHex"])
    require(8<=len(raw)<=65535,"Invalid DACL bytes")
    acl=c.create_string_buffer(raw)
    adv=c.WinDLL("advapi32",use_last_error=True)
    fn=adv.SetNamedSecurityInfoW
    fn.argtypes=[w.LPWSTR,c.c_int,w.DWORD,c.c_void_p,c.c_void_p,c.c_void_p,c.c_void_p]
    fn.restype=w.DWORD
    if current["owner"]!=profile["owner"]:
        parse_sid=adv.ConvertStringSidToSidW
        parse_sid.argtypes=[w.LPCWSTR,c.POINTER(c.c_void_p)];parse_sid.restype=w.BOOL
        free=c.WinDLL("kernel32",use_last_error=True).LocalFree
        free.argtypes=[c.c_void_p];free.restype=c.c_void_p
        owner=c.c_void_p()
        if not parse_sid(profile["owner"],c.byref(owner)):raise c.WinError(c.get_last_error())
        try:
            code=fn(str(target),1,0x1,owner,None,None,None)
            if code:raise c.WinError(code)
        finally:free(owner)
    info=0x4|(0x80000000 if profile["protected"] else 0x20000000)
    code=fn(str(target),1,info,None,None,c.cast(acl,c.c_void_p),None)
    if code:raise c.WinError(code)
    # An unprotected inherited DACL may differ under a different parent.
    # Fail closed; do not normalize or force ownership to manufacture equality.
    got=security(target,directory=target.is_dir())
    require(all(got[k]==profile[k] for k in ("owner","group","protected","aces")),
            "Restored DACL semantics differ; parent inheritance needs review")


def set_attributes(path,attrs):
    import ctypes as c
    from ctypes import wintypes as w
    fn=c.WinDLL("kernel32",use_last_error=True).SetFileAttributesW
    fn.argtypes=[w.LPCWSTR,w.DWORD];fn.restype=w.BOOL
    # DIRECTORY is derived from node type, not a writable attribute flag.
    flags=attrs&~0x10
    if not fn(str(path),flags or 0x80):raise c.WinError(c.get_last_error())


def hash_file(path):
    h=hashlib.sha256();size=0
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk);size+=len(chunk)
    return h.hexdigest(),size


def snapshot(project,*,skip=()):
    project=safe_path(project);require(os.name=="nt" and project.is_dir(),"Native NTFS tree required")
    require(set(skip)<= {".project-context-operation"},"Unsupported NTFS inventory exclusion")
    paths=[project];pending=[project]
    while pending:
        folder=pending.pop()
        for child in folder.iterdir():
            if child.relative_to(project).as_posix() in skip:continue
            child=safe_path(child);paths.append(child)
            require(len(paths)<=LIMIT,"NTFS inventory limit exceeded")
            if child.is_dir():pending.append(child)
    distinct_names([p.relative_to(project).as_posix() for p in paths[1:]])
    result={}
    for path in paths:
        path=safe_path(path)
        name="." if path==project else path.relative_to(project).as_posix()
        start=path.lstat();directory=stat.S_ISDIR(start.st_mode)
        attrs=start.st_file_attributes
        require(not attrs&~SUPPORTED,"Unsupported NTFS attributes: "+name)
        streams(path,directory=directory)
        sec=security(path,directory=directory)
        rec={"type":"directory" if directory else "file","attributes":attrs,
             "security":sec,"mode":stat.S_IMODE(start.st_mode)}
        if not directory:
            sha,size=hash_file(path);require(size==start.st_size,"File size drift")
            rec.update(sha256=sha,size=size)
        end=path.lstat()
        require((start.st_ino,start.st_size,start.st_mtime_ns,start.st_file_attributes)==
                (end.st_ino,end.st_size,end.st_mtime_ns,end.st_file_attributes),
                "NTFS node drift")
        result[name]=rec
    return result


def equivalent(a,b):
    # ACL padding/reserved bytes may vary after Windows canonicalization;
    # owner, group, protected flag and ordered ACE semantics must match.
    def normalize(inv):
        return {n:{**r,"security":{k:v for k,v in r["security"].items() if k!="daclHex"}}
                for n,r in inv.items()}
    return normalize(a)==normalize(b)


def copy_verified(src,dst,before):
    require(not dst.exists(),"New external copy destination required")
    dst.mkdir()
    # Apply ACL top-down before creating children, then verify the entire
    # copied tree. Both source and destination profiles allow only trusted
    # principals, so copying admitted DACLs cannot broaden to other users.
    for n,r in sorted(before.items(),key=lambda pair:(pair[0].count("/"),pair[0]!=".",pair[0])):
        target=dst if n=="." else dst/n
        source=src if n=="." else src/n
        if n!=".":
            if r["type"]=="directory":target.mkdir()
            else:
                with safe_path(source).open("rb") as f,target.open("xb") as out:
                    shutil.copyfileobj(f,out,1024*1024);out.flush();os.fsync(out.fileno())
        set_security(target,r["security"])
    # Set attributes only after all child writes are complete.
    for n,r in sorted(before.items(),key=lambda pair:pair[0].count("/"),reverse=True):
        target=dst if n=="." else dst/n
        set_attributes(target,r["attributes"])
    actual=snapshot(dst)
    require(equivalent(before,actual),"NTFS copy inventory differs")
    return actual


def backup_rehearse(project,backup,rehearsal):
    """Source primitive: exact native data/DACL rehearsal, no live restore."""
    project,backup,rehearsal=disjoint(project,backup,rehearsal)
    require(os.name=="nt" and project.is_dir() and not backup.exists() and not rehearsal.exists(),
            "Native NTFS and absent external destinations required")
    protected_role(backup.parent);protected_role(rehearsal.parent)
    before=snapshot(project)
    total=sum(r.get("size",0) for r in before.values())
    require(all(shutil.disk_usage(p).free>total*3+64*1024*1024 for p in {backup.parent,rehearsal.parent}),
            "Insufficient backup/rehearsal space")
    copied=copy_verified(project,backup,before)
    restored=copy_verified(backup,rehearsal,copied)
    require(equivalent(before,restored) and equivalent(before,snapshot(project)),
            "NTFS backup/rehearsal/source drift")
    return {"scope":"native-ntfs-backup-primitive","filesAndDirectories":len(before),
            "bytes":total,"physicalDiskIndependence":False,"verified":True}

def claim_created(root):
    """Normalize only newly created, caller-owned candidate nodes.

    Never use this on a pre-existing Project path. Current token's own SID
    may be assigned on a new node under a trusted DACL without escalation.
    """
    if os.name!="nt":return
    root=safe_path(root)
    pending=[root]
    while pending:
        path=safe_path(pending.pop())
        profile=windows_profile(path);directory=path.is_dir()
        require(profile["owner"] in (profile["currentUser"],"S-1-5-32-544"),
                "Unexpected owner of newly created node")
        try:
            verify_acl(profile["currentUser"],profile["currentUser"],profile["aces"],
                       profile["protected"],directory=directory,root=False)
        except ValueError as exc:
            # Relative diagnostic only; never print raw SID/ACL contents.
            raise ValueError("New staging ACL rejected at "+str(path.relative_to(root))+": "+str(exc)) from exc
        if profile["owner"]!=profile["currentUser"]:
            set_security(path,{**profile,"owner":profile["currentUser"]})
        if directory:pending.extend(path.iterdir())


def native_stamp(path):
    """Exact local security/attribute evidence for recognized recovery."""
    path=safe_path(path,exists=False)
    if not path.exists():return None
    if path.is_dir():
        inv=snapshot(path)
        return {n:{**r,"security":{k:v for k,v in r["security"].items() if k!="daclHex"}}
                for n,r in inv.items()}
    return {"attributes":path.stat().st_file_attributes,
            "security":{k:v for k,v in security(path,directory=False).items() if k!="daclHex"},
            "content":hash_file(path)}
