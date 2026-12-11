"""Print a read-only KOSIS catalog completeness and approval-readiness report."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.collection.catalog_audit import audit_catalog


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--catalog",
        default="data/metadata/catalog.csv",
        help="Catalog CSV path (read-only)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if any approved row is invalid or source identity is inconsistent",
    )
    args = parser.parse_args()

    report = audit_catalog(args.catalog)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    structural_errors = (
        report["duplicate_dataset_ids"]
        or report["canonical_id_mismatches"]
        or report["source_url_mismatches"]
        or report["invalid_year_ranges"]
        or report["approved_but_invalid"]
    )
    if args.strict and structural_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
