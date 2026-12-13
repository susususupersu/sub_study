import csv
import hashlib
import json
import shutil
from pathlib import Path

import pytest
import yaml

from src.data_workspace import (
    build_acquisition_register,
    create_mapping_template,
    inspect_source,
    refresh_acquisition_register,
    workspace_status,
)
from src.config import ROOT


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def fixtures():
    candidates = []
    reviews = []
    catalog = []
    for table_id, area, member, title in (
        ("T_STRUCTURE", "structure", "member_01", "기업 현황"),
        ("T_MANAGEMENT", "management", "member_02", "경영 활동"),
    ):
        dataset_id = f"115:{table_id}"
        url = f"https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId={table_id}"
        candidates.append({
            "dataset_id": dataset_id,
            "org_id": "115",
            "table_id": table_id,
            "source_category": "중견기업 기본현황",
            "table_name": title,
            "start_year_displayed": "2020",
            "end_year_displayed": "2024",
            "proposed_area": area,
            "proposed_job_function": "경영기획" if member == "member_01" else "경영관리",
            "proposed_member_slot": member,
            "confidence": "medium",
            "review_status": "candidate_requires_review",
            "source_url": url,
        })
        reviews.append({
            "dataset_id": dataset_id,
            "org_id": "115",
            "table_id": table_id,
            "source_category": "중견기업 기본현황",
            "table_name": title,
            "proposed_area": area,
            "proposed_member_slot": member,
            "classification_review_status": "pending_team_review",
            "period_displayed": "2020~2024",
            "publisher": "통계작성기관 미확정",
            "survey_type": "미확정",
            "dimensions_displayed": "산업별",
            "metrics_displayed": "기업 수",
            "note_count": "",
            "note_summary": "",
            "source_url": url,
            "metadata_observed_date": "2026-12-09",
            "metadata_verification_scope": "표시 메타데이터만 확인",
            "transmission_date": "2026-01-01",
            "currentness_review_status": "pending",
            "latest_period_verified": "",
            "currentness_checked_at": "",
            "currentness_reviewer": "",
            "currentness_evidence_url": "",
            "currentness_review_notes": "",
            "unit_verification_status": "pending",
            "population_verification_status": "pending",
            "rights_verification_status": "pending",
            "review_decision": "pending",
            "reviewer": "",
            "reviewed_at": "",
            "review_notes": "",
        })
        catalog.append({
            "dataset_id": dataset_id,
            "org_id": "115",
            "table_id": table_id,
            "table_name": title,
            "domain": "",
            "source_url": url,
            "status": "listed_metadata_pending",
            "usage_rights": "individual_rights_pending",
        })
    return candidates, reviews, catalog


def prepare_project(tmp_path):
    shutil.copytree(ROOT / "config", tmp_path / "config")
    candidates, reviews, catalog = fixtures()
    write_csv(tmp_path / "data/metadata/domain_assignment_candidates.csv", candidates)
    write_csv(tmp_path / "data/metadata/kosis_domain_review_register.csv", reviews)
    write_csv(tmp_path / "data/metadata/catalog.csv", catalog)
    write_csv(tmp_path / "data/metadata/manifest.csv", [{
        "dataset_id": "", "path": "", "downloaded_at": "", "sha256": "",
        "source_url": "", "release_version": "",
    }])
    return candidates, reviews, catalog


