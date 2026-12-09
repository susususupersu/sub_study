"""Isolated CI fixture integration: rollback on conflicting observation."""
import sys
from decimal import Decimal
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sqlalchemy import text
from src.common.db import engine
from src.common.local_import import read_candidate, import_local
from src.common.paths import ROOT

if __name__ == "__main__":
    # CI용 합성 DB에서 신규 적재, 재실행 중복 방지, 충돌 시 롤백을 확인합니다.
    base = ROOT / "data/interim/synthetic_db_ci"
    frame = read_candidate(base.with_suffix(".csv"), base.with_suffix(".json"))
    source = {"table_id": "TEST_ONLY", "table_name": "Synthetic fixture", "source_url": "https://example.invalid"}
    db = engine()
    try:
        assert import_local(db, frame, source, approved=True) == 4
        assert import_local(db, frame, source, approved=True) == 0
        # 원본 테스트 fixture를 건드리지 않고 사본의 값 하나만 바꿔 충돌 상황을 만듭니다.
        changed = frame.copy()
        changed.loc[0,"value"] = Decimal("999")
        try:
            import_local(db, changed, source, approved=True)
        except ValueError as exc:
            assert "differs" in str(exc)
        else:
            raise AssertionError("Conflicting candidate accepted")
        with db.connect() as conn:
            assert conn.execute(text("SELECT count(*) FROM core.observation")).scalar() == 5
            assert conn.execute(text("SELECT value FROM core.observation WHERE metric_code='synthetic_metric' AND year=2023 AND dimension_key='A'")).scalar() == Decimal("1200")
        print("Isolated DB reviewed import, idempotency, conflict rollback: passed")
    finally:
        db.dispose()
