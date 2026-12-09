"""Read-only project catalogue summary using the canonical analysis approval gate."""
from pathlib import Path

import pandas as pd

from src.common.paths import ROOT
from src.common.reviewed_query import APPROVED_USAGE_RIGHTS

DOMAIN_PAGES = (
    {"key": "structure", "label": "기업 구조", "page": "pages/1_structure.py", "icon": "🏢", "focus": "기업 수·산업·규모와 성장 구조"},
    {"key": "finance", "label": "경영·재무", "page": "pages/2_finance.py", "icon": "💹", "focus": "매출·수익성·자산·부채와 투자"},
    {"key": "employment", "label": "고용·인재", "page": "pages/3_employment.py", "icon": "👥", "focus": "인력·채용·이직·근속 특성"},
    {"key": "innovation", "label": "투자·혁신", "page": "pages/4_innovation.py", "icon": "🔬", "focus": "기술개발·혁신·신사업 활동"},
    {"key": "market", "label": "시장·성장전략", "page": "pages/5_market.py", "icon": "🌐", "focus": "국제화·시장 진출과 성장전략"},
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

    required_merge_evidence = (
        "left_table", "right_table", "keys", "population_match", "grain_match",
        "classification_match", "unit_review", "denominator_review",
        "cardinality", "reviewer",
    )
    if merge_registry.empty:
        approved_merges = pd.Series(False, index=merge_registry.index, dtype=bool)
    else:
        complete_review = merge_registry[list(required_merge_evidence)].apply(
            lambda column: column.str.strip().ne("")
        ).all(axis=1)
        approved_merges = (
            merge_registry["status"].str.lower().eq("approved")
            & complete_review
            & merge_registry["left_table"].isin(approved_ids)
            & merge_registry["right_table"].isin(approved_ids)
            & merge_registry["left_table"].ne(merge_registry["right_table"])
        )

    known_domains = [domain["key"] for domain in DOMAIN_PAGES]
    recognized_domain = domain_values.isin(known_domains)
    unknown_domain = domain_values.ne("") & ~recognized_domain

    domains = []
    for domain in DOMAIN_PAGES:
        subset = catalog.loc[domain_values.eq(domain["key"])]
        approved_count = approved_by_domain[domain["key"]]
        count = len(subset)
        if count == 0:
            state = "분야 배정 대기"
        elif approved_count == 0:
            state = "정의·이용조건 검수 대기"
        else:
            state = "분석 승인 자료 확보"
        domains.append({
            "분야": domain["label"],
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
        "approved_merges": int(approved_merges.sum()),
        "domains": domains,
    }
