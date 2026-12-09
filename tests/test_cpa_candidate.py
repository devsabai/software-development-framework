"""CPA primitive acceptance; not a V8 installation/release test."""
import csv
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"candidates/cpa"))
import platform_profile as plat
import filter_admission as filt
import adoption_review as adopt
import lfs_evidence as lfs
import safe_git_state as safe_git
import shutil
import hashlib


class PlatformTests(unittest.TestCase):
    def test_portable_names(self):
        self.assertEqual(plat.portable_name("ข้อมูล/Project File.txt"),"ข้อมูล/project file.txt")
        for name in ("../x","CON.txt","COM¹.txt","a:stream","x.","x ","A\\B",".GIT/config","a//b"):
            with self.subTest(name=name),self.assertRaises(plat.AdmissionError):
                plat.portable_name(name)
        for names in (["a","A"],["e\u0301","é"]):
            with self.assertRaises(plat.AdmissionError):plat.distinct_names(names)

    def test_acl_policy(self):
        user="S-1-5-21-1-2-3-1000"
        ace={"type":0,"flags":3,"mask":0x1F01FF,"sid":user}
        self.assertTrue(plat.verify_acl(user,user,[ace],True,directory=True,root=True))
        for changed in ([{**ace,"sid":"S-1-1-0"}],[{**ace,"type":1}],
                        [{**ace,"flags":8}],[{**ace,"mask":1}],[]):
            with self.assertRaises(plat.AdmissionError):
                plat.verify_acl(user,user,changed,True,directory=True,root=True)
        with self.assertRaises(plat.AdmissionError):
            plat.verify_acl(user,user,[ace],False,directory=True,root=True)

    @unittest.skipUnless(sys.platform=="linux","Native Linux check")
    def test_linux_protected_role(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);p.chmod(0o700)
            self.assertEqual(plat.protected_role(p)["platform"],"linux")
            p.chmod(0o755)
            with self.assertRaises(plat.AdmissionError):plat.protected_role(p)

    @unittest.skipUnless(os.name=="nt","Native Windows check")
    def test_windows_protected_role(self):
        # Only a disposable directory; never modify user ACL or global config.
        sysroot=Path(os.environ["SystemRoot"])/"System32"
        who=subprocess.check_output([str(sysroot/"whoami.exe"),"/user","/fo","csv","/nh"],text=True)
        sid=next(csv.reader(who.splitlines()))[1]
        with tempfile.TemporaryDirectory(prefix="cpa native ") as td:
            p=Path(td)/"control ข้อมูล";p.mkdir()
            subprocess.run([str(sysroot/"icacls.exe"),str(p),"/setowner","*"+sid],check=True,capture_output=True)
            subprocess.run([str(sysroot/"icacls.exe"),str(p),"/inheritance:r","/grant:r","*"+sid+":(OI)(CI)F"],
                           check=True,capture_output=True)
            self.assertEqual(plat.protected_role(p)["platform"],"windows")
            subprocess.run([str(sysroot/"icacls.exe"),str(p),"/grant","*S-1-1-0:(OI)(CI)RX"],
                           check=True,capture_output=True)
            with self.assertRaises(plat.AdmissionError):plat.protected_role(p)

    @unittest.skipUnless(os.name=="nt","Native Windows backup check")
    def test_windows_backup_and_stream_gate(self):
        import windows_backup as wb
        sysroot=Path(os.environ["SystemRoot"])/"System32"
        who=subprocess.check_output([str(sysroot/"whoami.exe"),"/user","/fo","csv","/nh"],text=True)
        sid=next(csv.reader(who.splitlines()))[1]
        with tempfile.TemporaryDirectory(prefix="cpa native backup ") as td:
            root=Path(td)/"protected";root.mkdir()
            subprocess.run([str(sysroot/"icacls.exe"),str(root),"/setowner","*"+sid],check=True,capture_output=True)
            subprocess.run([str(sysroot/"icacls.exe"),str(root),"/inheritance:r","/grant:r","*"+sid+":(OI)(CI)F"],
                           check=True,capture_output=True)
            project=root/"Project ข้อมูล";project.mkdir()
            f=project/"app.txt";f.write_bytes(b"actual bytes\r\n")
            (project/".git").mkdir();(project/".git/index").write_bytes(b"fixture index")
            # The controlled source profile is user-owned; runner elevation
            # can make newly created files default to Administrators owner.
            subprocess.run([str(sysroot/"icacls.exe"),str(project),"/setowner","*"+sid,"/T"],check=True,capture_output=True)
            before=wb.snapshot(project)
            r=wb.backup_rehearse(project,root/"backup",root/"rehearsal")
            self.assertTrue(r["verified"])
            self.assertTrue(wb.equivalent(before,wb.snapshot(root/"rehearsal")))
            self.assertTrue(wb.equivalent(before,wb.snapshot(project)))
            stream=Path(str(f)+":fixture")
            stream.write_bytes(b"alternate data")
            with self.assertRaises(plat.AdmissionError):wb.snapshot(project)
            stream.unlink()

    def test_staged_file_flush(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"staged";path.write_bytes(b"private staging")
            plat.flush_staged_file(path)
            self.assertEqual(path.read_bytes(),b"private staging")
            if os.name=="nt":
                path.chmod(stat.S_IREAD)
                try:
                    flags=path.stat().st_file_attributes
                    plat.flush_staged_file(path)
                    self.assertEqual(path.stat().st_file_attributes,flags)
                finally:path.chmod(stat.S_IWRITE|stat.S_IREAD)

    def test_no_replace_roles_and_hardlinks(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);a=root/"a";a.mkdir();b=root/"b";b.mkdir()
            self.assertEqual(plat.disjoint(a,b),[plat.safe_path(a),plat.safe_path(b)])
            with self.assertRaises(plat.AdmissionError):plat.disjoint(a,a/"child")
            p=a/"data";p.write_bytes(b"x")
            q=b/"link";os.link(p,q)
            with self.assertRaises(plat.AdmissionError):plat.safe_path(p)


class GitAdmissionTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(prefix="cpa-git-");self.addCleanup(t.cleanup)
        self.root=Path(t.name);self.project=self.root/"project";self.project.mkdir()
        home=self.root/"home";home.mkdir()
        self.env=patch.dict(os.environ,{"HOME":str(home),"XDG_CONFIG_HOME":str(home)},clear=False)
        self.env.start();self.addCleanup(self.env.stop)
        self.git("init","-q","--template=")
        (self.project/"app.txt").write_bytes(b"base\n")
        self.git("add","--","app.txt")
        self.git("commit","-qm","baseline")
        # Ensure local settings are explicit; identical standard system LFS
        # configuration may exist on Git for Windows.
        for key,val in filt.STANDARD.items():self.git("config","--local",key,val)

    def git(self,*args):
        env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_AUTHOR_NAME="CPA Fixture",GIT_AUTHOR_EMAIL="fixture@example.invalid",
                   GIT_COMMITTER_NAME="CPA Fixture",GIT_COMMITTER_EMAIL="fixture@example.invalid")
        return subprocess.run(["git","--no-optional-locks","-c","commit.gpgsign=false",
                               "-c","core.hooksPath="+os.devnull,"-C",str(self.project),*args],
                              env=env,check=True,capture_output=True).stdout

    def test_standard_dormant_lfs_read_only(self):
        (self.project/".gitattributes").write_bytes(b"*.bin filter=lfs diff=lfs merge=lfs -text\n")
        before=(self.project/".git/index").read_bytes()
        state=filt.audit(self.project,(".framework/managed.py",))
        self.assertEqual(state["configuration"],"standard-lfs")
        self.assertTrue(state["statusSafeForFilterScope"])
        self.assertEqual((self.project/".git/index").read_bytes(),before)
        self.assertFalse((self.project/".git/lfs").exists())

    def test_active_and_managed_filter_block(self):
        (self.project/".gitattributes").write_bytes(b"*.txt filter=lfs\n.framework/** filter=lfs\n")
        state=filt.audit(self.project,(".framework/managed.py",))
        self.assertIn("app.txt",state["activeLfsPaths"])
        self.assertIn(".framework/managed.py",state["managedTransforms"])
        self.assertFalse(state["statusSafeForFilterScope"])
        self.assertFalse((self.project/".git/lfs").exists())

    def test_subdirectory_not_exact_git_root(self):
        child=self.project/"nested";child.mkdir()
        with self.assertRaises(plat.AdmissionError):filt.audit(child)

    def test_unknown_config_rejected_before_status(self):
        self.git("config","--local","filter.lfs.clean","untrusted executable")
        with self.assertRaises(plat.AdmissionError):filt.audit(self.project)

    def test_active_lfs_pointer_and_materialized_evidence(self):
        data=b"fixture binary content\x00\xff"
        oid=hashlib.sha256(data).hexdigest()
        raw=("version https://git-lfs.github.com/spec/v1\noid sha256:"+oid+"\nsize "+str(len(data))+"\n").encode()
        # Stage a pointer with no attributes in force, never invoke git-lfs.
        (self.project/"asset.bin").write_bytes(raw)
        self.git("add","--","asset.bin");self.git("commit","-qm","pointer")
        (self.project/".gitattributes").write_bytes(b"*.bin filter=lfs diff=lfs merge=lfs -text\n")
        (self.project/"asset.bin").write_bytes(data)
        obj=self.project/".git/lfs/objects"/oid[:2]/oid[2:4]/oid
        obj.parent.mkdir(parents=True);obj.write_bytes(data)
        index=(self.project/".git/index").read_bytes()
        result=lfs.inspect(self.project)
        self.assertEqual(result["paths"]["asset.bin"]["classification"],"materialized-content")
        self.assertEqual(result["paths"]["asset.bin"]["localObjects"][oid],"verified")
        self.assertEqual((self.project/".git/index").read_bytes(),index)
        (self.project/"asset.bin").write_bytes(raw)
        self.assertEqual(lfs.inspect(self.project)["paths"]["asset.bin"]["classification"],"pointer-bytes")
        obj.write_bytes(b"corrupted")
        with self.assertRaises(plat.AdmissionError):lfs.inspect(self.project)

    def test_filter_free_state_matches_ordinary_git_status(self):
        (self.project/"app.txt").write_bytes(b"staged\n");self.git("add","--","app.txt")
        (self.project/"app.txt").write_bytes(b"unstaged\n")
        (self.project/"new.txt").write_bytes(b"new\n")
        self.git("add","--","new.txt")
        (self.project/".serena").mkdir()
        (self.project/".serena/project.yml").write_bytes(b"name: fixture\n")
        original=(self.project/".git/index").read_bytes()
        observed=safe_git.observe(self.project)
        raw=self.git("status","--porcelain=v1","-z","--no-renames","--untracked-files=all")
        expected=sorted([[row[3:].decode("utf-8"),row[:2].decode("ascii")] for row in raw.split(b"\0") if row])
        self.assertEqual(observed["status"],expected)
        self.assertEqual((self.project/".git/index").read_bytes(),original)

    def test_filter_free_state_active_pointer(self):
        data=b"fixture actual LFS content\x00\xff"
        oid=hashlib.sha256(data).hexdigest()
        raw=("version https://git-lfs.github.com/spec/v1\noid sha256:"+oid+"\nsize "+str(len(data))+"\n").encode()
        (self.project/"asset.bin").write_bytes(raw)
        self.git("add","--","asset.bin");self.git("commit","-qm","pointer")
        (self.project/".gitattributes").write_bytes(b"*.bin filter=lfs diff=lfs merge=lfs -text\n")
        (self.project/"asset.bin").write_bytes(data)
        index=(self.project/".git/index").read_bytes()
        result=safe_git.observe(self.project)
        self.assertEqual(result["status"],[[".gitattributes","??"]])
        self.assertEqual((self.project/".git/index").read_bytes(),index)
        self.assertFalse((self.project/".git/lfs").exists())
        (self.project/"asset.bin").write_bytes(b"edited")
        result=safe_git.observe(self.project)
        self.assertIn(["asset.bin"," M"],result["status"])
        # If a native Git LFS executable is available in this disposable test
        # environment, compare with actual porcelain. Only the fixture may
        # execute git-lfs and create local objects; candidate observe may not.
        if shutil.which("git-lfs"):
            raw_status=self.git("status","--porcelain=v1","-z","--no-renames","--untracked-files=all")
            expected=sorted([[row[3:].decode("utf-8"),row[:2].decode("ascii")] for row in raw_status.split(b"\0") if row])
            self.assertEqual(result["status"],expected)
        self.assertEqual((self.project/".git/index").read_bytes(),index)

    def test_filter_free_state_rejects_pending_and_intent_to_add(self):
        (self.project/"new.txt").write_bytes(b"new\n")
        self.git("add","-N","new.txt")
        with self.assertRaises(plat.AdmissionError):safe_git.observe(self.project)
        self.git("reset","--","new.txt")  # disposable fixture only
        (self.project/".git/MERGE_HEAD").write_bytes(self.git("rev-parse","HEAD"))
        with self.assertRaises(plat.AdmissionError):safe_git.observe(self.project)

    def test_lfs_pointer_negative(self):
        with self.assertRaises(plat.AdmissionError):lfs.pointer(b"not a pointer")
        with self.assertRaises(plat.AdmissionError):lfs.pointer(b"version https://git-lfs.github.com/spec/v1\noid sha256:"+b"0"*64+b"\nsize 01\n")

    def test_config_parser_and_strict_values(self):
        self.assertEqual(filt.config_records(b"filter.lfs.required\ntrue\0"),{"filter.lfs.required":["true"]})
        records={k:[v,v] for k,v in filt.STANDARD.items()}
        self.assertEqual(filt.filter_config(records),"standard-lfs")
        records["filter.other.clean"]=["unknown"]
        with self.assertRaises(plat.AdmissionError):filt.filter_config(records)


class AdoptionTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(prefix="cpa-adopt-");self.addCleanup(t.cleanup)
        self.project=Path(t.name)
        self.context=self.project/"project-context";self.context.mkdir()
        self.docs={n:(n+"\n").encode() for n in adopt.CONTEXT}
        self.adds={".gitignore":b"/.workspace/\n",".gitattributes":b".framework/** -text !eol\n"}
        self.state={"head":"a"*40,"index":{},"indexSha256":"b"*64,
                    "status":[[".gitignore","??"],[".gitattributes","??"],
                              ["project-context/README.md","??"],["project-context/notes.md","??"]]}
        (self.project/".gitignore").write_bytes(b"# existing\r\n")
        (self.project/".gitattributes").write_bytes(b"*.bin filter=lfs diff=lfs merge=lfs -text\r\n")
        (self.context/"README.md").write_bytes(self.docs["README.md"])
        (self.context/"notes.md").write_bytes(b"preserve me")

    def review(self,**kwargs):
        opts={"documents":self.docs,"additions":self.adds,"validate_context":lambda d:d==self.docs,
              "git_state":self.state};opts.update(kwargs)
        return adopt.review(self.project,**opts)

    def test_crlf_policy_and_exact_block(self):
        self.assertEqual(adopt.policy_bytes(b"# existing\r\n",b"/.workspace/\n"),
                         b"# existing\r\n/.workspace/\r\n")
        self.assertEqual(adopt.policy_bytes(b"/.workspace/\r\n",b"/.workspace/\n"),b"/.workspace/\r\n")
        self.assertEqual(adopt.policy_bytes(b"# /.workspace/\n",b"/.workspace/\n"),b"# /.workspace/\n/.workspace/\n")
        for old in (b"a\r\nb\n",b"a\rb",b"\xef\xbb\xbfa\n"):
            with self.assertRaises(plat.AdmissionError):adopt.policy_bytes(old,b"/.workspace/\n")

    def test_read_only_review_partial_context_and_explicit_staging(self):
        before={p:p.read_bytes() for p in self.project.rglob("*") if p.is_file()}
        r=self.review(stage_policies=(".gitignore",),stage_context=("project-context/context.json",))
        self.assertEqual(r["context"]["README.md"]["action"],"reuse")
        self.assertEqual(r["context"]["context.json"]["action"],"add")
        self.assertEqual(r["policy"][".gitattributes"]["action"],"append")
        self.assertTrue(r["policy"][".gitignore"]["stage"])
        self.assertFalse(r["policy"][".gitattributes"]["stage"])
        self.assertFalse(r["mutated"])
        self.assertEqual(before,{p:p.read_bytes() for p in self.project.rglob("*") if p.is_file()})
        self.assertEqual(r,self.review(stage_policies=(".gitignore",),stage_context=("project-context/context.json",)))

    def test_dirty_or_incompatible_context_rejected(self):
        self.state["status"][0][1]="MM"
        with self.assertRaises(plat.AdmissionError):self.review()
        self.state["status"][0][1]="??"
        (self.context/"README.md").write_bytes(b"different context")
        with self.assertRaises(plat.AdmissionError):self.review()

    def test_unapproved_context_or_validator(self):
        with self.assertRaises(plat.AdmissionError):self.review(stage_context=("project-context/notes.md",))
        with self.assertRaises(plat.AdmissionError):self.review(validate_context=lambda d:False)
