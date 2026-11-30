"""Verify a real Git-retained Publishing 0.2.0 flat archive against the current reader."""
from pathlib import Path
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"publishing"))
from history import collect
from publish import update_portal
from model import VERSION

def hashes(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}

def main():
    with tempfile.TemporaryDirectory(prefix="aisdf-legacy-acceptance-") as d:
        base=Path(d); snapshot=base/"old"
        commit=subprocess.check_output(["git","rev-parse","2f155d6"],cwd=ROOT,text=True).strip()
        archive=subprocess.check_output(["git","archive","--format=zip",commit,"publishing",
            "docs/modules/project-management/examples","docs/architecture/examples/publishing"],cwd=ROOT)
        with zipfile.ZipFile(io.BytesIO(archive)) as z: z.extractall(snapshot)
        settings=snapshot/"docs/architecture/examples/publishing"
        legacy=base/"project/docs/generated"
        records=snapshot/"docs/modules/project-management/examples"
        args=[sys.executable,"-B",str(snapshot/"publishing/publish.py"),"publish-all",
              "--records",str(records),"--mapping",str(settings/"compositions.json"),
              "--profile",str(settings/"style-profile.json"),"--output",str(legacy),"--root","PLN-001"]
        r=subprocess.run(args,capture_output=True,text=True,encoding="utf-8",timeout=120)
        assert r.returncode==0,r.stderr+r.stdout
        print("actual source commit",commit,"old publish",json.loads(r.stdout)["status"])
        before=hashes(legacy)
        out=base/"project/documents"; out.mkdir()
        groups,blocked=collect(out,legacy)
        assert blocked==0 and set(groups)=={"0.2.0"} and len(groups["0.2.0"])==3,(groups.keys(),blocked)
        result=update_portal(out,legacy_history=legacy)
        assert result["history"]["versions"]==["0.2.0"],result
        assert hashes(legacy)==before
        print("actual 0.2.0 manifests read by "+VERSION+":",len(groups["0.2.0"]),"generations;",len(before),"legacy files preserved")
        from html.parser import HTMLParser
        from urllib.parse import unquote
        class Links(HTMLParser):
            def __init__(self): super().__init__(); self.links=[]
            def handle_starttag(self,tag,attrs):
                if tag=="a": self.links.append(dict(attrs)["href"])
        page=out/"versions/v0.2.0/index.html"
        links=Links(); links.feed(page.read_text(encoding="utf-8"))
        assert len(links.links)==11 and all((page.parent/unquote(l)).is_file() for l in links.links)
        print("nine historical format links resolve; current and version navigation resolve")
        if "--move-records" in sys.argv:
            import shutil
            sys.path.insert(0,str(ROOT/"manager"))
            import pilot
            project=base/"project"
            old_records=project/"docs/markdown/project-management/records"
            shutil.copytree(records,old_records)
            records_before=hashes(old_records)
            def install(source):
                plan=pilot.make_plan(project,source)[0]
                return pilot.apply(project,source,plan["planDigest"])
            install(ROOT/"core"); install(ROOT/"modules/project-management")
            # Synthetic transition; actual older canonical records and generated archive.
            target=base/"migration-target"
            shutil.copytree(ROOT/"modules/project-management",target)
            descriptor=target/"module.json"
            m=json.loads(descriptor.read_text(encoding="utf-8"))
            m["version"]="0.1.2"; m["payload"].append("migration.json")
            m["update"]={"directFrom":[],"migrations":[{"id":"move-records","fromVersion":"0.1.1","mode":"instructions","path":"migration.json","dataImpact":"artifacts","recovery":"backup-only"}]}
            descriptor.write_text(json.dumps(m),encoding="utf-8")
            (target/"migration.json").write_text(json.dumps({"operation":"move-record-root","from":"docs/markdown/project-management/records","to":"documents/markdown/project-management/records"}),encoding="utf-8")
            install(target)
            moved=project/"documents/markdown/project-management/records"
            assert hashes(moved)==records_before and not list(old_records.rglob("*.md"))
            assert hashes(legacy)==before
            current=[sys.executable,"-B",str(ROOT/"publishing/publish.py"),"publish-all",
                     "--records",str(moved),"--mapping",str(ROOT/"publishing/mappings/compositions.json"),
                     "--output",str(out),"--root","PLN-001","--legacy-history",str(legacy)]
            r=subprocess.run(current,capture_output=True,text=True,encoding="utf-8",timeout=120)
            assert r.returncode==0,r.stderr+r.stdout
            assert hashes(legacy)==before and hashes(moved)==records_before
            result=update_portal(out,legacy_history=legacy)
            assert set(result["history"]["versions"])=={"0.2.0","0.11.0"},result
            links=Links(); links.feed(page.read_text(encoding="utf-8"))
            assert len(links.links)==11 and all((page.parent/unquote(l)).is_file() for l in links.links)
            print("Actual old records moved losslessly; old archive and all nine links retained; new three generations verified.")
            return
        # Deliberately corrupt a disposable historical output.
        victim=groups["0.2.0"][0]["files"]["html"]
        victim.write_bytes(b"tampered")
        result=update_portal(out,legacy_history=legacy)
        assert result["history"]["blocked"]==1 and result["history"]["generations"]==2,result
        links=Links(); links.feed(page.read_text(encoding="utf-8"))
        assert len(links.links)==8 and all((page.parent/unquote(l)).resolve()!=victim.resolve() for l in links.links)
        print("tampered generation omitted; remaining two retained; no invented versions")

if __name__=="__main__":
    main()
