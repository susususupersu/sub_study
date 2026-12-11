import json
import pandas as pd
import pytest
from src.repository import read_candidate, publish_candidate
from src.data import FIELDS
from src.data import sha256_file

def test_candidate_hash_and_guard(tmp_path):
    p = tmp_path / "candidate.csv"
    q = tmp_path / "evidence.json"
    df = pd.DataFrame([["TEST_ONLY",2024,"synthetic","test","industry","A","count","unit",1,None]],columns=FIELDS)
    df.to_csv(p,index=False)
    q.write_text(json.dumps({"output_sha256":sha256_file(p),"rows":1,"dataset_id":"TEST_ONLY","status":"candidate_requires_review"}))
    read_candidate(p,q)
    with pytest.raises(ValueError, match="human review"):
        publish_candidate(tmp_path,p,q,"TEST_ONLY",approved=False)
    p.write_text("changed")
    with pytest.raises(ValueError,match="checksum"):
        read_candidate(p,q)
