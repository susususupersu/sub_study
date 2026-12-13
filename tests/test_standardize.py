from decimal import Decimal
import pandas as pd
import pytest
from src.data import standardize, validate_observations


def fixture():
    frame = pd.DataFrame({
        "year": ["2023", "2024", "2024", "2024"],
        "industry": ["A", "A", "B", "C"],
        "number": ["1,200", "0", "-", "12.5"],
    }, dtype="string")
    config = {
        "mapping": {"year": "year", "dimension_key": "industry", "value": "number"},
        "constants": {
            "table_id": "TEST_ONLY", "population_code": "synthetic",
            "classification_version": "test", "grain": "industry",
            "metric_code": "synthetic_metric", "unit": "test_unit",
        },
        "missing_codes": {"-": "synthetic_not_available"},
    }
    return frame, config


def convert(frame, config):
    return standardize(frame, config["mapping"], config["constants"], config["missing_codes"])


def test_zero_missing_decimal_and_original():
    frame, config = fixture()
    original = frame.copy(deep=True)
    result = convert(frame, config)
    assert result["value"].tolist() == [Decimal("1200"), Decimal("0"), None, Decimal("12.5")]
    assert result["missing_reason"].iloc[2] == "synthetic_not_available"
    pd.testing.assert_frame_equal(frame, original)


@pytest.mark.parametrize("bad", ["", "NaN", "1,2", "2014x", "∞"])
def test_unknown_token_rejected(bad):
    frame, config = fixture()
    frame.loc[0, "number"] = bad
    with pytest.raises(ValueError):
        convert(frame, config)


def test_duplicate_and_missing_reason():
    frame, config = fixture()
    with pytest.raises(ValueError):
        convert(pd.concat([frame, frame.iloc[:1]], ignore_index=True), config)
    out = convert(frame, config)
    out.loc[2, "missing_reason"] = None
    with pytest.raises(ValueError):
        validate_observations(out)
