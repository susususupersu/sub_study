from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.repository import approved_catalog  # noqa: E402

if __name__ == "__main__":
    print("Approved tables:", len(approved_catalog()))
    print("Cross-domain merge requires the existing merge approval gate.")
