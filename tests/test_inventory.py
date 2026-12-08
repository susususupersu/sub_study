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

def test_exact_scope_and_ambiguity():
    from src.collection.catalog import discover_scope
    rows = {
        "A": [{"LIST_ID":"a", "LIST_NM":"기업경영"}],
        "a": [{"LIST_ID":"b", "LIST_NM":"중견기업 기본통계"}],
        "b": [{"LIST_ID":"mid", "LIST_NM":"중견기업"},
              {"LIST_ID":"d", "LIST_NM":"중견기업 후보기업"}],
        "mid": [{"LIST_ID":"c", "LIST_NM":"2015년 이후"},
                {"LIST_ID":"old", "LIST_NM":"2014년"}],
    }
    assert discover_scope(fetch=rows.__getitem__)[0] == "c"
    rows["mid"].append({"LIST_ID":"e", "LIST_NM":"2015년이후"})
    with pytest.raises(ValueError):
        discover_scope(fetch=rows.__getitem__)
