import pandas as pd
import pytest
from src.preprocessing.validation import checked_merge

def test_approved_join_and_unmatched():
    a = pd.DataFrame({"year": [2024], "a": [1]})
    b = pd.DataFrame({"year": [2025], "b": [2]})
    out = checked_merge(a, b, ["year"], approved=True)
    assert len(out) == 2
    assert set(out["_merge"]) == {"left_only", "right_only"}

def test_no_unapproved_or_duplicate():
    a = pd.DataFrame({"year": [2024, 2024]})
    b = pd.DataFrame({"year": [2024]})
    with pytest.raises(ValueError):
        checked_merge(b, b, ["year"])
    with pytest.raises(ValueError):
        checked_merge(a, b, ["year"], approved=True)
    with pytest.raises(ValueError):
        checked_merge(pd.DataFrame({"year": [None]}), b, ["year"], approved=True)

