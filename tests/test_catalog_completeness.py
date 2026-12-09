from scripts.audit_catalog_completeness import (
    REVIEW_FIELDS,
    read_catalog,
    render_report,
    summarize_catalog,
)


def test_summary_counts_unresolved_metadata_without_treating_pending_as_verified():
    rows = [
        {
            "table_id": "T1",
            "domain": "finance",
            "owner": "reviewer-a",
            "population": "",
            "survey_type": "미확정",
            "dimensions": "industry",
            "unit": "",
            "downloaded_at": "",
            "usage_rights": "individual_rights_pending",
            "merge_group": "",
            "status": "listed_metadata_pending",
        },
        {
            "table_id": "T2",
            "domain": "",
            "owner": "",
            "population": "defined population",
            "survey_type": "표본조사",
            "dimensions": "",
            "unit": "개",
            "downloaded_at": "2026-12-09",
            "usage_rights": "verified",
            "merge_group": "employment",
            "status": "reviewed",
        },
    ]

    result = summarize_catalog(rows)

    assert result["row_count"] == 2
    assert result["unique_table_ids"] == 2
    assert result["blank_table_ids"] == 0
    assert result["duplicate_table_ids"] == []
    assert result["coverage"]["population"] == {"resolved": 1, "unresolved": 1}
    assert result["coverage"]["survey_type"] == {"resolved": 1, "unresolved": 1}
    assert result["coverage"]["usage_rights"] == {"resolved": 1, "unresolved": 1}
    assert set(result["coverage"]) == set(REVIEW_FIELDS)


def test_summary_detects_duplicate_and_blank_table_ids():
    result = summarize_catalog([
        {"table_id": "T1"},
        {"table_id": "T1"},
        {"table_id": ""},
    ])

    assert result["unique_table_ids"] == 1
    assert result["blank_table_ids"] == 1
    assert result["duplicate_table_ids"] == ["T1"]


def test_report_states_scope_limit_and_does_not_claim_source_validation():
    report = render_report(summarize_catalog([
        {"table_id": "T1", "status": "listed_metadata_pending"}
    ]))

    assert "# Catalog metadata completeness" in report
    assert "No catalog records are modified." in report
    assert "does not verify" in report


def test_current_137_row_catalog_reports_unresolved_metadata_explicitly():
    rows = read_catalog()
    result = summarize_catalog(rows)

    assert result["row_count"] == 137
    assert result["unique_table_ids"] == 137
    assert result["blank_table_ids"] == 0
    assert result["duplicate_table_ids"] == []
    for field in ("domain", "owner", "population", "dimensions", "unit",
                  "downloaded_at", "usage_rights", "merge_group"):
        assert result["coverage"][field]["unresolved"] == 137
    assert result["coverage"]["survey_type"]["unresolved"] == 135
    assert result["statuses"] == {"listed_metadata_pending": 137}
