"""Read-only local preview restricted to catalog rows with explicit approval."""
import pandas as pd
from sqlalchemy import text
from src.common.paths import ROOT

SERIES = ["table_id", "population_code", "classification_version", "grain",
          "dimension_key", "metric_code", "unit"]

def approved_catalog(path=None, domain=None):
    frame = pd.read_csv(path or ROOT / "data/metadata/catalog.csv", dtype="string", keep_default_na=False)
    required = {"dataset_id","org_id","table_id","table_name","source_url","domain","status","population","unit"}
    if not required <= set(frame.columns):
        raise ValueError("Incomplete catalog schema")
    frame = frame[frame["status"] == "approved_for_analysis"].copy()
    if domain is not None:
        frame = frame[frame["domain"] == domain]
    if frame.empty:
        return frame
    if frame[list(required)].apply(lambda c:c.str.strip().eq("")).any().any() or frame["dataset_id"].duplicated().any():
        raise ValueError("Incomplete or duplicate approved metadata")
    if not (frame["dataset_id"] == frame["org_id"] + ":" + frame["table_id"]).all():
        raise ValueError("Canonical table ID mismatch")
    if not frame["source_url"].str.startswith("https://kosis.kr/").all():
        raise ValueError("Expected verified KOSIS source URL")
    return frame

def query_table(db, approved, table_id):
    if db.url.get_backend_name() != "postgresql" or db.url.host not in ("localhost","127.0.0.1","::1") or db.url.database != "mid_enterprise_dev":
        raise ValueError("Only local development DB preview supported")
    if table_id not in set(approved["dataset_id"]) or table_id == "TEST_ONLY":
        raise ValueError("Table is not in approved catalog")
    with db.begin() as conn:
        conn.execute(text("SET TRANSACTION READ ONLY"))
        frame = pd.read_sql_query(text(
            "SELECT table_id,year,population_code,classification_version,grain,dimension_key,"
            "metric_code,unit,value,missing_reason FROM mart.observation WHERE table_id=:id "
            "ORDER BY year LIMIT 50001"), conn, params={"id":table_id}, coerce_float=False)
    if len(frame) > 50000:
        raise ValueError("Preview exceeds 50000 rows; create a reviewed narrower mart")
    return frame

def series_keys(frame):
    if frame.empty:
        return []
    return list(frame[SERIES].drop_duplicates().itertuples(index=False, name=None))

def select_series(frame, key):
    if len(key) != len(SERIES):
        raise ValueError("Complete series key required")
    mask = pd.Series(True,index=frame.index)
    for col, val in zip(SERIES, key):
        mask &= frame[col].eq(val)
    result = frame.loc[mask].sort_values("year").copy()
    if result["year"].duplicated().any():
        raise ValueError("Series has duplicate years")
    return result
