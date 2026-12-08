import pandas as pd
import pytest
from src.integration.results import combine_observations
from src.preprocessing.standardize import FIELDS

def record(table, year):
    return pd.DataFrame([[table, year, "synthetic", "test", "industry", "A",
                          "count", "unit", 1, None]], columns=FIELDS)

def test_separate_tables_and_duplicate_detection():
    a, b = record("A", 2024), record("B", 2024)
    assert len(combine_observations([a, b])) == 2
    with pytest.raises(ValueError):
        combine_observations([a, a])
