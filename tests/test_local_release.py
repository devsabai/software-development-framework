"""Offline release identity, determinism and fail-closed checks."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
TOOL=ROOT/"releases/local_release.py"
INPUT=ROOT/"releases/LOCAL_PILOT_INPUT.json"
ANCHOR=(ROOT/"releases/LOCAL_PILOT_REGISTRY.sha256").read_text(encoding="utf-8").strip()


def hashes(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}


class LocalReleaseTests(unittest.TestCase):
    def call(self,*args,ok=True):
        p=subprocess.run([sys.executable,"-B",str(TOOL),*map(str,args)],cwd=ROOT,
                         capture_output=True,encoding="utf-8",timeout=150)
        self.assertEqual(p.returncode,0 if ok else 1,p.stdout+p.stderr)
        return json.loads(p.stdout) if ok else p.stderr

    def build(self,store,spec=INPUT,ok=True):
        return self.call("build","--repo",ROOT,"--spec",spec,"--store",store,ok=ok)

    def check(self,store,*args,anchor=ANCHOR,ok=True):
        return self.call(*args,"--store",store,"--registry-sha256",anchor,ok=ok)

    def test_reproducible_snapshot_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            a,b=Path(folder)/"a",Path(folder)/"b"
            for store in (a,b):
                result=self.build(store)
                self.assertEqual(result["registrySha256"],ANCHOR)
                self.assertEqual(result["components"],5)
            before=hashes(a)
            self.assertEqual(before,hashes(b))
            actual=json.loads((a/"registry.json").read_bytes())
            expected=json.loads((ROOT/"releases/LOCAL_PILOT_REGISTRY.json").read_bytes())
            self.assertEqual(actual,expected)
            self.assertEqual(len(self.check(a,"verify")["components"]),5)
            self.assertIn("new directory",self.build(a,ok=False))
            self.assertEqual(hashes(a),before)

    def test_wrong_expected_digest_or_duplicate_blocks_before_publication(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder); spec=json.loads(INPUT.read_bytes())
            altered=path/"altered.json"
            spec["components"][0]["payloadDigest"]="0"*64
            altered.write_text(json.dumps(spec),encoding="utf-8")
            self.assertIn("digest mismatch",self.build(path/"bad",altered,ok=False))
            self.assertFalse((path/"bad").exists())
            spec=json.loads(INPUT.read_bytes())
            spec["components"].append(spec["components"][0])
            altered.write_text(json.dumps(spec),encoding="utf-8")
            self.assertIn("Duplicate component/version",self.build(path/"duplicate",altered,ok=False))
            self.assertFalse((path/"duplicate").exists())

    def test_frozen_version_rejects_reencoded_identity(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            spec=json.loads(INPUT.read_bytes())
            item=spec["components"][0]
            descriptor=json.loads(subprocess.check_output(
                ["git","-C",str(ROOT),"show",item["commit"]+":core/core.json"]))
            names=descriptor["payload"]
            hashes_lf={n:hashlib.sha256(subprocess.check_output(
                ["git","-C",str(ROOT),"show",item["commit"]+":core/"+n])).hexdigest() for n in names}
            item["lfPaths"]=names
            item["payloadDigest"]=hashlib.sha256(json.dumps(
                hashes_lf,sort_keys=True,separators=(",",":")).encode()).hexdigest()
            path=root/"input.json"; path.write_text(json.dumps(spec),encoding="utf-8")
            self.assertIn("Historical component identity conflict",self.build(root/"blocked",path,ok=False))
            self.assertFalse((root/"blocked").exists())

    def test_tampered_registry_manifest_archive_and_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder); store=path/"store"
            self.build(store)
            self.assertIn("registry hash mismatch",self.check(store,"verify",anchor="0"*64,ok=False))
            target=path/"extract"
            args=("extract","--component","core","--version","0.2.1","--destination",target)
            self.check(store,*args)
            before=hashes(target)
            self.assertIn("Destination must be new",self.check(store,*args,ok=False))
            self.assertEqual(hashes(target),before)
            unknown=path/"unknown"
            self.assertIn("not in registry",self.check(store,"extract","--component","core","--version","9.9.9",
                         "--destination",unknown,ok=False))
            self.assertFalse(unknown.exists())
            root=store/"core/0.2.1"
            for name,message in (("release.json","manifest hash mismatch"),("package.zip","Archive hash mismatch")):
                f=root/name; raw=f.read_bytes()
                f.write_bytes(raw+b"tamper")
                dest=path/"blocked"
                self.assertIn(message,self.check(store,"extract","--component","core","--version","0.2.1",
                                                "--destination",dest,ok=False))
                self.assertFalse(dest.exists())
                f.write_bytes(raw)
            self.check(store,"verify")

    def test_in_repository_storage_and_future_lf_only(self):
        # Isolated Git fixture: no new production component or release tag.
        with tempfile.TemporaryDirectory() as folder:
            base=Path(folder); repo=base/"source"; repo.mkdir()
            def git(*args):
                subprocess.run(["git","-C",str(repo),*args],check=True,capture_output=True)
            git("init")
            (repo/".gitignore").write_bytes(b"/releases/storage/\n")
            (repo/"core").mkdir()
            contents={"core.json":b'{"kind":"core","id":"core","version":"0.2.2","payload":["core.json","README.md"]}\n',
                      "README.md":b"# Test fixture only\n"}
            for name,data in contents.items():
                (repo/"core"/name).write_bytes(data)
            git("add",".gitignore","core")
            git("-c","user.name=Release Fixture","-c","user.email=fixture@example.invalid",
                "-c","commit.gpgsign=false","commit","-m","Fixture only")
            commit=subprocess.check_output(["git","-C",str(repo),"rev-parse","HEAD"],text=True).strip()
            def payload(data):
                h={n:hashlib.sha256(b).hexdigest() for n,b in data.items()}
                return hashlib.sha256(json.dumps(h,sort_keys=True,separators=(",",":")).encode()).hexdigest()
            spec={"schema":"local-release-input-v1","profile":"utf8-explicit-eol-v1","components":[
                {"id":"core","version":"0.2.2","source":"core","descriptor":"core.json",
                 "payloadDigest":payload(contents),"commit":commit,"tag":"core/v0.2.2","lfPaths":list(contents)}]}
            src=base/"input.json"; src.write_text(json.dumps(spec),encoding="utf-8")
            storage=repo/"releases/storage"; storage.mkdir(parents=True)
            def build(target,ok=True):
                return self.call("build","--repo",repo,"--spec",src,"--store",target,ok=ok)
            self.assertIn("direct child",build(repo/"core"/"bad",False))
            self.assertFalse((repo/"core/bad").exists())
            (storage/"nested").mkdir()
            self.assertIn("direct child",build(storage/"nested/bad",False))
            store=storage/"candidate"
            result=build(store); anchor=result["registrySha256"]
            self.check(store,"verify",anchor=anchor)
            self.assertIn("overlap",self.check(store,"extract","--component","core","--version","0.2.2",
                        "--destination",repo/"unexpected",anchor=anchor,ok=False))
            self.assertFalse((repo/"unexpected").exists())
            dst=base/"extracted"
            self.check(store,"extract","--component","core","--version","0.2.2",
                       "--destination",dst,anchor=anchor)
            self.assertEqual({n:(dst/n).read_bytes() for n in contents},contents)
            before=hashes(store)
            self.assertIn("new directory",build(store,False))
            self.assertEqual(hashes(store),before)
            # A new version with CRLF bytes and even the correct digest is rejected.
            spec["components"][0]["lfPaths"]=[]
            spec["components"][0]["payloadDigest"]=payload({n:b.replace(b"\n",b"\r\n") for n,b in contents.items()})
            src.write_text(json.dumps(spec),encoding="utf-8")
            self.assertIn("all-LF",build(storage/"bad-profile",False))
            self.assertFalse((storage/"bad-profile").exists())
            # Even a correctly named storage path must be untracked and ignored.
            (storage/"tracked").write_bytes(b"fixture")
            git("add","-f","releases/storage/tracked")
            self.assertIn("Tracked storage paths",build(storage/"bad-tracked",False))
            self.assertFalse((storage/"bad-tracked").exists())
            git("rm","--cached","-f","releases/storage/tracked")
            (repo/".gitignore").write_bytes(b"")
            build(storage/"bad-unignored",False)
            self.assertFalse((storage/"bad-unignored").exists())

    def test_tracked_manifests_and_source_text(self):
        expected=json.loads((ROOT/"releases/LOCAL_PILOT_REGISTRY.json").read_bytes())
        self.assertEqual(hashlib.sha256((ROOT/"releases/LOCAL_PILOT_REGISTRY.json").read_bytes()).hexdigest(),ANCHOR)
        for row in expected["components"]:
            p=ROOT/"releases/manifests"/row["id"]/row["version"]/"release.json"
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),row["manifestSha256"])
        self.assertFalse(subprocess.check_output(["git","-C",str(ROOT),"ls-files","--","releases/storage"]))
        subprocess.run([sys.executable,"-B",str(ROOT/"releases/check_source_text.py")],cwd=ROOT,check=True)

    def test_archive_path_and_member_guards(self):
        # Pure validation checks do not execute any candidate payload.
        import importlib.util
        spec=importlib.util.spec_from_file_location("local_release_fixture",TOOL)
        mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        for names in (["../escape"],["C:/escape"],["a","A"],["A/x","a/y"],["a","a/b"],["CON.txt"]):
            with self.subTest(names=names), self.assertRaises(mod.ReleaseError):
                mod.paths(names)
        files={"file.txt":b"trusted"}
        data=mod.archive(files)
        self.assertEqual(mod.unpack(data,{"file.txt":mod.sha(b"trusted")}),files)
        with self.assertRaises(mod.ReleaseError):
            mod.unpack(data,{"file.txt":mod.sha(b"tampered")})
        out=io.BytesIO()
        with zipfile.ZipFile(out,"w") as z:
            z.writestr("../escape",b"bad")
        with self.assertRaises(mod.ReleaseError):
            mod.unpack(out.getvalue(),{"file.txt":mod.sha(b"bad")})
