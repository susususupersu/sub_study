"""Check the one supported project environment."""
import importlib
import sys

SUPPORTED_PYTHON = (3, 13, 8)
REQUIRED_MODULES = (
    "numpy",
    "pandas",
    "scipy",
    "matplotlib",
    "plotly",
    "streamlit",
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
    if sys.version_info[:3] != SUPPORTED_PYTHON:
        expected = ".".join(map(str, SUPPORTED_PYTHON))
        actual = ".".join(map(str, sys.version_info[:3]))
        raise SystemExit(f"Python {expected} is required; found {actual}.")

    missing = find_missing_modules()
    if missing:
        raise SystemExit(
            "Missing packages: " + ", ".join(missing)
            + ". Run scripts/setup.bat (Windows) or bash scripts/setup.sh (Linux/macOS)."
        )

    print(f"Environment OK: Python {'.'.join(map(str, SUPPORTED_PYTHON))}")
    print("Required packages are installed.")


if __name__ == "__main__":
    main()
