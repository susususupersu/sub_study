"""Join KOSIS detail metadata to six-role candidates without approving anything."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.data import require_lf_cells  # noqa: E402

OUTPUT_FIELDS = [
    "dataset_id", "org_id", "table_id", "source_category", "table_name",
    "proposed_area", "proposed_job_function", "proposed_member_slot",
    "assignment_rule", "confidence", "classification_review_status",
    "publisher", "period_displayed", "transmission_date",
    "dimensions_displayed", "metrics_displayed", "survey_type",
    "weight_note_flag", "multiple_response_note_flag",
    "target_population_note_flag", "note_count", "note_summary",
    "source_url", "metadata_endpoint", "metadata_observed_date",
    "metadata_verification_scope", "currentness_review_status", "latest_period_verified",
    "currentness_checked_at", "currentness_reviewer", "currentness_evidence_url",
    "currentness_review_notes", "unit_verification_status",
    "population_verification_status", "rights_verification_status",
    "reviewer", "reviewed_at", "review_decision", "review_notes",
]


def read_csv(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"CSV header is missing: {path}")
        return list(reader)


def build_review_register(
    candidates_path: str | Path,
    basic_path: str | Path,
    remaining_path: str | Path,
    output_path: str | Path,
    *,
    expected_count: int = 137,
    overwrite: bool = False,
) -> dict:
    output = Path(output_path)
    if output.exists() and not overwrite:
        raise FileExistsError(f"Refusing to overwrite existing review register: {output}")

    candidates = read_csv(candidates_path)
    basic = read_csv(basic_path)
    remaining = read_csv(remaining_path)

    candidate_by_id = {row["table_id"].strip(): row for row in candidates}
    if len(candidate_by_id) != len(candidates):
        raise ValueError("Candidate file contains duplicate or blank table_id values")

    detail_rows = basic + remaining
    previous_review_state = {}
    if output.exists() and overwrite:
        previous_rows = read_csv(output)
        preserve_fields = (
            "classification_review_status", "unit_verification_status",
            "population_verification_status", "rights_verification_status",
            "reviewer", "reviewed_at", "review_decision", "review_notes",
            "currentness_review_status", "latest_period_verified",
            "currentness_checked_at", "currentness_reviewer",
            "currentness_evidence_url", "currentness_review_notes",
        )
        for previous in previous_rows:
            previous_id = (previous.get("table_id") or "").strip()
            if not previous_id or previous_id in previous_review_state:
                raise ValueError("Existing review register contains duplicate or blank table_id")
            previous_review_state[previous_id] = {
                field: previous.get(field, "") for field in preserve_fields
            }
        if set(previous_review_state) != set(candidate_by_id):
            raise ValueError(
                "Existing review register IDs differ; refusing to drop manual review records"
            )
    detail_by_id = {row["table_id"].strip(): row for row in detail_rows}
    if len(detail_by_id) != len(detail_rows):
        raise ValueError("KOSIS detail evidence contains duplicate or blank table_id values")

    if len(candidates) != expected_count or len(detail_rows) != expected_count:
        raise ValueError(
            f"Expected {expected_count} candidates and detail rows; "
            f"found {len(candidates)} and {len(detail_rows)}"
        )
    if set(candidate_by_id) != set(detail_by_id):
        missing = sorted(set(candidate_by_id) - set(detail_by_id))
        extra = sorted(set(detail_by_id) - set(candidate_by_id))
        raise ValueError(f"Candidate/detail ID mismatch; missing={missing}, extra={extra}")

    register = []
    for table_id, candidate in candidate_by_id.items():
        detail = detail_by_id[table_id]
        for field in ("table_name", "source_url"):
            if (candidate.get(field) or "").strip() != (detail.get(field) or "").strip():
                raise ValueError(f"Candidate/detail {field} mismatch: {table_id}")
        endpoint = (detail.get("metadata_endpoint") or "").strip()
        if endpoint != "https://kosis.kr/statisticsList/selectStatisticsInfo.do":
            raise ValueError(f"Unexpected metadata endpoint: {table_id}")
        if (candidate.get("review_status") or "") != "candidate_requires_review":
            raise ValueError(f"Candidate is not review-only: {table_id}")

        is_basic = "metrics_displayed" in detail
        metrics = detail.get("metrics_displayed") if is_basic else detail.get("metrics_preview")
        previous = previous_review_state.get(table_id, {})
        register.append({
            "dataset_id": candidate["dataset_id"],
            "org_id": candidate["org_id"],
            "table_id": table_id,
            "source_category": candidate["source_category"],
            "table_name": candidate["table_name"],
            "proposed_area": candidate["proposed_area"],
            "proposed_job_function": candidate["proposed_job_function"],
            "proposed_member_slot": candidate["proposed_member_slot"],
            "assignment_rule": candidate["assignment_rule"],
            "confidence": candidate["confidence"],
            "classification_review_status": (
                previous.get("classification_review_status") or "pending_team_review"
            ),
            "publisher": detail.get("publisher", ""),
            "period_displayed": detail.get("period_displayed", ""),
            "transmission_date": detail.get("transmission_date", ""),
            "dimensions_displayed": detail.get("dimensions_displayed", ""),
            "metrics_displayed": metrics or "",
            "survey_type": detail.get("survey_type", ""),
            "weight_note_flag": detail.get("weight_note_flag", "not_recorded"),
            "multiple_response_note_flag": detail.get("multiple_response_note_flag", "not_recorded"),
            "target_population_note_flag": detail.get("target_population_note_flag", "not_recorded"),
            "note_count": detail.get("note_count", ""),
            "note_summary": detail.get("note_summary", ""),
            "source_url": candidate["source_url"],
            "metadata_endpoint": endpoint,
            "metadata_observed_date": detail.get("observed_date", ""),
            "metadata_verification_scope": detail.get("verification_scope", ""),
            "currentness_review_status": previous.get("currentness_review_status") or "pending",
            "latest_period_verified": previous.get("latest_period_verified", ""),
            "currentness_checked_at": previous.get("currentness_checked_at", ""),
            "currentness_reviewer": previous.get("currentness_reviewer", ""),
            "currentness_evidence_url": previous.get("currentness_evidence_url", ""),
            "currentness_review_notes": previous.get("currentness_review_notes", ""),
            "unit_verification_status": previous.get("unit_verification_status") or "pending",
            "population_verification_status": (
                previous.get("population_verification_status") or "pending"
            ),
            "rights_verification_status": previous.get("rights_verification_status") or "pending",
            "reviewer": previous.get("reviewer", ""),
            "reviewed_at": previous.get("reviewed_at", ""),
            "review_decision": previous.get("review_decision") or "pending",
            "review_notes": previous.get("review_notes", ""),
        })

    output.parent.mkdir(parents=True, exist_ok=True)
    require_lf_cells(register)
    with output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(register)

    return {
        "candidate_rows": len(candidates),
        "detail_rows": len(detail_rows),
        "review_register_rows": len(register),
        "unique_table_ids": len({row["table_id"] for row in register}),
        "review_decision_counts": dict(
            Counter(row["review_decision"] for row in register)
        ),
        "unit_verification_pending": sum(
            row["unit_verification_status"] == "pending" for row in register
        ),
        "population_verification_pending": sum(
            row["population_verification_status"] == "pending" for row in register
        ),
        "rights_verification_pending": sum(
            row["rights_verification_status"] == "pending" for row in register
        ),
        "currentness_review_pending": sum(
            row["currentness_review_status"] == "pending" for row in register
        ),
        "catalog_modified": False,
        "inventory_modified": False,
        "output_path": str(output),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", type=Path, default=ROOT / "data/metadata/domain_assignment_candidates.csv")
    parser.add_argument("--basic", type=Path, default=ROOT / "data/metadata/kosis_basic_metadata_review.csv")
    parser.add_argument("--remaining", type=Path, default=ROOT / "data/metadata/kosis_remaining_metadata_review.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "data/metadata/kosis_domain_review_register.csv")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    result = build_review_register(
        args.candidates, args.basic, args.remaining, args.output,
        overwrite=args.overwrite,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
