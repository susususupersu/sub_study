"""API credentials stay local. Verify endpoint and table parameters against KOSIS guide."""
import os
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

import pandas as pd
import requests
from dotenv import load_dotenv

from src.config import ROOT
from src.repository import APPROVED_USAGE_RIGHTS, DOMAIN_CODES

def fetch_json(endpoint, params):
    if endpoint not in {"https://kosis.kr/openapi/statisticsList.do", "https://kosis.kr/openapi/Param/statisticsParameterData.do"}:
        raise ValueError("Endpoint not approved")
    load_dotenv(ROOT / ".env")
    key = os.getenv("KOSIS_API_KEY")
    if not key:
        raise RuntimeError("Set KOSIS_API_KEY locally")
    try:
        response = requests.get(endpoint, params={**params, "apiKey": key, "format": "json"}, timeout=30)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        raise RuntimeError("KOSIS request failed; verify endpoint, parameters and key privately") from None
    if isinstance(data, dict) and ("err" in data or "errMsg" in data):
        raise RuntimeError("KOSIS returned an API error; inspect parameter definitions")
    return data



"""Inventory the verified KOSIS subtree. No credentials or real data in test fixtures."""

LIST_URL = "https://kosis.kr/openapi/statisticsList.do"

def list_children(parent_id):
    rows = fetch_json(LIST_URL, {
        "method": "getList", "vwCd": "MT_ZTITLE",
        "parentListId": parent_id, "jsonVD": "Y",
    })
    if not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows):
        raise ValueError("Unexpected KOSIS list response")
    if any("err" in r or "errMsg" in r for r in rows):
        raise ValueError("KOSIS list error")
    return rows

def inventory(root_id, fetch=list_children, max_nodes=500):
    if not root_id or not root_id.strip():
        raise ValueError("Verified subtree ID required")
    seen, tables = set(), {}
    queue = [root_id]
    while queue:
        node = queue.pop(0)
        if node in seen:
            continue
        if len(seen) >= max_nodes:
            raise RuntimeError("Traversal limit reached; inventory incomplete")
        seen.add(node)
        for row in fetch(node):
            org, tbl = row.get("ORG_ID"), row.get("TBL_ID")
            child = row.get("LIST_ID")
            if org and tbl:
                key = (str(org), str(tbl))
                name = row.get("TBL_NM")
                if not name:
                    raise ValueError("Missing table name")
                if key in tables and tables[key]["table_name"] != name:
                    raise ValueError("Conflicting names for table ID")
                tables[key] = {
                    "dataset_id": f"{key[0]}:{key[1]}",
                    "org_id": key[0], "table_id": key[1], "table_name": name,
                    "source_url": "https://kosis.kr/statHtml/statHtml.do?" +
                        urlencode({"orgId": key[0], "tblId": key[1]}),
                    "status": "listed_metadata_pending",
                }
            elif child and child != node:
                queue.append(str(child))
            else:
                raise ValueError("Unknown listing row; review API response")
    if not tables:
        raise ValueError("No tables found; verify subtree and access")
    return [tables[k] for k in sorted(tables)]

# Official KOSIS topic tree root per API guide (not a guessed subtree ID).
TARGET_PATH = ("기업경영", "중견기업 기본통계", "중견기업", "2015년 이후")

def _normalized(name):
    return "".join(str(name).split())

def discover_scope(fetch=list_children, root="A", path=TARGET_PATH):
    """Follow the exact approved topic path, never select ambiguous matches."""
    node = root
    evidence = []
    for segment in path:
        matches = [r for r in fetch(node)
                   if r.get("LIST_ID") and not r.get("TBL_ID")
                   and _normalized(r.get("LIST_NM", "")) == _normalized(segment)]
        if len(matches) != 1:
            raise ValueError(f"Expected one exact category: {segment}; found {len(matches)}")
        row = matches[0]
        node = str(row["LIST_ID"])
        evidence.append({"name": str(row["LIST_NM"]), "list_id": node})
    return node, evidence

"""Read-only audit of catalog completeness and approval readiness."""

METADATA_FIELDS = (
    "dataset_id",
    "org_id",
    "table_id",
    "table_name",
    "source_url",
    "domain",
    "population",
    "survey_type",
    "start_year",
    "end_year",
    "dimensions",
    "unit",
    "usage_rights",
)
CATALOG_FIELDS = METADATA_FIELDS + ("status",)


