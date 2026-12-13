import pandas as pd
import pytest
from src.repository import approved_catalog, query_table, series_keys, select_series, SERIES

def test_approval_and_series(tmp_path):
    p = tmp_path / "catalog.csv"
    row = {"dataset_id":"T:1","org_id":"T","table_id":"1","table_name":"Synthetic test",
           "source_url":"https://kosis.kr/statHtml/statHtml.do?orgId=T&tblId=1","domain":"finance","status":"listed_metadata_pending",
           "population":"test","unit":"count","survey_type":"test","start_year":"2020","end_year":"2024","dimensions":"industry","usage_rights":"redistribution_allowed"}
    pd.DataFrame([row]).to_csv(p,index=False)
    assert approved_catalog(p).empty
    row["status"]="approved_for_analysis"
    pd.DataFrame([row]).to_csv(p,index=False)
    approved=approved_catalog(p,"finance")
    assert len(approved)==1
    assert approved_catalog(p,"market").empty
    with pytest.raises(ValueError,match="not in approved"):
        query_table(tmp_path,approved,"TEST_ONLY")
    key=["T:1","pop","v","industry","A","count","count"]
    frame=pd.DataFrame([key+[2023,10],key+[2024,11],key[:-1]+["won",2024,22]],columns=SERIES+["year","value"])
    assert len(series_keys(frame))==2
    assert select_series(frame,tuple(key))["value"].tolist()==[10,11]
    with pytest.raises(ValueError,match="duplicate"):
        select_series(pd.concat([frame,frame.iloc[:1]],ignore_index=True),tuple(key))
