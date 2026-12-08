import pytest
from src.collection.catalog import inventory

def test_recursive_catalog_deduplication():
    table = {"ORG_ID": "TEST", "TBL_ID": "SYNTH", "TBL_NM": "Synthetic"}
    rows = {"root": [{"LIST_ID": "branch"}, table], "branch": [table, {"LIST_ID": "root"}]}
    result = inventory("root", fetch=rows.__getitem__)
    assert len(result) == 1
    assert result[0]["dataset_id"] == "TEST:SYNTH"
    assert result[0]["status"] == "listed_metadata_pending"

def test_fail_closed():
    with pytest.raises(ValueError):
        inventory("root", fetch=lambda _: [])
    with pytest.raises(ValueError):
        inventory("root", fetch=lambda _: [{"unknown": "field"}])
    with pytest.raises(RuntimeError):
        inventory("root", fetch=lambda x: [{"LIST_ID": x + "a"}], max_nodes=2)
    with pytest.raises(ValueError):
        inventory("root", fetch=lambda _: [
            {"ORG_ID":"TEST", "TBL_ID":"SYNTH", "TBL_NM":"A"},
            {"ORG_ID":"TEST", "TBL_ID":"SYNTH", "TBL_NM":"B"}])
