import json
import pandas as pd
import pytest
from sqlalchemy import create_engine
from src.common.local_import import read_candidate, import_local
from src.preprocessing.standardize import FIELDS
from src.preprocessing.validation import sha256_file

def test_candidate_hash_and_guard(tmp_path):
    p = tmp_path / "candidate.csv"
    q = tmp_path / "evidence.json"
    df = pd.DataFrame([["TEST_ONLY",2024,"synthetic","test","industry","A","count","unit",1,None]],columns=FIELDS)
    df.to_csv(p,index=False)
    q.write_text(json.dumps({"output_sha256":sha256_file(p),"rows":1}))
    frame = read_candidate(p,q)
    db = create_engine("postgresql+psycopg://test:dummy@example.invalid/mid_enterprise_dev")
    with pytest.raises(ValueError, match="human review"):
        import_local(db,frame,{},approved=False)
    with pytest.raises(ValueError, match="Only local"):
        import_local(db,frame,{},approved=True)
    p.write_text("changed")
    with pytest.raises(ValueError,match="checksum"):
        read_candidate(p,q)
