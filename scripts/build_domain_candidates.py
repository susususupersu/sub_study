"""Build a review-only six-role assignment candidate file from the KOSIS web inventory."""
from argparse import ArgumentParser
from pathlib import Path
import json
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from src.config import ROOT  # noqa: E402
from src.domain_assignment import build_domain_candidates  # noqa: E402


def main() -> int:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--inventory",
        type=Path,
        default=ROOT / "data/metadata/kosis_web_inventory_full.csv",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "data/metadata/domain_assignment_candidates.csv",
    )
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    result = build_domain_candidates(
        args.inventory,
        args.output,
        catalog_path=ROOT / "data/metadata/catalog.csv",
        overwrite=args.overwrite,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
