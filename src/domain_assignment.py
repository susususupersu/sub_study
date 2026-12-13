"""Evidence-traceable six-role classification candidates for the 137 KOSIS tables."""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from src.data import require_lf_cells
from src.team import load_team_config

REQUIRED_SOURCE_FIELDS = {
    "dataset_id",
    "org_id",
    "table_id",
    "category_id",
    "category",
    "table_name",
    "start_year_displayed",
    "end_year_displayed",
    "table_icon",
    "suggested_domain",
    "source_url",
    "observed_date",
}

OUTPUT_FIELDS = [
    "dataset_id",
    "org_id",
    "table_id",
    "source_category_id",
    "source_category",
    "table_name",
    "start_year_displayed",
    "end_year_displayed",
    "table_icon",
    "source_suggested_domain",
    "proposed_area",
    "proposed_job_function",
    "proposed_member_slot",
    "assignment_rule",
    "confidence",
    "review_status",
    "source_url",
    "observed_date",
]

CATEGORY_RULES = {
    "중견기업 기본현황": ("structure", "basic_profile_company_structure", "medium"),
    "인재확보": ("employment", "talent_and_employment", "medium"),
    "기술혁신": ("innovation", "technology_innovation_rd_ip", "medium"),
    "신사업 추진": ("innovation", "new_business_planning", "medium"),
    "투자현황": ("innovation", "investment_as_strategic_planning", "medium_low"),
    "금융 및 자금조달": ("finance", "financing_and_funding", "medium"),
    "국제화 추진": ("market", "international_market_expansion", "medium"),
    "기업의 사회적 책임": ("management", "corporate_responsibility_management", "medium_low"),
    "중견기업 진입 및 성장": ("structure", "ma_and_corporate_structure", "medium"),
}

CATEGORY_COUNTS_EXPECTED = {
    "중견기업 기본현황": 11,
    "인재확보": 19,
    "기술혁신": 22,
    "신사업 추진": 12,
    "투자현황": 7,
    "금융 및 자금조달": 10,
    "국제화 추진": 27,
    "수·위탁 거래 및 동반 성장": 9,
    "기업의 사회적 책임": 5,
    "중견기업 진입 및 성장": 3,
    "기타": 12,
}


def classify_inventory_row(row: dict[str, str]) -> tuple[str, str, str]:
    """Return (domain, rule, confidence) without changing the source row."""
    category = (row.get("category") or "").strip()
    title = (row.get("table_name") or "").strip()

    if not category or not title:
        raise ValueError("Source category and table_name are required")

    if category == "중견기업 기본현황" and "매출액, 영업이익, 자산 및 부채" in title:
        return "finance", "basic_profile_financial_performance", "medium_low"

    if category == "수·위탁 거래 및 동반 성장":
        if "결제기간" in title or "결제수단" in title:
            return "finance", "supplier_payment_terms_and_methods", "medium_low"
        return "management", "supplier_relationship_and_operations", "medium_low"

    if category == "기타":
        if "가업승계" in title or "중소기업 회귀" in title:
            return "structure", "other_corporate_status_and_succession", "medium_low"
        if "ESG" in title:
            return "management", "other_esg_management", "medium_low"
        if "지원정책" in title or "가장 큰 경영 애로사항" in title:
            return "management", "other_management_environment_and_policy", "medium_low"
        raise ValueError(f"Unclassified table in 기타 category: {title}")

    rule = CATEGORY_RULES.get(category)
    if rule is None:
        raise ValueError(f"Unrecognized KOSIS category: {category}")
    return rule


def _validate_source_row(row: dict[str, str]) -> None:
    missing = sorted(field for field in REQUIRED_SOURCE_FIELDS if not (row.get(field) or "").strip())
    if missing:
        raise ValueError(f"Inventory row is missing required fields: {', '.join(missing)}")

    if row["dataset_id"] != f'{row["org_id"]}:{row["table_id"]}':
        raise ValueError(f'Non-canonical dataset_id: {row["dataset_id"]}')

    parsed = urlparse(row["source_url"])
    query = parse_qs(parsed.query)
    if (
        parsed.scheme != "https"
        or parsed.hostname != "kosis.kr"
        or parsed.path != "/statHtml/statHtml.do"
        or query.get("orgId") != [row["org_id"]]
        or query.get("tblId") != [row["table_id"]]
    ):
        raise ValueError(f'KOSIS source URL does not match row identity: {row["dataset_id"]}')


