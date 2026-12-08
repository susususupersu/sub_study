"""Explicit synthetic fixture load; local development DB only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.common.db import engine
from src.common.paths import ROOT

if __name__ == "__main__":
    db = engine()
    if db.url.host not in ("localhost", "127.0.0.1", "::1") or db.url.database != "mid_enterprise_dev":
        raise SystemExit("Only local mid_enterprise_dev is permitted")
    with db.begin() as conn:
        for path in ("database/schema/001_init.sql", "database/fixtures/synthetic.sql"):
            conn.exec_driver_sql((ROOT / path).read_text(encoding="utf-8"))
    print("Synthetic fixture loaded; not KOSIS data")

