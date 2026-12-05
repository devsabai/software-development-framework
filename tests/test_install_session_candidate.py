"""Source-only INS acceptance against the independently pinned V4 runtime.

All writes are confined to new temporary projects and external control roots.
No live project or released package mutation. Explicit release directory needed.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest

ROOT = Path(__file__).resolve().parents[1]
TRUST_SHA = "d2d2121825125ee3b0ef424b11ab3271f81f0ab24a062c0a52ab889d38ae73f7"
VERIFIER_SHA = "aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb"


@unittest.skipUnless(os.environ.get("AISDF_INS_V4_RELEASE"), "Exact V4 release directory required")
class InstallSessionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory(prefix="aisdf-ins-v4-")
        cls.addClassCleanup(tmp.cleanup)
        cls.base = Path(tmp.name)
        release = Path(os.environ["AISDF_INS_V4_RELEASE"])
        raw = (release/"git_distribution.py").read_bytes()
        trust = (release/"trust.json").read_bytes()
        assert hashlib.sha256(raw).hexdigest()==VERIFIER_SHA
        assert hashlib.sha256(trust).hexdigest()==TRUST_SHA
        cls.approved=json.loads(trust)
        v=types.ModuleType("verified_v4")
        exec(compile(raw,"<verified-v4>","exec"),v.__dict__)
        cls.store=release/"store"
        cat,payloads,count=v.verify(cls.store/"repository",cls.approved["distributionCommit"],
                                    cls.approved["registrySha256"],cls.approved["catalogSha256"])
        assert count==387 and len(payloads)==23
        assert cat["manager"]=={"id":"manager",**{k:cls.approved[k] for k in
                ("version","sourceCommit","manifestSha256","payloadDigest")}}
        cls.runtime=cls.base/"runtime"
        cls.runtime.mkdir()
        for n,b in payloads["manager","0.12.1"].items():
            p=cls.runtime/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        cls.docs=cls.base/"context"
        cls.docs.mkdir()
        for n in ("README.md","context.json","project.md"):
            # Real minimum only as disposable test data; never label as
            # the identity of a different actual consuming project.
            (cls.docs/n).write_bytes((ROOT/"project-context"/n).read_bytes())
        cls.verifier=release/"git_distribution.py"

    def run_case(self, code):
        with tempfile.TemporaryDirectory(dir=self.base,prefix="case-") as t:
            args=[sys.executable,"-I","-B","-c", """
from pathlib import Path
import sys,json,subprocess,shutil
sys.path[:0]=[sys.argv[1],sys.argv[2]]
import install_session as i
import clone_session as c
import pilot
from shared_workflow import readiness,domain_session
b=Path(sys.argv[3]); project=b/"project";control=b/"control"
project.mkdir();control.mkdir()
docs=Path(sys.argv[4]);store=Path(sys.argv[5]);verifier=Path(sys.argv[6])
approved=json.loads(sys.argv[7])
def git(*args):
    return subprocess.check_output(["git","-C",str(project),*args],stderr=subprocess.PIPE)
def seed_git():
    git("init","-q","--template=")
    (project/"app.py").write_bytes(b"print('hello')\\n")
    (project/".gitignore").write_bytes(b"/app-cache/\\n")
    (project/".gitattributes").write_bytes(b"*.py text eol=lf\\n")
    git("add","--",".")
    git("-c","user.name=Fixture","-c","user.email=fixture@localhost","commit","-qm","fixture")
def options(mode="framework",enabled=None,stage=False):
    sel={n:{"version":i.TARGETS[n],"registrySha256":approved["registrySha256"]}
         for n in ("core","project-management","requirement-engineering")}
    return dict(mode=mode,approved=approved,store=store,verifier=verifier,docs=docs,
                selection=sel if mode=="framework" else None,
                enabled=[] if enabled is None else enabled,stage_shared=stage)
def blocked(fn,reason):
    try:fn()
    except (pilot.PilotError,ValueError,OSError) as e:assert reason in str(e),str(e)
    else:raise AssertionError("Expected fail closed")
""" + code,str(self.runtime),str(ROOT/"candidates/ins"),t,str(self.docs),
                  str(self.store),str(self.verifier),json.dumps(self.approved)]
            r=subprocess.run(args,capture_output=True)
            self.assertEqual(r.returncode,0,r.stderr.decode("utf-8","replace"))

    def test_mode01_preserves_application(self):
        self.run_case("""
(project/"app.txt").write_bytes(b"application")
o=options("context-only")
p=i.plan(project,control,**o)
assert p["contextAction"]=="create"
assert not any(control.iterdir()) and not (project/".framework").exists()
r=i.apply(p,approved_digest=p["planDigest"])
assert r["result"]=="candidate-installation-verified"
assert (project/"app.txt").read_bytes()==b"application"
assert (project/"project-context/project.md").is_file()
assert not (project/".framework/installed").exists()
assert not (project/"AGENTS.md").exists() and not (project/".workspace").exists()
assert not (project/i.MARKER).exists()
""")

    def test_mode02_single_scope_context_reuse_activation_and_git(self):
        self.run_case("""
