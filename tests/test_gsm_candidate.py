"""Focused GSM tests against independently verified V6 helpers and V7 overlay."""
import hashlib
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/"candidates/gsm"
spec=importlib.util.spec_from_file_location("gsm_versioned",HERE/"versioned.py")
versioned=importlib.util.module_from_spec(spec);spec.loader.exec_module(versioned)


@unittest.skipUnless(os.environ.get("AISDF_GSM_V6_RELEASE"),"Exact V6 release required")
class GitStateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        v,raw,launch,boot,store,cat,payloads,pin=versioned.load_old(os.environ["AISDF_GSM_V6_RELEASE"])
        src={n:(HERE/n).read_bytes() for n in versioned.INPUTS}
        man=versioned.compose_payload(v,payloads["manager","0.14.0"],src,pin)
        cls.assertions=(len(man),man)
        tmp=tempfile.TemporaryDirectory(prefix="gsm-source-runtime-");cls.addClassCleanup(tmp.cleanup)
        cls.runtime=Path(tmp.name)
        for n,b in man.items():
            p=cls.runtime/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        sys.path.insert(0,str(cls.runtime))
        cls.addClassCleanup(lambda:sys.path.remove(str(cls.runtime)))
        import git_state,setup_backup,pilot,manager_upgrade_contract
        cls.gs=git_state;cls.sb=setup_backup;cls.pilot=pilot;cls.transition=manager_upgrade_contract

    def setUp(self):
        td=tempfile.TemporaryDirectory(prefix="gsm-disposable-");self.addCleanup(td.cleanup)
        self.base=Path(td.name);self.project=self.base/"project";self.project.mkdir()
        self.control=self.base/"control";self.control.mkdir(mode=0o700)
        self.backup=self.base/"backup";self.rehearsal=self.base/"rehearsal"
        self.git("init","-q","--template=")
        (self.project/"app.txt").write_bytes(b"base\n")
        (self.project/"other.txt").write_bytes(b"base\n")
        (self.project/".gitignore").write_bytes(b"local-only/\n")
        self.git("add","--","app.txt","other.txt",".gitignore")
        self.git("commit","-qm","baseline")

    def git(self,*args):
        env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_AUTHOR_NAME="Disposable GSM Fixture",GIT_AUTHOR_EMAIL="fixture@example.invalid",
                   GIT_COMMITTER_NAME="Disposable GSM Fixture",GIT_COMMITTER_EMAIL="fixture@example.invalid")
        return subprocess.run(["git","--no-optional-locks","-c","core.hooksPath="+os.devnull,
                               "-c","commit.gpgsign=false","-C",str(self.project),*args],
                              env=env,check=True,capture_output=True).stdout

    def dirty(self):
        (self.project/"app.txt").write_bytes(b"staged\n");self.git("add","--","app.txt")
        (self.project/"app.txt").write_bytes(b"unstaged after staging\n")
        (self.project/"other.txt").unlink()
        folder=self.project/".serena";folder.mkdir()
        (folder/".gitignore").write_bytes(b"cache/\n");(folder/"project.yml").write_bytes(b"name: fixture\n")
        (self.project/"local-only").mkdir();(self.project/"local-only/data").write_bytes(b"ignored\n")

    def test_exact_sources_and_composition(self):
        self.assertEqual(self.assertions[0],30)
        self.assertEqual(self.transition.SOURCE_VERSIONS,("0.12.1","0.13.0","0.14.0"))
        self.assertEqual(self.transition.TARGET_VERSION,"0.15.0")

    def test_discovery_clean_and_dirty(self):
        self.assertEqual(self.gs.inspect(self.project)["classification"],"clean")
        self.dirty()
        s=self.gs.inspect(self.project)
        self.assertEqual(s["classification"],"verified-safe")
        self.assertEqual(s["status"],[[".serena/.gitignore","??"],[".serena/project.yml","??"],
                                      ["app.txt","MM"],["other.txt"," D"]])
        self.assertNotIn("local-only/data",str(s["status"]))

    def test_staging_preserves_partial_and_untracked(self):
        self.dirty();s=self.gs.inspect(self.project)
        (self.project/"AGENTS.md").write_bytes(b"# reviewed\n")
        self.gs.verify(self.project,s,allowed=("AGENTS.md",),staged=False)
        self.git("add","--","AGENTS.md")
        current=self.gs.verify(self.project,s,allowed=("AGENTS.md",),staged=True)
        self.assertEqual(current["index"]["app.txt"],s["index"]["app.txt"])
        self.assertEqual((self.project/"app.txt").read_bytes(),b"unstaged after staging\n")
        self.assertIn(["app.txt","MM"],current["status"])

    def test_conflicts_and_index_flags(self):
        (self.project/".gitignore").write_bytes(b"changed\n")
        self.assertEqual(self.gs.discovery(self.project)["classification"],"blocked")
        with self.assertRaises(self.pilot.PilotError):
            self.gs.inspect(self.project)
        (self.project/".gitignore").write_bytes(b"local-only/\n")
        self.git("update-index","--assume-unchanged","app.txt")
        with self.assertRaises(self.pilot.PilotError):
            self.gs.inspect(self.project)

    def test_pending_and_intent_to_add(self):
        (self.project/".git/MERGE_HEAD").write_bytes(self.git("rev-parse","HEAD"))
        with self.assertRaises(self.pilot.PilotError):
            self.gs.inspect(self.project)
        (self.project/".git/MERGE_HEAD").unlink()
        (self.project/"new.txt").write_bytes(b"intent\n");self.git("add","-N","new.txt")
        with self.assertRaises(self.pilot.PilotError):
            self.gs.inspect(self.project)

    def test_unrelated_index_drift(self):
        self.dirty();s=self.gs.inspect(self.project)
        self.git("add","--","app.txt")
        with self.assertRaises(self.pilot.PilotError):
            self.gs.verify(self.project,s,staged=True)

    def test_full_backup_and_policy_rehearsal(self):
        self.dirty();s=self.gs.inspect(self.project)
        e=self.sb.backup(self.project,self.control,self.backup,self.rehearsal)
        self.assertEqual(e["gitState"],s)
        self.assertEqual((self.rehearsal/".git/index").read_bytes(),(self.project/".git/index").read_bytes())
        self.sb.check_policy_effect(self.rehearsal,{".gitignore":b"local-only/\n/.framework/\n"},s)
        with self.assertRaises(self.pilot.PilotError):
            self.sb.check_policy_effect(self.rehearsal,{".gitignore":b"local-only/\n/.serena/\n"},s)
        (self.backup/"app.txt").write_bytes(b"corruption")
        with self.assertRaises(self.pilot.PilotError):
            self.sb.verify(self.project,self.control,self.backup,self.rehearsal)

    def test_policy_collision_in_parent_and_case(self):
        self.assertTrue(self.gs.overlaps(".FRAMEWORK/manager/x",(".framework",)))
        self.assertTrue(self.gs.overlaps("a",("a/b",)))
        self.assertFalse(self.gs.overlaps(".serena/.gitignore",(".gitignore",)))
