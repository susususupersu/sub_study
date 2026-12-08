"""Validate a clean source archive without secrets, local datasets or generated outputs."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"README.md","AGENTS.md","requirements.txt","scripts/setup.bat","scripts/setup.sh",
            "scripts/run_all.py","database/schema/001_init.sql","dashboard/app.py",
            "data/metadata/catalog.csv","docs/qa.md","docs/start-here.md"}

def verify(archive):
    with ZipFile(archive) as z:
        names = [name for name in z.namelist() if not name.endswith("/")]
        if len(names) != len(set(names)) or not REQUIRED <= set(names):
            raise ValueError("Duplicate or missing archive paths")
        for name in names:
            path = Path(name)
            if path.is_absolute() or ".." in path.parts or "\\" in name:
                raise ValueError("Unsafe archive member")
            if any(p in {".git",".venv","__pycache__",".env","secrets.toml"} or
                   (p.startswith(".env.") and p != ".env.example") for p in path.parts):
                raise ValueError("Local or secret-bearing path")
            if path.suffix in {".dump",".backup",".log"}:
                raise ValueError("Local output in archive")
            if name.startswith(("data/raw/","data/interim/","data/processed/","outputs/")) and path.name != "README.md":
                raise ValueError("Unreviewed source or generated data in archive")
        if len([p for p in names if p.startswith(".github/skills/") and p.endswith("/SKILL.md")]) != 16:
            raise ValueError("Skill count mismatch")
        return {"file_count":len(names), "sha256":hashlib.sha256(Path(archive).read_bytes()).hexdigest(),
                "files":{name:hashlib.sha256(z.read(name)).hexdigest() for name in sorted(names)}}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir",required=True)
    args = parser.parse_args()
    out = Path(args.output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    archive = out / "sub_study_starter.zip"
    manifest = out / "snapshot_manifest.json"
    if archive.exists() or manifest.exists():
        raise FileExistsError("Preserve previous snapshot; choose a new output directory")
    sha = subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    subprocess.run(["git","archive","--format=zip","--output",str(archive),sha],cwd=ROOT,check=True)
    report = verify(archive)
    report["commit"] = sha
    manifest.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(f"Verified {report['file_count']} files from {sha}; archive SHA256 {report['sha256']}")