def test_build_register_joins_three_sources_and_keeps_assignment_provisional(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    out = tmp_path / "register.csv"
    write_csv(c, candidates)
    write_csv(r, reviews)
    write_csv(k, catalog)

    result = build_acquisition_register(
        c, r, k, out, team_path=ROOT / "config/team.json", expected_count=2
    )

    rows = list(csv.DictReader(out.open(encoding="utf-8-sig", newline="")))
    assert b"\r\n" not in out.read_bytes()
    assert result["register_rows"] == 2
    assert result["unique_dataset_ids"] == 2
    assert result["actual_observations_created"] == 0
    assert {row["dataset_id"] for row in rows} == {row["dataset_id"] for row in candidates}
    assert rows[0]["raw_relative_path"].startswith("data/original/01_structure/")
    assert rows[1]["raw_relative_path"].startswith("data/original/02_management/")
    assert all(row["acquisition_status"] == "not_received" for row in rows)
    assert all(row["assignment_status"] == "pending_team_review" for row in rows)
    assert all(row["rights_review_status"] == "pending" for row in rows)
    assert all(row["transmission_date"] == "2026-01-01" for row in rows)
    assert all(row["currentness_review_status"] == "pending" for row in rows)
    assert all(row["latest_period_verified"] == "" for row in rows)
    assert all(row["catalog_status_snapshot"] == "listed_metadata_pending" for row in rows)


def test_build_register_rejects_source_or_assignment_mismatch(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    write_csv(c, candidates)
    reviews[0]["table_name"] = "다른 표명"
    write_csv(r, reviews)
    write_csv(k, catalog)

    with pytest.raises(ValueError, match="table_name mismatch"):
        build_acquisition_register(
            c, r, k, tmp_path / "register.csv",
            team_path=ROOT / "config/team.json", expected_count=2,
        )


def test_build_register_refuses_to_overwrite_existing_register(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    out = tmp_path / "register.csv"
    write_csv(c, candidates)
    write_csv(r, reviews)
    write_csv(k, catalog)
    out.write_text("preserve", encoding="utf-8")

    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        build_acquisition_register(
            c, r, k, out, team_path=ROOT / "config/team.json", expected_count=2
        )
    assert out.read_text(encoding="utf-8") == "preserve"


def test_mapping_template_is_table_specific_but_not_executable_until_completed(tmp_path):
    prepare_project(tmp_path)
    register = tmp_path / "data/metadata/kosis_acquisition_register.csv"
    candidates, reviews, catalog = fixtures()
    build_acquisition_register(
        tmp_path / "data/metadata/domain_assignment_candidates.csv",
        tmp_path / "data/metadata/kosis_domain_review_register.csv",
        tmp_path / "data/metadata/catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )

    target = create_mapping_template("115:T_STRUCTURE", root=tmp_path)
    document = yaml.safe_load(target.read_text(encoding="utf-8"))
    assert document["dataset_id"] == "115:T_STRUCTURE"
    assert document["constants"]["table_id"] == "T_STRUCTURE"
    assert document["source_metadata"]["proposed_area_only"] == "structure"
    assert document["mapping"]["year"] == "__REPLACE_AFTER_SOURCE_INSPECTION__"
    assert (tmp_path / "data/original/01_structure/T_STRUCTURE").is_dir()
    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        create_mapping_template("115:T_STRUCTURE", root=tmp_path)


def test_status_and_inspect_are_read_only_and_detect_local_raw_file(tmp_path):
    prepare_project(tmp_path)
    register = tmp_path / "data/metadata/kosis_acquisition_register.csv"
    build_acquisition_register(
        tmp_path / "data/metadata/domain_assignment_candidates.csv",
        tmp_path / "data/metadata/kosis_domain_review_register.csv",
        tmp_path / "data/metadata/catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    source = tmp_path / "data/original/01_structure/T_STRUCTURE/source.csv"
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text(
        "산업,연도,항목,값\n제조업,2023,기업 수,120\n서비스업,2023,기업 수,80\n",
        encoding="utf-8-sig",
    )
    before = source.read_bytes()

    report = workspace_status(tmp_path)
    preview = inspect_source("115:T_STRUCTURE", root=tmp_path)

    assert report["total_candidates"] == 2
    assert report["raw_files_received"] == 1
    assert report["mapping_templates_created"] == 0
    assert report["approved_datasets"] == 0
    assert report["currentness_review_counts"]["pending"] == 2
    assert preview["columns"] == ["산업", "연도", "항목", "값"]
    assert preview["sample_rows"][0] == ["제조업", "2023", "기업 수", "120"]
    assert preview["mapping_inferred"] is False
    assert source.read_bytes() == before


def test_inspect_rejects_path_traversal_and_invalid_header_width(tmp_path):
    prepare_project(tmp_path)
    register = tmp_path / "data/metadata/kosis_acquisition_register.csv"
    build_acquisition_register(
        tmp_path / "data/metadata/domain_assignment_candidates.csv",
        tmp_path / "data/metadata/kosis_domain_review_register.csv",
        tmp_path / "data/metadata/catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    rows = list(csv.DictReader(register.open(encoding="utf-8-sig", newline="")))
    rows[0]["raw_relative_path"] = "../../outside.csv"
    write_csv(register, rows)
    with pytest.raises(ValueError, match="escapes project root"):
        inspect_source("115:T_STRUCTURE", root=tmp_path)



def test_refresh_persists_file_hashes_and_preserves_manual_review_fields(tmp_path):
    prepare_project(tmp_path)
    register_path = tmp_path / "data/metadata/kosis_acquisition_register.csv"
    build_acquisition_register(
        tmp_path / "data/metadata/domain_assignment_candidates.csv",
        tmp_path / "data/metadata/kosis_domain_review_register.csv",
        tmp_path / "data/metadata/catalog.csv",
        register_path,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    rows = list(csv.DictReader(register_path.open(encoding="utf-8-sig", newline="")))
    rows[0]["review_notes"] = "사람이 작성한 검토 메모"
    rows[0]["rights_review_status"] = "pending_manual_review"
    rows[0].update({
        "currentness_review_status": "verified",
        "latest_period_verified": "2025",
        "currentness_checked_at": "2026-12-12",
        "currentness_reviewer": "member_01",
        "currentness_evidence_url": (
            "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T_STRUCTURE"
        ),
        "currentness_review_notes": "공식 통계표 화면에서 최신 수록기간 확인",
    })
    write_csv(register_path, rows)

    raw = tmp_path / rows[0]["raw_relative_path"]
    raw.parent.mkdir(parents=True, exist_ok=True)
    raw.write_bytes(b"official source csv")
    mapping = tmp_path / rows[0]["mapping_relative_path"]
    mapping.parent.mkdir(parents=True, exist_ok=True)
    mapping.write_text("dataset_id: 115:T_STRUCTURE\n", encoding="utf-8")
    candidate = tmp_path / rows[0]["candidate_relative_path"]
    candidate.parent.mkdir(parents=True, exist_ok=True)
    candidate.write_bytes(b"column\nvalue\n")
    evidence = candidate.with_suffix(".json")
    evidence.write_text(json.dumps({
        "dataset_id": rows[0]["dataset_id"],
        "output_sha256": hashlib.sha256(candidate.read_bytes()).hexdigest(),
        "source_path": rows[0]["raw_relative_path"],
        "mapping_path": rows[0]["mapping_relative_path"],
        "source_sha256": hashlib.sha256(raw.read_bytes()).hexdigest(),
        "mapping_sha256": hashlib.sha256(mapping.read_bytes()).hexdigest(),
        "rows": 1,
        "status": "candidate_requires_review",
    }), encoding="utf-8")

    result = refresh_acquisition_register(tmp_path, all_local=True)
    refreshed = list(csv.DictReader(register_path.open(encoding="utf-8-sig", newline="")))
    first = next(row for row in refreshed if row["dataset_id"] == "115:T_STRUCTURE")

    assert b"\r\n" not in register_path.read_bytes()
    assert result["rows_refreshed"] == 2
    assert result["review_fields_preserved"] is True
    assert first["acquisition_status"] == "received"
    assert first["raw_sha256"] == hashlib.sha256(raw.read_bytes()).hexdigest()
    assert first["mapping_status"] == "created"
    assert first["candidate_status"] == "generated_valid"
    assert first["candidate_sha256"] == hashlib.sha256(candidate.read_bytes()).hexdigest()
    assert first["review_notes"] == "사람이 작성한 검토 메모"
    assert first["rights_review_status"] == "pending_manual_review"
    assert first["currentness_review_status"] == "verified"
    assert first["latest_period_verified"] == "2025"
    assert first["currentness_checked_at"] == "2026-12-12"
    assert first["currentness_reviewer"] == "member_01"
    assert first["currentness_review_notes"] == "공식 통계표 화면에서 최신 수록기간 확인"

    first_hash = first["raw_sha256"]
    raw.write_bytes(b"changed source")
    refresh_acquisition_register(tmp_path, all_local=True)
    updated = list(csv.DictReader(register_path.open(encoding="utf-8-sig", newline="")))[0]
    assert updated["raw_sha256"] == first_hash
    assert updated["raw_sha256_current"] != first_hash
    assert updated["acquisition_status"] == "changed_after_receipt"
    assert updated["candidate_status"] == "invalid_or_incomplete"


def test_build_register_rejects_non_kosis_currentness_evidence(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    write_csv(c, candidates)
    reviews[0].update({
        "currentness_review_status": "verified",
        "latest_period_verified": "2025",
        "currentness_checked_at": "2026-12-12",
        "currentness_reviewer": "member_01",
        "currentness_evidence_url": "https://example.com/not-kosis",
    })
    write_csv(r, reviews)
    write_csv(k, catalog)

    with pytest.raises(ValueError, match="official HTTPS KOSIS URL"):
        build_acquisition_register(
            c, r, k, tmp_path / "register.csv",
            team_path=ROOT / "config/team.json", expected_count=2,
        )


def test_refresh_rejects_incomplete_currentness_review_without_overwriting(tmp_path):
    prepare_project(tmp_path)
    register_path = tmp_path / "data/metadata/kosis_acquisition_register.csv"
    build_acquisition_register(
        tmp_path / "data/metadata/domain_assignment_candidates.csv",
        tmp_path / "data/metadata/kosis_domain_review_register.csv",
        tmp_path / "data/metadata/catalog.csv", register_path,
        team_path=tmp_path / "config/team.json", expected_count=2,
    )
    rows = list(csv.DictReader(register_path.open(encoding="utf-8-sig", newline="")))
    rows[0]["currentness_review_status"] = "verified"
    write_csv(register_path, rows)
    before = register_path.read_bytes()

    with pytest.raises(ValueError, match="currentness review requires"):
        refresh_acquisition_register(tmp_path, all_local=True)
    assert register_path.read_bytes() == before


def test_build_register_propagates_verified_currentness_review(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    out = tmp_path / "register.csv"
    write_csv(c, candidates)
    reviews[0].update({
        "currentness_review_status": "verified",
        "latest_period_verified": "2025",
        "currentness_checked_at": "2026-12-12",
        "currentness_reviewer": "member_01",
        "currentness_evidence_url": (
            "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T_STRUCTURE"
        ),
        "currentness_review_notes": "최신 수록기간 확인 완료",
    })
    write_csv(r, reviews)
    write_csv(k, catalog)

    build_acquisition_register(
        c, r, k, out, team_path=ROOT / "config/team.json", expected_count=2,
    )
    rows = list(csv.DictReader(out.open(encoding="utf-8-sig", newline="")))
    first = next(row for row in rows if row["dataset_id"] == "115:T_STRUCTURE")
    assert first["currentness_review_status"] == "verified"
    assert first["latest_period_verified"] == "2025"
    assert first["currentness_checked_at"] == "2026-12-12"
    assert first["currentness_reviewer"] == "member_01"
    assert first["currentness_evidence_url"].startswith("https://kosis.kr/")
    assert first["currentness_review_notes"] == "최신 수록기간 확인 완료"


def test_build_register_rejects_currentness_evidence_for_another_table(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    write_csv(c, candidates)
    reviews[0].update({
        "currentness_review_status": "verified",
        "latest_period_verified": "2025",
        "currentness_checked_at": "2026-12-12",
        "currentness_reviewer": "member_01",
        "currentness_evidence_url": (
            "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T_OTHER"
        ),
    })
    write_csv(r, reviews)
    write_csv(k, catalog)

    with pytest.raises(ValueError, match="must identify this KOSIS table"):
        build_acquisition_register(
            c, r, k, tmp_path / "register.csv",
            team_path=ROOT / "config/team.json", expected_count=2,
        )


def test_build_register_rejects_non_iso_currentness_check_date(tmp_path):
    candidates, reviews, catalog = fixtures()
    c = tmp_path / "candidates.csv"
    r = tmp_path / "review.csv"
    k = tmp_path / "catalog.csv"
    write_csv(c, candidates)
    reviews[0].update({
        "currentness_review_status": "verified",
        "latest_period_verified": "2025",
        "currentness_checked_at": "20261212",
        "currentness_reviewer": "member_01",
        "currentness_evidence_url": (
            "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T_STRUCTURE"
        ),
    })
    write_csv(r, reviews)
    write_csv(k, catalog)

    with pytest.raises(ValueError, match="YYYY-MM-DD"):
        build_acquisition_register(
            c, r, k, tmp_path / "register.csv",
            team_path=ROOT / "config/team.json", expected_count=2,
        )


def test_refresh_rejects_embedded_cr_without_overwriting_manual_notes(tmp_path):
    prepare_project(tmp_path)
    meta = tmp_path / "data/metadata"
    register = meta / "kosis_acquisition_register.csv"
    build_acquisition_register(
        meta / "domain_assignment_candidates.csv",
        meta / "kosis_domain_review_register.csv",
        meta / "catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    with register.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    rows[0]["review_notes"] = "first\r\nsecond"
    write_csv(register, rows)
    original = register.read_bytes()
    with pytest.raises(ValueError, match="CSV cell contains CR"):
        refresh_acquisition_register(tmp_path, all_local=True)
    assert register.read_bytes() == original
    rows[0]["review_notes"] = "first\nsecond"
    write_csv(register, rows)
    refresh_acquisition_register(tmp_path, all_local=True)
    with register.open(encoding="utf-8-sig", newline="") as handle:
        refreshed = list(csv.DictReader(handle))
    assert refreshed[0]["review_notes"] == "first\nsecond"
    assert b"\r" not in register.read_bytes()


def test_scoped_refresh_preserves_other_members_remote_only_records(tmp_path):
    prepare_project(tmp_path)
    meta = tmp_path / "data/metadata"
    register = meta / "kosis_acquisition_register.csv"
    build_acquisition_register(
        meta / "domain_assignment_candidates.csv",
        meta / "kosis_domain_review_register.csv",
        meta / "catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    with register.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    rows[1].update({
        "acquisition_status": "received",
        "raw_sha256": "a" * 64,
        "raw_sha256_current": "a" * 64,
        "mapping_status": "created",
        "candidate_status": "generated_valid",
        "candidate_sha256": "b" * 64,
        "review_notes": "other member evidence",
    })
    write_csv(register, rows)
    raw = tmp_path / rows[0]["raw_relative_path"]
    raw.parent.mkdir(parents=True, exist_ok=True)
    raw.write_bytes(b"synthetic source")
    report = refresh_acquisition_register(tmp_path, dataset_id=rows[0]["dataset_id"])
    with register.open(encoding="utf-8-sig", newline="") as handle:
        after = list(csv.DictReader(handle))
    assert report["rows_refreshed"] == 1
    assert report["rows_preserved"] == 1
    assert after[0]["acquisition_status"] == "received"
    assert after[0]["raw_sha256"] == hashlib.sha256(raw.read_bytes()).hexdigest()
    assert after[1] == rows[1]


def test_refresh_requires_explicit_scope_and_preserves_file_on_invalid_selection(tmp_path):
    prepare_project(tmp_path)
    meta = tmp_path / "data/metadata"
    register = meta / "kosis_acquisition_register.csv"
    build_acquisition_register(
        meta / "domain_assignment_candidates.csv",
        meta / "kosis_domain_review_register.csv",
        meta / "catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    before = register.read_bytes()
    with pytest.raises(ValueError, match="exactly one refresh scope"):
        refresh_acquisition_register(tmp_path)
    with pytest.raises(ValueError, match="exactly one refresh scope"):
        refresh_acquisition_register(tmp_path, dataset_id="115:T_STRUCTURE", all_local=True)
    with pytest.raises(ValueError, match="Unknown dataset_id"):
        refresh_acquisition_register(tmp_path, dataset_id="UNKNOWN")
    assert register.read_bytes() == before


def test_refresh_detects_intervening_register_write(tmp_path, monkeypatch):
    import src.data_workspace as workspace

    prepare_project(tmp_path)
    meta = tmp_path / "data/metadata"
    register = meta / "kosis_acquisition_register.csv"
    build_acquisition_register(
        meta / "domain_assignment_candidates.csv",
        meta / "kosis_domain_review_register.csv",
        meta / "catalog.csv",
        register,
        team_path=tmp_path / "config/team.json",
        expected_count=2,
    )
    validate = workspace.require_lf_cells
    with register.open(encoding="utf-8-sig", newline="") as handle:
        other = list(csv.DictReader(handle))
    other[1]["review_notes"] = "intervening review"
    observed = []

    def simulate_other_writer(rows):
        validate(rows)
        write_csv(register, other)
        observed.append(register.read_bytes())

    monkeypatch.setattr(workspace, "require_lf_cells", simulate_other_writer)
    with pytest.raises(RuntimeError, match="changed during refresh"):
        refresh_acquisition_register(tmp_path, dataset_id=other[0]["dataset_id"])
    assert register.read_bytes() == observed[0]
    assert not list(meta.glob(".kosis_acquisition_register_*.tmp"))
