"""Starter smoke suite. Real analysis mode is intentionally unavailable until data contracts are verified."""
import argparse
import os
from pathlib import Path
import json
import subprocess
import sys

import nbformat
from nbclient import NotebookClient
from jupyter_client.kernelspec import KernelSpecManager

ROOT = Path(__file__).resolve().parents[1]


def resolve_kernel(kernel_name, available_kernels):
    """Return a configured kernel name or raise an actionable setup error."""
    if kernel_name not in available_kernels:
        available = ", ".join(sorted(available_kernels)) or "(none)"
        raise SystemExit(
            f"Jupyter kernel '{kernel_name}' is not installed. "
            "Run scripts/setup.bat (Windows) or bash scripts/setup.sh (Linux/macOS) "
            "to register the project kernel 'sub_study'. "
            f"Available kernels: {available}. "
            "For an explicitly verified alternate kernel, set SUB_STUDY_KERNEL."
        )
    return kernel_name


def execute_notebook(path, kernel_name, timeout):
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=timeout,
        kernel_name=kernel_name,
        resources={"metadata": {"path": str(ROOT)}},
        allow_errors=False,
    )
    client.execute()
    return notebook


def starter_notebooks(root=ROOT):
    """Execute only maintained starter templates, not unfinished member notebooks."""
    root = Path(root)
    members = json.loads((root / "config/team.json").read_text(encoding="utf-8"))["members"]
    paths = [root / "notebooks/00_environment.ipynb"]
    paths += [root / f"notebooks/{i:02}_{m['proposed_area']}/analysis.ipynb" for i, m in enumerate(members, 1)]
    paths += [root / "notebooks/99_integration/integration.ipynb"]
    paths += [root / m["workspace"] / "practice.ipynb" for m in members]
    if any(not path.is_file() for path in paths):
        raise FileNotFoundError("A required starter notebook is missing")
    return paths


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["starter"], default="starter")
    parser.add_argument("--cell-timeout", type=int, default=60)
    args = parser.parse_args()
    if args.cell_timeout < 1 or args.cell_timeout > 300:
        raise SystemExit("--cell-timeout must be between 1 and 300 seconds")

    subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, check=True)
    paths = starter_notebooks()
    requested_kernel = os.environ.get("SUB_STUDY_KERNEL", "sub_study")
    available_kernels = KernelSpecManager().find_kernel_specs()
    kernel_name = resolve_kernel(requested_kernel, available_kernels)
    for path in paths:
        print("Executing", path.relative_to(ROOT), flush=True)
        execute_notebook(path, kernel_name, args.cell_timeout)
        print("PASS", path.relative_to(ROOT), flush=True)
    print(f"Starter tests and {len(paths)} notebooks executed. Real analysis are not validated.")


if __name__ == "__main__":
    main()
