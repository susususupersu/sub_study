import csv

import pytest

from src.config import ROOT
from src.domain_assignment import (
    build_domain_candidates,
    classify_inventory_row,
)


def row(category: str, title: str, table_id: str = "DT_TEST") -> dict[str, str]:
    return {
        "dataset_id": f"115:{table_id}",
        "org_id": "115",
        "table_id": table_id,
        "category_id": "CAT001",
        "category": category,
        "table_name": title,
        "start_year_displayed": "2015",
        "end_year_displayed": "2024",
        "table_icon": "통계표",
        "make_at": "Y",
        "path_id": "J2.1;CAT001.5;.6",
        "suggested_domain": "structure",
        "source_url": f"https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId={table_id}",
        "observed_date": "2026-12-08",
        "status": "listed_metadata_pending",
    }


def test_category_and_cross_cutting_assignment_rules():
    assert classify_inventory_row(
        row("중견기업 기본현황", "중견기업 산업별 매출액, 영업이익, 자산 및 부채")
    ) == ("finance", "basic_profile_financial_performance", "medium_low")
    assert classify_inventory_row(
        row("중견기업 기본현황", "중견기업 산업별 기업 수, 종사자 수 및 평균 업력")
    )[0] == "structure"
    assert classify_inventory_row(
        row("투자현황", "R&D 투자실적")
    ) == ("innovation", "investment_as_strategic_planning", "medium_low")
    assert classify_inventory_row(
        row("기업의 사회적 책임", "사회적 책임 경영 인지 및 도입")
    ) == ("management", "corporate_responsibility_management", "medium_low")
    assert classify_inventory_row(
        row("수·위탁 거래 및 동반 성장", "위탁기업(모기업) 결제기간 및 결제수단별 비중")
    )[0] == "finance"
    assert classify_inventory_row(
        row("수·위탁 거래 및 동반 성장", "위탁기업과의 불공정 거래 경험")
    )[0] == "management"
    assert classify_inventory_row(
        row("중견기업 진입 및 성장", "인수합병(M&A) 경험")
    )[0] == "structure"
    assert classify_inventory_row(
        row("기타", "가업승계 상황")
    )[0] == "structure"
    assert classify_inventory_row(
        row("기타", "중견기업 ESG경영 인지 및 도입 여부")
    )[0] == "management"
    assert classify_inventory_row(
        row("기타", "가장 큰 경영 애로사항")
    )[0] == "management"


def test_unknown_category_or_unmapped_other_title_fails_closed():
    with pytest.raises(ValueError, match="Unrecognized KOSIS category"):
        classify_inventory_row(row("미확인 분류", "임의 통계표"))
    with pytest.raises(ValueError, match="Unclassified table in 기타"):
        classify_inventory_row(row("기타", "새로운 분류가 필요한 표"))


def test_builder_preserves_all_137_ids_and_leaves_catalog_unchanged(tmp_path):
    metadata = ROOT / "data/metadata"
    inventory = metadata / "kosis_web_inventory_full.csv"
    catalog = metadata / "catalog.csv"
    output = tmp_path / "domain_assignment_candidates.csv"
    inventory_before = inventory.read_bytes()
    catalog_before = catalog.read_bytes()

    result = build_domain_candidates(inventory, output, catalog_path=catalog)

    with inventory.open(encoding="utf-8-sig", newline="") as handle:
        source_rows = list(csv.DictReader(handle))
    with catalog.open(encoding="utf-8-sig", newline="") as handle:
        catalog_rows = list(csv.DictReader(handle))
    with output.open(encoding="utf-8-sig", newline="") as handle:
        candidates = list(csv.DictReader(handle))

    assert b"\r\n" not in output.read_bytes()
    assert result["source_rows"] == result["candidate_rows"] == 137
    assert result["domain_counts"] == {
        "structure": 18,
        "employment": 19,
        "innovation": 41,
        "finance": 13,
        "market": 27,
        "management": 19,
    }
    assert {r["dataset_id"] for r in candidates} == {r["dataset_id"] for r in source_rows}
    assert len({r["dataset_id"] for r in candidates}) == 137
    assert all(r["review_status"] == "candidate_requires_review" for r in candidates)
    assert {r["proposed_area"] for r in candidates} == {
        "structure", "management", "employment", "innovation", "market", "finance"
    }
    assert all(r["domain"] == "" for r in catalog_rows)
    assert all(r["owner"] == "" for r in catalog_rows)
    assert inventory.read_bytes() == inventory_before
    assert catalog.read_bytes() == catalog_before


