"""V4 exact source/distribution fixture and actual-snapshot Node preservation.

No source Project commits, release refs or actual adoption. The optional
external snapshot is a previously verified protected backup, read-only.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from mfm_v3_fixture import git, commit, write

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("dre_versioned", ROOT / "candidates/dre/versioned.py")
dre = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dre)


@unittest.skipUnless(os.environ.get("AISDF_DRE_V3_RELEASE"), "Exact V3 release required")
class V4Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory(prefix="aisdf-dre-v4-")
        cls.addClassCleanup(tmp.cleanup)
        cls.base = Path(tmp.name)
        old = Path(os.environ["AISDF_DRE_V3_RELEASE"])
        raw, v, cat, payloads = dre.v3(old/"git_distribution.py", old/"store")
        new = dre.components(payloads)
        inv = {"components":{cid:{"version":ver,"files":v.file_map(p)}
                            for (cid,ver),p in new.items()},
               "verifierSha256":dre.sha(dre.verifier_bytes(raw)),
               "launcherSha256":dre.sha(dre.launcher_bytes())}
        cls.inventory = dre.sha(dre.mfm.canonical(inv))
        if os.environ.get("AISDF_DRE_CONTROLLED_DIR"):
            cls.out = Path(os.environ["AISDF_DRE_CONTROLLED_DIR"]).absolute()
            cls.store = cls.out / "store"
            cls.trust = cls.out / "trust.json"
            assert dre.sha(cls.trust.read_bytes()) == os.environ["AISDF_DRE_TRUST_SHA256"]
            cls.approved = json.loads(cls.trust.read_bytes())
            verifier = (cls.out / "git_distribution.py").read_bytes()
            assert dre.sha(verifier) == cls.approved["verifierSha256"] == inv["verifierSha256"]
            assert dre.sha((cls.out / "trusted_launch.py").read_bytes()) == os.environ["AISDF_DRE_LAUNCHER_SHA256"] == inv["launcherSha256"]
            nv = dre.load(verifier)
            catalogue, cls.payloads, cls.count = nv.verify(cls.store/"repository",
                cls.approved["distributionCommit"], cls.approved["registrySha256"], cls.approved["catalogSha256"])
            assert catalogue["manager"] == {"id":"manager", **{k:cls.approved[k] for k in ("version","sourceCommit","manifestSha256","payloadDigest")}}
            assert catalogue["historicalRegistrySha256"] == cls.approved["historicalRegistrySha256"]
            assert all(cls.payloads[k]==p for k,p in payloads.items())
            assert all(cls.payloads[k]==p for k,p in new.items())
            assert json.loads((cls.out/"review.json").read_bytes())["inventorySha256"]==cls.inventory
            assert json.loads((cls.store/"git-pin.json").read_bytes())=={"commit":cls.approved["distributionCommit"]}
            cls.runtime=cls.base/"runtime"
            cls.runtime.mkdir()
            for n,b in cls.payloads["manager","0.12.1"].items():write(cls.runtime,n,b)
            return
        # Exact committed source inputs in a separate disposable repository.
        src = cls.base/"source"
        src.mkdir()
        for n in dre.source_paths():
            write(src,n,(ROOT/n).read_bytes())
        write(src,".gitattributes",b"* -text !eol\n")
        git(src,"init","-q","--template=")
        source_commit=commit(src)
        cls.out=cls.base/"release"
        script = ("import sys,json; sys.path.insert(0,sys.argv[1]); import versioned as d; "
                  "r=d.prepare(sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5],expected_inventory=sys.argv[6]); "
                  "print(r['inventorySha256'])")
        args=[sys.executable,"-I","-B","-c",script,str(src/"candidates/dre"),
              str(old/"git_distribution.py"),str(old/"store"),source_commit,str(cls.out),cls.inventory]
        changed=src/"candidates/dre/renderer_service.py"
        original=changed.read_bytes()
        changed.write_bytes(original+b"\n# unreviewed change\n")
        denied=subprocess.run(args,capture_output=True)
        assert denied.returncode!=0 and b"Working source differs" in denied.stderr,denied.stderr
        assert not cls.out.exists()
        changed.write_bytes(original)
        subprocess.run(args,check=True,capture_output=True)
        review=json.loads((cls.out/"review.json").read_bytes())
        assert review["inventorySha256"]==cls.inventory
        dist=cls.out/"distribution"
        git(dist,"init","-q","--template=")
        git(dist,"fetch","--no-tags",str(old/"store/repository"),dre.PARENT)
        distribution=commit(dist,dre.PARENT)
        cls.store=cls.out/"store"
        repo=cls.store/"repository"
        repo.mkdir(parents=True)
        git(repo,"init","--bare","-q","--template=")
        git(repo,"fetch","--no-tags",str(dist),distribution)
        nv=dre.load((cls.out/"git_distribution.py").read_bytes())
        write(cls.store,"git-pin.json",nv.json_bytes({"commit":distribution}))
        catalogue, cls.payloads, cls.count=nv.verify(repo,distribution,review["registrySha256"],review["catalogSha256"])
        assert all(cls.payloads[k]==p for k,p in payloads.items())
        assert len(cls.payloads)==23
        assert catalogue["manager"]==review["manager"]
        cls.approved={k:review["manager"][k] for k in ("version","sourceCommit","manifestSha256","payloadDigest")}
        cls.approved.update(distributionCommit=distribution,registrySha256=review["registrySha256"],
                            catalogSha256=review["catalogSha256"],
                            historicalRegistrySha256=review["historicalRegistrySha256"],
                            verifierSha256=review["verifierSha256"])
        cls.trust=cls.out/"trust.json"
        cls.trust.write_bytes(nv.json_bytes(cls.approved))
        cls.runtime=cls.base/"runtime"
        cls.runtime.mkdir()
        for n,b in cls.payloads["manager","0.12.1"].items():write(cls.runtime,n,b)

    def test_exact_v4_retention_and_versions(self):
        self.assertEqual(len(self.payloads),23)
        self.assertGreater(self.count,337)
        self.assertEqual(json.loads(self.payloads["manager","0.12.1"]["manager.json"])["version"],"0.12.1")
        pub=json.loads(self.payloads["document-publishing","0.12.0"]["publishing.json"])
        self.assertEqual(pub["compatibility"]["core"],">=0.3.1 <0.3.2")

    def test_exact_publishing_default_and_pending(self):
        pub=self.base/"exact-publisher"
        pub.mkdir()
        for n,b in self.payloads["document-publishing","0.12.0"].items():write(pub,n,b)
        script = """
