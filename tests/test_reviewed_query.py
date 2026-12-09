import pandas as pd
import pytest
from sqlalchemy import create_engine

from src.common.reviewed_query import approved_catalog, query_table, series_keys, select_series, SERIES


def catalog_row():
    return {
        "dataset_id": "115:DT_TEST",
        "org_id": "115",
        "table_id": "DT_TEST",
        "table_name": "Synthetic test",
        "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST",
        "domain": "finance",
        "status": "listed_metadata_pending",
        "population": "middle_enterprise",
        "survey_type": "survey",
        "start_year": "2020",
        "end_year": "2024",
        "dimensions": "industry",
        "unit": "count",
        "usage_rights": "individual_rights_pending",
    }


def test_approval_and_series(tmp_path):
    path = tmp_path / "catalog.csv"
    row = catalog_row()
    pd.DataFrame([row]).to_csv(path, index=False)
    assert approved_catalog(path).empty

    row["status"] = "approved_for_analysis"
    row["usage_rights"] = "analysis_allowed"
    pd.DataFrame([row]).to_csv(path, index=False)
    approved = approved_catalog(path, "finance")
    assert len(approved) == 1
    assert approved_catalog(path, "market").empty

    with pytest.raises(ValueError, match="Only local"):
        query_table(
            create_engine(
                "postgresql+psycopg://test:dummy@example.invalid/mid_enterprise_dev"
            ),
            approved,
            "115:DT_TEST",
        )
    with pytest.raises(ValueError, match="not in approved"):
        query_table(
            create_engine(
                "postgresql+psycopg://test:dummy@localhost/mid_enterprise_dev"
            ),
            approved,
            "TEST_ONLY",
        )

    key = ["115:DT_TEST", "pop", "v", "industry", "A", "count", "count"]
    frame = pd.DataFrame(
        [
            key + [2023, 10],
            key + [2024, 11],
            key[:-1] + ["won", 2024, 22],
        ],
        columns=SERIES + ["year", "value"],
    )
    assert len(series_keys(frame)) == 2
    assert select_series(frame, tuple(key))["value"].tolist() == [10, 11]
    with pytest.raises(ValueError, match="duplicate"):
        select_series(pd.concat([frame, frame.iloc[:1]], ignore_index=True), tuple(key))


def test_pending_rights_block_analysis_approval(tmp_path):
    row = catalog_row()
    row["status"] = "approved_for_analysis"
    path = tmp_path / "catalog.csv"
    pd.DataFrame([row]).to_csv(path, index=False)

    with pytest.raises(ValueError, match="usage_rights"):
        approved_catalog(path)


def test_source_url_must_match_official_table_identity(tmp_path):
    row = catalog_row()
    row["status"] = "approved_for_analysis"
    row["usage_rights"] = "analysis_allowed"
    row["source_url"] = (
        "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_DIFFERENT"
    )
    path = tmp_path / "catalog.csv"
    pd.DataFrame([row]).to_csv(path, index=False)

    with pytest.raises(ValueError, match="source URL"):
        approved_catalog(path)


def test_approved_catalog_rejects_unrecognized_domain_and_missing_metadata(tmp_path):
    row = catalog_row()
    row["status"] = "approved_for_analysis"
    row["usage_rights"] = "analysis_allowed"
    row["domain"] = "unassigned"
    path = tmp_path / "catalog.csv"
    pd.DataFrame([row]).to_csv(path, index=False)

    with pytest.raises(ValueError, match="unknown domain"):
        approved_catalog(path)

    row["domain"] = "finance"
    row["unit"] = ""
    pd.DataFrame([row]).to_csv(path, index=False)
    with pytest.raises(ValueError, match="blank required metadata"):
        approved_catalog(path)
