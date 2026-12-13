"""Execute maintained Python starters, not personal drafts or historical notebooks."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def starter_scripts(root=ROOT):
    root = Path(root)
    members = json.loads((root / "config/team.json").read_text(encoding="utf-8"))["members"]
    paths = [root / "analysis/00_environment.py", root / "analysis/00_data_setup.py"]
    paths += [root / f"analysis/{i:02}_{m['proposed_area']}/analysis.py" for i, m in enumerate(members, 1)]
    paths += [root / "analysis/99_integration/integration.py"]
    paths += [root / m["workspace"] / "practice.py" for m in members]
    if any(not path.is_file() for path in paths):
        raise FileNotFoundError("A required starter Python script is missing")
    return paths

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["starter"], default="starter")
    args = parser.parse_args()
    if args.mode == "starter":
        for path in starter_scripts():
            subprocess.run([sys.executable, str(path)], cwd=ROOT, check=True, timeout=60)
            print("PASS", path.relative_to(ROOT), flush=True)
        print(f"{len(starter_scripts())} Python starters passed; actual data analysis not validated.")

if __name__ == "__main__":
    main()
