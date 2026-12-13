"""Isolated end-to-end test; never creates actual KOSIS data or approves live catalog."""
import sys

import pandas as pd
import pytest
import yaml

from scripts import prepare_data
from src.config import ROOT
from src.data import sha256_file
from src.repository import approved_catalog, publish_candidate, query_table


def test_csv_to_dashboard_with_review_gate(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest

    meta = tmp_path / "data/metadata"
    meta.mkdir(parents=True)
    dataset = "115:TEST_E2E_ONLY"
    source = tmp_path / "raw.csv"
    source.write_text("year;industry;number\n2023;A;12\n2024;A;15\n", encoding="utf-8")
    mapping = tmp_path / "mapping.yaml"
    mapping.write_text(yaml.safe_dump({
        "dataset_id": dataset, "encoding": "utf-8", "delimiter": ";",
        "mapping": {"year": "year", "dimension_key": "industry", "value": "number"},
        "constants": {"table_id": "TEST_E2E_ONLY", "population_code": "synthetic",
                      "classification_version": "test", "grain": "industry",
                      "metric_code": "count", "unit": "count"},
        "missing_codes": {},
    }), encoding="utf-8")
    original_hash = sha256_file(source)
    monkeypatch.setattr(prepare_data, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["prepare_data", "--input", str(source),
                        "--mapping", str(mapping), "--output-name", "fixture.csv"])
    prepare_data.main()
    candidate = tmp_path / ".work/candidates/fixture.csv"
    evidence = candidate.with_suffix(".json")
    assert b"\r\n" not in candidate.read_bytes()
    assert sha256_file(source) == original_hash
    row = dict(dataset_id=dataset, org_id="115", table_id="TEST_E2E_ONLY",
               table_name="Synthetic test fixture", domain="finance",
               source_url="https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=TEST_E2E_ONLY",
               status="listed_metadata_pending", population="synthetic", survey_type="synthetic",
               start_year="2023", end_year="2024", dimensions="industry", unit="count",
               usage_rights="individual_rights_pending")
    def catalog():
        pd.DataFrame([row]).to_csv(meta / "catalog.csv", index=False)
    catalog()
    with pytest.raises(ValueError, match="not in approved"):
        publish_candidate(tmp_path, candidate, evidence, dataset, True)
    row["status"] = "approved_for_analysis"
    with pytest.raises(ValueError, match="usage_rights"):
        catalog()
        publish_candidate(tmp_path, candidate, evidence, dataset, True)
    row["usage_rights"] = "redistribution_allowed"
    catalog()
    dest = publish_candidate(tmp_path, candidate, evidence, dataset, True)
    assert dest.read_bytes() == candidate.read_bytes()
    pd.DataFrame(columns=["dataset_id", "path", "source_url", "sha256"]).to_csv(
        meta / "manifest.csv", index=False)
    approved = approved_catalog(meta / "catalog.csv")
    with pytest.raises(ValueError, match="manifest"):
        query_table(tmp_path, approved, dataset)
    pd.DataFrame([dict(dataset_id=dataset, path=dest.relative_to(tmp_path).as_posix(),
                       source_url=row["source_url"], sha256=sha256_file(dest))]).to_csv(
        meta / "manifest.csv", index=False)
    frame = query_table(tmp_path, approved, dataset)
    assert len(frame) == 2
    assert pd.to_numeric(frame.copy()["value"]).mean() == 13.5
    monkeypatch.setattr("src.repository.ROOT", tmp_path)
    monkeypatch.setattr("src.config.ROOT", tmp_path)
    app = AppTest.from_file(str(ROOT / "dashboard/pages/6_finance.py")).run(timeout=20)
    assert not app.exception
    app.checkbox[0].check().run(timeout=20)
    assert not app.exception
    assert len(app.dataframe) == 1
    assert len(app.dataframe[0].value) == 2
    app.multiselect[0].set_value([2024]).run(timeout=20)
    assert not app.exception
    assert len(app.dataframe[0].value) == 1
    assert int(app.dataframe[0].value.iloc[0]["year"]) == 2024
    dest.write_text("tampered", encoding="utf-8")
    app.run(timeout=20)
    assert not app.exception
    assert app.error
    assert not app.dataframe
    assert sha256_file(source) == original_hash
