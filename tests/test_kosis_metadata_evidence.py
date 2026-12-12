"""Reconcile public KOSIS detail-review evidence with the canonical 137-row catalog."""
import csv
import re

from src.config import ROOT


def read_csv(relative_path):
    with (ROOT / relative_path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def years_from_display(value):
    return [int(year) for year in re.findall(r"(?:19|20)\d{2}", value)]


def test_kosis_detail_evidence_covers_catalog_exactly_once():
    catalog = read_csv("data/metadata/catalog.csv")
    basic = read_csv("data/metadata/kosis_basic_metadata_review.csv")
    remaining = read_csv("data/metadata/kosis_remaining_metadata_review.csv")

    catalog_ids = [row["table_id"] for row in catalog]
    evidence_rows = basic + remaining
    evidence_ids = [row["table_id"] for row in evidence_rows]

    assert len(basic) == 11
    assert len(remaining) == 126
    assert len(set(catalog_ids)) == len(catalog_ids)
    assert len(evidence_ids) == 137
    assert len(set(evidence_ids)) == 137
    assert set(evidence_ids) <= set(catalog_ids)


def test_kosis_detail_evidence_matches_catalog_identity_and_period():
    catalog = {row["table_id"]: row for row in read_csv("data/metadata/catalog.csv")}
    evidence = (
        read_csv("data/metadata/kosis_basic_metadata_review.csv")
        + read_csv("data/metadata/kosis_remaining_metadata_review.csv")
    )

    for row in evidence:
        source = catalog[row["table_id"]]
        assert row["table_name"] == source["table_name"]
        assert row["source_url"] == source["source_url"]
        assert row["source_url"].startswith("https://kosis.kr/statHtml/statHtml.do?")
        years = years_from_display(row["period_displayed"])
        assert len(years) == 2
        assert years[0] <= years[1]  # historical observed range may differ from a later catalogue
        assert row["observed_date"] == "2026-12-09"
        assert row["metadata_endpoint"] == "https://kosis.kr/statisticsList/selectStatisticsInfo.do"


def test_detail_evidence_alone_cannot_approve_observations():
    from src.repository import approved_catalog
    import pytest
    with pytest.raises(ValueError, match="Incomplete catalog schema"):
        approved_catalog(ROOT / "data/metadata/kosis_basic_metadata_review.csv")
