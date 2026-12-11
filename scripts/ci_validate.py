"""CI entry point. Synthetic inputs exist only in a temporary ignored directory."""
import os
from pathlib import Path
import subprocess
import tempfile
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
PY = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(*args):
    subprocess.run([str(PY), *args], cwd=ROOT, check=True)


def write_inputs(directory):
    flat = directory / "flat.csv"
    flat.write_text(
        "year,industry,number\n2023,A,1200\n2024,A,0\n2024,B,-\n2024,C,12.5\n",
        encoding="utf-8",
    )
    flat_mapping = directory / "flat_mapping.yaml"
    flat_mapping.write_text("""dataset_id: TEST_ONLY
encoding: utf-8
mapping:
  year: year
  dimension_key: industry
  value: number
constants:
  table_id: TEST_ONLY
  population_code: synthetic
  classification_version: test
  grain: industry
  metric_code: synthetic_metric
  unit: test_unit
missing_codes:
  '-': synthetic_not_available
""", encoding="utf-8")

    wide = directory / "wide.csv"
    wide.write_text(
        'classification,annual,annual\ncode,2023,2024\nA,"1,200",-\nB,0,12.5\n',
        encoding="utf-8",
    )
    wide_mapping = directory / "wide_mapping.yaml"
    wide_mapping.write_text("""dataset_id: TEST_ONLY
encoding: utf-8
layout: annual_wide
header_rows: 2
id_columns: ['classification | code']
year_columns:
  'annual | 2023': 2023
  'annual | 2024': 2024
mapping:
  year: __year
  dimension_key: 'classification | code'
  value: __value
constants:
  table_id: TEST_ONLY
  population_code: synthetic
  classification_version: test
  grain: industry
  metric_code: synthetic_metric
  unit: test_unit
missing_codes:
  '-': synthetic_not_available
""", encoding="utf-8")
    return [(flat, flat_mapping), (wide, wide_mapping)]


def main():
    if not PY.is_file():
        raise SystemExit("Project virtual environment missing; run setup first.")
    run("-c", "import sys; assert sys.prefix != sys.base_prefix")
    run("-m", "pip", "check")
    run("-m", "ipykernel", "install", "--sys-prefix", "--name", "sub_study", "--display-name", "sub_study (.venv)")
    run("scripts/check_environment.py")
    run("-m", "ruff", "check", "src", "scripts", "dashboard", "tests")
    run("-m", "pytest", "-q")
    run("scripts/run_all.py", "--mode", "starter")
    run("-m", "compileall", "-q", "src", "scripts", "dashboard")

    work_root = ROOT / ".work"
    work_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ci-inputs-", dir=work_root) as temp:
        pairs = write_inputs(Path(temp))
        for (source, mapping), layout in zip(pairs, ("flat", "wide")):
            name = f"ci_{uuid4().hex}_{layout}.csv"
            candidate = ROOT / ".work/candidates" / name
            evidence = candidate.with_suffix(".json")
            try:
                run("scripts/prepare_data.py", "--input", str(source), "--mapping", str(mapping), "--output-name", name)
            finally:
                # Remove only this CI run's uniquely named candidate and evidence.
                for output in (candidate, evidence):
                    if output.is_file():
                        output.unlink()


if __name__ == "__main__":
    main()
