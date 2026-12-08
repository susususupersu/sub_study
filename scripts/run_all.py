"""Starter smoke suite. Real analysis mode is intentionally unavailable until data contracts are verified."""
import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["starter"], default="starter")
    p.parse_args()
    subprocess.run([sys.executable, "-m", "pytest"], cwd=ROOT, check=True)
    paths = sorted((ROOT / "notebooks").rglob("*.ipynb"))
    paths = [path for path in paths if ".ipynb_checkpoints" not in path.parts and not path.name.endswith(".executed.ipynb")]
    with TemporaryDirectory(prefix="sub_study_notebooks_") as folder:
        for idx, path in enumerate(paths):
            print("Executing", path.relative_to(ROOT), flush=True)
            subprocess.run([sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute",
                            "--ExecutePreprocessor.timeout=120", "--output-dir", folder,
                            "--output", f"{idx:02d}.ipynb", str(path)],
                           cwd=ROOT, check=True)
    print(f"Starter tests and {len(paths)} notebooks executed. Real analysis and shared DB are not validated.")

if __name__ == "__main__":
    main()
