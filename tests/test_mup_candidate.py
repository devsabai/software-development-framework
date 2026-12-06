"""MUP source-candidate checks. No actual Project mutation."""
import importlib.util
import os
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/"candidates/mup"
sys.path.insert(0,str(HERE))
import manager_upgrade_contract as contract
spec=importlib.util.spec_from_file_location("mup_versioned_source",HERE/"versioned.py")
versioned=importlib.util.module_from_spec(spec)
spec.loader.exec_module(versioned)
del sys.path[0]


def trust(version):
    return {"version":version,**contract.SOURCE_PINS[version],
            "registrySha256":contract.REGISTRY,
            "historicalRegistrySha256":contract.HISTORICAL.copy()}


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.old=trust("0.12.1")
        self.new={**trust("0.13.0"),"version":"0.14.0"}
        # Only synthetic maps here; actual release bytes are checked below.
        self.payloads={(cid,ver):{"test":cid.encode()} for cid,ver in contract.COMPONENTS.items()}
        self.payloads["manager","0.12.1"]={"test":b"v4"}
        self.target={**self.payloads,("manager","0.13.0"):{"test":b"v5"},
                     ("manager","0.14.0"):{"test":b"v6"}}

    def test_exact_source_versions(self):
        for v in contract.SOURCE_VERSIONS:
            self.assertEqual(contract.source_pin(trust(v)),v)

    def test_reject_wrong_or_unknown_source(self):
        for bad in ({**self.old,"version":"0.11.0"},{**self.old,"sourceCommit":"0"*40},
                    {**self.old,"registrySha256":"0"*64},
                    {**self.old,"historicalRegistrySha256":[]},{**self.old,"extra":True}):
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                contract.source_pin(bad)

    def test_preserve_payloads(self):
        result=contract.validate_transition(self.old,self.new,self.payloads,self.target)
        self.assertEqual(result["preservedComponents"],contract.COMPONENTS)
        self.assertEqual(result["source"],"0.12.1")

    def test_reject_missing_or_changed_payload(self):
        for key in self.payloads:
            for changed in (None,{"test":b"changed"}):
                target=dict(self.target)
                if changed is None:
                    del target[key]
                else:
                    target[key]=changed
                with self.subTest(key=key,changed=changed),self.assertRaises(ValueError):
                    contract.validate_transition(self.old,self.new,self.payloads,target)

    def test_reject_unexpected_target_or_other_component(self):
        for new in ({**self.new,"version":"0.13.0"},{**self.new,"catalogSha256":"wrong"}):
            with self.assertRaises(ValueError):
                contract.validate_transition(self.old,new,self.payloads,self.target)
        with self.assertRaises(ValueError):
            contract.validate_transition(self.old,self.new,self.payloads,
                                         {**self.target,("core","0.3.2"):{"test":b"new"}})


@unittest.skipUnless(os.environ.get("AISDF_MUP_V5_RELEASE"),"Exact V5 external release required")
class ExactPredecessorTests(unittest.TestCase):
    def test_actual_predecessors_and_compiled_candidate(self):
        v,raw,launcher,bootstrap,store,catalog,payloads=versioned.load_old(os.environ["AISDF_MUP_V5_RELEASE"])
        old4=trust("0.12.1")
        _,v4,count=v.verify(store/"repository",old4["distributionCommit"],
                            old4["registrySha256"],old4["catalogSha256"])
        self.assertEqual(count,387)
        self.assertTrue(all(payloads[k]==p for k,p in v4.items()))
        sources={n:(HERE/n).read_bytes() for n in versioned.INPUTS}
        candidate=versioned.compose_payload(v,payloads["manager","0.13.0"],sources)
        self.assertEqual(len(candidate),28)
        target={**payloads,("manager","0.14.0"):candidate}
        new={**trust("0.13.0"),"version":"0.14.0"}
        self.assertEqual(contract.validate_transition(old4,new,v4,target)["retainedIdentities"],23)
        self.assertEqual(contract.validate_transition(trust("0.13.0"),new,payloads,target)["retainedIdentities"],24)
