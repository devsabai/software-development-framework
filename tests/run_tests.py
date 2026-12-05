"""Foreground test runner with persistent logs, including partial results on tool disconnect."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
SUITES=["test_pilot.py","test_domain_packages.py","test_publishing_package.py","test_upgrade_recovery.py","test_extended_upgrade.py","test_conditional_release_gates.py","test_local_release.py","test_project_agent.py","test_agent_workspace.py","test_external_pilot_guide.py","test_git_portability.py","test_publishing.py","test_project_context.py","test_context_trust.py","test_context_operations.py","test_context_transaction.py","test_context_gate.py","test_managed_coordination.py","test_context_cli.py","test_context_candidates.py","test_context_acceptance.py","test_project_local_pilot.py","test_git_native_distribution.py","test_platform_operations.py","test_shared_installation_activation.py","test_shared_output_review.py","test_mfm_integrated.py","test_mfm_versioned.py","test_dre_candidate.py","test_dre_versioned.py","test_install_session_candidate.py","test_ins_versioned.py"]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite",choices=SUITES)
    parser.add_argument("--combined",action="store_true")
    parser.add_argument("--logs",required=True,type=Path,help="New directory for this run; never overwrite logs")
    args=parser.parse_args()
    parser.error("--suite and --combined are mutually exclusive") if args.suite and args.combined else None
    logs=args.logs.absolute()
    logs.mkdir(parents=True,exist_ok=False)
    suites=[None] if args.combined else [args.suite] if args.suite else SUITES
    results=[]
    for suite in suites:
        name=suite or "combined"
        cmd=[sys.executable,"-B","-m","unittest","discover","-s","tests","-v"]
        if suite: cmd+=["-p",suite]
        logfile=logs/(name+".log")
        start=datetime.now(timezone.utc).isoformat()
        with logfile.open("x",encoding="utf-8") as f:
            f.write("START "+start+"\n"); f.flush()
            run=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT,
                               env={**__import__("os").environ,"PYTHONIOENCODING":"utf-8"})
            f.write("\nEXIT "+str(run.returncode)+"\n"); f.flush()
        results.append({"suite":name,"returncode":run.returncode,"log":logfile.name,"startedAt":start,
                        "finishedAt":datetime.now(timezone.utc).isoformat()})
        tmp=logs/"summary.tmp"
        tmp.write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
        tmp.replace(logs/"summary.json")
        print(name,run.returncode,flush=True)
    return 0 if all(r["returncode"]==0 for r in results) else 1

if __name__=="__main__":
    sys.exit(main())
