"""CI entry point. Test only inside the project virtual environment."""
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PY = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

def run(*args):
    subprocess.run([str(PY), *args], cwd=ROOT, check=True)

if __name__ == "__main__":
    if not PY.is_file():
        raise SystemExit("Project virtual environment missing; run setup first.")
    run("-c", "import sys; assert sys.prefix != sys.base_prefix")
    run("-m", "pip", "check")
    run("-m", "ipykernel", "install", "--sys-prefix", "--name", "python3", "--display-name", "sub_study (.venv)")
    run("scripts/check_environment.py")
    run("scripts/run_all.py", "--mode", "starter")
    run("-m", "compileall", "-q", "src", "scripts", "dashboard")
    run("scripts/audit_catalog.py", "--strict")
    run("scripts/prepare_data.py", "--input", "tests/fixtures/synthetic_flat.csv", "--mapping",
        "tests/fixtures/synthetic_mapping.yaml", "--output-name", "synthetic_ci.csv")
    run("scripts/prepare_data.py", "--input", "tests/fixtures/synthetic_wide.csv", "--mapping",
        "tests/fixtures/synthetic_wide_mapping.yaml", "--output-name", "synthetic_wide_ci.csv")
