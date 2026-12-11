import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib

SUPPORTED_PYTHON = {(3, 12), (3, 13)}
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
    current = sys.version_info[:2]
    if current not in SUPPORTED_PYTHON:
        supported = ", ".join(f"{major}.{minor}" for major, minor in sorted(SUPPORTED_PYTHON))
        raise SystemExit(f"Supported Python versions: {supported}; found {current[0]}.{current[1]}.")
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

