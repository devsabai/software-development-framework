"""Native no-replace publication for reviewed Windows and Linux hosts.

No link, check-then-rename, overwrite or copy fallback. Capability is verified
on the actual target filesystem by the transaction engine before journaling.
"""
import errno
import os
import sys


def rename_noreplace(src, dst):
    if os.name == "nt":
        from platform_profile import windows_move
        windows_move(src,dst)
        return
    if sys.platform != "linux":
        raise OSError(errno.ENOTSUP, "Unsupported no-replace platform")
    import ctypes
    libc = ctypes.CDLL(None, use_errno=True)
    try:
        rename = libc.renameat2
    except AttributeError as exc:
        raise OSError(errno.ENOSYS, "libc renameat2 unavailable") from exc
    rename.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int,
                       ctypes.c_char_p, ctypes.c_uint]
    rename.restype = ctypes.c_int
    # AT_FDCWD and RENAME_NOREPLACE from the Linux ABI. No raw syscall
    # numbers or platform-specific fallback; errno is retained verbatim.
    if rename(-100, os.fsencode(src), -100, os.fsencode(dst), 1) != 0:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error), os.fspath(dst))
