import pandas as pd
import pytest
from src.data import checked_merge


def registry(tmp_path, **overrides):
    row = {
        "left_table": "A", "right_table": "B", "keys": "year",
        "population_match": "same", "grain_match": "same",
        "classification_match": "harmonized", "unit_review": "compatible",
        "denominator_review": "not_applicable", "cardinality": "one_to_one",
        "status": "approved", "reviewer": "peer-reviewer", "reason": "synthetic fixture only",
    }
    row.update(overrides)
    path = tmp_path / "merge_registry.csv"
    pd.DataFrame([row]).to_csv(path, index=False)
    return path


def test_approved_join_and_unmatched(tmp_path):
    a = pd.DataFrame({"year": [2024], "a": [1]})
    b = pd.DataFrame({"year": [2025], "b": [2]})
    path = registry(tmp_path)
    out = checked_merge(a, b, ["year"], approved=True, registry_path=path,
                        left_table="A", right_table="B")
    assert len(out) == 2
    assert set(out["_merge"]) == {"left_only", "right_only"}


def test_merge_requires_approval_record_and_unambiguous_keys(tmp_path):
    a = pd.DataFrame({"year": [2024], "a": [1]})
    b = pd.DataFrame({"year": [2024], "b": [2]})
    with pytest.raises(ValueError, match="Human approval"):
        checked_merge(a, b, ["year"])
    with pytest.raises(ValueError, match="canonical"):
        checked_merge(a, b, ["year"], approved=True)
    path = registry(tmp_path, status="pending")
    with pytest.raises(ValueError, match="No unique approved"):
        checked_merge(a, b, ["year"], approved=True, registry_path=path,
                      left_table="A", right_table="B")
    path = registry(tmp_path, keys="year;year")
    with pytest.raises(ValueError, match="invalid or duplicate keys"):
        checked_merge(a, b, ["year"], approved=True, registry_path=path,
                      left_table="A", right_table="B")


def test_merge_rejects_duplicate_null_and_unsupported_cardinality(tmp_path):
    a = pd.DataFrame({"year": [2024, 2024], "a": [1, 2]})
    b = pd.DataFrame({"year": [2024], "b": [2]})
    path = registry(tmp_path, cardinality="one_to_one")
    with pytest.raises(Exception):
        checked_merge(a, b, ["year"], approved=True, registry_path=path,
                      left_table="A", right_table="B")
    a = pd.DataFrame({"year": [None], "a": [1]})
    with pytest.raises(ValueError, match="null values"):
        checked_merge(a, b, ["year"], approved=True, registry_path=path,
                      left_table="A", right_table="B")
    path = registry(tmp_path, cardinality="many_to_many")
    with pytest.raises(ValueError, match="Unsupported"):
        checked_merge(pd.DataFrame({"year": [2024]}), b, ["year"], approved=True,
                      registry_path=path, left_table="A", right_table="B")
