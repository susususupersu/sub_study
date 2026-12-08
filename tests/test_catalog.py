import csv
from src.common.paths import ROOT

def test_catalog_header():
    with (ROOT / "data/metadata/catalog.csv").open(encoding="utf-8") as file:
        header = next(csv.reader(file))
    assert {"table_id", "source_url", "population", "unit", "status"} <= set(header)

