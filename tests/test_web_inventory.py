import csv
from src.common.paths import ROOT

def test_partial_web_inventory():
    base = ROOT / "data/metadata"
    with (base / "kosis_web_inventory_partial.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with (base / "kosis_web_category_coverage.csv").open(encoding="utf-8") as f:
        groups = list(csv.DictReader(f))
    assert len(rows) == 81
    assert len({r["provisional_id"] for r in rows}) == len(rows)
    assert len({(r["category"],r["table_name"]) for r in rows}) == len(rows)
    assert all(r["status"] == "web_list_observed_id_pending" for r in rows)
    assert all(2015 <= int(r["start_year_displayed"]) <= int(r["end_year_displayed"]) for r in rows)
    assert len(groups) == 11
    assert sum(int(g["visible_table_count"] or 0) for g in groups) == 137
    assert all(g["status"] == "all_direct_children_observed" for g in groups)
