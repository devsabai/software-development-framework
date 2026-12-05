"""Candidate source compatibility and inventory; no release build or real install."""
import copy
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from test_context_trust import ROOT,engine,trust_api,validator,context_documents
from test_context_operations import ops
from test_context_transaction import tx
from test_managed_coordination import managed,synthetic_package

spec=importlib.util.spec_from_file_location("pc_release",ROOT/"releases/local_release.py")
release=importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)

BASELINE="8d7b1e1fe46c68893fa6c09c0b41ae203de63ea8"
CANDIDATES={"core":"0.3.0","manager":"0.11.0","project-management":"0.1.2",
            "requirement-engineering":"0.1.2","document-publishing":"0.11.1"}
LEGACY={"core":"0.2.2","project-management":"0.1.1",
        "requirement-engineering":"0.1.1","document-publishing":"0.11.0"}


def source_files(cid,legacy=False):
    root,desc,_=release.SOURCES[cid]
    if legacy:
        rows=json.loads((ROOT/"releases/LOCAL_PILOT_UP06_5_INPUT.json").read_bytes())["components"]
        row=next(x for x in rows if x["id"]==cid and x["version"]==LEGACY[cid])
        def read(n):
            raw=release.blob(ROOT,row["commit"],root+"/"+n)
            return raw if n in row["lfPaths"] else raw.replace(b"\n",b"\r\n")
    else:
        def read(n):
            # Future releases use committed LF bytes, not Windows checkout EOL.
            raw=(ROOT/root/n).read_bytes().replace(b"\r\n",b"\n")
            if b"\r" in raw:raise AssertionError("Unsupported source line ending")
            return raw
    descriptor=json.loads(read(desc))
    names=release.manager_files(descriptor["version"],descriptor) if cid=="manager" else descriptor["payload"]
    files={n:read(n) for n in names}
    if legacy:
        assert engine.digest({n:trust_api.sha(b) for n,b in files.items()})==row["payloadDigest"]
    return descriptor,files


class InventoryTests(unittest.TestCase):
    def test_exact_candidate_payloads_and_versions(self):
        for cid,version in CANDIDATES.items():
            with self.subTest(cid=cid):
                d,files=source_files(cid)
                self.assertEqual(d["version"],version)
                self.assertEqual(release.descriptor_check(cid,version,files),release.SOURCES[cid][2])
        self.assertEqual(engine.VERSION,"0.11.0")
        self.assertEqual(set(source_files("manager")[1]),set(ops.OPERATOR_FILES))
        self.assertEqual(set(source_files("core")[1]),{
            p.relative_to(ROOT/"core").as_posix() for p in (ROOT/"core").rglob("*") if p.is_file()})

    def test_shared_validator_and_agent_templates(self):
        core=source_files("core")[1]
        manager=source_files("manager")[1]
        release.verify_context_pair({("core","0.3.0"):core,("manager","0.11.0"):manager})
        self.assertEqual(engine.CONTEXT_AGENT_BYTES,
            (ROOT/"project-context/architecture/examples/agent/AGENTS.template.md").read_bytes())
        old=subprocess.check_output(["git","show",BASELINE+":docs/architecture/examples/agent/AGENTS.template.md"],cwd=ROOT)
        self.assertEqual(engine.AGENT_BYTES,old)
        bad={**manager,"context_validator.py":b"different"}
        with self.assertRaises(release.ReleaseError):
            release.verify_context_pair({("core","0.3.0"):core,("manager","0.11.0"):bad})

    def test_historical_manager_profiles_remain_exact(self):
        for version in ("0.5.1","0.6.0","0.7.0"):
            tag="manager/v"+version
            files={n:subprocess.check_output(["git","show",tag+":manager/"+n],cwd=ROOT)
                   for n in release.MANAGER_FILES}
            self.assertEqual(release.descriptor_check("manager",version,files),"manager")
        d,files=source_files("manager")
        with self.assertRaises(release.ReleaseError):
            release.descriptor_check("manager","0.11.0",
                {n:b for n,b in files.items() if n!="managed_coordination.py"})
        d["version"]="0.12.0"
        with self.assertRaises(release.ReleaseError):
            release.manager_files("0.12.0",d)

    def test_bridge_preserves_owned_artifacts_and_runtime(self):
        for cid in ("project-management","requirement-engineering","document-publishing"):
            with self.subTest(cid=cid):
                old,oldfiles=source_files(cid,True)
                new,newfiles=source_files(cid)
                self.assertEqual(set(oldfiles),set(newfiles))
                self.assertEqual(new["update"],{"directFrom":[old["version"]],"migrations":[]})
                self.assertTrue(engine.compatible("0.2.2",new["compatibility"]["core"]))
                self.assertTrue(engine.compatible("0.3.0",new["compatibility"]["core"]))
                self.assertFalse(engine.compatible("0.3.0",old["compatibility"]["core"]))
                descriptor=release.SOURCES[cid][1]
                changed={descriptor,"README.md","INSTALLED.md"} if cid=="document-publishing" else {
                    descriptor,"AI.md","README.md","CHANGELOG.md"}
                for n in set(oldfiles)-changed:
                    self.assertEqual(newfiles[n].replace(b"\r\n",b"\n"),
                                     oldfiles[n].replace(b"\r\n",b"\n"),n)
                for field in ("artifacts","runtime","inputs","contract","documents"):
                    if field in old:self.assertEqual(old[field],new[field],field)

    def test_new_profile_rejects_bad_bundle(self):
        d,files=source_files("core")
        broken=copy.copy(files)
        broken["PROJECT_CONTEXT.md"]+=b"\nchanged"
        with self.assertRaises(release.ReleaseError):
            release.descriptor_check("core","0.3.0",broken)


