"""Read-only project catalogue summary using the canonical analysis approval gate."""
from pathlib import Path

import pandas as pd

from src.config import ROOT
from src.repository import APPROVED_USAGE_RIGHTS
from src.team import load_team_config
from src.data import approved_merge_rows

TEAM = load_team_config()
DOMAIN_PAGES = tuple(
    {
        "key": member["proposed_area"],
        "label": member["job_function"],
        "job_function": member["job_function"],
        "domain_label": member["domain_label"],
        "page": member["dashboard_page"],
        "icon": member["icon"],
        "focus": member["scope"],
    }
    for member in TEAM["members"]
)

CATALOG_COLUMNS = (
    "dataset_id", "org_id", "table_id", "table_name", "domain",
    "source_url", "start_year", "end_year", "unit", "usage_rights", "status",
)
MERGE_COLUMNS = (
    "left_table", "right_table", "keys", "population_match", "grain_match",
    "classification_match", "unit_review", "denominator_review",
    "cardinality", "status", "reviewer", "reason",
)


def load_catalog(path=None):
    """Load and structurally validate the catalogue without modifying its source."""
    source = Path(path) if path is not None else ROOT / "data/metadata/catalog.csv"
    frame = pd.read_csv(source, dtype="string", keep_default_na=False)
    missing = set(CATALOG_COLUMNS) - set(frame.columns)
    if missing:
        raise ValueError(f"Catalog columns missing: {', '.join(sorted(missing))}")
    for column in CATALOG_COLUMNS:
        frame[column] = frame[column].astype("string").fillna("").str.strip()
    if frame.empty:
        return frame
    if frame["dataset_id"].eq("").any() or frame["dataset_id"].duplicated().any():
        raise ValueError("Catalog dataset_id is blank or duplicated")
    if frame["org_id"].eq("").any() or frame["table_id"].eq("").any():
        raise ValueError("Catalog source table identity is incomplete")
    canonical_ids = frame["org_id"] + ":" + frame["table_id"]
    if not frame["dataset_id"].eq(canonical_ids).all():
        raise ValueError("Catalog dataset_id does not match org_id:table_id")
    if not frame["source_url"].str.startswith("https://kosis.kr/", na=False).all():
        raise ValueError("Catalog contains a non-KOSIS or blank source URL")
    return frame


def load_merge_registry(path=None):
    """Load the human-reviewed merge registry; an empty registry is valid."""
    source = Path(path) if path is not None else ROOT / "data/metadata/merge_registry.csv"
    frame = pd.read_csv(source, dtype="string", keep_default_na=False)
    missing = set(MERGE_COLUMNS) - set(frame.columns)
    if missing:
        raise ValueError(f"Merge registry columns missing: {', '.join(sorted(missing))}")
    for column in MERGE_COLUMNS:
        frame[column] = frame[column].astype("string").fillna("").str.strip()
    return frame


def summarize_catalog(catalog, merge_registry, approved_catalog_frame):
    """Count only rows already validated by reviewed_query.approved_catalog()."""
    if approved_catalog_frame is None:
        raise ValueError("Validated approved catalogue is required for dashboard KPIs")

    domain_values = catalog["domain"].fillna("").astype("string").str.strip()
    approved = approved_catalog_frame.copy()
    if not approved.empty:
        required = {"dataset_id", "domain", "status", "usage_rights"}
        if required - set(approved.columns):
            raise ValueError("Validated approval frame has an incomplete schema")
        if not approved["status"].eq("approved_for_analysis").all():
            raise ValueError("Dashboard approval frame contains a non-approved status")
        if not approved["usage_rights"].isin(APPROVED_USAGE_RIGHTS).all():
            raise ValueError("Dashboard approval frame contains unapproved usage rights")
        if approved["dataset_id"].duplicated().any():
            raise ValueError("Dashboard approval frame contains duplicate dataset IDs")

    approved_ids = set(approved["dataset_id"].astype(str)) if not approved.empty else set()
    approved_by_domain = {
        key: int(approved["domain"].eq(key).sum()) if not approved.empty else 0
        for key in (domain["key"] for domain in DOMAIN_PAGES)
    }

    valid_merges = approved_merge_rows(merge_registry, approved_ids)
    approved_merges = len(valid_merges)

    known_domains = [domain["key"] for domain in DOMAIN_PAGES]
    recognized_domain = domain_values.isin(known_domains)
    unknown_domain = domain_values.ne("") & ~recognized_domain

    domains = []
    for domain in DOMAIN_PAGES:
        subset = catalog.loc[domain_values.eq(domain["key"])]
        approved_count = approved_by_domain[domain["key"]]
        count = len(subset)
        if count == 0:
            state = "분석영역 배정 대기"
        elif approved_count == 0:
            state = "정의·이용조건 검수 대기"
        else:
            state = "분석 승인 자료 확보"
        domains.append({
            "담당 직무": domain["job_function"],
            "분석 범위": domain["domain_label"],
            "등록 통계표": count,
            "분석 승인": approved_count,
            "진행 상태": state,
        })

    return {
        "total_tables": len(catalog),
        "assigned_tables": int(recognized_domain.sum()),
        "unassigned_tables": int(domain_values.eq("").sum()),
        "unknown_domain_tables": int(unknown_domain.sum()),
        "approved_tables": len(approved_ids),
        "merge_registry_rows": len(merge_registry),
        "approved_merges": int(approved_merges),
        "domains": domains,
    }
