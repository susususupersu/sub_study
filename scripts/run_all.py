"""Run shared project starters; personal scratch files are intentionally excluded."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def starter_scripts(root=ROOT):
    """Return the shared setup, six domain-analysis and integration entry points."""
    root = Path(root)
    members = json.loads((root / "config/team.json").read_text(encoding="utf-8"))["members"]
    paths = [root / "analysis/00_environment.py", root / "analysis/00_data_setup.py"]
    paths += [
        root / f"analysis/{index:02}_{member['proposed_area']}/analysis.py"
        for index, member in enumerate(members, 1)
    ]
    paths += [root / "analysis/99_integration/integration.py"]
    if any(not path.is_file() for path in paths):
        raise FileNotFoundError("A required shared starter script is missing")
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["starter"], default="starter")
    args = parser.parse_args()
    if args.mode == "starter":
        paths = starter_scripts()
        for path in paths:
            subprocess.run([sys.executable, str(path)], cwd=ROOT, check=True, timeout=60)
            print("PASS", path.relative_to(ROOT), flush=True)
        print(f"{len(paths)} shared starters passed; personal scratch files and real data analysis are excluded.")


if __name__ == "__main__":
    main()