def build_domain_candidates(
    inventory_path: str | Path,
    output_path: str | Path,
    *,
    team_config_path: str | Path | None = None,
    catalog_path: str | Path | None = None,
    expected_count: int = 137,
    overwrite: bool = False,
) -> dict:
    """Build a separate candidate CSV; never mutates inventory or catalog."""
    inventory_path = Path(inventory_path)
    output_path = Path(output_path)

    if output_path.exists() and not overwrite:
        raise FileExistsError(f"Refusing to overwrite existing candidate file: {output_path}")

    team = load_team_config(team_config_path)
    member_by_domain = {
        member["proposed_area"]: member
        for member in team["members"]
    }
    if set(member_by_domain) != {
        "structure", "management", "employment", "innovation", "market", "finance"
    }:
        raise ValueError("Team config does not define the six canonical analysis domains")

    with inventory_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not REQUIRED_SOURCE_FIELDS.issubset(reader.fieldnames):
            missing = sorted(REQUIRED_SOURCE_FIELDS - set(reader.fieldnames or []))
            raise ValueError(f"Inventory schema is missing fields: {', '.join(missing)}")
        source_rows = list(reader)

    if len(source_rows) != expected_count:
        raise ValueError(f"Expected {expected_count} inventory rows, found {len(source_rows)}")

    if catalog_path is not None:
        with Path(catalog_path).open("r", encoding="utf-8-sig", newline="") as handle:
            catalog_reader = csv.DictReader(handle)
            catalog_rows = list(catalog_reader)
            catalog_fields = set(catalog_reader.fieldnames or [])
        required_catalog_fields = {"dataset_id", "org_id", "table_id", "table_name", "source_url"}
        if not required_catalog_fields.issubset(catalog_fields):
            missing = sorted(required_catalog_fields - catalog_fields)
            raise ValueError(f"Catalog schema is missing fields: {', '.join(missing)}")
        inventory_by_id = {row["dataset_id"].strip(): row for row in source_rows}
        catalog_by_id = {row["dataset_id"].strip(): row for row in catalog_rows}
        if len(catalog_by_id) != len(catalog_rows) or set(inventory_by_id) != set(catalog_by_id):
            raise ValueError("Catalog and web inventory dataset_id sets do not match")
        for dataset_id, source_row in inventory_by_id.items():
            catalog_row = catalog_by_id[dataset_id]
            for field in ("org_id", "table_id", "table_name", "source_url"):
                if (source_row.get(field) or "").strip() != (catalog_row.get(field) or "").strip():
                    raise ValueError(f"Catalog/web inventory mismatch for {dataset_id}: {field}")

    dataset_ids = [row.get("dataset_id", "").strip() for row in source_rows]
    if any(not dataset_id for dataset_id in dataset_ids) or len(set(dataset_ids)) != len(dataset_ids):
        raise ValueError("Inventory contains blank or duplicate dataset_id values")

    category_counts = Counter()
    candidates = []
    for row in source_rows:
        _validate_source_row(row)
        category = row["category"].strip()
        category_counts[category] += 1
        domain, rule, confidence = classify_inventory_row(row)
        member = member_by_domain[domain]
        candidates.append({
            "dataset_id": row["dataset_id"].strip(),
            "org_id": row["org_id"].strip(),
            "table_id": row["table_id"].strip(),
            "source_category_id": row["category_id"].strip(),
            "source_category": category,
            "table_name": row["table_name"].strip(),
            "start_year_displayed": row["start_year_displayed"].strip(),
            "end_year_displayed": row["end_year_displayed"].strip(),
            "table_icon": row["table_icon"].strip(),
            "source_suggested_domain": row["suggested_domain"].strip(),
            "proposed_area": domain,
            "proposed_job_function": member["job_function"],
            "proposed_member_slot": member["id"],
            "assignment_rule": rule,
            "confidence": confidence,
            "review_status": "candidate_requires_review",
            "source_url": row["source_url"].strip(),
            "observed_date": row["observed_date"].strip(),
        })

    if expected_count == 137 and dict(category_counts) != CATEGORY_COUNTS_EXPECTED:
        raise ValueError(
            "KOSIS category counts differ from the reviewed 11-category inventory: "
            f"{dict(category_counts)}"
        )

    domain_counts = Counter(row["proposed_area"] for row in candidates)
    if sum(domain_counts.values()) != expected_count:
        raise ValueError("Candidate assignments do not preserve the expected row count")
    if expected_count == 137 and set(domain_counts) != set(member_by_domain):
        raise ValueError("The 137-table candidate set does not cover all six domains")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    require_lf_cells(candidates)
    with output_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(candidates)

    return {
        "source_rows": len(source_rows),
        "candidate_rows": len(candidates),
        "category_counts": dict(category_counts),
        "domain_counts": dict(domain_counts),
        "review_status": "candidate_requires_review",
        "catalog_modified": False,
        "inventory_modified": False,
        "output_path": str(output_path),
    }
