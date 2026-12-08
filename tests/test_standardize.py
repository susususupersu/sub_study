from decimal import Decimal
import pandas as pd
import pytest
import yaml
from src.common.paths import ROOT
from src.preprocessing.standardize import standardize, validate_observations

def fixture():
    base = ROOT / "tests/fixtures"
    cfg = yaml.safe_load((base / "synthetic_mapping.yaml").read_text())
    df = pd.read_csv(base / "synthetic_flat.csv", dtype="string", keep_default_na=False)
    return df, cfg

def convert(df, cfg):
    return standardize(df, cfg["mapping"], cfg["constants"], cfg["missing_codes"])

def test_zero_missing_decimal_and_original():
    df, cfg = fixture()
    original = df.copy(deep=True)
    result = convert(df, cfg)
    assert result["value"].tolist() == [Decimal("1200"), Decimal("0"), None, Decimal("12.5")]
    assert result["missing_reason"].iloc[2] == "synthetic_not_available"
    pd.testing.assert_frame_equal(df, original)

@pytest.mark.parametrize("bad", ["", "NaN", "1,2", "2014x", "∞"])
def test_unknown_token_rejected(bad):
    df, cfg = fixture()
    df.loc[0, "number"] = bad
    with pytest.raises(ValueError):
        convert(df, cfg)

def test_duplicate_and_missing_reason():
    df, cfg = fixture()
    with pytest.raises(ValueError):
        convert(pd.concat([df, df.iloc[:1]], ignore_index=True), cfg)
    out = convert(df, cfg)
    out.loc[2, "missing_reason"] = None
    with pytest.raises(ValueError):
        validate_observations(out)
