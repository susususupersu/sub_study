"""Review-gated local PostgreSQL import. No update/delete or shared DB writes."""
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import pandas as pd
from sqlalchemy import text
from src.preprocessing.standardize import KEY, FIELDS, validate_observations
from src.preprocessing.validation import sha256_file

def read_candidate(csv_path, evidence_path):
    csv_path = Path(csv_path)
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
    with db.begin() as conn:
        conn.execute(text("INSERT INTO meta.source_table (table_id,table_name,source_url) VALUES (:table_id,:table_name,:source_url) ON CONFLICT DO NOTHING"), source)
        current = conn.execute(text("SELECT table_name,source_url FROM meta.source_table WHERE table_id=:table_id"), source).one()
        if tuple(current) != (source["table_name"], source["source_url"]):
            raise ValueError("Source metadata conflict; review rather than overwrite")
        inserted = 0
        for row in frame[FIELDS].to_dict("records"):
            row = {k: None if pd.isna(v) else v for k, v in row.items()}
            inserted += conn.execute(text(f"INSERT INTO core.observation ({fields}) VALUES ({binds}) ON CONFLICT ({keys}) DO NOTHING"), row).rowcount
            actual = conn.execute(text(f"SELECT value, missing_reason FROM core.observation WHERE {predicate}"), row).one()
            if tuple(actual) != (row["value"], row["missing_reason"]):
                raise ValueError("Existing observation differs; transaction rolled back")
    return inserted
