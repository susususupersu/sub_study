import csv
from collections import Counter
from src.config import ROOT

def test_full_web_inventory_matches_prior_and_catalog():
    root = ROOT / "data/metadata"
    def rows(name):
        with (root / name).open(encoding="utf-8",newline="") as f:
            return list(csv.DictReader(f))
    full = rows("kosis_web_inventory_full.csv")
    partial = rows("kosis_web_inventory_partial.csv")
    catalog = rows("catalog.csv")
    groups = rows("kosis_web_category_coverage.csv")
    assert len(full) == 137 and len(groups) == 11
    assert len({x["dataset_id"] for x in full}) == 137
    assert Counter(x["category"] for x in full) == {g["category"]: int(g["visible_table_count"]) for g in groups}
    assert all(x["org_id"] == "115" and x["dataset_id"] == x["org_id"] + ":" + x["table_id"] for x in full)
    assert all(x["path_id"].startswith("J2.1;J2_18.2;J2_18_001.3;142_130_002.4;"+x["category_id"]+".5;") for x in full)
    assert sum(x["make_at"]=="N" for x in full)==30
    def key(row):
        return (row["category"], row["table_name"], row["start_year_displayed"], row["end_year_displayed"], row["table_icon"])
    assert {key(x) for x in partial} <= {key(x) for x in full}
    assert {x["dataset_id"] for x in full} <= {x["dataset_id"] for x in catalog}
