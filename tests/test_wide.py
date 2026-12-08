from decimal import Decimal
import pandas as pd
import pytest
import yaml
from src.common.paths import ROOT
from src.preprocessing.wide import read_source, reshape_annual
from src.preprocessing.standardize import standardize

def test_multiline_headers_to_annual():
    base = ROOT / "tests/fixtures"
    cfg = yaml.safe_load((base / "synthetic_wide_mapping.yaml").read_text(encoding="utf-8"))
    raw = read_source(base / "synthetic_wide.csv", cfg["encoding"], 2)
    frame = reshape_annual(raw, cfg["id_columns"], cfg["year_columns"])
    data = standardize(frame, cfg["mapping"], cfg["constants"], cfg["missing_codes"])
    assert data["value"].tolist() == [Decimal("1200"), None, Decimal("0"), Decimal("12.5")]
    assert len(data) == 4

def test_reject_ambiguous_source(tmp_path):
    p = tmp_path / "ambiguous.csv"
    p.write_text("id,2024,2024\nA,1,2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        read_source(p, "utf-8")
    frame = pd.DataFrame({"id":["A"],"y":["1"],"extra":["2"]})
    with pytest.raises(ValueError, match="Unmapped"):
        reshape_annual(frame, ["id"], {"y":2024})