def test_builder_rejects_wrong_row_count_duplicate_id_and_bad_source_url(tmp_path):
    source = tmp_path / "inventory.csv"
    fields = [
        "dataset_id", "org_id", "table_id", "category_id", "category", "table_name",
        "start_year_displayed", "end_year_displayed", "table_icon", "make_at", "path_id",
        "suggested_domain", "source_url", "observed_date", "status",
    ]
    valid = row("인재확보", "중견기업 인력현황")
    with source.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(valid)
    output = tmp_path / "out.csv"

    with pytest.raises(ValueError, match="Expected 137 inventory rows"):
        build_domain_candidates(source, output)

    with pytest.raises(ValueError, match="Expected 2 inventory rows"):
        build_domain_candidates(source, output, expected_count=2)

    with source.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(valid)
        writer.writerow(valid)
    with pytest.raises(ValueError, match="duplicate dataset_id"):
        build_domain_candidates(source, output, expected_count=2)

    valid["dataset_id"] = "115:DT_TEST"
    valid["source_url"] = "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=OTHER"
    with source.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(valid)
    with pytest.raises(ValueError, match="source URL"):
        build_domain_candidates(source, output, expected_count=1)


def test_builder_refuses_to_overwrite_existing_candidate_file(tmp_path):
    metadata = ROOT / "data/metadata"
    output = tmp_path / "domain_assignment_candidates.csv"
    output.write_text("preserve me", encoding="utf-8")

    with pytest.raises(FileExistsError, match="Refusing to overwrite"):
        build_domain_candidates(
            metadata / "kosis_web_inventory_full.csv",
            output,
        )
    assert output.read_text(encoding="utf-8") == "preserve me"


def test_builder_rejects_catalog_inventory_mismatch(tmp_path):
    metadata = ROOT / "data/metadata"
    catalog = tmp_path / "catalog.csv"
    with (metadata / "catalog.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
        fields = list(rows[0])
    rows[0]["table_name"] = "mismatched title"
    with catalog.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    with pytest.raises(ValueError, match="Catalog/web inventory mismatch"):
        build_domain_candidates(
            metadata / "kosis_web_inventory_full.csv",
            tmp_path / "candidate.csv",
            catalog_path=catalog,
        )


def test_catalog_candidate_uses_lf_without_live_api(tmp_path, monkeypatch):
    import sys
    from scripts import collect_catalog

    metadata = tmp_path / "data/metadata"
    metadata.mkdir(parents=True)
    (metadata / "catalog.csv").write_bytes(b"dataset_id,table_name\n")
    rows = [{"dataset_id": "TEST_ONLY", "table_name": "fixture, with comma"}]
    monkeypatch.setattr(collect_catalog, "ROOT", tmp_path)
    monkeypatch.setattr(collect_catalog, "inventory", lambda root: rows)
    monkeypatch.setattr(sys, "argv", ["collect_catalog", "--root-id", "TEST_ONLY", "--confirm-scope"])
    collect_catalog.main()
    output = tmp_path / ".work/candidates/catalog_candidate.csv"
    assert b"\r" not in output.read_bytes()
    with output.open(encoding="utf-8-sig", newline="") as handle:
        assert list(csv.DictReader(handle)) == rows
