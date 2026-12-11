"""Local-only reviewed CSV import. Shared database is deliberately excluded."""
import argparse
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.common.db import engine
from src.common.local_import import read_candidate, import_local

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--csv", required=True, help="Standardized candidate CSV")
    p.add_argument("--evidence", required=True, help="Candidate provenance JSON")
    p.add_argument(
        "--table-id",
        required=True,
        help="Canonical dataset ID in org_id:table_id format",
    )
    p.add_argument("--table-name", required=True, help="Exact approved catalog table name")
    p.add_argument("--source-url", required=True, help="Exact approved KOSIS table URL")
    p.add_argument(
        "--reviewed-local-only",
        action="store_true",
        required=True,
        help="Confirm that a human has reviewed this candidate; catalog approval is also enforced",
    )
    a = p.parse_args()
    frame = read_candidate(a.csv, a.evidence)
    db = engine()
    try:
        count = import_local(db, frame, {"table_id": a.table_id, "table_name": a.table_name,
                             "source_url": a.source_url}, approved=a.reviewed_local_only)
        print(f"Local import: {count} new rows, {len(frame)-count} identical existing rows")
    finally:
        db.dispose()
