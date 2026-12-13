import csv

import pytest

from scripts.build_kosis_domain_review_register import build_review_register


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def fixture_rows():
    candidates = [
        {
            "dataset_id": "115:T1", "org_id": "115", "table_id": "T1",
            "source_category": "인재확보", "table_name": "인력 현황",
            "proposed_area": "employment", "proposed_job_function": "인사",
            "proposed_member_slot": "member_03", "assignment_rule": "talent",
            "confidence": "medium", "review_status": "candidate_requires_review",
            "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T1",
        },
        {
            "dataset_id": "115:T2", "org_id": "115", "table_id": "T2",
            "source_category": "기타", "table_name": "경영 애로사항",
            "proposed_area": "management", "proposed_job_function": "경영관리",
            "proposed_member_slot": "member_02", "assignment_rule": "other_management",
            "confidence": "medium_low", "review_status": "candidate_requires_review",
            "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T2",
        },
    ]
    basic = [{
        "table_id": "T1", "table_name": "인력 현황", "publisher": "산업통상부",
        "period_displayed": "2020~2024", "transmission_date": "2026-01-01",
        "dimensions_displayed": "특성별(5)", "metrics_displayed": "인력 수",
        "survey_type": "표본조사", "note_summary": "가중치 주의",
        "source_url": candidates[0]["source_url"],
        "metadata_endpoint": "https://kosis.kr/statisticsList/selectStatisticsInfo.do",
        "observed_date": "2026-12-09", "verification_scope": "metadata only",
    }]
    remaining = [{
        "table_id": "T2", "table_name": "경영 애로사항", "publisher": "산업통상부",
        "period_displayed": "년 2020~2024", "transmission_date": "2026-01-01",
        "dimensions_displayed": "특성별(5)", "metrics_preview": "애로사항",
        "survey_type": "표본조사(가중치 적용)", "weight_note_flag": "표시",
        "multiple_response_note_flag": "미표시", "target_population_note_flag": "표시",
        "note_count": "2", "source_url": candidates[1]["source_url"],
        "metadata_endpoint": "https://kosis.kr/statisticsList/selectStatisticsInfo.do",
        "observed_date": "2026-12-09", "verification_scope": "metadata only",
    }]
    return candidates, basic, remaining


def test_register_joins_both_evidence_sources_and_keeps_all_review_gates_pending(tmp_path):
    candidates, basic, remaining = fixture_rows()
    c = tmp_path / "candidates.csv"
    b = tmp_path / "basic.csv"
    r = tmp_path / "remaining.csv"
    out = tmp_path / "register.csv"
    write_csv(c, candidates)
    write_csv(b, basic)
    write_csv(r, remaining)

    result = build_review_register(c, b, r, out, expected_count=2)

    with out.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert b"\r\n" not in out.read_bytes()
    assert result["review_register_rows"] == 2
    assert {row["table_id"] for row in rows} == {"T1", "T2"}
    assert rows[0]["metrics_displayed"] == "인력 수"
    assert rows[1]["metrics_displayed"] == "애로사항"
    assert rows[0]["weight_note_flag"] == "not_recorded"
    assert rows[1]["weight_note_flag"] == "표시"
    assert all(row["classification_review_status"] == "pending_team_review" for row in rows)
    assert all(row["unit_verification_status"] == "pending" for row in rows)
    assert all(row["population_verification_status"] == "pending" for row in rows)
    assert all(row["rights_verification_status"] == "pending" for row in rows)
    assert all(row["transmission_date"] == "2026-01-01" for row in rows)
    assert all(row["currentness_review_status"] == "pending" for row in rows)
    assert all(row["latest_period_verified"] == "" for row in rows)
    assert all(row["review_decision"] == "pending" for row in rows)
    assert all(row["reviewer"] == "" for row in rows)


