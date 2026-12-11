"""Read-only preview restricted to catalog rows with complete approval evidence."""
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pandas as pd
from sqlalchemy import text

from src.common.paths import ROOT

SERIES = [
    "table_id",
    "population_code",
    "classification_version",
    "grain",
    "dimension_key",
    "metric_code",
    "unit",
]
APPROVED_USAGE_RIGHTS = frozenset({"analysis_allowed", "redistribution_allowed"})
DOMAIN_CODES = frozenset({"structure", "finance", "employment", "innovation", "market"})
APPROVAL_FIELDS = frozenset(
    {
        "dataset_id",
        "org_id",
        "table_id",
        "table_name",
        "source_url",
        "domain",
        "status",
        "population",
        "survey_type",
        "start_year",
        "end_year",
        "dimensions",
        "unit",
        "usage_rights",
    }
)


def _is_matching_kosis_url(row):
    parsed = urlparse(row["source_url"])
    query = parse_qs(parsed.query)
    return (
        parsed.scheme == "https"
        and parsed.hostname == "kosis.kr"
        and parsed.path == "/statHtml/statHtml.do"
        and query.get("orgId") == [row["org_id"]]
        and query.get("tblId") == [row["table_id"]]
    )


def approved_catalog(path=None, domain=None):
    """Return only rows whose metadata, rights, source identity and status pass review."""
    source = Path(path) if path is not None else ROOT / "data/metadata/catalog.csv"
    frame = pd.read_csv(source, dtype="string", keep_default_na=False)
    missing = APPROVAL_FIELDS - set(frame.columns)
    if missing:
        raise ValueError(f"Incomplete catalog schema: {', '.join(sorted(missing))}")

    if domain is not None and domain not in DOMAIN_CODES:
        raise ValueError(f"Unknown domain filter: {domain}")

    for column in APPROVAL_FIELDS:
        frame[column] = frame[column].astype("string").fillna("").str.strip()

    frame = frame.loc[frame["status"].eq("approved_for_analysis")].copy()
    if domain is not None:
        frame = frame.loc[frame["domain"].eq(domain)].copy()
    if frame.empty:
        return frame

    if frame[list(APPROVAL_FIELDS)].apply(lambda column: column.eq("")).any().any():
        raise ValueError("Approved catalog rows contain blank required metadata")
    if frame["dataset_id"].duplicated().any():
        raise ValueError("Duplicate approved dataset_id")
    if not frame["domain"].isin(DOMAIN_CODES).all():
        raise ValueError("Approved catalog contains an unknown domain code")
    if not frame["usage_rights"].isin(APPROVED_USAGE_RIGHTS).all():
        raise ValueError("Analysis approval requires an approved usage_rights value")
    if not (frame["dataset_id"] == frame["org_id"] + ":" + frame["table_id"]).all():
        raise ValueError("Canonical dataset_id mismatch")
    if not frame.apply(_is_matching_kosis_url, axis=1).all():
        raise ValueError("KOSIS source URL does not match org_id and table_id")

    years = frame[["start_year", "end_year"]].apply(
        lambda column: pd.to_numeric(column, errors="coerce")
    )
    if years.isna().any().any():
        raise ValueError("Approved catalog contains invalid year coverage")
    if (
        (years["start_year"] < 2015)
        | (years["end_year"] > 2100)
        | (years["start_year"] > years["end_year"])
    ).any():
        raise ValueError("Approved catalog year coverage is outside project scope")

    return frame


def query_table(db, approved, table_id):
    if (
        db.url.get_backend_name() != "postgresql"
        or db.url.host not in ("localhost", "127.0.0.1", "::1")
        or db.url.database != "mid_enterprise_dev"
    ):
        raise ValueError("Only local development DB preview supported")
    if table_id not in set(approved["dataset_id"]) or table_id == "TEST_ONLY":
        raise ValueError("Table is not in approved catalog")
    with db.begin() as conn:
        conn.execute(text("SET TRANSACTION READ ONLY"))
        frame = pd.read_sql_query(
            text(
                "SELECT table_id,year,population_code,classification_version,grain,dimension_key,"
                "metric_code,unit,value,missing_reason FROM mart.observation WHERE table_id=:id "
                "ORDER BY year LIMIT 50001"
            ),
            conn,
            params={"id": table_id},
            coerce_float=False,
        )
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
    mask = pd.Series(True, index=frame.index)
    for col, val in zip(SERIES, key):
        mask &= frame[col].eq(val)
    result = frame.loc[mask].sort_values("year").copy()
    if result["year"].duplicated().any():
        raise ValueError("Series has duplicate years")
    return result
