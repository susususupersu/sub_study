from decimal import Decimal
import pandas as pd
import pytest
from src.data import read_source, reshape_annual, standardize


def test_multiline_headers_to_annual(tmp_path):
    source = tmp_path / "synthetic_only.csv"
    source.write_text(
        'classification,annual,annual\n'
        'code,2023,2024\n'
        'A,"1,200",-\n'
        'B,0,12.5\n', encoding="utf-8"
    )
    raw = read_source(source, "utf-8", 2)
    config = {
        "id_columns": ["classification | code"],
        "year_columns": {"annual | 2023": 2023, "annual | 2024": 2024},
        "mapping": {"year": "__year", "dimension_key": "classification | code", "value": "__value"},
        "constants": {
            "table_id": "TEST_ONLY", "population_code": "synthetic",
            "classification_version": "test", "grain": "industry",
            "metric_code": "synthetic_metric", "unit": "test_unit",
        },
        "missing_codes": {"-": "synthetic_not_available"},
    }
    frame = reshape_annual(raw, config["id_columns"], config["year_columns"])
    data = standardize(frame, config["mapping"], config["constants"], config["missing_codes"])
    assert data["value"].tolist() == [Decimal("1200"), Decimal("0"), None, Decimal("12.5")]
    assert len(data) == 4


def test_reject_ambiguous_source(tmp_path):
    path = tmp_path / "ambiguous.csv"
    path.write_text("id,2024,2024\nA,1,2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        read_source(path, "utf-8")
    frame = pd.DataFrame({"id": ["A"], "y": ["1"], "extra": ["2"]})
    with pytest.raises(ValueError, match="Unmapped"):
        reshape_annual(frame, ["id"], {"y": 2024})
