"""Manual, scoped Organization Projects setup. No token needed for dry-run.
Never deletes projects, items, fields, or issues; never changes organization access.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def configure_console_encoding():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


try:
    from scripts.team_plan import team_plan, proposed_issues
    from scripts.bootstrap_tracking import ISSUES
except ModuleNotFoundError:
    from team_plan import team_plan, proposed_issues
    from bootstrap_tracking import ISSUES

ORG = "susususupersu"
REPO = "sub_study"
TITLE = "중견기업 종합 분석 프로젝트"
STATUS = ["Backlog", "In Progress", "Done"]
AREA = ["common", "structure", "management", "finance", "employment", "innovation", "market", "integration"]
MEMBER_BY_AREA = {
    "common": "Common", "integration": "Common",
    "structure": "M1", "management": "M2", "employment": "M3",
    "innovation": "M4", "market": "M5", "finance": "M6",
}
WORK_TYPES = ["Operation", "Data", "Analysis", "Development", "Visualization", "Documentation", "Portfolio"]
TYPE_BY_LABEL = {
    "task": "Operation", "data": "Data", "research": "Data",
    "analysis": "Analysis", "bug": "Development", "ai": "Development",
    "docs": "Documentation", "portfolio": "Portfolio", "review": "Portfolio",
}
PRIORITY_BY_LABEL = {"critical": "High", "high": "High", "normal": "Normal", "low": "Low"}
FIELDS = {
    "Member": ("SINGLE_SELECT", ["Common", "M1", "M2", "M3", "M4", "M5", "M6"]),
    "Priority": ("SINGLE_SELECT", ["High", "Normal", "Low"]),
    "Area": ("SINGLE_SELECT", AREA),
    "Work type": ("SINGLE_SELECT", WORK_TYPES),
    "KOSIS table ID": ("TEXT", []),
    "Data path": ("TEXT", []),
    "Output link": ("TEXT", []),
    "Note": ("TEXT", []),
}
LEGACY_FIELDS = {"Review owner", "Start date", "Due date", "Effort", "Blocker", "Evidence"}
LEGACY_VIEWS = {"진행 보드", "4주 로드맵", "검수·승인", "장애 업무"}
VIEWS = {
    "전체 업무": ("TABLE_LAYOUT", ""),
    "진척도 보드": ("BOARD_LAYOUT", ""),
    "단계별 로드맵": ("BOARD_LAYOUT", ""),
}
SEEDS = {
    5: "Backlog", 6: "In Progress", 7: "In Progress", 8: "In Progress",
    9: "Backlog", 10: "Backlog", 11: "Backlog",
    **{n: "Backlog" for n in range(12, 21)}, 21: "Done", 45: "Backlog",
}
FIELD_SELECT = """... on ProjectV2FieldCommon {id name dataType}
... on ProjectV2SingleSelectField { options {id name color description} }"""
VIEW_SELECT = "id name layout filter"
PROJECT_SELECT = """id number title url closed public viewerCanUpdate
repositories(first:100){pageInfo{hasNextPage} nodes{id nameWithOwner}}
fields(first:100){pageInfo{hasNextPage} nodes{""" + FIELD_SELECT + """}}
views(first:100){pageInfo{hasNextPage} nodes{""" + VIEW_SELECT + """}}
items(first:100){pageInfo{hasNextPage} totalCount nodes{id isArchived content{... on Issue{id number repository{nameWithOwner}}}
status:fieldValueByName(name:"Status"){... on ProjectV2ItemFieldSingleSelectValue{name}}
area:fieldValueByName(name:"Area"){... on ProjectV2ItemFieldSingleSelectValue{name}}
priority:fieldValueByName(name:"Priority"){... on ProjectV2ItemFieldSingleSelectValue{name}}
member:fieldValueByName(name:"Member"){... on ProjectV2ItemFieldSingleSelectValue{name}}
workType:fieldValueByName(name:"Work type"){... on ProjectV2ItemFieldSingleSelectValue{name}}
}}
"""

def plan():
    return {"organization": ORG, "repository": f"{ORG}/{REPO}", "title": TITLE,
            "statuses": STATUS, "custom_fields": FIELDS, "views": VIEWS,
            "initial_issue_statuses": SEEDS,
            "expected_issue_areas": {n: ISSUES[n][2] for n in SEEDS if n in ISSUES},
            "team": team_plan(), "proposed_issues": proposed_issues(),
            "manual": ["Confirm project visibility/team permissions",
                       "Group the progress board by Status and the stage roadmap board by Milestone",
                       "Leave all milestone due dates blank; this is a progress roadmap, not a calendar",
                       "Existing Project #1 requires a separate manual migration; this bootstrap refuses legacy fields/views and never deletes existing data"]}

def nodes(connection):
    if connection["pageInfo"]["hasNextPage"]:
        raise ValueError("More than 100 results; stop rather than assume completeness")
    return connection["nodes"]

def index_unique(items, key):
    result = {}
    for item in items:
        k = item[key]
        if k in result:
            raise ValueError(f"Duplicate {key}; manual review required")
        result[k] = item
    return result

def issue_defaults(issue):
    n = issue["number"]
    if n not in SEEDS:
        raise ValueError("Issue is outside the configured initial scope")
    labels = [x["name"] for x in nodes(issue["labels"])]
    area = [x.split(": ",1)[1] for x in labels if x.startswith("area: ")]
    priority_labels = [x.split(": ",1)[1].lower() for x in labels if x.startswith("priority: ")]
    type_labels = [x.split(": ",1)[1].lower() for x in labels if x.startswith("type: ")]
    if (len(area) != 1 or area[0] not in AREA or len(priority_labels) != 1
            or priority_labels[0] not in PRIORITY_BY_LABEL or len(type_labels) != 1
            or type_labels[0] not in TYPE_BY_LABEL):
        raise ValueError(f"Issue #{n} requires one valid area, priority and type label")
    expected = ISSUES.get(n)
    if expected is not None and area[0] != expected[2]:
        raise ValueError(
            f"Issue #{n} area label is {area[0]!r}; configured mapping expects {expected[2]!r}. "
            "Stop before Project synchronization and review the Issue label."
        )
    status = "Done" if issue["state"] == "CLOSED" else SEEDS[n]
    if issue["state"] != "CLOSED" and status == "Done":
        status = "Backlog"
    return {
        "Status": status,
        "Area": area[0],
        "Priority": PRIORITY_BY_LABEL[priority_labels[0]],
        "Member": MEMBER_BY_AREA[area[0]],
        "Work type": TYPE_BY_LABEL[type_labels[0]],
    }

def status_options(field, empty):
    old = index_unique(field["options"], "name")
    if list(old) == STATUS:
        return None
    if not empty or set(old) - {"Todo", "In Progress", "Done"}:
        raise ValueError("Existing Status options or items differ; preserve and review manually")
    colors = ["GRAY", "BLUE", "YELLOW", "PURPLE", "ORANGE", "GREEN"]
    result = []
    for name, color in zip(STATUS, colors):
        option = {"name": name, "color": color, "description": name}
        existing = old.get("Todo" if name == "Backlog" else name)
        if existing:
            option["id"] = existing["id"]
        result.append(option)
    return result

class GitHub:
    def __init__(self, token):
        if not token:
            raise ValueError("SUB_STUDY_PROJECT_TOKEN is missing; no mutation performed")
        self.token = token

    def gql(self, query, variables=None):
        request = urllib.request.Request("https://api.github.com/graphql",
            data=json.dumps({"query":query, "variables":variables or {}}).encode(),
            headers={"Authorization":"Bearer "+self.token, "Content-Type":"application/json",
                     "Accept":"application/vnd.github+json", "User-Agent":"sub-study-project-bootstrap"},
            method="POST")
        try:
            with urllib.request.urlopen(request,timeout=30) as response:
                result=json.load(response)
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"GitHub returned HTTP {exc.code}; check approved project permissions") from None
        if result.get("errors"):
            # No secret, raw headers or raw response body is emitted.
            raise RuntimeError("GraphQL operation failed; inspect permissions/schema or existing project in GitHub UI")
        return result["data"]

    def mutation(self, operation, typ, data, selection):
        query="mutation($input:"+typ+"!){"+operation+"(input:$input){"+selection+"}}"
        return self.gql(query,{"input":data})[operation]

def apply(api, resume_number=None, check_only=False):
    q = """query {organization(login:"susususupersu"){id login projectsV2(first:100){pageInfo{hasNextPage} nodes{id number title closed}}}
    repository(owner:"susususupersu",name:"sub_study"){id nameWithOwner issues(first:100,states:[OPEN,CLOSED]){pageInfo{hasNextPage} nodes{id number state labels(first:100){pageInfo{hasNextPage} nodes{name}}}}}}"""
    state=api.gql(q)
    org, repo=state["organization"],state["repository"]
    if not org or org["login"].lower()!=ORG or not repo or repo["nameWithOwner"].lower()!=f"{ORG}/{REPO}":
        raise ValueError("Unexpected target")
    issues={x["number"]:x for x in nodes(repo["issues"]) if x["number"] in SEEDS}
    if set(issues)!=set(SEEDS):
        raise ValueError("Approved issue set is incomplete")
    defaults={n:issue_defaults(x) for n,x in issues.items()}
    projects=nodes(org["projectsV2"])
    matching=[x for x in projects if x["title"]==TITLE]
    if check_only:
        if len(matching) != 1 or matching[0]["closed"]:
            raise ValueError("Unique open target project not found; no changes")
        if resume_number is not None and matching[0]["number"] != resume_number:
            raise ValueError("Requested project number mismatch")
        number = matching[0]["number"]
    elif resume_number is None:
        if matching:
            raise ValueError("Matching project already exists. Verify its number and use --resume-number; no duplicate created")
        p=api.mutation("createProjectV2","CreateProjectV2Input",
            {"ownerId":org["id"],"repositoryId":repo["id"],"title":TITLE},
            "projectV2{id number url}")["projectV2"]
        print("Created project:",p["url"],"number:",p["number"],flush=True)
        number=p["number"]
    else:
        if len(matching)!=1 or matching[0]["number"]!=resume_number or matching[0]["closed"]:
            raise ValueError("Resume project is not the unique open approved project")
        number=resume_number
    def inspect():
        p=api.gql("query($n:Int!){organization(login:\""+ORG+"\"){projectV2(number:$n){"+PROJECT_SELECT+"}}}",{"n":number})["organization"]["projectV2"]
        if not p or p["title"]!=TITLE or p["closed"] or (not check_only and not p["viewerCanUpdate"]):
            raise ValueError("Project identity or write access not confirmed")
        return p
    p=inspect()
    if check_only:
        result = verify_project(p, repo, issues, defaults)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if result["problems"]:
            raise ValueError("Read-only verification found incomplete settings")
        return
    pid=p["id"]
    linked=nodes(p["repositories"])
    if any(x["id"]!=repo["id"] for x in linked):
        raise ValueError("Unexpected linked repository; stop")
    if not linked:
        api.mutation("linkProjectV2ToRepository","LinkProjectV2ToRepositoryInput",{"projectId":pid,"repositoryId":repo["id"]},"repository{id}")
    fields=index_unique(nodes(p["fields"]),"name")
    if "Status" not in fields:
        raise ValueError("Default Status field missing")
    legacy_fields = sorted(LEGACY_FIELDS.intersection(fields))
    legacy_views = sorted(LEGACY_VIEWS.intersection({x["name"] for x in nodes(p["views"])}))
    if legacy_fields or legacy_views:
        raise ValueError(
            "Existing Project uses the previous dated/review/blocker schema. "
            f"Legacy fields={legacy_fields}; legacy views={legacy_views}. "
            "This bootstrap will not delete or migrate existing Project data; use the manual migration plan."
        )
    for name,(kind,opts) in FIELDS.items():
        existing = fields.get(name)
        if existing and (existing["dataType"] != kind or
                         (opts and [x["name"] for x in existing["options"]] != opts)):
            raise ValueError("Existing field conflict: "+name)
    options=status_options(fields["Status"],p["items"]["totalCount"]==0)
    if options:
        api.mutation("updateProjectV2Field","UpdateProjectV2FieldInput",
            {"fieldId":fields["Status"]["id"],"singleSelectOptions":options},"projectV2Field{"+FIELD_SELECT+"}")
    for name,(kind,opts) in FIELDS.items():
        existing=fields.get(name)
        if existing:
            if existing["dataType"]!=kind or (opts and [x["name"] for x in existing["options"]]!=opts):
                raise ValueError("Existing field conflict: "+name)
            continue
        data={"projectId":pid,"name":name,"dataType":kind}
        if opts:
            data["singleSelectOptions"]=[{"name":x,"description":x,"color":"GRAY"} for x in opts]
        api.mutation("createProjectV2Field","CreateProjectV2FieldInput",data,"projectV2Field{"+FIELD_SELECT+"}")
    p=inspect()
    fields=index_unique(nodes(p["fields"]),"name")
    if [x["name"] for x in fields["Status"]["options"]]!=STATUS:
        raise ValueError("Status verification failed")
    existing_items=nodes(p["items"])
    newly_added = set()
    # Preserve all existing project items/values; only initialize newly linked issues.
    for item in existing_items:
        content=item.get("content") or {}
        if content.get("repository",{}).get("nameWithOwner","").lower()!=f"{ORG}/{REPO}":
            raise ValueError("Unexpected existing item; stop rather than modify mixed project")
    present=index_unique([x["content"] for x in existing_items],"id")
    for n in sorted(issues):
        issue=issues[n]
        if issue["id"] in present:
            continue
        item=api.mutation("addProjectV2ItemById","AddProjectV2ItemByIdInput",
            {"projectId":pid,"contentId":issue["id"]},"item{id}")["item"]["id"]
        for name,value in defaults[n].items():
            opt=index_unique(fields[name]["options"],"name")[value]["id"]
            api.mutation("updateProjectV2ItemFieldValue","UpdateProjectV2ItemFieldValueInput",
                {"projectId":pid,"itemId":item,"fieldId":fields[name]["id"],"value":{"singleSelectOptionId":opt}},"projectV2Item{id}")
        newly_added.add(n)
        print("Added issue",n,flush=True)
    p=inspect()
    views=index_unique(nodes(p["views"]),"name")
    for name,(layout,filter_query) in VIEWS.items():
        if name in views:
            if views[name]["layout"]!=layout or (views[name].get("filter") or "")!=filter_query:
                raise ValueError("Existing view differs: "+name)
            continue
        view=api.mutation("createProjectV2View","CreateProjectV2ViewInput",
            {"projectId":pid,"name":name,"layout":layout},"projectV2View{"+VIEW_SELECT+"}")["projectV2View"]
        if filter_query:
            api.mutation("updateProjectV2View","UpdateProjectV2ViewInput",{"viewId":view["id"],"filter":filter_query},"projectV2View{"+VIEW_SELECT+"}")
    p=inspect()
    result = verify_project(p, repo, issues, defaults, newly_added)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if result["problems"]:
        raise ValueError("Project exists but final configuration verification is incomplete")

def verify_project(p, repo, issues, defaults, newly_added=()):
    """Check actual returned values; existing team assignments are never overwritten."""
    problems = []
    fields = index_unique(nodes(p["fields"]), "name")
    views = index_unique(nodes(p["views"]), "name")
    items = index_unique([x for x in nodes(p["items"])
                          if (x.get("content") or {}).get("id")], "id")
    # Index by actual Issue node ID, not the project item node ID.
    actual = index_unique(list(items.values()), "id")
    by_issue = {x["content"]["id"]: x for x in actual.values()}
    if len(by_issue) != len(actual):
        problems.append("Duplicate issue reference")
    if not any(x["id"] == repo["id"] for x in nodes(p["repositories"])):
        problems.append("Repository not linked")
    for name in ("Assignees","Milestone","Status"):
        if name not in fields:
            problems.append("Missing default field: "+name)
    if [x["name"] for x in fields.get("Status",{}).get("options",[])] != STATUS:
        problems.append("Status options differ")
    for name,(kind,opts) in FIELDS.items():
        f = fields.get(name,{})
        if f.get("dataType") != kind or (opts and [x["name"] for x in f.get("options",[])] != opts):
            problems.append("Missing or mismatched field: "+name)
    for name,(layout,filter_query) in VIEWS.items():
        v = views.get(name,{})
        if v.get("layout") != layout or (v.get("filter") or "") != filter_query:
            problems.append("Missing or mismatched view: "+name)
    verified_count = 0
    for n,issue in sorted(issues.items()):
        item = by_issue.get(issue["id"])
        if not item or item.get("isArchived"):
            problems.append(f"Issue #{n} missing or archived")
            continue
        before = len(problems)
        for name,alias in (("Status","status"),("Area","area"),("Priority","priority"),
                           ("Member","member"),("Work type","workType")):
            value = (item.get(alias) or {}).get("name")
            allowed = STATUS if name=="Status" else FIELDS[name][1]
            if value not in allowed:
                problems.append(f"Issue #{n}: missing or invalid {name}")
            elif n in newly_added and value != defaults[n][name]:
                problems.append(f"Issue #{n}: initial {name} value did not persist")
        if issue["state"]=="CLOSED" and (item.get("status") or {}).get("name")!="Done":
            problems.append(f"Issue #{n}: closed issue not Done")
        if len(problems)==before:
            verified_count += 1
    return {"url":p["url"],"number":p["number"],"issues_values_verified":verified_count,
            "issues_expected":len(issues),"visibility":"public" if p["public"] else "private",
            "problems":problems,"manual_verification_remaining":plan()["manual"]}

if __name__=="__main__":
    configure_console_encoding()
    parser=argparse.ArgumentParser()
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--apply",action="store_true")
    mode.add_argument("--check",action="store_true",help="Authenticated read-only verification; no mutations")
    parser.add_argument("--resume-number",type=int)
    args=parser.parse_args()
    if not args.apply and not args.check:
        print(json.dumps(plan(),ensure_ascii=False,indent=2))
    else:
        apply(GitHub(os.getenv("SUB_STUDY_PROJECT_TOKEN")),args.resume_number, check_only=args.check)
