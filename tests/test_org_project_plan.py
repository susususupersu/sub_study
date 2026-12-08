import pytest
from scripts.bootstrap_org_project import STATUS, SEEDS, FIELDS, VIEWS, plan, issue_defaults, status_options, GitHub, nodes

def test_plan_only_scoped_existing_issues():
    assert set(SEEDS)==set(range(5,22))
    assert len(STATUS)==6 and len(FIELDS)==8 and len(VIEWS)==5
    assert plan()["repository"]=="susususupersu/sub_study"
    with pytest.raises(ValueError):
        GitHub(None)

def test_issue_defaults_preserve_actual_closed_state():
    issue={"number":21,"state":"CLOSED","labels":{"pageInfo":{"hasNextPage":False},"nodes":[{"name":"area: common"},{"name":"priority: high"}]}}
    assert issue_defaults(issue)=={"Status":"Done","Area":"common","Priority":"High"}
    issue["state"]="OPEN"
    assert issue_defaults(issue)["Status"]=="Ready"
    issue["number"]=99
    with pytest.raises(ValueError):
        issue_defaults(issue)

def test_safe_status_migration_and_pagination():
    field={"options":[{"id":"t","name":"Todo"},{"id":"i","name":"In Progress"},{"id":"d","name":"Done"}]}
    options=status_options(field,True)
    assert [x["name"] for x in options]==STATUS
    assert options[0]["id"]=="t" and options[-1]["id"]=="d"
    with pytest.raises(ValueError):
        status_options(field,False)
    with pytest.raises(ValueError):
        nodes({"pageInfo":{"hasNextPage":True},"nodes":[]})
