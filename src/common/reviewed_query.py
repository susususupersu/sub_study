"""Read-only local preview restricted to catalog rows with explicit approval."""
import pandas as pd
from sqlalchemy import text
from src.common.paths import ROOT

SERIES = ["table_id", "population_code", "classification_version", "grain",
          "dimension_key", "metric_code", "unit"]

def approved_catalog(path=None, domain=None):
    """승인 상태인 통계표만 catalog에서 골라 반환합니다.

    domain을 지정하면 해당 분야만 남깁니다. 'listed_metadata_pending' 등
    미승인 표는 분석 화면의 조회 선택지에 포함하지 않습니다.
    """
    frame = pd.read_csv(path or ROOT / "data/metadata/catalog.csv", dtype="string", keep_default_na=False)
    required = {"dataset_id","org_id","table_id","table_name","source_url","domain","status","population","unit"}
    if not required <= set(frame.columns):
        raise ValueError("Incomplete catalog schema")
    # 원본 catalog를 직접 수정하지 않도록 필터 결과의 사본을 사용합니다.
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
    """승인 목록에 있는 표 하나를 로컬 DB에서 읽기 전용으로 미리 봅니다.

    50,000행을 넘는 조회는 중단합니다. 대량 추출 대신 검수된 mart 설계를
    먼저 좁혀야 합니다.
    """
    if db.url.get_backend_name() != "postgresql" or db.url.host not in ("localhost","127.0.0.1","::1") or db.url.database != "mid_enterprise_dev":
        raise ValueError("Only local development DB preview supported")
    if table_id not in set(approved["dataset_id"]) or table_id == "TEST_ONLY":
        raise ValueError("Table is not in approved catalog")
    with db.begin() as conn:
        # 조회 세션에 쓰기 금지를 설정해 화면 조회가 데이터를 바꾸지 못하게 합니다.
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
    """동일한 모집단·분류·집계수준·차원·지표·단위의 연도 계열을 선택합니다.

    연도별 중복 관측이 있으면 하나로 임의 집계하지 않고 오류로 처리합니다.
    """
    if len(key) != len(SERIES):
        raise ValueError("Complete series key required")
    mask = pd.Series(True,index=frame.index)
    for col, val in zip(SERIES, key):
        mask &= frame[col].eq(val)
    result = frame.loc[mask].sort_values("year").copy()
    if result["year"].duplicated().any():
        raise ValueError("Series has duplicate years")
    return result
