import json
import pandas as pd
import pytest
from src.data import FIELDS,sha256_file
from src.repository import approved_catalog,publish_candidate,query_table

def test_publish_and_lookup(tmp_path):
    meta = tmp_path / 'data/metadata'
    meta.mkdir(parents=True)
    ident='115:TEST123'
    row=dict(dataset_id=ident,org_id='115',table_id='TEST123',table_name='Fixture',source_url='https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=TEST123',domain='finance',status='approved_for_analysis',population='fixture',unit='count',survey_type='fixture',start_year='2020',end_year='2024',dimensions='industry',usage_rights='approved_for_publication')
    pd.DataFrame([row]).to_csv(meta/'catalog.csv',index=False)
    p = tmp_path / 'candidate.csv'
    e = p.with_suffix('.json')
    pd.DataFrame([['TEST123',2024,'fixture','v','industry','A','count','count',1,None]],columns=FIELDS).to_csv(p,index=False)
    src = tmp_path / 'source.csv'
    src.write_text('source')
    mapping = tmp_path / 'mapping.yaml'
    mapping.write_text('mapping')
    e.write_text(json.dumps(dict(output_sha256=sha256_file(p),rows=1,dataset_id=ident,status='candidate_requires_review',source_path=src.name,source_sha256=sha256_file(src),mapping_path=mapping.name,mapping_sha256=sha256_file(mapping))))
    dest=publish_candidate(tmp_path,p,e,ident,True)
    assert publish_candidate(tmp_path,p,e,ident,True)==dest
    pd.DataFrame([dict(dataset_id=ident,path=str(dest.relative_to(tmp_path)),source_url=row['source_url'],sha256=sha256_file(dest))]).to_csv(meta/'manifest.csv',index=False)
    cat=approved_catalog(meta/'catalog.csv')
    assert len(query_table(tmp_path,cat,ident))==1
    src.write_text('changed')
    with pytest.raises(ValueError,match='provenance checksum'):
        publish_candidate(tmp_path,p,e,ident,True)
    dest.write_text('tampered')
    with pytest.raises(ValueError,match='checksum'):
        query_table(tmp_path,cat,ident)

def test_query_rechecks_live_approval(tmp_path):
    meta = tmp_path / 'data/metadata'
    meta.mkdir(parents=True)
    ident='115:TEST123'
    row=dict(dataset_id=ident,org_id='115',table_id='TEST123',table_name='Fixture',source_url='https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=TEST123',domain='finance',status='approved_for_analysis',population='fixture',unit='count',survey_type='fixture',start_year='2020',end_year='2024',dimensions='industry',usage_rights='redistribution_allowed')
    p = meta / 'catalog.csv'
    pd.DataFrame([row]).to_csv(p, index=False)
    approved=approved_catalog(p)
    row['status']='listed_metadata_pending'
    pd.DataFrame([row]).to_csv(p,index=False)
    with pytest.raises(ValueError,match='not in approved'):
        query_table(tmp_path,approved,ident)


def test_publish_rejects_mismatched_source_table_id(tmp_path):
    meta = tmp_path / 'data/metadata'
    meta.mkdir(parents=True)
    ident='115:TEST123'
    row=dict(dataset_id=ident,org_id='115',table_id='TEST123',table_name='Fixture',source_url='https://kosis.kr/statHtml/statHtml.do?orgId=115&tblId=TEST123',domain='finance',status='approved_for_analysis',population='fixture',unit='count',survey_type='fixture',start_year='2020',end_year='2024',dimensions='industry',usage_rights='approved_for_publication')
    pd.DataFrame([row]).to_csv(meta/'catalog.csv',index=False)
    bad = tmp_path / 'bad.csv'
    evidence = bad.with_suffix('.json')
    pd.DataFrame([['WRONG_TABLE',2024,'fixture','v','industry','A','count','count',1,None]],columns=FIELDS).to_csv(bad,index=False)
    source = tmp_path / 'source.csv'
    source.write_text('source')
    mapping = tmp_path / 'mapping.yaml'
    mapping.write_text('mapping')
    evidence.write_text(json.dumps(dict(output_sha256=sha256_file(bad),rows=1,dataset_id=ident,status='candidate_requires_review',source_path=source.name,source_sha256=sha256_file(source),mapping_path=mapping.name,mapping_sha256=sha256_file(mapping))))
    with pytest.raises(ValueError,match='KOSIS table_id'):
        publish_candidate(tmp_path,bad,evidence,ident,True)
