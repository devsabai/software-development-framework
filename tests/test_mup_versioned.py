"""Exact Linux V6 candidate acceptance; disposable Projects only.

Requires independently pinned V4/V5 and V6 delivery inputs. No live project
writes, source commits, remote or release ref changes from this suite.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types
import unittest

ROOT=Path(__file__).resolve().parents[1]
ENV=("AISDF_MUP_V4_RELEASE","AISDF_MUP_V5_RELEASE","AISDF_MUP_V6_RELEASE",
     "AISDF_MUP_V6_TRUST_SHA256","AISDF_MUP_V6_BOOTSTRAP_SHA256","AISDF_MUP_V6_LAUNCHER_SHA256")
OLD_TRUST={"0.12.1":"d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7",
           "0.13.0":"a8af3cd857d55abd9182c828d6656acc8363b2e1b8756f45553ca40b4277c21c"}
OLD_LAUNCH={"0.12.1":"7cc7d524a231bb68ad216a0a5f202b79494289c00225139e18176bb87e79eb50",
            "0.13.0":"cd5636797ebd7421ed6ff0b5ea5cff32593c2fd49a5fa5778ebd65dd22922c3e"}
V5_BOOT="7b679b48ba3742eb52843c8cc491b123fa4c1f33be32da335e2d4c6e1c7553b9"
COMPONENTS={"core":"0.3.1","project-management":"0.1.3","requirement-engineering":"0.1.3",
            "document-publishing":"0.12.0"}


def sha(b):return hashlib.sha256(b).hexdigest()


@unittest.skipUnless(all(os.environ.get(n) for n in ENV),"Exact reviewed MUP release inputs required")
class MupExactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.releases={v:Path(os.environ[n]).absolute() for v,n in
                      zip(("0.12.1","0.13.0","0.14.0"),ENV[:3])}
        cls.trust={};cls.trustsha={**OLD_TRUST,"0.14.0":os.environ[ENV[3]]}
        cls.launchsha={**OLD_LAUNCH,"0.14.0":os.environ[ENV[5]]}
        cls.bootsha={"0.13.0":V5_BOOT,"0.14.0":os.environ[ENV[4]]}
        cls.payloads={}
        tmp=tempfile.TemporaryDirectory(prefix="mup-verified-test-runtime-")
        cls.addClassCleanup(tmp.cleanup)
        cls.runtime={}
        for version,release in cls.releases.items():
            assert sha((release/"trust.json").read_bytes())==cls.trustsha[version]
            assert sha((release/"trusted_launch.py").read_bytes())==cls.launchsha[version]
            if version in cls.bootsha:
                assert sha((release/"bootstrap_launch.py").read_bytes())==cls.bootsha[version]
            pin=json.loads((release/"trust.json").read_bytes());cls.trust[version]=pin
            assert pin["version"]==version
            raw=(release/"git_distribution.py").read_bytes()
            assert sha(raw)==pin["verifierSha256"]
            v=types.ModuleType("verified")
            exec(compile(raw,"<verified>", "exec"),v.__dict__)
            cat,payloads,count=v.verify(release/"store/repository",pin["distributionCommit"],
                                       pin["registrySha256"],pin["catalogSha256"])
            assert cat["manager"]=={"id":"manager",**{k:pin[k] for k in
                                      ("version","sourceCommit","manifestSha256","payloadDigest")}}
            cls.payloads[version]=payloads
            root=Path(tmp.name)/version;root.mkdir();cls.runtime[version]=root
            for name,data in payloads["manager",version].items():
                file=root/name;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(data)
        for old in ("0.12.1","0.13.0"):
            assert all(cls.payloads["0.14.0"][k]==b for k,b in cls.payloads[old].items())

    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix="mup-exact-project-")
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.project=self.base/"project"
        self.control=self.base/"control";self.control.mkdir(mode=0o700)
        self.backup=self.base/"backup";self.rehearsal=self.base/"rehearsal"
        self.docs=self.base/"docs";self.docs.mkdir()
        for n in ("README.md","context.json","project.md"):
            (self.docs/n).write_bytes((ROOT/"project-context"/n).read_bytes())
        self.planfile=self.base/"plan.json"
        self.grant=self.base/"grant.json"

    def git(self,*args,project=None):
        env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_AUTHOR_NAME="Disposable MUP Fixture",GIT_AUTHOR_EMAIL="fixture@example.invalid",
                   GIT_COMMITTER_NAME="Disposable MUP Fixture",GIT_COMMITTER_EMAIL="fixture@example.invalid")
        r=subprocess.run(["git","--no-optional-locks","-c","core.hooksPath="+os.devnull,
                          "-c","commit.gpgsign=false","-C",str(project or self.project),*args],
                         capture_output=True,env=env,check=True)
        return r.stdout

    def run_cmd(self,args,ok=True):
        r=subprocess.run(args,capture_output=True,text=True,encoding="utf-8",timeout=240)
        if not ok:
            self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
            return r.stderr
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        return json.loads(r.stdout)

    def boot(self,version,control,*args,project=None,ok=True):
        rel=self.releases[version]
        return self.run_cmd([sys.executable,"-I","-B",str(rel/"bootstrap_launch.py"),
             "--project",str(project or self.project),"--control",str(control),
             "--store",str(rel/"store"),"--verifier",str(rel/"git_distribution.py"),
             "--trust-file",str(rel/"trust.json"),"--trust-sha256",self.trustsha[version],*args],ok=ok)

    def installed(self,version,*args,project=None,store_name="fixture",ok=True):
        rel=self.releases[version];project=project or self.project
        return self.run_cmd([sys.executable,"-I","-B",str(rel/"trusted_launch.py"),
             "--project",str(project),"--store",str(project/".framework/manager/releases"/store_name),
             "--trust-file",str(rel/"trust.json"),"--trust-sha256",self.trustsha[version],*args],ok=ok)

    def seed(self,version):
        rel=self.releases[version]
        if version=="0.12.1":
            (self.base/"mfm-disposable.json").write_text(json.dumps(
                {"scope":"source-disposable-only","project":self.project.name}))
            selection={cid:{"version":ver,"registrySha256":self.trust[version]["registrySha256"]}
                       for cid,ver in COMPONENTS.items()}
            opts={"mode":"framework","approved":self.trust[version],"store":str(rel/"store"),
                  "verifier":str(rel/"git_distribution.py"),"docs":str(self.docs),"selection":selection}
            script=("import sys,json; sys.path.insert(0,sys.argv[1]); import fresh_setup as f; "
                    "p=f.plan(sys.argv[2],sys.argv[3],**json.loads(sys.argv[4])); "
                    "print(json.dumps(f.apply(sys.argv[2],sys.argv[3],p,approved_digest=p['planDigest'])))")
            self.run_cmd([sys.executable,"-I","-B","-c",script,str(self.runtime[version]),
                          str(self.base),str(self.project),json.dumps(opts)])
            self.git("init","-q","--template=")
            self.git("add","--",".")
            self.git("commit","-qm","V4 installed")
        else:
            self.project.mkdir();self.git("init","-q","--template=")
            (self.project/"app.py").write_bytes(b"# application\n")
            self.git("add","--","app.py");self.git("commit","-qm","Application")
            c=self.base/"fresh-control";c.mkdir(mode=0o700)
            self.grant.write_text(json.dumps({"mode":"framework","shared":list(COMPONENTS),
                                               "personal":["project-management"],"stageShared":True}))
            p=self.boot(version,c,"fresh-plan","--docs",str(self.docs),"--grant",str(self.grant))
            f=self.base/"fresh-plan.json";f.write_text(json.dumps(p))
            self.boot(version,c,"fresh-apply","--plan",str(f),"--approve",p["planDigest"])
            self.git("commit","-qm","V5 installed")
        (self.project/"app.py").write_bytes(b"# application\n")
        doc=self.project/"documents/markdown/project-management/fixture.md"
        doc.parent.mkdir(parents=True,exist_ok=True);doc.write_bytes(b"# unchanged canonical fixture\n")
        self.git("add","--","app.py","documents");self.git("commit","-qm","Canonical fixture")
        self.assertFalse(self.git("status","--porcelain"))
        self.assertEqual(self.installed(version,"git-check")["result"],"shared-index-verified")

    def upgrade(self,version,op,*args,ok=True):
        rel=self.releases[version]
        return self.boot("0.14.0",self.control,op,
             "--source-trust-file",str(rel/"trust.json"),"--source-trust-sha256",self.trustsha[version],
             "--source-store",str(self.project/".framework/manager/releases/fixture"),
             "--backup",str(self.backup),"--rehearsal",str(self.rehearsal),*args,ok=ok)

    def plan(self,version):
        b=self.upgrade(version,"upgrade-backup")
        self.assertEqual(b["result"],"backup-and-restore-rehearsal-verified")
        p=self.upgrade(version,"upgrade-plan")
        self.assertEqual(p["personal"],"preserve")
        self.planfile.write_text(json.dumps(p))
        self.assertFalse(any(self.control.iterdir()))
        return p

    def check_success(self,version,negative=False):
        self.seed(version)
        before=self.installed(version,"status")
        config=self.project/".workspace/config/framework.json"
        personal=config.read_bytes() if config.exists() else None
        p=self.plan(version)
        if negative:
            err=self.upgrade(version,"upgrade-apply","--plan",str(self.planfile),
                             "--approve","0"*64,ok=False)
            self.assertIn("approval",err.lower())
            old=(self.project/"app.py").read_bytes()
            (self.project/"app.py").write_bytes(b"drift")
            self.upgrade(version,"upgrade-apply","--plan",str(self.planfile),
                         "--approve",p["planDigest"],ok=False)
            (self.project/"app.py").write_bytes(old)
            back=self.backup/"app.py";back.write_bytes(b"bad backup")
            self.upgrade(version,"upgrade-apply","--plan",str(self.planfile),
                         "--approve",p["planDigest"],ok=False)
            back.write_bytes(old)
            self.assertFalse(any(self.control.iterdir()))
        r=self.upgrade(version,"upgrade-apply","--plan",str(self.planfile),"--approve",p["planDigest"])
        self.assertEqual(r["result"],"manager-upgrade-verified")
        self.assertEqual(r["managerVersion"],"0.14.0")
        self.assertEqual(r["lockSha256"],before["lockSha256"])
        self.assertEqual(r["activation"],before["activation"])
        self.assertEqual(config.read_bytes() if config.exists() else None,personal)
        self.assertFalse((self.project/".project-context-operation").exists())
        self.assertTrue((self.project/".framework/manager/releases/fixture").exists())
        self.assertFalse((self.project/".framework/manager/bin"/version).exists())
        self.assertEqual((self.project/"app.py").read_bytes(),b"# application\n")
        self.assertEqual((self.project/"documents/markdown/project-management/fixture.md").read_bytes(),
                         b"# unchanged canonical fixture\n")
        self.installed("0.14.0","git-check",store_name="upgrade-0.14.0",ok=False)
        # Stage only exact shared Manager/metadata paths, never local stores.
        paths=[a["path"] for a in p["actions"] if "/releases/" not in a["path"]]
        self.git("add","-A","--",*paths)
        index=self.installed("0.14.0","git-check",store_name="upgrade-0.14.0")
        self.assertEqual(index["result"],"shared-index-verified")
        self.git("commit","-qm","V6 adopted")
        self.assertFalse(self.git("status","--porcelain"))
        self.assertEqual(self.upgrade(version,"upgrade-plan")["result"],"no-op")

    def test_v4_upgrade_preserves_absent_personal(self):
        self.check_success("0.12.1",negative=True)

    def test_v5_upgrade_preserves_configured_personal(self):
        self.check_success("0.13.0")

    def test_interruption_and_verified_rollback(self):
        version="0.12.1";self.seed(version);p=self.plan(version)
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
        raise OSError("injected interruption after config retirement")
u.move=interrupt
u.apply(p,approved_digest=p["planDigest"])
"""
        r=subprocess.run([sys.executable,"-I","-B","-c",script,str(self.runtime["0.14.0"]),
                          str(self.planfile)],capture_output=True,text=True,timeout=240)
        self.assertNotEqual(r.returncode,0,r.stdout+r.stderr)
        self.assertIn("injected interruption",r.stderr)
        self.assertTrue((self.project/".project-context-operation").exists())
        self.installed(version,"status",ok=False)
        self.installed("0.14.0","status",store_name="upgrade-0.14.0",ok=False)
        q=self.upgrade(version,"upgrade-recover-plan","--plan",str(self.planfile))
        rf=self.base/"recovery.json";rf.write_text(json.dumps(q))
        out=self.upgrade(version,"upgrade-recover","--plan",str(self.planfile),"--recovery",str(rf),
                         "--approve",q["recoveryDigest"])
        self.assertEqual(out["managerVersion"],version)
        self.assertFalse((self.project/".project-context-operation").exists())
        self.assertFalse(self.git("status","--porcelain"))
        self.assertEqual(self.installed(version,"git-check")["result"],"shared-index-verified")

    def test_v6_fresh_and_clone(self):
        self.project.mkdir();self.git("init","-q","--template=")
        (self.project/"app.py").write_bytes(b"# application\n")
        self.git("add","--","app.py");self.git("commit","-qm","Application")
        self.grant.write_text(json.dumps({"mode":"framework","shared":list(COMPONENTS),
                                           "personal":["project-management"],"stageShared":True}))
        p=self.boot("0.14.0",self.control,"fresh-plan","--docs",str(self.docs),"--grant",str(self.grant))
        self.planfile.write_text(json.dumps(p))
        self.boot("0.14.0",self.control,"fresh-apply","--plan",str(self.planfile),"--approve",p["planDigest"])
        self.assertEqual(self.installed("0.14.0","git-check")["result"],"shared-index-verified")
        self.git("commit","-qm","Fresh V6")
        clone=self.base/"clone"
        subprocess.run(["git","clone","--no-local","-q",str(self.project),str(clone)],check=True)
        c=self.base/"clone-control";c.mkdir(mode=0o700)
        self.grant.write_text('{"personal":["requirement-engineering"]}')
        p=self.boot("0.14.0",c,"clone-plan","--grant",str(self.grant),project=clone)
        self.planfile.write_text(json.dumps(p))
        self.boot("0.14.0",c,"clone-apply","--plan",str(self.planfile),"--approve",p["planDigest"],project=clone)
        self.assertEqual(self.installed("0.14.0","git-check",project=clone)["result"],"shared-index-verified")
        self.assertEqual(self.installed("0.14.0","status",project=clone)["activation"]["enabled"],
                         ["requirement-engineering"])

    def test_v6_context_only(self):
        self.project.mkdir();self.git("init","-q","--template=")
        (self.project/"app.py").write_bytes(b"# application\n")
        self.git("add","--","app.py");self.git("commit","-qm","Application")
        self.grant.write_text('{"mode":"context-only","shared":[],"personal":[],"stageShared":true}')
        p=self.boot("0.14.0",self.control,"fresh-plan","--docs",str(self.docs),"--grant",str(self.grant))
        self.planfile.write_text(json.dumps(p))
        self.boot("0.14.0",self.control,"fresh-apply","--plan",str(self.planfile),"--approve",p["planDigest"])
        self.assertEqual(self.installed("0.14.0","status")["mode"],"context-only")
        self.assertFalse((self.project/".framework/installed").exists())
