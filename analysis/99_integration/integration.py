from pathlib import Path

from src.config import ROOT

if __name__ == "__main__":
    files = sorted((ROOT / "data" / "processed").glob("*/*.csv"))
    print(f"Processed CSV files available for integration: {len(files)}")
    for path in files:
        print("-", path.relative_to(ROOT).as_posix())
    print("Do not merge automatically. Confirm population, period, classification, unit and join keys first.")
    print("Use src.data.safe_merge() with an explicit cardinality after those checks.")
