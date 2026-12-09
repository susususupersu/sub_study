import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import importlib

from src.visualization.style import configure

SUPPORTED_PYTHON = {(3, 12), (3, 13)}


def main():
    current = sys.version_info[:2]
    if current not in SUPPORTED_PYTHON:
        supported = ", ".join(f"{major}.{minor}" for major, minor in sorted(SUPPORTED_PYTHON))
        raise SystemExit(f"Supported Python versions: {supported}; found {current[0]}.{current[1]}.")

    for mod in (
        "pandas",
        "numpy",
        "scipy",
        "sqlalchemy",
        "psycopg",
        "streamlit",
        "plotly",
        "ipykernel",
    ):
        importlib.import_module(mod)

    print("Python:", sys.version.split()[0], "font:", configure() or "NOT VERIFIED")
    print("Import check passed. DB and real data are separate tests.")


if __name__ == "__main__":
    main()