class CandidateMatrix(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory(prefix="aisdf-pc-candidates-")
        self.addCleanup(temp.cleanup)
        self.base=Path(temp.name)
        self.project,self.store,self.candidate=(self.base/n for n in ("project","recovery","context-candidate"))
        for p in (self.project,self.store,self.candidate):p.mkdir()
        self.packages={}
        self.trust={}
        for cid in LEGACY:
            for legacy in (True,False):
                d,files=source_files(cid,legacy)
                version=d["version"]
                root=self.base/(cid+"-"+version)
                root.mkdir()
                for n,b in files.items():
                    p=root/n
                    p.parent.mkdir(parents=True,exist_ok=True)
                    p.write_bytes(b)
                registry=self.base/("registry-"+cid+"-"+version)
                source,_,kind=release.SOURCES[cid]
                anchor=synthetic_package(registry,cid,version,kind,source,files)
                self.packages[cid,version]=root
                self.trust[cid,version]=(registry,anchor)
        registry,anchor=self.trust["core","0.3.0"]
        row=json.loads((registry/"registry.json").read_bytes())["components"][0]
        pin={"id":"core.project-context","version":"0.1.0",
             "bundleSha256":trust_api.sha((self.packages["core","0.3.0"]/"context/bundle.json").read_bytes()),
             "origin":{"coreVersion":"0.3.0","sourceCommit":row["commit"],
                       "registrySha256":anchor,"packageSha256":row["archiveSha256"]}}
        self.docs=dict(zip(validator.REQUIRED,context_documents(pin)))
        for n,b in self.docs.items():
            p=self.candidate/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        (self.project/"app.txt").write_bytes(b"unchanged")

    def selection(self,key):
        selected=self.trust[key]
        return [selected]+[x for x in self.trust.values() if x!=selected]

    def context(self):
        trust=self.selection(("core","0.3.0"))
        p,_=ops.make_context_plan(engine,validator,trust_api,self.project,self.candidate,
                                  self.store,trust,"0.3.0")
        return tx.apply_context(engine,validator,ops,trust_api,self.project,self.candidate,
                                self.store,trust,"0.3.0",p["planDigest"])

    def install(self,cid,version):
        key=(cid,version)
        source=self.packages[key]
        trust=self.selection(key)
        p=managed.managed_plan(engine,self.project,source,self.store,trust)
        return managed.apply(engine,validator,ops,tx,self.project,source,self.store,trust,p["planDigest"])

    def status(self):
        result,code=managed.status(engine,validator,ops,trust_api,self.project,
                                   self.store,list(self.trust.values()))
        self.assertEqual(code,0,result)
        return result

    def test_fresh_core_only_and_each_independent_bridge(self):
        self.context()
        self.install("core","0.3.0")
        self.assertEqual(self.status()["components"],{"core":"0.3.0"})
        self.assertEqual((self.project/"AGENTS.md").read_bytes(),engine.CONTEXT_AGENT_BYTES)
        for cid in ("requirement-engineering","project-management","document-publishing"):
            self.install(cid,CANDIDATES[cid])
            self.assertEqual(self.status()["readiness"],"ready")
        self.assertEqual(self.status()["components"],{k:CANDIDATES[k] for k in LEGACY})
        self.assertEqual((self.project/"app.txt").read_bytes(),b"unchanged")
        for name,data in self.docs.items():self.assertEqual((self.project/name).read_bytes(),data)
        self.assertFalse((self.project/"documents").exists())

    def test_each_bridge_individually_on_legacy_core(self):
        self.install("core","0.2.2")
        for cid in ("project-management","requirement-engineering","document-publishing"):
            self.install(cid,CANDIDATES[cid])
        self.assertEqual(self.status()["context"],"not-applicable")
        self.assertFalse((self.project/"project-context").exists())
        self.assertEqual((self.project/"AGENTS.md").read_bytes(),engine.AGENT_BYTES)
        self.context()
        self.install("core","0.3.0")
        self.assertEqual(self.status()["readiness"],"ready")
        # Existing Project-owned AGENTS must be preserved; separately reviewed adoption.
        self.assertEqual((self.project/"AGENTS.md").read_bytes(),engine.AGENT_BYTES)

    def test_all_legacy_consumers_bridge_then_core_upgrade(self):
        self.install("core","0.2.2")
        for cid in ("project-management","requirement-engineering","document-publishing"):
            self.install(cid,LEGACY[cid])
        self.context()
        key=("core","0.3.0")
        with self.assertRaises(engine.PilotError):
            managed.managed_plan(engine,self.project,self.packages[key],self.store,self.selection(key))
        for cid in ("project-management","requirement-engineering"):
            self.install(cid,CANDIDATES[cid])
        with self.assertRaises(engine.PilotError):
            managed.managed_plan(engine,self.project,self.packages[key],self.store,self.selection(key))
        # Do not mock runtime admission. Run this matrix using the existing
        # compatible Publishing interpreter; other environments skip explicitly.
        if sys.version_info[:2]!=(3,13):
            self.skipTest("Publishing Python 3.13 required")
        for line in (ROOT/"publishing/requirements.txt").read_text().splitlines():
            if not line.strip():continue
            name,version=line.split("==")
            try:found=importlib.metadata.version(name)
            except importlib.metadata.PackageNotFoundError:
                self.skipTest("Publishing dependency unavailable: "+name)
            if found!=version:self.skipTest("Publishing dependency incompatible: "+name)
        old=source_files("document-publishing",True)[1]
        new=source_files("document-publishing")[1]
        pub=("document-publishing","0.11.1")
        plan=managed.managed_plan(engine,self.project,self.packages[pub],self.store,self.selection(pub))
        evidence=plan["preflight"]["dependencyTransition"]
        self.assertEqual(evidence["profile"],"publishing-0.11.0-to-0.11.1-eol-only-v1")
        self.assertEqual(plan["runtime"]["status"],"python-dependencies-present")
        for n in engine.PUBLISHING_DEPENDENCY_FILES:
            self.assertNotEqual(trust_api.sha(old[n]),trust_api.sha(new[n]))
            self.assertEqual(old[n].replace(b"\r\n",b"\n"),new[n])
            self.assertEqual(evidence["files"][n],{
                "beforeSha256":trust_api.sha(old[n]),"afterSha256":trust_api.sha(new[n]),
                "normalizedSha256":trust_api.sha(new[n]),"change":"crlf-to-lf"})
        result=self.install(*pub)
        self.assertEqual(result["plan"]["planDigest"],plan["planDigest"])
        self.install("core","0.3.0")
        self.assertEqual(self.status()["readiness"],"ready")
        self.assertEqual(self.status()["components"],{k:CANDIDATES[k] for k in LEGACY})
        for n,b in self.docs.items():self.assertEqual((self.project/n).read_bytes(),b)
        self.assertEqual((self.project/"app.txt").read_bytes(),b"unchanged")

    def dependency_pair(self):
        cid="document-publishing"
        before=(cid,"0.11.0"); after=(cid,"0.11.1")
        old=engine.trusted_entry(cid,engine.package(self.packages[before]),self.selection(before))
        new=engine.trusted_entry(cid,engine.package(self.packages[after]),self.selection(after))
        return self.packages[before],self.packages[after],old,new,self.selection(after)

    def test_eol_only_requires_coordination_and_trust(self):
        target,source,old,new,trust=self.dependency_pair()
        for coordinated,anchors in ((False,trust),(True,[])):
            with self.assertRaises(engine.PilotError):
                engine.publishing_dependency_transition(target,source,old,new,anchors,coordinated)
        with self.assertRaises(engine.PilotError):
            engine.publishing_dependency_transition(target,source,{**old,"version":"0.10.0"},new,trust,True)
        with self.assertRaises(engine.PilotError):
            engine.publishing_dependency_transition(target,source,old,{**new,"version":"0.11.2"},trust,True)

    def test_eol_only_rejects_raw_drift(self):
        target,source,old,new,trust=self.dependency_pair()
        p=source/"requirements.txt"
        p.write_bytes(p.read_bytes()+b"\n")
        with self.assertRaisesRegex(engine.PilotError,"raw hash mismatch"):
            engine.publishing_dependency_transition(target,source,old,new,trust,True)

    def test_eol_only_rejects_trusted_changed_dependency_content(self):
        target,source,old,new,trust=self.dependency_pair()
        _,files=source_files("document-publishing")
        files["requirements.txt"]+=b"example==1.0.0\n"
        changed=self.base/"changed-pub";changed.mkdir()
        for n,b in files.items():
            p=changed/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        registry=self.base/"changed-registry"
        anchor=synthetic_package(registry,"document-publishing","0.11.1",
                                 "shared-infrastructure","publishing",files)
        anchors=[(registry,anchor),self.trust["document-publishing","0.11.0"]]
        admitted=engine.trusted_entry("document-publishing",engine.package(changed),anchors,anchor)
        with self.assertRaisesRegex(engine.PilotError,"Runtime dependency change requires reviewed transition"):
            engine.publishing_dependency_transition(target,changed,old,admitted,anchors,True)

    def test_old_pm_re_bridge_then_core_upgrade_without_publisher(self):
        self.install("core","0.2.2")
        for cid in ("project-management","requirement-engineering"):
            self.install(cid,LEGACY[cid])
        self.context()
        for cid in ("project-management","requirement-engineering"):
            self.install(cid,CANDIDATES[cid])
        self.install("core","0.3.0")
        self.assertEqual(self.status()["components"],{"core":"0.3.0",
              "project-management":"0.1.2","requirement-engineering":"0.1.2"})
        self.assertEqual(self.status()["readiness"],"ready")


if __name__=="__main__":
    unittest.main()
