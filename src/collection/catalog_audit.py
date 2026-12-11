"""Read-only audit of catalog completeness and approval readiness."""
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pandas as pd

from src.common.paths import ROOT
from src.common.reviewed_query import APPROVED_USAGE_RIGHTS, DOMAIN_CODES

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
