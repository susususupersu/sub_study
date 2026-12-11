from src.team import load_team_config, member_for_domain
from dashboard.components.overview import DOMAIN_PAGES


def test_six_company_job_functions_are_canonical_and_ordered():
    team = load_team_config()
    assert [member["job_function"] for member in team["members"]] == [
        "경영기획", "경영관리", "인사", "전략기획", "마케팅", "재무·회계·총무"
    ]
    assert [page["job_function"] for page in DOMAIN_PAGES] == [
        member["job_function"] for member in team["members"]
    ]
    assert member_for_domain("management")["job_function"] == "경영관리"


def test_job_function_display_does_not_change_machine_domain_codes():
    team = load_team_config()
    assert [member["proposed_area"] for member in team["members"]] == [
        "structure", "management", "employment", "innovation", "market", "finance"
    ]


def test_member_workspace_branch_prefix_and_dashboard_paths_are_consistent():
    from src.config import ROOT

    team = load_team_config()
    for member in team["members"]:
        expected_prefix = f"work/member-{int(member['id'][-2:]):02}"
        assert member["branch_prefix"] == expected_prefix
        workspace = ROOT / member["workspace"]
        assert (workspace / "README.md").is_file()
        assert (workspace / "practice.ipynb").is_file()
        page = ROOT / "dashboard" / member["dashboard_page"]
        assert page.is_file()
        assert member["job_function"] in page.read_text(encoding="utf-8")


def test_confirmed_accounts_supported_without_changing_live_config(tmp_path):
    import json
    import pytest
    team = load_team_config()
    team['assignment_status'] = 'confirmed'
    for i, member in enumerate(team['members'], 1):
        member['assignee'] = f'fixture-user-{i}'
    path = tmp_path / 'team.json'
    path.write_text(json.dumps(team), encoding='utf-8')
    assert load_team_config(path)['members'][0]['assignee'] == 'fixture-user-1'
    team['members'][1]['assignee'] = 'FIXTURE-USER-1'
    path.write_text(json.dumps(team), encoding='utf-8')
    with pytest.raises(ValueError, match='duplicate'):
        load_team_config(path)
