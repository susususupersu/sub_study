import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from dashboard.components.overview import (
    DOMAIN_PAGES,
    load_catalog,
    load_merge_registry,
    summarize_catalog,
)
from src.common.paths import ROOT


def test_integrated_dashboard_starts():
    app = AppTest.from_file(str(ROOT / "dashboard/app.py")).run(timeout=20)
    assert not app.exception
    assert any("대한민국 중견기업 종합 분석 대시보드" in item.value for item in app.title)
    assert len(app.metric) == 4
    assert len(DOMAIN_PAGES) == 5


def test_catalog_summary_uses_current_repository_metadata():
    catalog = load_catalog()
    merge_registry = load_merge_registry()
    summary = summarize_catalog(catalog, merge_registry)

    assert summary["total_tables"] == len(catalog)
    assert (summary["assigned_tables"] + summary["unassigned_tables"] + summary["unknown_domain_tables"]) == len(catalog)
    assert summary["approved_tables"] == int(
        catalog["status"].eq("approved_for_analysis").sum()
    )
    assert summary["merge_registry_rows"] == len(merge_registry)
    if merge_registry.empty:
        assert summary["approved_merges"] == 0
    assert len(summary["domains"]) == 5


def test_catalog_loader_rejects_duplicate_ids(tmp_path):
    frame = pd.DataFrame(
        [
            {
                "dataset_id": "115:DT_TEST",
                "org_id": "115",
                "table_id": "DT_TEST",
                "table_name": "테스트 통계표",
                "domain": "",
                "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST",
                "start_year": "2024",
                "end_year": "2024",
                "unit": "",
                "usage_rights": "pending",
                "status": "listed_metadata_pending",
            },
            {
                "dataset_id": "115:DT_TEST",
                "org_id": "115",
                "table_id": "DT_TEST",
                "table_name": "중복 통계표",
                "domain": "",
                "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST",
                "start_year": "2024",
                "end_year": "2024",
                "unit": "",
                "usage_rights": "pending",
                "status": "listed_metadata_pending",
            },
        ]
    )
    path = tmp_path / "catalog.csv"
    frame.to_csv(path, index=False)

    with pytest.raises(ValueError, match="blank or duplicated"):
        load_catalog(path)


def test_summary_counts_only_fully_reviewed_pairs_of_approved_tables():
    catalog = pd.DataFrame(
        [
            {"dataset_id": "115:A", "domain": "structure", "status": "approved_for_analysis"},
            {"dataset_id": "115:B", "domain": "finance", "status": "approved_for_analysis"},
            {"dataset_id": "115:C", "domain": "", "status": "listed_metadata_pending"},
            {"dataset_id": "115:D", "domain": "unknown-domain", "status": "listed_metadata_pending"},
        ]
    )
    review = {
        "left_table": "115:A",
        "right_table": "115:B",
        "keys": "year,industry",
        "population_match": "matched",
        "grain_match": "matched",
        "classification_match": "matched",
        "unit_review": "matched",
        "denominator_review": "matched",
        "cardinality": "1:1",
        "status": "approved",
        "reviewer": "peer-reviewer",
        "reason": "Comparable after review",
    }
    merge_registry = pd.DataFrame(
        [
            review,
            {**review, "right_table": "115:C"},
            {**review, "reviewer": ""},
            {**review, "status": "pending"},
        ]
    )

    summary = summarize_catalog(catalog, merge_registry)

    assert summary["total_tables"] == 4
    assert summary["assigned_tables"] == 2
    assert summary["unassigned_tables"] == 1
    assert summary["unknown_domain_tables"] == 1
    assert summary["approved_tables"] == 2
    assert summary["merge_registry_rows"] == 4
    assert summary["approved_merges"] == 1
    assert summary["domains"][0]["등록 통계표"] == 1
    assert summary["domains"][1]["분석 승인"] == 1


def test_field_pages_start():
    paths = sorted((ROOT / "dashboard/pages").glob("*.py"))
    assert len(paths) == 5
    for path in paths:
        app = AppTest.from_file(str(path)).run(timeout=20)
        assert not app.exception
        assert app.info
        app.checkbox[0].check().run(timeout=20)
        assert not app.exception
        assert app.warning
        app.multiselect[0].set_value([]).run(timeout=20)
        assert not app.exception
        assert any("선택된 데이터" in item.value for item in app.info)


def test_unapproved_local_view():
    app = AppTest.from_file(str(ROOT / "dashboard/pages/1_structure.py")).run(timeout=20)
    app.checkbox[1].check().run(timeout=20)
    assert not app.exception
    assert any("검수 완료 통계표가 없습니다" in item.value for item in app.info)
