"""Single-PC, six-role CSV data workspace and KOSIS intake register.

This module prepares folders and review metadata only. It never downloads or fabricates
KOSIS observations, edits catalog approval fields, or modifies source CSV files.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import tempfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import yaml

from src.config import ROOT
from src.data import require_lf_cells
from src.team import load_team_config

REGISTER_FIELDS = [
    "dataset_id", "org_id", "table_id", "table_name", "source_category",
    "proposed_area", "proposed_job_function", "proposed_member_slot",
    "assignment_confidence", "assignment_status", "period_displayed",
    "publisher_displayed", "survey_type_displayed", "dimensions_displayed",
    "metrics_displayed", "note_count", "note_summary", "source_url",
    "metadata_observed_date", "metadata_verification_scope", "transmission_date",
    "currentness_review_status", "latest_period_verified", "currentness_checked_at",
    "currentness_reviewer", "currentness_evidence_url", "currentness_review_notes",
    "catalog_domain_snapshot", "catalog_status_snapshot",
    "acquisition_status", "raw_relative_path", "raw_sha256",
    "raw_sha256_current", "raw_encoding", "raw_layout", "mapping_status", "mapping_relative_path",
    "candidate_status", "candidate_relative_path", "candidate_sha256",
    "unit_review_status", "population_review_status",
    "classification_review_status", "rights_review_status",
    "review_decision", "reviewer", "reviewed_at", "review_notes",
]


def read_csv_rows(path: str | Path) -> list[dict[str, str]]:
    source = Path(path)
    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"CSV header is missing: {source}")
        return list(reader)


def _unique_index(rows: list[dict[str, str]], key: str, label: str) -> dict[str, dict[str, str]]:
    indexed: dict[str, dict[str, str]] = {}
    for row in rows:
        value = (row.get(key) or "").strip()
        if not value:
            raise ValueError(f"{label} contains a blank {key}")
        if value in indexed:
            raise ValueError(f"{label} contains duplicate {key}: {value}")
        indexed[value] = row
    return indexed


def _matching_kosis_url(row: dict[str, str]) -> bool:
    parsed = urlparse(row.get("source_url", ""))
    query = parse_qs(parsed.query)
    return (
        parsed.scheme == "https"
        and parsed.hostname == "kosis.kr"
        and parsed.path == "/statHtml/statHtml.do"
        and query.get("orgId") == [row.get("org_id", "")]
        and query.get("tblId") == [row.get("table_id", "")]
    )


def _domain_folders(team: dict) -> dict[str, str]:
    return {
        member["proposed_area"]: f"{index:02}_{member['proposed_area']}"
        for index, member in enumerate(team["members"], start=1)
    }


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_path(root: Path, relative: str) -> Path:
    resolved_root = root.resolve()
    resolved = (root / relative).resolve()
    if not resolved.is_relative_to(resolved_root):
        raise ValueError(f"Workspace path escapes project root: {relative}")
    return resolved


CURRENTNESS_REVIEW_FIELDS = (
    "currentness_review_status", "latest_period_verified", "currentness_checked_at",
    "currentness_reviewer", "currentness_evidence_url", "currentness_review_notes",
)
CURRENTNESS_REVIEW_STATUSES = (
    "pending", "verified", "update_required", "unavailable", "discontinued"
)


def _validate_currentness_review(row: dict[str, str], label: str) -> str:
    status = (row.get("currentness_review_status") or "pending").strip()
    if status not in CURRENTNESS_REVIEW_STATUSES:
        raise ValueError(f"{label}: invalid currentness_review_status: {status}")
    if status == "pending":
        return status

    checked_at = (row.get("currentness_checked_at") or "").strip()
    reviewer = (row.get("currentness_reviewer") or "").strip()
    evidence_url = (row.get("currentness_evidence_url") or "").strip()
    missing = [name for name, value in (
        ("currentness_checked_at", checked_at),
        ("currentness_reviewer", reviewer),
        ("currentness_evidence_url", evidence_url),
    ) if not value]
    if missing:
        raise ValueError(f"{label}: currentness review requires {', '.join(missing)}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked_at):
        raise ValueError(f"{label}: currentness_checked_at must use YYYY-MM-DD")
    try:
        date.fromisoformat(checked_at)
    except ValueError:
        raise ValueError(f"{label}: currentness_checked_at must use YYYY-MM-DD") from None

    parsed = urlparse(evidence_url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme != "https" or not (host == "kosis.kr" or host.endswith(".kosis.kr")):
        raise ValueError(f"{label}: currentness_evidence_url must be an official HTTPS KOSIS URL")
    table_query = parse_qs(parsed.query)
    if (
        parsed.path != "/statHtml/statHtml.do"
        or table_query.get("orgId") != [row.get("org_id", "")]
        or table_query.get("tblId") != [row.get("table_id", "")]
    ):
        raise ValueError(f"{label}: currentness_evidence_url must identify this KOSIS table")
    if (
        status in {"verified", "update_required"}
        and not (row.get("latest_period_verified") or "").strip()
    ):
        raise ValueError(f"{label}: {status} requires latest_period_verified")
    return status


def build_acquisition_register(
    candidates_path: str | Path,
    review_path: str | Path,
    catalog_path: str | Path,
    output_path: str | Path,
    *,
    team_path: str | Path | None = None,
    expected_count: int = 137,
    overwrite: bool = False,
) -> dict:
    """Join the three existing metadata sources into a review-only intake queue."""
    output = Path(output_path)
    if output.exists() and not overwrite:
        raise FileExistsError(f"Refusing to overwrite existing acquisition register: {output}")

    candidates = read_csv_rows(candidates_path)
    reviews = read_csv_rows(review_path)
    catalog = read_csv_rows(catalog_path)
    candidate_by_id = _unique_index(candidates, "dataset_id", "Assignment candidates")
    review_by_id = _unique_index(reviews, "dataset_id", "KOSIS metadata review")
    catalog_by_id = _unique_index(catalog, "dataset_id", "Catalog")

    if any(len(rows) != expected_count for rows in (candidates, reviews, catalog)):
        raise ValueError(
            f"Expected {expected_count} rows in candidates, review and catalog; "
            f"found {len(candidates)}, {len(reviews)}, {len(catalog)}"
        )
    id_sets = (set(candidate_by_id), set(review_by_id), set(catalog_by_id))
    if not (id_sets[0] == id_sets[1] == id_sets[2]):
        raise ValueError("Candidate, review and catalog dataset_id sets do not match")

    team = load_team_config(team_path)
    folders = _domain_folders(team)
    members = {member["proposed_area"]: member for member in team["members"]}
    records = []

    for candidate in candidates:
        dataset_id = candidate["dataset_id"].strip()
        review = review_by_id[dataset_id]
        catalog_row = catalog_by_id[dataset_id]
        org_id = candidate.get("org_id", "").strip()
        table_id = candidate.get("table_id", "").strip()
        if dataset_id != f"{org_id}:{table_id}":
            raise ValueError(f"Non-canonical dataset_id: {dataset_id}")
        if not re.fullmatch(r"[A-Za-z0-9_:-]+", table_id):
            raise ValueError(f"Unsafe KOSIS table_id: {table_id}")

        for field in ("table_name", "source_url"):
            values = {
                (candidate.get(field) or "").strip(),
                (review.get(field) or "").strip(),
                (catalog_row.get(field) or "").strip(),
            }
            if len(values) != 1 or "" in values:
                raise ValueError(f"Candidate/review/catalog {field} mismatch: {dataset_id}")

        if not _matching_kosis_url(candidate):
            raise ValueError(f"KOSIS source URL does not match org_id/table_id: {dataset_id}")
        if candidate.get("review_status") != "candidate_requires_review":
            raise ValueError(f"Assignment candidate is not review-only: {dataset_id}")

        area = (candidate.get("proposed_area") or "").strip()
        if area not in members:
            raise ValueError(f"Unknown proposed analysis area: {dataset_id}")
        member = members[area]
        if review.get("proposed_area") != area:
            raise ValueError(f"Candidate/review proposed_area mismatch: {dataset_id}")
        if candidate.get("proposed_member_slot") != member["id"]:
            raise ValueError(f"Proposed member slot does not match config/team.json: {dataset_id}")
        if review.get("proposed_member_slot") != member["id"]:
            raise ValueError(f"Review member slot does not match config/team.json: {dataset_id}")

        currentness = {field: (review.get(field) or "") for field in CURRENTNESS_REVIEW_FIELDS}
        if not currentness["currentness_review_status"]:
            currentness["currentness_review_status"] = "pending"
        _validate_currentness_review(review, f"KOSIS review {dataset_id}")

        folder = folders[area]
        records.append({
            "dataset_id": dataset_id,
            "org_id": org_id,
            "table_id": table_id,
            "table_name": candidate["table_name"],
            "source_category": candidate.get("source_category", ""),
            "proposed_area": area,
            "proposed_job_function": member["job_function"],
            "proposed_member_slot": member["id"],
            "assignment_confidence": candidate.get("confidence", ""),
            "assignment_status": review.get("classification_review_status", "pending_team_review"),
            "period_displayed": review.get("period_displayed", "")
                or f"{candidate.get('start_year_displayed', '')}~{candidate.get('end_year_displayed', '')}",
            "publisher_displayed": review.get("publisher", ""),
            "survey_type_displayed": review.get("survey_type", ""),
            "dimensions_displayed": review.get("dimensions_displayed", ""),
            "metrics_displayed": review.get("metrics_displayed", ""),
            "note_count": review.get("note_count", ""),
            "note_summary": review.get("note_summary", ""),
            "source_url": candidate["source_url"],
            "metadata_observed_date": review.get("metadata_observed_date", ""),
            "metadata_verification_scope": review.get("metadata_verification_scope", ""),
            "transmission_date": review.get("transmission_date", ""),
            **currentness,
            "catalog_domain_snapshot": catalog_row.get("domain", ""),
            "catalog_status_snapshot": catalog_row.get("status", ""),
            "acquisition_status": "not_received",
            "raw_relative_path": f"data/original/{folder}/{table_id}/source.csv",
            "raw_sha256": "",
            "raw_encoding": "not_checked",
            "raw_layout": "not_checked",
            "mapping_status": "not_created",
            "mapping_relative_path": f"data/reference/{folder}/{table_id}.yaml",
            "candidate_status": "not_created",
            "candidate_relative_path": f".work/candidates/{table_id}_v001.csv",
            "candidate_sha256": "",
            "unit_review_status": review.get("unit_verification_status", "pending"),
            "population_review_status": review.get("population_verification_status", "pending"),
            "classification_review_status": review.get("classification_review_status", "pending_team_review"),
            "rights_review_status": review.get("rights_verification_status", "pending"),
            "review_decision": review.get("review_decision", "pending"),
            "reviewer": review.get("reviewer", ""),
            "reviewed_at": review.get("reviewed_at", ""),
            "review_notes": review.get("review_notes", ""),
        })

    output.parent.mkdir(parents=True, exist_ok=True)
    require_lf_cells(records)
    with output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=REGISTER_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)

    return {
        "candidate_rows": len(candidates),
        "review_rows": len(reviews),
        "catalog_rows": len(catalog),
        "register_rows": len(records),
        "unique_dataset_ids": len({row["dataset_id"] for row in records}),
        "proposed_area_counts": dict(Counter(row["proposed_area"] for row in records)),
        "raw_files_expected": len(records),
        "raw_files_received_at_setup": 0,
        "actual_observations_created": 0,
        "catalog_modified": False,
        "source_files_modified": False,
        "output_path": str(output),
    }


def _write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def initialize_data_workspace(root: str | Path = ROOT) -> dict:
    """Create six local raw-data folders and reference mapping folders, without overwriting."""
    project = Path(root).resolve()
    team = load_team_config(project / "config/team.json")
    folders = _domain_folders(team)
    created = []

    for member in team["members"]:
        folder = folders[member["proposed_area"]]
        raw_dir = project / "data/original" / folder
        reference_dir = project / "data/reference" / folder
        raw_dir.mkdir(parents=True, exist_ok=True)
        reference_dir.mkdir(parents=True, exist_ok=True)
        raw_readme = (
            f"# {folder} — {member['job_function']} 원본 데이터\n\n"
            "- 이 폴더는 해당 직무의 KOSIS 원본 CSV를 보관하는 로컬 전용 공간입니다.\n"
            "- 통계표별 위치: <table_id>/source.csv\n"
            "- 원본 파일은 수정·덮어쓰기하지 않습니다. 재다운로드는 별도 버전 파일로 보존합니다.\n"
            "- 원본 데이터는 Git에 커밋하지 않습니다. 실제 값은 담당 팀원이 공식 KOSIS에서 확보합니다.\n"
            "- 분류는 잠정 후보이며 팀 검토 전 담당 직무가 확정된 것은 아닙니다.\n"
        )
        reference_readme = (
            f"# {folder} — {member['job_function']} 매핑\n\n"
            "- 통계표별 YAML 매핑을 보관합니다.\n"
            "- python scripts/setup_data_workspace.py mapping-template --dataset-id <dataset_id> 로 생성합니다.\n"
            "- 원문 CSV의 헤더·단위·분류·모집단·결측 표기를 확인한 뒤 매핑을 직접 완성합니다.\n"
            "- 미확인 항목을 추측하지 말고 null/검토 대기로 남깁니다.\n"
        )
        if _write_if_missing(raw_dir / "README.md", raw_readme):
            created.append((raw_dir / "README.md").relative_to(project).as_posix())
        if _write_if_missing(reference_dir / "README.md", reference_readme):
            created.append((reference_dir / "README.md").relative_to(project).as_posix())

    template = (
        "# KOSIS table-specific mapping template\n"
        "# Copy only after inspecting the downloaded source CSV.\n"
        "# Replace every __REPLACE_AFTER_SOURCE_INSPECTION__ value with a real source column.\n"
        "# Move verified constants from mapping to constants only when the table definition supports it.\n"
        "dataset_id: \"__ORG_ID__:__TABLE_ID__\"\n"
        "source_metadata:\n"
        "  table_id: \"__TABLE_ID__\"\n"
        "  table_name: \"__VERIFY_FROM_KOSIS__\"\n"
        "  source_url: \"__VERIFY_FROM_KOSIS__\"\n"
        "encoding: utf-8-sig\n"
        "layout: flat\n"
        "delimiter: \",\"\n"
        "header_rows: 1\n"
        "id_columns: []\n"
        "year_columns: {}\n"
        "mapping:\n"
        "  year: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  population_code: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  classification_version: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  grain: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  dimension_key: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  metric_code: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  unit: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "  value: __REPLACE_AFTER_SOURCE_INSPECTION__\n"
        "constants:\n"
        "  table_id: \"__TABLE_ID__\"\n"
        "missing_codes: {}\n"
    )
    if _write_if_missing(project / "data/reference/mapping.template.yaml", template):
        created.append("data/reference/mapping.template.yaml")

    candidates = project / "data/metadata/domain_assignment_candidates.csv"
    reviews = project / "data/metadata/kosis_domain_review_register.csv"
    catalog = project / "data/metadata/catalog.csv"
    register = project / "data/metadata/kosis_acquisition_register.csv"
    register_result = None
    if not register.exists():
        register_result = build_acquisition_register(
            candidates, reviews, catalog, register, team_path=project / "config/team.json"
        )
        created.append("data/metadata/kosis_acquisition_register.csv")

    (project / ".work/candidates").mkdir(parents=True, exist_ok=True)
    (project / "data/processed").mkdir(parents=True, exist_ok=True)
    return {
        "created_paths": created,
        "existing_register_preserved": register_result is None,
        "register_result": register_result,
        "role_workspaces": len(team["members"]),
        "raw_data_downloaded": False,
        "actual_observations_created": False,
    }


def create_mapping_template(
    dataset_id: str,
    *,
    root: str | Path = ROOT,
    register_path: str | Path | None = None,
) -> Path:
    """Create one unfilled mapping file for a selected table; never overwrite."""
    project = Path(root).resolve()
    register_file = Path(register_path) if register_path else project / "data/metadata/kosis_acquisition_register.csv"
    rows = read_csv_rows(register_file)
    matches = [row for row in rows if row.get("dataset_id") == dataset_id]
    if len(matches) != 1:
        raise ValueError(f"Expected one acquisition-register row for {dataset_id}; found {len(matches)}")
    row = matches[0]
    table_id = row["table_id"]
    if not re.fullmatch(r"[A-Za-z0-9_:-]+", table_id):
        raise ValueError(f"Unsafe KOSIS table_id: {table_id}")

    target = _safe_path(project, row["mapping_relative_path"])
    if target.exists():
        raise FileExistsError(f"Refusing to overwrite existing mapping: {target}")

    raw_path = _safe_path(project, row["raw_relative_path"])
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    target.parent.mkdir(parents=True, exist_ok=True)

    document = {
        "dataset_id": dataset_id,
        "source_metadata": {
            "table_id": table_id,
            "table_name": row["table_name"],
            "source_url": row["source_url"],
            "proposed_area_only": row["proposed_area"],
            "period_displayed_not_verified": row["period_displayed"],
        },
        "encoding": "utf-8-sig",
        "layout": "flat",
        "delimiter": ",",
        "header_rows": 1,
        "id_columns": [],
        "year_columns": {},
        "mapping": {
            "year": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "population_code": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "classification_version": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "grain": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "dimension_key": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "metric_code": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "unit": "__REPLACE_AFTER_SOURCE_INSPECTION__",
            "value": "__REPLACE_AFTER_SOURCE_INSPECTION__",
        },
        "constants": {"table_id": table_id},
        "missing_codes": {},
    }
    header = (
        "# Candidate mapping only. Inspect source.csv and the official KOSIS table first.\n"
        "# Do not run prepare_data.py until every placeholder and metadata constant is reviewed.\n"
        "# For annual-wide exports, set layout=annual_wide and define header_rows/id_columns/year_columns.\n"
    )
    target.write_text(
        header + yaml.safe_dump(document, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return target


def _evidence_matches(evidence, row, project, raw_path, mapping_path, candidate_path):
    if not raw_path.is_file() or not mapping_path.is_file():
        return False
    raw_digest = _sha256_file(raw_path)
    if row.get("raw_sha256") and row["raw_sha256"] != raw_digest:
        return False
    if (
        evidence.get("source_path") != raw_path.relative_to(project).as_posix()
        or evidence.get("mapping_path") != mapping_path.relative_to(project).as_posix()
        or evidence.get("source_sha256") != raw_digest
        or evidence.get("mapping_sha256") != _sha256_file(mapping_path)
        or evidence.get("status") != "candidate_requires_review"
        or type(evidence.get("rows")) is not int
    ):
        return False
    from src.backup_restore import csv_profile
    return csv_profile(candidate_path.read_bytes(), str(candidate_path))["rows"] == evidence["rows"]


def refresh_acquisition_register(
    root: str | Path = ROOT, *, dataset_id: str | None = None, all_local: bool = False,
) -> dict:
    """Refresh only a selected local dataset, or an explicitly complete local workspace."""
    if (dataset_id is None) == (not all_local):
        raise ValueError("Select exactly one refresh scope: dataset_id or all_local")
    project = Path(root).resolve()
    register_path = project / "data/metadata/kosis_acquisition_register.csv"
    original_bytes = register_path.read_bytes()
    rows = read_csv_rows(register_path)
    indexed = _unique_index(rows, "dataset_id", "Acquisition register")
    if dataset_id is not None and dataset_id not in indexed:
        raise ValueError(f"Unknown dataset_id: {dataset_id}")
    selected_rows = rows if all_local else [indexed[dataset_id]]
    counts = Counter()

    for row in selected_rows:
        for field in CURRENTNESS_REVIEW_FIELDS:
            row.setdefault(field, "")
        if not row.get("currentness_review_status"):
            row["currentness_review_status"] = "pending"
        _validate_currentness_review(row, f"Acquisition register {row.get('dataset_id', '')}")
        raw_path = _safe_path(project, row["raw_relative_path"])
        mapping_path = _safe_path(project, row["mapping_relative_path"])
        candidate_path = _safe_path(project, row["candidate_relative_path"])
        evidence_path = candidate_path.with_suffix(".json")

        if raw_path.is_file():
            digest = _sha256_file(raw_path)
            row["raw_sha256_current"] = digest
            if not row.get("raw_sha256"):
                row["raw_sha256"] = digest
            row["acquisition_status"] = "received" if row["raw_sha256"] == digest else "changed_after_receipt"
            counts["raw_received"] += 1
            if row["acquisition_status"] == "changed_after_receipt":
                counts["raw_changed"] += 1
        elif row.get("raw_sha256") or row.get("acquisition_status") == "received":
            row["raw_sha256_current"] = ""
            row["acquisition_status"] = "missing_after_receipt"
            counts["raw_missing_after_receipt"] += 1
        else:
            row["acquisition_status"] = "not_received"
            counts["raw_not_received"] += 1

        if mapping_path.is_file():
            row["mapping_status"] = "created"
            counts["mapping_created"] += 1
        elif row.get("mapping_status") == "created":
            row["mapping_status"] = "missing_after_creation"
            counts["mapping_missing_after_creation"] += 1
        else:
            row["mapping_status"] = "not_created"
            counts["mapping_not_created"] += 1

        csv_exists = candidate_path.is_file()
        evidence_exists = evidence_path.is_file()
        if csv_exists and evidence_exists:
            try:
                evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
                digest = _sha256_file(candidate_path)
                valid = (
                    evidence.get("dataset_id") == row["dataset_id"]
                    and evidence.get("output_sha256") == digest
                    and _evidence_matches(evidence, row, project, raw_path, mapping_path, candidate_path)
                )
            except (OSError, ValueError, TypeError, AttributeError):
                valid = False
                digest = ""
            if valid:
                row["candidate_status"] = "generated_valid"
                row["candidate_sha256"] = digest
                counts["candidate_valid"] += 1
            else:
                row["candidate_status"] = "invalid_or_incomplete"
                counts["candidate_invalid"] += 1
        elif csv_exists or evidence_exists:
            row["candidate_status"] = "invalid_or_incomplete"
            counts["candidate_invalid"] += 1
        elif row.get("candidate_sha256") or row.get("candidate_status") == "generated_valid":
            row["candidate_status"] = "missing_after_generation"
            counts["candidate_missing_after_generation"] += 1
        else:
            row["candidate_status"] = "not_created"
            counts["candidate_not_created"] += 1

    require_lf_cells(rows)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8-sig",
            newline="",
            dir=register_path.parent,
            prefix=".kosis_acquisition_register_",
            suffix=".tmp",
            delete=False,
        ) as handle:
            temporary_path = Path(handle.name)
            writer = csv.DictWriter(handle, fieldnames=REGISTER_FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        if register_path.read_bytes() != original_bytes:
            raise RuntimeError("Acquisition register changed during refresh; retry after review")
        os.replace(temporary_path, register_path)
    finally:
        if temporary_path and temporary_path.exists():
            temporary_path.unlink()

    return {
        "rows_refreshed": len(selected_rows),
        "rows_preserved": len(rows) - len(selected_rows),
        "scope": "all_local" if all_local else dataset_id,
        "counts": dict(counts),
        "review_fields_preserved": True,
        "catalog_modified": False,
        "raw_files_modified": False,
    }


def workspace_status(root: str | Path = ROOT) -> dict:
    """Read-only live status derived from the register and local file presence."""
    project = Path(root).resolve()
    register_path = project / "data/metadata/kosis_acquisition_register.csv"
    rows = read_csv_rows(register_path)
    currentness_counts = Counter(
        _validate_currentness_review(row, f"Acquisition register {row.get('dataset_id', '')}")
        for row in rows
    )
    catalog = _unique_index(read_csv_rows(project / "data/metadata/catalog.csv"), "dataset_id", "Catalog")
    from src.repository import approved_catalog

    try:
        approved_frame = approved_catalog(path=project / "data/metadata/catalog.csv")
        approved_ids = set(approved_frame["dataset_id"].astype(str))
    except (OSError, ValueError):
        approved_ids = set()
    manifest_rows = read_csv_rows(project / "data/metadata/manifest.csv")
    manifest_by_id: dict[str, list[dict[str, str]]] = defaultdict(list)
    for manifest_row in manifest_rows:
        if manifest_row.get("dataset_id"):
            manifest_by_id[manifest_row["dataset_id"]].append(manifest_row)
    processed_root = (project / "data/processed").resolve()

    enriched = []
    by_area: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        raw_path = _safe_path(project, row["raw_relative_path"])
        mapping_path = _safe_path(project, row["mapping_relative_path"])
        candidate_path = _safe_path(project, row["candidate_relative_path"])
        evidence_path = candidate_path.with_suffix(".json")
        raw_exists = raw_path.is_file()
        mapping_exists = mapping_path.is_file()
        candidate_exists = candidate_path.is_file()
        evidence_exists = evidence_path.is_file()
        pair_valid = False
        if candidate_exists and evidence_exists:
            try:
                evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
                pair_valid = (
                    evidence.get("dataset_id") == row["dataset_id"]
                    and evidence.get("output_sha256") == _sha256_file(candidate_path)
                    and _evidence_matches(evidence, row, project, raw_path, mapping_path, candidate_path)
                )
            except (OSError, ValueError, TypeError, AttributeError):
                pair_valid = False

        catalog_row = catalog.get(row["dataset_id"], {})
        approved = False
        manifest_matches = manifest_by_id.get(row["dataset_id"], [])
        if row["dataset_id"] in approved_ids and len(manifest_matches) == 1:
            manifest_row = manifest_matches[0]
            try:
                processed_path = _safe_path(project, manifest_row.get("path", ""))
                approved = (
                    processed_path.is_relative_to(processed_root)
                    and processed_path.suffix.lower() == ".csv"
                    and processed_path.is_file()
                    and manifest_row.get("source_url") == catalog_row.get("source_url")
                    and manifest_row.get("sha256") == _sha256_file(processed_path)
                )
            except (OSError, ValueError):
                approved = False
        item = {
            **row,
            "raw_file_exists": raw_exists,
            "raw_sha256_live": _sha256_file(raw_path) if raw_exists else "",
            "mapping_exists": mapping_exists,
            "candidate_csv_exists": candidate_exists,
            "candidate_evidence_exists": evidence_exists,
            "candidate_pair_valid": pair_valid,
            "approved_for_analysis": approved,
        }
        enriched.append(item)
        by_area[row["proposed_area"]].append(item)

    area_summary = []
    team = load_team_config(project / "config/team.json")
    for member in team["members"]:
        area = member["proposed_area"]
        items = by_area.get(area, [])
        if not items:
            continue
        area_summary.append({
            "proposed_area": area,
            "job_function": member["job_function"],
            "table_candidates": len(items),
            "raw_files_received": sum(item["raw_file_exists"] for item in items),
            "mapping_templates_created": sum(item["mapping_exists"] for item in items),
            "valid_candidate_pairs": sum(item["candidate_pair_valid"] for item in items),
            "approved_datasets": sum(item["approved_for_analysis"] for item in items),
        })

    return {
        "total_candidates": len(enriched),
        "unique_dataset_ids": len({item["dataset_id"] for item in enriched}),
        "raw_files_received": sum(item["raw_file_exists"] for item in enriched),
        "mapping_templates_created": sum(item["mapping_exists"] for item in enriched),
        "candidate_csvs_present": sum(item["candidate_csv_exists"] for item in enriched),
        "valid_candidate_pairs": sum(item["candidate_pair_valid"] for item in enriched),
        "approved_datasets": sum(item["approved_for_analysis"] for item in enriched),
        "currentness_review_counts": {
            status: currentness_counts.get(status, 0) for status in CURRENTNESS_REVIEW_STATUSES
        },
        "actual_observations_created_by_setup": 0,
        "areas": area_summary,
        "records": enriched,
    }


def inspect_source(
    dataset_id: str,
    *,
    root: str | Path = ROOT,
    encoding: str = "utf-8-sig",
    delimiter: str = ",",
    header_rows: int = 1,
    sample_rows: int = 5,
) -> dict:
    """Read-only preview of a selected raw CSV; never infers semantic mappings."""
    if type(header_rows) is not int or not 1 <= header_rows <= 5:
        raise ValueError("header_rows must be between 1 and 5")
    if type(sample_rows) is not int or not 1 <= sample_rows <= 20:
        raise ValueError("sample_rows must be between 1 and 20")
    if delimiter not in (",", "\t", ";"):
        raise ValueError("delimiter must be comma, tab or semicolon")

    project = Path(root).resolve()
    rows = read_csv_rows(project / "data/metadata/kosis_acquisition_register.csv")
    matches = [row for row in rows if row.get("dataset_id") == dataset_id]
    if len(matches) != 1:
        raise ValueError(f"Expected one acquisition-register row for {dataset_id}; found {len(matches)}")
    source = _safe_path(project, matches[0]["raw_relative_path"])
    if not source.is_file():
        raise FileNotFoundError(f"Raw source CSV not found: {source}")

    with source.open("r", encoding=encoding, newline="") as handle:
        reader = csv.reader(handle, delimiter=delimiter)
        headers = [next(reader, None) for _ in range(header_rows)]
        if any(header is None for header in headers):
            raise ValueError("One or more requested header rows are missing")
        width = len(headers[0])
        if width == 0 or any(len(header) != width for header in headers):
            raise ValueError("Header rows have inconsistent column counts")
        columns = [
            " | ".join(part.strip() for part in (header[index] for header in headers))
            for index in range(width)
        ]
        if any(not column.replace("|", "").strip() for column in columns) or len(set(columns)) != width:
            raise ValueError("Blank source column name; inspect the original export")
        samples = []
        for row in reader:
            if len(row) != width:
                raise ValueError("Source rows have inconsistent column counts")
            samples.append(row)
            if len(samples) >= sample_rows:
                break

    return {
        "dataset_id": dataset_id,
        "source_path": source.relative_to(project).as_posix(),
        "encoding": encoding,
        "delimiter": "\\t" if delimiter == "\t" else delimiter,
        "header_rows": header_rows,
        "columns": columns,
        "sample_rows": samples,
        "mapping_inferred": False,
        "source_modified": False,
    }
