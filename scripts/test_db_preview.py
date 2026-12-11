"""End-to-end synthetic local DB preview test. Never run against shared DB."""
import os
import sys
from decimal import Decimal
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pandas as pd
from sqlalchemy import text
from src.common.db import engine
from src.common.local_import import read_candidate, import_local
from src.common.reviewed_query import query_table, select_series, series_keys
from src.common.paths import ROOT

if __name__ == "__main__":
    # GitHub Actions에서만 실행하는 합성 데이터 end-to-end 미리보기 검사입니다.
    if os.getenv("GITHUB_ACTIONS") != "true":
        raise SystemExit("CI fixture only")
    base = ROOT / "data/interim/synthetic_wide_db_ci"
    data = read_candidate(base.with_suffix(".csv"), base.with_suffix(".json"))
    # A separate synthetic ID exercises the approved lookup path without publishing
    # a fake official catalog entry. This test does not verify actual KOSIS sources.
    data = data.assign(table_id="CI_SYNTHETIC:WIDE")
    source = {"table_id":"CI_SYNTHETIC:WIDE", "table_name":"CI synthetic wide fixture",
              "source_url":"https://example.invalid"}
    approved = pd.DataFrame({"dataset_id":[source["table_id"]]})
    db = engine()
    try:
        assert import_local(db, data, source, approved=True) == 4
        # synthetic ID를 테스트용 승인 목록에 넣어 조회 게이트를 검증합니다.
        actual = query_table(db, approved, source["table_id"])
        assert len(actual) == 4
        keys = series_keys(actual)
        assert len(keys) == 2
        series = select_series(actual, next(key for key in keys if key[4] == "A"))
        assert series["year"].tolist() == [2023, 2024]
        assert series["value"].tolist() == [Decimal("1200"), Decimal("0")]
        missing = select_series(actual, next(key for key in keys if key[4] == "B"))
        assert pd.isna(missing.iloc[0]["value"])
        assert missing.iloc[0]["missing_reason"] == "synthetic_not_available"
        assert missing.iloc[1]["value"] == Decimal("12.5")
        with db.begin() as conn:
            conn.execute(text("SET TRANSACTION READ ONLY"))
            assert conn.execute(text("SHOW transaction_read_only")).scalar() == "on"
        print("Synthetic wide CSV -> candidate -> local PostgreSQL -> reviewed series: passed")
    finally:
        db.dispose()
