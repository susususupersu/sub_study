import ast
import subprocess
import sys

from scripts.run_all import starter_scripts
from src.config import ROOT


def test_python_templates():
    paths = starter_scripts()
    assert len(paths) == 9
    for path in paths:
        assert path.suffix == ".py"
        ast.parse(path.read_text(encoding="utf-8"))


def test_shared_starter_workflow_executes_from_repository_root():
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "run_all.py"), "--mode", "starter"],
        cwd=ROOT,
        check=True,
        timeout=120,
    )
