"""Review-gated local PostgreSQL import. No update/delete or shared DB writes."""
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import pandas as pd
from sqlalchemy import text
from src.preprocessing.standardize import KEY, FIELDS, validate_observations
from src.preprocessing.validation import sha256_file

def read_candidate(csv_path, evidence_path):
    """CSV 후보와 JSON 증빙을 대조한 뒤 표준 데이터로 읽습니다.

    파일 해시, 열 순서, 행 수, 연도, 숫자값, 관측 키를 확인합니다.
    검증에 실패하면 DB에 적재하지 않고 예외를 발생시킵니다.
    """
    csv_path = Path(csv_path)
    # 증빙 JSON은 후보 CSV를 만들 때 생성한 해시/행 수 기록입니다.
    evidence = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    if evidence.get("output_sha256") != sha256_file(csv_path):
        raise ValueError("Candidate checksum mismatch")
    frame = pd.read_csv(csv_path, dtype="string", keep_default_na=False, encoding="utf-8")
    if list(frame.columns) != FIELDS or len(frame) != evidence.get("rows"):
        raise ValueError("Candidate schema or row count mismatch")
    if not frame["year"].str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("Invalid year")
    frame["year"] = frame["year"].astype(int)
    if not frame["year"].between(2015, 2100).all():
        raise ValueError("Year out of scope")
    try:
        frame["value"] = [None if v == "" else Decimal(v) for v in frame["value"]]
    except InvalidOperation:
        raise ValueError("Invalid candidate numeric value") from None
    frame["missing_reason"] = [v or None for v in frame["missing_reason"]]
    validate_observations(frame)
    return frame

def import_local(db, frame, source, approved=False):
    """사람이 검토한 후보만 개인 PC의 mid_enterprise_dev에 추가합니다.

    기존 행을 덮어쓰지 않습니다. 동일 키의 값이 다르면 트랜잭션 전체를
    롤백하므로 원본 또는 기존 관측값을 조용히 변경하지 않습니다.
    """
    if not approved:
        raise ValueError("Candidate requires human review")
    if db.url.get_backend_name() != "postgresql" or db.url.host not in ("localhost","127.0.0.1","::1") or db.url.database != "mid_enterprise_dev":
        raise ValueError("Only local mid_enterprise_dev is allowed")
    validate_observations(frame)
    if set(frame["table_id"]) != {source["table_id"]}:
        raise ValueError("Source metadata and candidate must identify the same table")
    if not source.get("table_name") or not source.get("source_url"):
        raise ValueError("Source name and URL required")
    # Existing values are never overwritten. Conflicts cause a transaction rollback.
    fields = ", ".join(FIELDS)
    keys = ", ".join(KEY)
    binds = ", ".join(":" + c for c in FIELDS)
    predicate = " AND ".join(c + " = :" + c for c in KEY)
    # begin() 블록은 하나의 트랜잭션입니다. 중간 오류 시 전체 변경이 롤백됩니다.
    with db.begin() as conn:
        conn.execute(text("INSERT INTO meta.source_table (table_id,table_name,source_url) VALUES (:table_id,:table_name,:source_url) ON CONFLICT DO NOTHING"), source)
        current = conn.execute(text("SELECT table_name,source_url FROM meta.source_table WHERE table_id=:table_id"), source).one()
        if tuple(current) != (source["table_name"], source["source_url"]):
            raise ValueError("Source metadata conflict; review rather than overwrite")
        # 새로 추가한 행 수만 세며, 이미 동일하게 존재하는 행은 건너뜁니다.
        inserted = 0
        for row in frame[FIELDS].to_dict("records"):
            row = {k: None if pd.isna(v) else v for k, v in row.items()}
            inserted += conn.execute(text(f"INSERT INTO core.observation ({fields}) VALUES ({binds}) ON CONFLICT ({keys}) DO NOTHING"), row).rowcount
            actual = conn.execute(text(f"SELECT value, missing_reason FROM core.observation WHERE {predicate}"), row).one()
            if tuple(actual) != (row["value"], row["missing_reason"]):
                raise ValueError("Existing observation differs; transaction rolled back")
    return inserted
