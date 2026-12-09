import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from dashboard.components.overview import DOMAIN_PAGES, load_catalog, load_merge_registry, summarize_catalog
from src.common.paths import ROOT
from src.common.reviewed_query import approved_catalog


def approved_row(dataset_id="115:DT_TEST", table_id="DT_TEST", status="approved_for_analysis", rights="analysis_allowed", domain="finance"):
    return {
        "dataset_id": dataset_id, "org_id": "115", "table_id": table_id,
        "table_name": "Approved test table",
        "source_url": f"https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId={table_id}",
        "domain": domain, "status": status, "population": "middle_enterprise",
        "survey_type": "survey", "start_year": "2020", "end_year": "2024",
        "dimensions": "industry", "unit": "count", "usage_rights": rights,
    }


def test_integrated_dashboard_starts():
    app = AppTest.from_file(str(ROOT / "dashboard/app.py")).run(timeout=20)
    assert not app.exception
    assert any("대한민국 중견기업 종합 분석 대시보드" in item.value for item in app.title)
    assert len(app.metric) == 4
    assert len(DOMAIN_PAGES) == 5


def test_current_catalog_summary_uses_canonical_approval_gate():
    catalog = load_catalog()
    merge_registry = load_merge_registry()
    approved = approved_catalog()
    summary = summarize_catalog(catalog, merge_registry, approved)
    assert summary["total_tables"] == len(catalog)
    assert summary["assigned_tables"] + summary["unassigned_tables"] + summary["unknown_domain_tables"] == len(catalog)
    assert summary["approved_tables"] == len(approved)
    assert summary["merge_registry_rows"] == len(merge_registry)
    assert summary["approved_merges"] == 0
    assert len(summary["domains"]) == 5


def test_only_fully_validated_approvals_count_in_dashboard(tmp_path):
    path = tmp_path / "catalog.csv"
    rows = [
        approved_row("115:A", "A", domain="structure"),
        approved_row("115:B", "B", domain="finance"),
        approved_row("115:C", "C", status="listed_metadata_pending", rights="individual_rights_pending"),
    ]
    pd.DataFrame(rows).to_csv(path, index=False)
    validated = approved_catalog(path=path)
    catalog = pd.DataFrame(rows)
    merge = pd.DataFrame([{
        "left_table": "115:A", "right_table": "115:B", "keys": "year",
        "population_match": "matched", "grain_match": "matched",
        "classification_match": "matched", "unit_review": "matched",
        "denominator_review": "matched", "cardinality": "1:1",
        "status": "approved", "reviewer": "peer", "reason": "reviewed",
    }])
    summary = summarize_catalog(catalog, merge, validated)
    assert summary["approved_tables"] == 2
    assert summary["approved_merges"] == 1
    assert summary["domains"][0]["분석 승인"] == 1
    assert summary["domains"][1]["분석 승인"] == 1


def test_status_alone_cannot_create_approval_kpi(tmp_path):
    path = tmp_path / "catalog.csv"
    pd.DataFrame([approved_row(rights="individual_rights_pending")]).to_csv(path, index=False)
    with pytest.raises(ValueError, match="usage_rights"):
        approved_catalog(path=path)


def test_summary_rejects_unvalidated_approval_frame():
    catalog = pd.DataFrame([approved_row()])
    merge = pd.DataFrame(columns=[
        "left_table", "right_table", "keys", "population_match", "grain_match",
        "classification_match", "unit_review", "denominator_review", "cardinality",
        "status", "reviewer", "reason",
    ])
    bad = pd.DataFrame([approved_row(rights="individual_rights_pending")])
    with pytest.raises(ValueError, match="unapproved usage rights"):
        summarize_catalog(catalog, merge, bad)


def test_catalog_loader_rejects_duplicate_ids(tmp_path):
    frame = pd.DataFrame([approved_row(), approved_row()])
    path = tmp_path / "catalog.csv"
    frame.to_csv(path, index=False)
    with pytest.raises(ValueError, match="blank or duplicated"):
        load_catalog(path)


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