import sys,shutil
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,sys.argv[1])
import publish,narrative,runtime_check,renderer_service as s
base=Path(sys.argv[2]);root=Path(sys.argv[3])
assert s.provenance()["renderer"]=="python"
with patch.object(narrative,"_node_make",side_effect=AssertionError("Node called by default")):
    ex=root/"project-context/architecture/examples/publishing"
    records=base/"records-pm"
    shutil.copytree(root/"project-context/modules/project-management/examples",records)
    a=(records,ex/"compositions.json",ex/"style-profile.json",base/"out-pm","pm-task-register","PLN-001")
    m=publish.publish(*a)
    assert m["overallStatus"]=="data-verified-draft" and m["rendererProvenance"]["renderer"]=="python"
    assert publish.status(*a)["status"]=="data-verified-draft"
    with s.selection("nodejs"):
        assert publish.status(*a)["status"]=="stale"
    re=base/"records-re"
    shutil.copytree(root/"project-context/modules/requirement-engineering/examples",re)
    a=(re,ex/"compositions.json",ex/"style-profile.json",base/"out-re","re-specification","SRS-001")
    m=publish.publish(*a)
    assert m["overallStatus"]=="incomplete-diagram" and m["mode"]=="not-promoted"
    assert not (publish.location(*a[3:])/"current.json").exists()
with patch.object(runtime_check,"diagram_runtime",side_effect=AssertionError("unexpected Node probe")):
    assert runtime_check.inspect()["diagrams"]["status"]=="deferred"
