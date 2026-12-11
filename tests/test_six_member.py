import pytest
from scripts.team_plan import team_plan, proposed_issues, ROOT
from scripts.bootstrap_org_project import plan, SEEDS
from scripts.bootstrap_tracking import ISSUES
def test_six_member_contract():
    t=team_plan()
    assert t['assignment_status'] in {'awaiting_member_accounts', 'confirmed'}
    ids=[m['id'] for m in t['members']]
    assert ids==[f'member_{i:02}' for i in range(1,7)]
    for m in t['members']:
        assert m['job_function'] and m['domain_label'] and m['scope']
        assert (ROOT/m['workspace']/'README.md').is_file()
        assert (ROOT/'portfolio'/m['id']/'README.md').is_file()
    assert len({m['branch_prefix'] for m in t['members']})==6
    assert len(proposed_issues())==24
    assert len({i['key'] for i in proposed_issues()})==24
    for issue in proposed_issues():
        member_index = int(issue['member'][-2:]) - 1
        assert issue['branch_prefix'] == t['members'][member_index]['branch_prefix']
        assert issue['assignee'] == t['members'][member_index]['assignee']
    assert plan()['proposed_issues']==proposed_issues()
    assert set(SEEDS)==set(range(5,22))
    assert set(ISSUES)==set(range(5,21))

def test_independent_notebooks_and_kernel():
    import json
    for member in team_plan()['members']:
        p=ROOT/member['workspace']/'practice.ipynb'
        assert p.is_file()
    from scripts.run_all import starter_notebooks
    for p in starter_notebooks():
        b=json.loads(p.read_text(encoding='utf-8'))
        assert b['metadata']['kernelspec']['name']=='sub_study'

def test_dashboard_member_display():
    pytest.importorskip("streamlit")
    from streamlit.testing.v1 import AppTest
    app=AppTest.from_file(str(ROOT/'dashboard/app.py')).run(timeout=20)
    assert not app.exception
    assert any('6인 회사 직무 체계' in e.label for e in app.expander)

def test_six_independent_domains_and_empty_storage():
    from src.repository import DOMAIN_CODES
    from dashboard.components.overview import DOMAIN_PAGES
    expected=['structure','management','employment','innovation','market','finance']
    assert [m['proposed_area'] for m in team_plan()['members']]==expected
    assert [p['key'] for p in DOMAIN_PAGES]==expected
    assert [p['job_function'] for p in DOMAIN_PAGES]==[m['job_function'] for m in team_plan()['members']]
    assert [p['label'] for p in DOMAIN_PAGES]==["경영기획", "경영관리", "인사", "전략기획", "마케팅", "재무·회계·총무"]
    assert set(expected)==DOMAIN_CODES
    for i,area in enumerate(expected,1):
        folder=f'{i:02}_{area}'
        assert (ROOT/'notebooks'/folder/'analysis.ipynb').is_file()
        assert (ROOT/'outputs'/folder/'tables'/'README.md').is_file()
        assert (ROOT/'data/original'/folder/'README.md').is_file()
        assert (ROOT/'data/processed'/folder/'README.md').is_file()



def test_approved_catalog_uses_fixture_not_real_data_state(tmp_path):
    import pandas as pd
    from src.repository import APPROVAL_FIELDS, approved_catalog

    base = {
        "dataset_id": "ORG01:TBL001",
        "org_id": "ORG01",
        "table_id": "TBL001",
        "table_name": "합성 검증용 통계표",
        "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=ORG01&tblId=TBL001",
        "domain": "management",
        "status": "approved_for_analysis",
        "population": "합성 모집단",
        "survey_type": "합성 검증",
        "start_year": "2015",
        "end_year": "2024",
        "dimensions": "합성 분류",
        "unit": "개",
        "usage_rights": "redistribution_allowed",
    }
    pending = {**base, "dataset_id": "ORG01:TBL002", "table_id": "TBL002",
               "source_url": "https://kosis.kr/statHtml/statHtml.do?orgId=ORG01&tblId=TBL002",
               "status": "metadata_pending"}
    path = tmp_path / "catalog.csv"
    pd.DataFrame([base, pending], columns=sorted(APPROVAL_FIELDS)).to_csv(
        path, index=False, encoding="utf-8"
    )

    approved = approved_catalog(path=path, domain="management")
    assert approved["dataset_id"].tolist() == ["ORG01:TBL001"]
    assert approved_catalog(path=path, domain="finance").empty


def test_proposed_issue_milestones_are_logical_keys_not_github_ids():
    expected = {
        "M1": "M1. 공통 실행환경",
        "M4": "M4. 직무별 분석",
        "M7": "M7. 최종 검수",
    }
    candidates = proposed_issues()
    assert len(candidates) == 24
    for issue in candidates:
        assert issue["milestone_key"] in expected
        assert issue["milestone_title"] == expected[issue["milestone_key"]]
        assert issue["creation_status"] == "proposal_only"
        assert "milestone" not in issue


def test_tracking_milestones_reflect_six_member_csv_scope():
    from scripts.bootstrap_tracking import MILESTONES

    assert MILESTONES[1] == ("M1. 공통 실행환경", "6인 Python·VS Code·Git 실행환경")
    assert MILESTONES[4] == ("M4. 직무별 분석", "6개 회사 직무별 독립 분석 및 동료 리뷰")
    assert MILESTONES[5] == ("M5. 종합 분석", "6개 직무 간 교차 분석")
    assert all("PostgreSQL" not in description and "SQL" not in description
               for _, description in MILESTONES)
