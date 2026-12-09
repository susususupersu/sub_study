"""Local-only reviewed CSV import. Shared database is deliberately excluded."""
import argparse
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.common.db import engine
from src.common.local_import import read_candidate, import_local

if __name__ == "__main__":
    # 필수 인자와 명시적 검토 확인 플래그가 없으면 적재 단계로 진행하지 않습니다.
    p = argparse.ArgumentParser()
    for flag in ("csv", "evidence", "table-id", "table-name", "source-url"):
        p.add_argument("--" + flag, required=True)
    p.add_argument("--reviewed-local-only", action="store_true", required=True)
    a = p.parse_args()
    # CSV 내용과 별도 JSON 증빙의 해시·행 수·스키마를 먼저 대조합니다.
    frame = read_candidate(a.csv, a.evidence)
    db = engine()
    try:
        count = import_local(db, frame, {"table_id": a.table_id, "table_name": a.table_name,
                             "source_url": a.source_url}, approved=a.reviewed_local_only)
        print(f"Local import: {count} new rows, {len(frame)-count} identical existing rows")
    finally:
        # 성공/실패와 관계없이 DB 연결 풀을 정리합니다.
        db.dispose()
