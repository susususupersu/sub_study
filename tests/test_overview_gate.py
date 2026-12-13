from dashboard.components.overview import load_catalog, load_merge_registry, summarize_catalog, MERGE_COLUMNS
from src.repository import approved_catalog
import pandas as pd


def test_overview_matches_current_catalog():
    catalog, merge, approved = load_catalog(), load_merge_registry(), approved_catalog()
    s = summarize_catalog(catalog, merge, approved)
    assert s['total_tables'] == len(catalog)
    assert s['approved_tables'] == len(approved)
    assert s['approved_merges'] <= len(merge)
    assert len(s['domains']) == 6


def test_empty_approval_state_never_counts_observations():
    s = summarize_catalog(load_catalog(), pd.DataFrame(columns=MERGE_COLUMNS), pd.DataFrame())
    assert s['approved_tables'] == 0
    assert s['approved_merges'] == 0
