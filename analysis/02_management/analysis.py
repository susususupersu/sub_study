from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import argparse  # noqa: E402
from src.repository import approved_catalog, query_table  # noqa: E402

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset-id")
    args = parser.parse_args()
    catalog = approved_catalog(domain="management")
    print("Approved tables:", len(catalog))
    if args.dataset_id:
        frame = query_table(ROOT, catalog, args.dataset_id)
        print("Rows:", len(frame))
        print(frame.copy().describe(include="all").to_string())
    else:
        print("Select an approved dataset ID; no observations generated.")

if __name__ == "__main__":
    main()