shutil.copytree(docs,project/"project-context")
(project/"project-context/extra.md").write_bytes(b"retain me")
seed_git()
head=git("rev-parse","HEAD")
p=i.plan(project,control,**options(enabled=["project-management"],stage=True))
assert p["contextAction"]=="reuse"
r=i.apply(p,approved_digest=p["planDigest"])
assert r["activation"]["enabled"]==["project-management"]
assert r["activation"]["disabled"]==["requirement-engineering"]
assert r["gitCheck"]["result"]=="shared-index-verified"
assert git("rev-parse","HEAD")==head
assert not git("diff","--name-only")
assert (project/"project-context/extra.md").read_bytes()==b"retain me"
assert (project/".gitignore").read_bytes().startswith(b"/app-cache/\\n")
assert (project/".gitattributes").read_bytes().startswith(b"*.py text eol=lf\\n")
assert not git("ls-files","--",".workspace",".framework/manager/releases")
assert not git("diff","--cached","--name-only","--","app.py","project-context")
assert (project/"app.py").read_bytes()==b"print('hello')\\n"
live=project/".framework/manager/releases/fixture"
s=domain_session(project,approved=approved,store=live,requested=["project-management"],authorized=True)
assert s["selected"]==["project-management"]
""")

    def test_explicit_empty_activation(self):
        self.run_case("""
o=options()
o["selection"]={"core":o["selection"]["core"]}
p=i.plan(project,control,**o)
r=i.apply(p,approved_digest=p["planDigest"])
assert r["activation"]["enabled"]==[] and r["activation"]["disabled"]==[]
assert (project/".workspace/config/framework.json").is_file()
assert r["gitStage"]=="not-requested"
""")

    def test_wrong_digest_and_drift_no_mutation(self):
        self.run_case("""
(project/"app.txt").write_bytes(b"one")
p=i.plan(project,control,**options())
blocked(lambda:i.apply(p,approved_digest="0"*64),"Exact bounded")
(project/"app.txt").write_bytes(b"two")
blocked(lambda:i.apply(p,approved_digest=p["planDigest"]),"Stale or changed")
assert not any(control.iterdir()) and not (project/".framework").exists()
""")

    def test_invalid_personal_and_existing_instructions_block(self):
        self.run_case("""
o=options(enabled=["software-architecture"])
blocked(lambda:i.plan(project,control,**o),"Personal modules")
(project/"AGENTS.md").write_bytes(b"existing instructions")
blocked(lambda:i.plan(project,control,**options()),"separate review")
assert not any(control.iterdir()) and not (project/".framework").exists()
""")

    def test_clone_onboarding_reuses_shared_baseline(self):
        self.run_case("""
seed_git()
p=i.plan(project,control,**options(enabled=["project-management"],stage=True))
i.apply(p,approved_digest=p["planDigest"])
git("-c","user.name=Fixture","-c","user.email=fixture@localhost","commit","-qm","installed")
clone=b/"clone"
subprocess.run(["git","clone","--no-local","-q",str(project),str(clone)],check=True)
assert not (clone/".workspace").exists()
assert not (clone/".framework/manager/releases").exists()
cc=b/"clone-control";cc.mkdir()
q=c.plan(clone,cc,approved=approved,store=store,verifier=verifier,enabled=["requirement-engineering"])
assert q["hydrate"]
assert not any(cc.iterdir())
r=c.apply(q,approved_digest=q["planDigest"])
assert r["activation"]["enabled"]==["requirement-engineering"]
assert r["gitCheck"]["result"]=="shared-index-verified"
assert not subprocess.check_output(["git","-C",str(clone),"status","--porcelain"])
assert (project/".workspace/config/framework.json").read_bytes()!=(clone/".workspace/config/framework.json").read_bytes()
assert (clone/".framework/installed/framework.lock.json").read_bytes()==(project/".framework/installed/framework.lock.json").read_bytes()
""")

    def test_interruption_preserves_evidence_and_blocks_retry(self):
        self.run_case("""
from unittest.mock import patch
(project/"app.txt").write_bytes(b"preserve")
p=i.plan(project,control,**options())
original=i.rename_noreplace
def fail_after_framework(src,dst):
    if dst.name=="project-context":raise OSError("injected interruption")
    return original(src,dst)
with patch.object(i,"rename_noreplace",side_effect=fail_after_framework):
    blocked(lambda:i.apply(p,approved_digest=p["planDigest"]),"injected interruption")
assert (project/i.MARKER).is_file()
assert (control/"writer.lock").is_file()
j=json.loads((control/"journal.json").read_bytes())
assert j["phase"]=="applying" and j["plan"]==p
assert j["journalDigest"]==pilot.digest({k:v for k,v in j.items() if k!="journalDigest"})
assert (project/"app.txt").read_bytes()==b"preserve"
blocked(lambda:i.apply(p,approved_digest=p["planDigest"]),"pending evidence")
other=b/"other-control";other.mkdir()
blocked(lambda:i.plan(project,other,**options()),"separate review")
""")

    def test_invalid_context_and_pending_recovery_block(self):
        self.run_case("""
(project/"project-context").mkdir()
blocked(lambda:i.plan(project,control,**options()),"Existing Context")
(project/i.MARKER).write_bytes(b"pending")
blocked(lambda:i.plan(project,control,**options()),"separate review")
assert not any(control.iterdir())
""")
