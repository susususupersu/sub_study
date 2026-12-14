import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib

SUPPORTED_PYTHON = {(3, 13, 8)}
REQUIRED_MODULES = (
    "pandas", "numpy", "scipy", "matplotlib", "streamlit", "plotly",
    "yaml",
)


def find_missing_modules(importer=importlib.import_module):
    missing = []
    for module in REQUIRED_MODULES:
        try:
            importer(module)
        except (ImportError, ModuleNotFoundError):
            missing.append(module)
    return missing


def main():
    current = sys.version_info[:3]
    if current not in SUPPORTED_PYTHON:
        supported = ", ".join(".".join(map(str, version)) for version in sorted(SUPPORTED_PYTHON))
        found = ".".join(map(str, current))
        raise SystemExit(f"Supported Python version: {supported}; found {found}.")
    missing = find_missing_modules()
    if missing:
        raise SystemExit(
            "Missing required project packages: " + ", ".join(missing) +
            ". Run scripts/setup.bat (Windows) or bash scripts/setup.sh (Linux/macOS)."
        )
    from src.visualization import configure
    print("Python:", sys.version.split()[0], "font:", configure() or "NOT VERIFIED")
    print("Import check passed. Real data and actual team PCs are separate tests.")


if __name__ == "__main__":
    main()
