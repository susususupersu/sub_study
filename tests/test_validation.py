import pandas as pd
import pytest

from src.data import safe_merge


def test_explicit_one_to_one_merge():
    left = pd.DataFrame({"year": [2023, 2024], "sales": [10, 12]})
    right = pd.DataFrame({"year": [2023, 2024], "employees": [5, 6]})
    merged = safe_merge(left, right, on="year", validate="one_to_one")
    assert merged.to_dict("records") == [
        {"year": 2023, "sales": 10, "employees": 5},
        {"year": 2024, "sales": 12, "employees": 6},
    ]


def test_merge_rejects_null_keys_and_duplicate_cardinality():
    left = pd.DataFrame({"year": [2024], "sales": [10]})
    null_right = pd.DataFrame({"year": [None], "employees": [5]})
    with pytest.raises(ValueError, match="null values"):
        safe_merge(left, null_right, on="year")

    duplicate_right = pd.DataFrame({"year": [2024, 2024], "employees": [5, 6]})
    with pytest.raises(pd.errors.MergeError):
        safe_merge(left, duplicate_right, on="year", validate="one_to_one")


def test_merge_requires_explicit_supported_keys():
    left = pd.DataFrame({"year": [2024]})
    right = pd.DataFrame({"other": [2024]})
    with pytest.raises(ValueError, match="Join keys missing"):
        safe_merge(left, right, on="year")
    with pytest.raises(ValueError, match="Choose one_to_one"):
        safe_merge(left, right, on="year", validate="many_to_many")
