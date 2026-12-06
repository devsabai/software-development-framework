"""Exact V7 Linux disposable acceptance. No actual Project mutation."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest

import test_mup_versioned as mup

ROOT=Path(__file__).resolve().parents[1]
VERSIONS=("0.12.1","0.13.0","0.14.0","0.15.0")
ENV=("AISDF_GSM_V4_RELEASE","AISDF_GSM_V5_RELEASE","AISDF_GSM_V6_RELEASE","AISDF_GSM_V7_RELEASE",
     "AISDF_GSM_V7_TRUST_SHA256","AISDF_GSM_V7_BOOTSTRAP_SHA256","AISDF_GSM_V7_LAUNCHER_SHA256")
TRUST={**mup.OLD_TRUST,"0.14.0":"8b04b3215a1b7496b9951858ec9d9a0d239b6fec200ad24fb4493074c48fa25a"}
LAUNCH={**mup.OLD_LAUNCH,"0.14.0":"504e2bc27fcbb3753945e215bb270f3db38240db92bf457d0359f760e5c9ae75"}
BOOT={"0.13.0":mup.V5_BOOT,"0.14.0":"45b506a54f3693bc1a70e127048302b94d6f5d6aea255f29c9d072a284026c8d"}


def sha(raw):return hashlib.sha256(raw).hexdigest()


@unittest.skipUnless(all(os.environ.get(n) for n in ENV),"Exact reviewed GSM release inputs required")
class GsmExactTests(unittest.TestCase):
    git=mup.MupExactTests.git
    run_cmd=mup.MupExactTests.run_cmd
    boot=mup.MupExactTests.boot
    installed=mup.MupExactTests.installed
    seed=mup.MupExactTests.seed

    @classmethod
    def setUpClass(cls):
        cls.releases={v:Path(os.environ[n]).absolute() for v,n in zip(VERSIONS,ENV[:4])}
        cls.trustsha={**TRUST,"0.15.0":os.environ[ENV[4]]}
        cls.launchsha={**LAUNCH,"0.15.0":os.environ[ENV[6]]}
        cls.bootsha={**BOOT,"0.15.0":os.environ[ENV[5]]}
        cls.trust={};cls.runtime={};cls.payloads={}
        temp=tempfile.TemporaryDirectory(prefix="gsm-exact-runtime-");cls.addClassCleanup(temp.cleanup)
        for ver,rel in cls.releases.items():
            assert sha((rel/"trust.json").read_bytes())==cls.trustsha[ver]
            assert sha((rel/"trusted_launch.py").read_bytes())==cls.launchsha[ver]
            if ver in cls.bootsha:assert sha((rel/"bootstrap_launch.py").read_bytes())==cls.bootsha[ver]
            trust=json.loads((rel/"trust.json").read_bytes());cls.trust[ver]=trust
            assert trust["version"]==ver
            raw=(rel/"git_distribution.py").read_bytes()
            assert sha(raw)==trust["verifierSha256"]
            v=types.ModuleType("verified_distribution")
            exec(compile(raw,"<verified>","exec"),v.__dict__)
            cat,payloads,count=v.verify(rel/"store/repository",trust["distributionCommit"],
                                       trust["registrySha256"],trust["catalogSha256"])
            assert cat["manager"]=={"id":"manager",**{k:trust[k] for k in ("version","sourceCommit","manifestSha256","payloadDigest")}}
            cls.payloads[ver]=payloads
            runtime=Path(temp.name)/ver;runtime.mkdir();cls.runtime[ver]=runtime
            for n,b in payloads["manager",ver].items():
                p=runtime/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        assert len(cls.payloads["0.15.0"])==26
        for ver in VERSIONS[:-1]:
            assert all(cls.payloads["0.15.0"][k]==b for k,b in cls.payloads[ver].items())

    def setUp(self):
        mup.MupExactTests.setUp(self)

    def dirty(self):
        # Establish an unrelated tracked baseline, then prepare a mixed Git state.
        for n,b in (("partial.txt",b"original\n"),("deleted.txt",b"original\n")):
            (self.project/n).write_bytes(b)
        ignore=self.project/".gitignore"
        old=ignore.read_bytes() if ignore.exists() else b""
        ignore.write_bytes(old+b"\n/local-only/\n")
        self.git("add","--","partial.txt","deleted.txt",".gitignore")
        self.git("commit","-qm","Unrelated baseline")
        (self.project/"partial.txt").write_bytes(b"staged\n")
        (self.project/"new-staged.txt").write_bytes(b"new staged\n")
        self.git("add","--","partial.txt","new-staged.txt")
        (self.project/"partial.txt").write_bytes(b"unstaged\n")
        (self.project/"deleted.txt").unlink()
        (self.project/".serena").mkdir()
        (self.project/".serena/.gitignore").write_bytes(b"cache/\n")
        (self.project/".serena/project.yml").write_bytes(b"name: disposable-tunnel\n")
        (self.project/"local-only").mkdir()
        (self.project/"local-only/config").write_bytes(b"ignored data\n")
        return self.observe()

    def observe(self):
        names=("partial.txt","deleted.txt","new-staged.txt",".serena/.gitignore",
               ".serena/project.yml","local-only/config")
        index={}
        for raw in self.git("ls-files","--stage","-z").split(b"\0"):
            if not raw:continue
            header,path=raw.split(b"\t",1);index[path.decode()]=header.decode()
        status={}
        for raw in self.git("status","--porcelain=v1","-z","--untracked-files=all","--no-renames").split(b"\0"):
            if raw:status[raw[3:].decode()]=raw[:2].decode()
        return {"head":self.git("rev-parse","HEAD"),"rawIndex":(self.project/".git/index").read_bytes(),
                "index":{n:index.get(n) for n in names},
                "status":{n:status.get(n) for n in names},
                "files":{n:((self.project/n).read_bytes(),(self.project/n).stat().st_mode)
                         if (self.project/n).exists() else None for n in names}}

    def preserved(self,before,*,raw_index=False,head=True):
        after=self.observe()
        for k in ("index","status","files"):
            self.assertEqual(after[k],before[k],k)
        if head:self.assertEqual(after["head"],before["head"])
        if raw_index:self.assertEqual(after["rawIndex"],before["rawIndex"])

    def setup_backup(self,control=None):
        return self.boot("0.15.0",control or self.control,"setup-backup",
                         "--backup",str(self.backup),"--rehearsal",str(self.rehearsal))

    def setup_plan(self,route):
        args=["--grant",str(self.grant),"--backup",str(self.backup),"--rehearsal",str(self.rehearsal)]
        if route=="fresh":args+=["--docs",str(self.docs)]
        p=self.boot("0.15.0",self.control,route+"-plan",*args)
        self.planfile.write_text(json.dumps(p))
        return p

    def fresh(self,dirty=True,mode="framework",stage=True):
        self.project.mkdir();self.git("init","-q","--template=")
        (self.project/"app.py").write_bytes(b"# application\n")
        self.git("add","--","app.py");self.git("commit","-qm","Application")
        before=self.dirty() if dirty else None
        shared=["core","project-management","requirement-engineering"] if mode=="framework" else []
        personal=["project-management","requirement-engineering"] if mode=="framework" else []
        self.grant.write_text(json.dumps({"mode":mode,"shared":shared,"personal":personal,"stageShared":stage}))
        d=self.boot("0.15.0",self.control,"git-discover")
        self.assertEqual(d["classification"],"verified-safe" if dirty else "clean")
        self.setup_backup()
        p=self.setup_plan("fresh")
        self.assertEqual(p["backupEvidence"]["gitState"]["classification"],d["classification"])
        if dirty:
            file=self.project/".serena/project.yml";old=file.read_bytes()
            file.write_bytes(b"drift")
            self.boot("0.15.0",self.control,"fresh-apply","--plan",str(self.planfile),
                      "--approve",p["planDigest"],ok=False)
            file.write_bytes(old)
            self.assertFalse(any(self.control.iterdir()))
            self.boot("0.15.0",self.control,"fresh-apply","--plan",str(self.planfile),"--approve","0"*64,ok=False)
        r=self.boot("0.15.0",self.control,"fresh-apply","--plan",str(self.planfile),"--approve",p["planDigest"])
        self.assertEqual(r["result"],"candidate-installation-verified")
        if before:self.preserved(before,raw_index=not stage)
        if mode=="framework" and stage:
            self.assertEqual(self.installed("0.15.0","git-check")["result"],"shared-index-verified")
            self.assertEqual(self.installed("0.15.0","status")["activation"]["enabled"],personal)
        return before

    def test_dirty_fresh_serena_and_clone(self):
        self.fresh()
        self.assertEqual((self.project/".serena/project.yml").read_bytes(),b"name: disposable-tunnel\n")
        self.assertFalse(self.git("ls-files","--",".serena"))
        # Commit disposable test baseline only, then reproduce a dirty clone.
        self.git("commit","-qm","Disposable V7 shared setup")
        clone=self.base/"clone"
        subprocess.run(["git","clone","--no-local","-q",str(self.project),str(clone)],check=True)
        self.project=clone;self.control=self.base/"clone-control";self.control.mkdir(mode=0o700)
        self.backup=self.base/"clone-backup";self.rehearsal=self.base/"clone-rehearsal"
        before=self.dirty()
        self.grant.write_text('{"personal":["requirement-engineering"]}')
        self.setup_backup();p=self.setup_plan("clone")
        r=self.boot("0.15.0",self.control,"clone-apply","--plan",str(self.planfile),"--approve",p["planDigest"])
        self.assertEqual(r["result"],"candidate-clone-onboarding-verified")
        self.preserved(before,raw_index=True)
        self.assertEqual(self.installed("0.15.0","status")["activation"]["enabled"],["requirement-engineering"])

    def test_dirty_context_only_without_staging(self):
        self.fresh(mode="context-only",stage=False)
        self.assertEqual(self.installed("0.15.0","status")["mode"],"context-only")

    def test_clean_fresh(self):
        self.fresh(dirty=False)

    def upgrade(self,version,op,*args,ok=True):
        rel=self.releases[version]
        return self.boot("0.15.0",self.control,op,
             "--source-trust-file",str(rel/"trust.json"),"--source-trust-sha256",self.trustsha[version],
             "--source-store",str(self.project/".framework/manager/releases/fixture"),
             "--backup",str(self.backup),"--rehearsal",str(self.rehearsal),*args,ok=ok)

    def upgrade_plan(self,version):
        b=self.upgrade(version,"upgrade-backup")
        self.assertEqual(b["result"],"backup-and-restore-rehearsal-verified")
        p=self.upgrade(version,"upgrade-plan")
        self.planfile.write_text(json.dumps(p))
        return p

    def upgrade_check(self,version):
        self.seed(version)
        ready=self.installed(version,"status")
        before=self.dirty();p=self.upgrade_plan(version)
        self.assertEqual(p["gitState"]["classification"],"verified-safe")
        r=self.upgrade(version,"upgrade-apply","--plan",str(self.planfile),"--approve",p["planDigest"])
        self.assertEqual(r["managerVersion"],"0.15.0")
        self.assertEqual(r["activation"],ready["activation"])
        self.assertEqual(r["lockSha256"],ready["lockSha256"])
        self.preserved(before,raw_index=True)
        paths=[a["path"] for a in p["actions"] if "/releases/" not in a["path"]]
        self.git("add","-A","--",*paths)
        self.preserved(before)
        self.assertEqual(self.installed("0.15.0","git-check",store_name="upgrade-0.15.0")["result"],"shared-index-verified")
        self.git("commit","-qm","V7 adoption","--only","--",*paths)
        self.preserved(before,head=False)
        self.assertEqual(self.upgrade(version,"upgrade-plan")["result"],"no-op")

    def test_dirty_v4_upgrade(self):
        self.upgrade_check("0.12.1")

    def test_dirty_v5_upgrade(self):
        self.upgrade_check("0.13.0")

    def test_dirty_v6_upgrade(self):
        self.upgrade_check("0.14.0")

    def test_dirty_interrupted_upgrade_and_rollback(self):
        version="0.14.0";self.seed(version);before=self.dirty();p=self.upgrade_plan(version)
        script="""
import json,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import manager_upgrade as u
p=json.loads(Path(sys.argv[2]).read_bytes())
assert Path(p["project"]).parent.name.startswith("mup-exact-project-")
original=u.move
def interrupt(src,dst):
    original(src,dst)
    if dst==Path(p["control"])/"retired/5":
        raise OSError("injected GSM interruption")
u.move=interrupt
u.apply(p,approved_digest=p["planDigest"])
"""
        r=subprocess.run([sys.executable,"-I","-B","-c",script,str(self.runtime["0.15.0"]),
                          str(self.planfile)],capture_output=True,text=True,timeout=240)
        self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertIn("injected GSM interruption",r.stderr)
        self.installed(version,"status",ok=False)
        q=self.upgrade(version,"upgrade-recover-plan","--plan",str(self.planfile))
        rf=self.base/"recovery.json";rf.write_text(json.dumps(q))
        out=self.upgrade(version,"upgrade-recover","--plan",str(self.planfile),
                         "--recovery",str(rf),"--approve",q["recoveryDigest"])
        self.assertEqual(out["managerVersion"],version)
        self.preserved(before,raw_index=True)
        self.assertEqual(self.installed(version,"git-check")["result"],"shared-index-verified")
