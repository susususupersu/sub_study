import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib

SUPPORTED_PYTHON = {(3, 12), (3, 13)}
REQUIRED_MODULES = (
    "pandas", "numpy", "scipy", "matplotlib", "streamlit", "plotly",
    "ipykernel", "nbformat", "nbclient", "yaml",
)


def find_missing_modules(importer=importlib.import_module):
    missing = []
    for module in REQUIRED_MODULES:
        try:
            importer(module)
        except (ImportError, ModuleNotFoundError):
            missing.append(module)
    return missing


def validate_project_kernel(kernel_names):
    return "sub_study" in set(kernel_names)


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
    from jupyter_client.kernelspec import KernelSpecManager
    available_kernels = KernelSpecManager().find_kernel_specs()
    if not validate_project_kernel(available_kernels):
        raise SystemExit(
            "Project Jupyter kernel 'sub_study' is not registered. "
            "Run the project setup script again inside the repository."
        )
    print("Python:", sys.version.split()[0], "font:", configure() or "NOT VERIFIED")
    print("Import check passed. Real data and actual team PCs are separate tests.")

if __name__ == "__main__":
    main()

