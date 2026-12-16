"""List processed CSVs for human-reviewed integration; never merge automatically."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.config import ROOT  # noqa: E402


def main():
    files = sorted((ROOT / "data" / "processed").glob("*/*.csv"))
    print(f"Processed CSV files available for integration: {len(files)}")
    for path in files:
        print("-", path.relative_to(ROOT).as_posix())
    print("Before combining, compare population, period, classification, unit and join keys.")
    print("Use src.data.safe_merge() only with explicit keys and justified cardinality.")


if __name__ == "__main__":
    main()
