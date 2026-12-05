"""Native no-replace conflict and concurrency, without mocking the OS."""
import errno
import importlib.util
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from test_context_trust import ROOT, engine

spec=importlib.util.spec_from_file_location("native_operations",ROOT/"manager/platform_operations.py")
native=importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)


class NativeOperationsTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="aisdf-native-")
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)

    def test_no_replace_and_existing_destination(self):
        a,b,c=(self.root/n for n in ("a","b","c"))
        a.write_bytes(b"first");c.write_bytes(b"second")
        native.rename_noreplace(a,b)
        self.assertFalse(a.exists())
        with self.assertRaises(FileExistsError):native.rename_noreplace(c,b)
        self.assertEqual(b.read_bytes(),b"first")
        self.assertEqual(c.read_bytes(),b"second")

    def test_competing_native_writers(self):
        a,b,d=(self.root/n for n in ("a","b","destination"))
        a.write_bytes(b"one");b.write_bytes(b"two")
        barrier=threading.Barrier(2,timeout=5)
        def publish(source):
            barrier.wait()
            try:native.rename_noreplace(source,d)
            except FileExistsError:return False
            return True
        with ThreadPoolExecutor(max_workers=2) as pool:
            result=list(pool.map(publish,(a,b)))
        self.assertEqual(sum(result),1)
        winner,loser=(a,b) if result[0] else (b,a)
        self.assertFalse(winner.exists())
        self.assertEqual({d.read_bytes(),loser.read_bytes()},{b"one",b"two"})

    def test_real_capability_probe_leaves_no_journal(self):
        engine.probe_regular_operations(self.root)
        self.assertEqual(list(self.root.iterdir()),[])

    @unittest.skipUnless(sys.platform=="linux","Linux libc availability scenario")
    def test_missing_linux_primitive_never_falls_back(self):
        a,b=self.root/"a",self.root/"b";a.write_bytes(b"keep")
        with patch("ctypes.CDLL",return_value=object()):
            with self.assertRaises(OSError) as exc:native.rename_noreplace(a,b)
        self.assertEqual(exc.exception.errno,errno.ENOSYS)
        self.assertEqual(a.read_bytes(),b"keep")
        self.assertFalse(b.exists())

if __name__=="__main__":unittest.main()
