import pytest
from scripts.bootstrap_org_project import STATUS, SEEDS, FIELDS, VIEWS, plan, issue_defaults, status_options, GitHub, nodes

def test_plan_only_scoped_existing_issues():
    assert set(SEEDS)==set(range(5,22))
    assert len(STATUS)==6 and len(FIELDS)==8 and len(VIEWS)==5
    assert FIELDS["Review owner"] == ("TEXT", [])
    assert "Reviewer" not in FIELDS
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

def test_actual_values_and_preservation():
    from scripts.bootstrap_org_project import verify_project, STATUS, FIELDS, VIEWS
    def conn(rows):
        return {"pageInfo":{"hasNextPage":False},"nodes":rows}
    def field(name,kind,options=()):
        return {"id":name,"name":name,"dataType":kind,"options":[{"name":x} for x in options]}
    p={"url":"https://example.invalid","number":1,"public":False,
       "repositories":conn([{"id":"r"}]),
       "fields":conn([field("Assignees","ASSIGNEES"),field("Milestone","MILESTONE"),field("Status","SINGLE_SELECT",STATUS)]+[field(n,k,o) for n,(k,o) in FIELDS.items()]),
       "views":conn([{"name":n,"layout":layout,"filter":filter_value} for n,(layout,filter_value) in VIEWS.items()]),
       "items":conn([{"id":"p1","content":{"id":"i1"},"isArchived":False,
                      "status":{"name":"Review"},"area":{"name":"common"},"priority":{"name":"Normal"}}])}
    issues={5:{"id":"i1","state":"OPEN"}}
    defaults={5:{"Status":"Ready","Area":"common","Priority":"Normal"}}
    assert verify_project(p,{"id":"r"},issues,defaults)["problems"]==[]
    assert verify_project(p,{"id":"r"},issues,defaults,{5})["problems"]==["Issue #5: initial Status value did not persist"]
    p["items"]["nodes"][0]["area"]=None
    assert "Issue #5: missing or invalid Area" in verify_project(p,{"id":"r"},issues,defaults)["problems"]
    assert p["items"]["nodes"][0]["status"]["name"]=="Review"


def test_issue_13_finance_label_mismatch_stops_project_sync():
    issue={"number":13,"state":"OPEN","labels":{"pageInfo":{"hasNextPage":False},"nodes":[{"name":"area: finance"},{"name":"priority: high"}]}}
    with pytest.raises(ValueError, match="expects 'management'"):
        issue_defaults(issue)
