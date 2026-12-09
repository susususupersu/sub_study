"""CI entry point. Test only inside the project virtual environment."""
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PY = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

def run(*args):
    """프로젝트 가상환경 Python으로 명령을 실행하고 실패 시 즉시 중단합니다."""
    subprocess.run([str(PY), *args], cwd=ROOT, check=True)

if __name__ == "__main__":
    # CI가 전역 Python을 우연히 사용하는 일을 막고 저장소 .venv를 요구합니다.
    if not PY.is_file():
        raise SystemExit("Project virtual environment missing; run setup first.")
    run("-c", "import sys; assert sys.prefix != sys.base_prefix")
    run("-m", "pip", "check")
    run("-m", "ipykernel", "install", "--sys-prefix", "--name", "python3", "--display-name", "sub_study (.venv)")
    run("scripts/check_environment.py")
    run("scripts/run_all.py", "--mode", "starter")
    run("-m", "compileall", "-q", "src", "scripts", "dashboard")
    run("scripts/prepare_data.py", "--input", "tests/fixtures/synthetic_flat.csv", "--mapping",
        "tests/fixtures/synthetic_mapping.yaml", "--output-name", "synthetic_ci.csv")
    run("scripts/prepare_data.py", "--input", "tests/fixtures/synthetic_wide.csv", "--mapping",
        "tests/fixtures/synthetic_wide_mapping.yaml", "--output-name", "synthetic_wide_ci.csv")