"""
        r=subprocess.run([sys.executable,"-I","-B","-c",script,str(pub),str(self.base),str(ROOT)],capture_output=True)
        self.assertEqual(r.returncode,0,r.stderr.decode("utf-8","replace"))

    @unittest.skipUnless(os.environ.get("AISDF_DRE_BACKUP"),"Actual historical snapshot required")
    def test_actual_snapshot_transition_preserves_node_and_rollback(self):
        parent=self.base/"adoption"
        parent.mkdir()
        legacy=parent/"legacy"
        snapshot=Path(os.environ["AISDF_DRE_BACKUP"])
        shutil.copytree(snapshot,legacy,symlinks=True)
        backup=parent/"backup"
        shutil.copytree(legacy,backup,symlinks=True)
        docs=parent/"docs"
        docs.mkdir()
        for n in ("README.md","context.json","project.md"):
            shutil.copy2(legacy/"project-context"/n,docs/n)
        (parent/"mfm-disposable.json").write_text(json.dumps({"scope":"source-disposable-only","project":"prepared"}))
        prepared=parent/"prepared"
        selection={cid:{"version":ver,"registrySha256":self.approved["registrySha256"]}
                   for cid,ver in dre.TARGETS.items()}
        args={"mode":"framework","approved":self.approved,"store":str(self.store),
              "verifier":str(self.out/"git_distribution.py"),"docs":str(docs),"selection":selection}
        script=("import sys,json; sys.path.insert(0,sys.argv[1]); import fresh_setup as f; "
                "p=f.plan(sys.argv[2],sys.argv[3],**json.loads(sys.argv[4])); "
                "print(json.dumps(f.apply(sys.argv[2],sys.argv[3],p,approved_digest=p['planDigest'])))")
        result=subprocess.run([sys.executable,"-I","-B","-c",script,str(self.runtime),
                               str(parent),str(prepared),json.dumps(args)],capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr.decode())
        handoff=parent/"handoff"
        handoff.mkdir()
        script=("import sys,json; from pathlib import Path; sys.path.insert(0,sys.argv[1]); "
                "import adoption_review as a; old,new=a.propose(Path(sys.argv[2])); "
                "out=Path(sys.argv[3]); approved=json.loads(sys.argv[4]); "
                "new['project-context/framework-profile.md']=new['project-context/framework-profile.md'].replace("
                "b'Pre-install proposal only',b'Disposable V4 fixture')+"
                "('\\nExact fixture anchors: '+json.dumps(approved)+'\\n').encode(); "
                "[( (out/n).parent.mkdir(parents=True,exist_ok=True), (out/n).write_bytes(b)) for n,b in new.items()]")
        result=subprocess.run([sys.executable,"-B","-c",script,str(ROOT/"candidates/mfm"),
                               str(legacy),str(handoff),json.dumps(self.approved)],capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr.decode())
        control=parent/"control"
        control.mkdir()
        cli=[sys.executable,"-I","-B",str(self.out/"trusted_launch.py"),"--project",str(prepared),
             "--store",str(prepared/".framework/manager/releases/fixture"),"--trust-file",str(self.trust),
             "--trust-sha256",hashlib.sha256(self.trust.read_bytes()).hexdigest()]
        roots=["--legacy-project",str(legacy),"--backup",str(backup),"--control",str(control),"--handoff",str(handoff)]
        def run(op,*args):
            r=subprocess.run([*cli,op,*roots,*args],capture_output=True)
            self.assertEqual(r.returncode,0,r.stderr.decode("utf-8","replace"))
            return json.loads(r.stdout)
        p=run("transition-plan","--backup-policy","full-project-except-volatile-workspace-retain-config-v1")
        prefix="publishing/diagram-runtime/node_modules/"
        links={n:v for n,v in p["beforeInventory"].items() if n.startswith(prefix) and isinstance(v,dict)}
        self.assertEqual(len(links),12)
        self.assertEqual(p["afterComponents"],dre.TARGETS)
        pf=parent/"plan.json"
        pf.write_text(json.dumps(p))
        r=run("transition-apply","--plan",str(pf),"--approve",p["planDigest"])
        self.assertEqual(r["result"],"transition-complete-pending-git-review")
        self.assertTrue((legacy/".framework/installed/core/core.json").is_file())
        for n,v in links.items():
            self.assertEqual(os.readlink(legacy/n),v["target"])
        # Stage only in a separate disposable copy, since rollback binds Git metadata.
        gitcopy=parent/"post-install"
        shutil.copytree(legacy,gitcopy,symlinks=True)
        git(gitcopy,"add","-A","--",".framework","AGENTS.md",".gitignore",".gitattributes","project-context/framework-profile.md")
        checked=cli.copy()
        checked[checked.index("--project")+1]=str(gitcopy)
        checked[checked.index("--store")+1]=str(gitcopy/".framework/manager/releases/fixture")
        result=subprocess.run([*checked,"git-check"],capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr.decode("utf-8","replace"))
        self.assertEqual(json.loads(result.stdout)["result"],"shared-index-verified")
        q=run("transition-recover-plan")
        qf=parent/"recovery.json"
        qf.write_text(json.dumps(q))
        self.assertEqual(run("transition-recover","--plan",str(qf),"--approve",q["recoveryDigest"])["result"],
                         "historical-restoration-verified")
        self.assertTrue((legacy/".framework/core/core.json").is_file())
        for n,v in links.items():
            self.assertEqual(os.readlink(legacy/n),v["target"])
        # Plan inventory preservation includes every runtime regular-file hash.
        script=("import sys,json;sys.path.insert(0,sys.argv[1]);import node_inventory as n;"
                "from pathlib import Path;print(json.dumps(n.inventory(Path(sys.argv[2]))))")
        inv=subprocess.run([sys.executable,"-I","-B","-c",script,str(self.runtime),str(legacy)],capture_output=True)
        self.assertEqual(inv.returncode,0,inv.stderr.decode())
        self.assertEqual(json.loads(inv.stdout),p["beforeInventory"])
