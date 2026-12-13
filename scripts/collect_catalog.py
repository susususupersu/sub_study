"""Run only with a confirmed target subtree ID and personal KOSIS key."""
import argparse
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.collection import inventory
from src.config import ROOT
from src.data import require_lf_cells

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root-id", required=True, help="Verified KOSIS target list ID")
    parser.add_argument("--confirm-scope", action="store_true", required=True)
    args = parser.parse_args()
    rows = inventory(args.root_id)
    template = ROOT / "data/metadata/catalog.csv"
    with template.open(encoding="utf-8") as f:
        fields = next(csv.reader(f))
    output = ROOT / ".work/candidates/catalog_candidate.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    require_lf_cells(rows)
    with output.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} distinct table IDs listed; human metadata and completeness review required.")
    print("Candidate saved:", output.relative_to(ROOT))

if __name__ == "__main__":
    main()