def test_register_rejects_candidate_detail_id_mismatch(tmp_path):
    candidates, basic, remaining = fixture_rows()
    c = tmp_path / "candidates.csv"
    b = tmp_path / "basic.csv"
    r = tmp_path / "remaining.csv"
    write_csv(c, candidates)
    write_csv(b, basic)
    remaining[0]["table_id"] = "T3"
    write_csv(r, remaining)

    with pytest.raises(ValueError, match="ID mismatch"):
        build_review_register(c, b, r, tmp_path / "register.csv", expected_count=2)


def test_register_rejects_title_or_url_mismatch(tmp_path):
    candidates, basic, remaining = fixture_rows()
    c = tmp_path / "candidates.csv"
    b = tmp_path / "basic.csv"
    r = tmp_path / "remaining.csv"
    write_csv(c, candidates)
    basic[0]["table_name"] = "wrong title"
    write_csv(b, basic)
    write_csv(r, remaining)

    with pytest.raises(ValueError, match="table_name mismatch"):
        build_review_register(c, b, r, tmp_path / "register.csv", expected_count=2)


def test_register_refuses_to_overwrite_existing_file(tmp_path):
    candidates, basic, remaining = fixture_rows()
    c = tmp_path / "candidates.csv"
    b = tmp_path / "basic.csv"
    r = tmp_path / "remaining.csv"
    out = tmp_path / "register.csv"
    write_csv(c, candidates)
    write_csv(b, basic)
    write_csv(r, remaining)
    out.write_text("preserve", encoding="utf-8")

    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        build_review_register(c, b, r, out, expected_count=2)


def test_register_overwrite_preserves_manual_review_fields(tmp_path):
    candidates, basic, remaining = fixture_rows()
    c = tmp_path / "candidates.csv"
    b = tmp_path / "basic.csv"
    r = tmp_path / "remaining.csv"
    out = tmp_path / "register.csv"
    write_csv(c, candidates)
    write_csv(b, basic)
    write_csv(r, remaining)

    build_review_register(c, b, r, out, expected_count=2)
    with out.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    rows[0].update({
        "classification_review_status": "approved_by_team",
        "unit_verification_status": "verified",
        "population_verification_status": "verified",
        "rights_verification_status": "approved",
        "reviewer": "member_03",
        "reviewed_at": "2026-12-12",
        "review_decision": "approved",
        "review_notes": "기존 수동 검토 기록 보존",
        "currentness_review_status": "verified",
        "latest_period_verified": "2025",
        "currentness_checked_at": "2026-12-12",
        "currentness_reviewer": "member_03",
        "currentness_evidence_url": (
            "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=T1"
        ),
        "currentness_review_notes": "최신성 수동 검토 기록 보존",
    })
    write_csv(out, rows)

    result = build_review_register(c, b, r, out, expected_count=2, overwrite=True)
    assert result["review_decision_counts"] == {"approved": 1, "pending": 1}
    assert result["unit_verification_pending"] == 1
    assert result["population_verification_pending"] == 1
    assert result["rights_verification_pending"] == 1
    assert result["currentness_review_pending"] == 1
    with out.open(encoding="utf-8-sig", newline="") as handle:
        refreshed = list(csv.DictReader(handle))
    first = next(row for row in refreshed if row["table_id"] == "T1")
    assert first["classification_review_status"] == "approved_by_team"
    assert first["unit_verification_status"] == "verified"
    assert first["population_verification_status"] == "verified"
    assert first["rights_verification_status"] == "approved"
    assert first["reviewer"] == "member_03"
    assert first["reviewed_at"] == "2026-12-12"
    assert first["review_decision"] == "approved"
    assert first["review_notes"] == "기존 수동 검토 기록 보존"
    assert first["currentness_review_status"] == "verified"
    assert first["latest_period_verified"] == "2025"
    assert first["currentness_checked_at"] == "2026-12-12"
    assert first["currentness_reviewer"] == "member_03"
    assert first["currentness_evidence_url"].startswith("https://kosis.kr/")
    assert first["currentness_review_notes"] == "최신성 수동 검토 기록 보존"