def _matching_kosis_url(row):
    parsed = urlparse(row["source_url"])
    query = parse_qs(parsed.query)
    return (
        parsed.scheme == "https"
        and parsed.hostname == "kosis.kr"
        and parsed.path == "/statHtml/statHtml.do"
        and query.get("orgId") == [row["org_id"]]
        and query.get("tblId") == [row["table_id"]]
    )


def audit_catalog(path=None):
    """Return a read-only completeness report; pending metadata is reported, not modified."""
    source = Path(path) if path is not None else ROOT / "data/metadata/catalog.csv"
    frame = pd.read_csv(source, dtype="string", keep_default_na=False)
    missing_columns = set(CATALOG_FIELDS) - set(frame.columns)
    if missing_columns:
        raise ValueError(f"Catalog columns missing: {', '.join(sorted(missing_columns))}")

    for column in CATALOG_FIELDS:
        frame[column] = frame[column].astype("string").fillna("").str.strip()

    missing_counts = {
        column: int(frame[column].eq("").sum()) for column in METADATA_FIELDS
    }
    domain_counts = {
        str(key) if key else "(blank)": int(value)
        for key, value in frame["domain"].value_counts(dropna=False).items()
    }
    status_counts = {
        str(key) if key else "(blank)": int(value)
        for key, value in frame["status"].value_counts(dropna=False).items()
    }
    rights_counts = {
        str(key) if key else "(blank)": int(value)
        for key, value in frame["usage_rights"].value_counts(dropna=False).items()
    }

    duplicate_ids = sorted(
        frame.loc[
            frame["dataset_id"].ne("") & frame["dataset_id"].duplicated(keep=False),
            "dataset_id",
        ].unique().tolist()
    )
    rows_with_issues = []
    eligible_count = 0
    approved_valid_count = 0
    approved_invalid_count = 0
    canonical_mismatch_ids = []
    invalid_url_ids = []
    invalid_year_ids = []
    unknown_domain_ids = []
    unapproved_rights_ids = []

    for row in frame.to_dict("records"):
        dataset_id = row["dataset_id"] or "(missing dataset_id)"
        issues = []
        if row["dataset_id"] in duplicate_ids:
            issues.append("duplicate_dataset_id")
        missing = [field for field in METADATA_FIELDS if not row[field]]
        if missing:
            issues.append("missing:" + ",".join(missing))
        if not row["status"]:
            issues.append("missing:status")
        if row["dataset_id"] != f'{row["org_id"]}:{row["table_id"]}':
            canonical_mismatch_ids.append(dataset_id)
            issues.append("canonical_id_mismatch")
        if not _matching_kosis_url(row):
            invalid_url_ids.append(dataset_id)
            issues.append("source_url_mismatch")
        try:
            start_year = int(row["start_year"])
            end_year = int(row["end_year"])
            valid_year = 2015 <= start_year <= end_year <= 2100
        except (TypeError, ValueError):
            valid_year = False
        if not valid_year:
            invalid_year_ids.append(dataset_id)
            issues.append("invalid_year_range")
        if row["domain"] not in DOMAIN_CODES:
            unknown_domain_ids.append(dataset_id)
            issues.append("unknown_domain")
        if row["usage_rights"] not in APPROVED_USAGE_RIGHTS:
            unapproved_rights_ids.append(dataset_id)
            issues.append("usage_rights_not_approved")

        eligible = not issues
        if eligible:
            eligible_count += 1
        approved = row["status"] == "approved_for_analysis"
        if approved and eligible:
            approved_valid_count += 1
        elif approved:
            approved_invalid_count += 1
        if issues:
            rows_with_issues.append(
                {"dataset_id": dataset_id, "issues": issues}
            )

    return {
        "total_rows": len(frame),
        "unique_dataset_ids": int(frame["dataset_id"].nunique()),
        "duplicate_dataset_ids": duplicate_ids,
        "missing_metadata_counts": missing_counts,
        "domain_counts": domain_counts,
        "status_counts": status_counts,
        "usage_rights_counts": rights_counts,
        "eligible_for_approval": eligible_count,
        "approved_and_valid": approved_valid_count,
        "approved_but_invalid": approved_invalid_count,
        "canonical_id_mismatches": canonical_mismatch_ids,
        "source_url_mismatches": invalid_url_ids,
        "invalid_year_ranges": invalid_year_ids,
        "unknown_domains": unknown_domain_ids,
        "unapproved_usage_rights": unapproved_rights_ids,
        "rows_with_issues": rows_with_issues,
    }
