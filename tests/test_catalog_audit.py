import pandas as pd
import pytest

from src.collection.catalog_audit import audit_catalog


def row(status="listed_metadata_pending", rights="individual_rights_pending"):
    return {
        "dataset_id": "115:DT_TEST",
        "org_id": "115",
        "table_id": "DT_TEST",
        "table_name": "Test table",
        "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST",
        "domain": "finance",
        "population": "middle_enterprise",
        "survey_type": "survey",
        "start_year": "2020",
        "end_year": "2024",
        "dimensions": "industry",
        "unit": "count",
        "usage_rights": rights,
        "status": status,
    }


def test_audit_reports_pending_catalog_without_mutating(tmp_path):
    path = tmp_path / "catalog.csv"
    original = pd.DataFrame([row()])
    original.to_csv(path, index=False)
    original_bytes = path.read_bytes()

    report = audit_catalog(path)

    assert report["total_rows"] == 1
    assert report["unique_dataset_ids"] == 1
    assert report["eligible_for_approval"] == 0
    assert report["approved_and_valid"] == 0
    assert report["approved_but_invalid"] == 0
    assert report["usage_rights_counts"] == {"individual_rights_pending": 1}
    assert report["missing_metadata_counts"]["population"] == 0
    assert path.read_bytes() == original_bytes


def test_audit_counts_eligible_and_approved_rows(tmp_path):
    path = tmp_path / "catalog.csv"
    pending = row(rights="analysis_allowed")
    approved = row(status="approved_for_analysis", rights="redistribution_allowed")
    approved["dataset_id"] = "115:DT_TEST_2"
    approved["table_id"] = "DT_TEST_2"
    approved["source_url"] = (
        "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST_2"
    )
    pd.DataFrame([pending, approved]).to_csv(path, index=False)

    report = audit_catalog(path)

    assert report["eligible_for_approval"] == 2
    assert report["approved_and_valid"] == 1
    assert report["approved_but_invalid"] == 0
    assert report["duplicate_dataset_ids"] == []


def test_audit_flags_invalid_approved_metadata(tmp_path):
    path = tmp_path / "catalog.csv"
    invalid = row(status="approved_for_analysis")
    invalid["source_url"] = "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=OTHER"
    invalid["end_year"] = "2014"
    invalid["domain"] = ""
    pd.DataFrame([invalid]).to_csv(path, index=False)

    report = audit_catalog(path)

    assert report["approved_and_valid"] == 0
    assert report["approved_but_invalid"] == 1
    assert report["source_url_mismatches"] == ["115:DT_TEST"]
    assert report["invalid_year_ranges"] == ["115:DT_TEST"]
    assert report["unknown_domains"] == ["115:DT_TEST"]


def test_audit_rejects_missing_catalog_columns(tmp_path):
    path = tmp_path / "catalog.csv"
    pd.DataFrame([{"dataset_id": "115:DT_TEST"}]).to_csv(path, index=False)

    with pytest.raises(ValueError, match="Catalog columns missing"):
        audit_catalog(path)
