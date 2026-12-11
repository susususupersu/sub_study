import json

import pandas as pd
import pytest
from sqlalchemy import create_engine

from src.common.local_import import read_candidate, import_local
from src.common.paths import ROOT
from src.preprocessing.standardize import FIELDS
from src.preprocessing.validation import sha256_file


def _candidate_evidence(candidate, rows=1, dataset_id="TEST_ONLY"):
    source = ROOT / "tests/fixtures/synthetic_flat.csv"
    mapping = ROOT / "tests/fixtures/synthetic_mapping.yaml"
    return {
        "dataset_id": dataset_id,
        "source_path": source.relative_to(ROOT).as_posix(),
        "source_sha256": sha256_file(source),
        "mapping_path": mapping.relative_to(ROOT).as_posix(),
        "mapping_sha256": sha256_file(mapping),
        "output_sha256": sha256_file(candidate),
        "rows": rows,
        "status": "candidate_requires_review",
    }


def _catalog_row(status="listed_metadata_pending", usage_rights="individual_rights_pending"):
    return {
        "dataset_id": "115:DT_TEST",
        "org_id": "115",
        "table_id": "DT_TEST",
        "table_name": "Approved test table",
        "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST",
        "domain": "finance",
        "status": status,
        "population": "middle_enterprise",
        "survey_type": "survey",
        "start_year": "2020",
        "end_year": "2024",
        "dimensions": "industry",
        "unit": "count",
        "usage_rights": usage_rights,
    }


def _one_observation(table_id="TEST_ONLY"):
    return pd.DataFrame(
        [
            [
                table_id,
                2024,
                "synthetic",
                "test",
                "industry",
                "A",
                "count",
                "unit",
                1,
                None,
            ]
        ],
        columns=FIELDS,
    )


def test_candidate_hash_and_local_only_guard(tmp_path):
    csv_path = tmp_path / "candidate.csv"
    evidence_path = tmp_path / "evidence.json"
    _one_observation().to_csv(csv_path, index=False)
    evidence_path.write_text(
        json.dumps(_candidate_evidence(csv_path)), encoding="utf-8"
    )

    frame = read_candidate(csv_path, evidence_path)
    remote = create_engine(
        "postgresql+psycopg://test:dummy@example.invalid/mid_enterprise_dev"
    )
    with pytest.raises(ValueError, match="human review"):
        import_local(remote, frame, {}, approved=False)
    with pytest.raises(ValueError, match="Only local"):
        import_local(
            remote,
            frame,
            {"table_id": "TEST_ONLY", "table_name": "Synthetic fixture", "source_url": "https://example.invalid"},
            approved=True,
            allow_synthetic=True,
        )

    csv_path.write_text("changed", encoding="utf-8")
    with pytest.raises(ValueError, match="checksum"):
        read_candidate(csv_path, evidence_path)


def test_candidate_requires_source_and_mapping_provenance(tmp_path):
    csv_path = tmp_path / "candidate.csv"
    evidence_path = tmp_path / "evidence.json"
    _one_observation().to_csv(csv_path, index=False)
    evidence = _candidate_evidence(csv_path)
    evidence["source_sha256"] = "0" * 64
    evidence_path.write_text(json.dumps(evidence), encoding="utf-8")

    with pytest.raises(ValueError, match="Original source checksum"):
        read_candidate(csv_path, evidence_path)


def test_real_import_requires_approved_catalog_and_verified_rights(tmp_path):
    catalog_path = tmp_path / "catalog.csv"
    pd.DataFrame([_catalog_row()]).to_csv(catalog_path, index=False)
    local = create_engine(
        "postgresql+psycopg://test:dummy@localhost:5432/mid_enterprise_dev"
    )
    frame = _one_observation("115:DT_TEST")
    source = {
        "table_id": "115:DT_TEST",
        "table_name": "Approved test table",
        "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=DT_TEST",
    }

    with pytest.raises(ValueError, match="not approved"):
        import_local(
            local,
            frame,
            source,
            approved=True,
            catalog_path=catalog_path,
        )

    approved_row = _catalog_row(
        status="approved_for_analysis",
        usage_rights="individual_rights_pending",
    )
    pd.DataFrame([approved_row]).to_csv(catalog_path, index=False)
    with pytest.raises(ValueError, match="usage_rights"):
        import_local(
            local,
            frame,
            source,
            approved=True,
            catalog_path=catalog_path,
        )


def test_real_import_rejects_source_metadata_mismatch_before_database_write(tmp_path):
    catalog_path = tmp_path / "catalog.csv"
    row = _catalog_row(
        status="approved_for_analysis",
        usage_rights="analysis_allowed",
    )
    pd.DataFrame([row]).to_csv(catalog_path, index=False)
    local = create_engine(
        "postgresql+psycopg://test:dummy@localhost:5432/mid_enterprise_dev"
    )
    frame = _one_observation("115:DT_TEST")
    source = {
        "table_id": "115:DT_TEST",
        "table_name": "Different table name",
        "source_url": row["source_url"],
    }

    with pytest.raises(ValueError, match="differs from the approved catalog"):
        import_local(
            local,
            frame,
            source,
            approved=True,
            catalog_path=catalog_path,
        )
