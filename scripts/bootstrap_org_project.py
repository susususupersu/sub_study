"""Manual, scoped Organization Projects setup. No token needed for dry-run.
Never deletes projects, items, fields, or issues; never changes organization access.
"""
import argparse
import json
import os
import urllib.request
import urllib.error

ORG = "susususupersu"
REPO = "sub_study"
TITLE = "중견기업 종합 분석 프로젝트"
STATUS = ["Backlog", "Ready", "In Progress", "Review", "Approval", "Done"]
AREA = ["common", "structure", "finance", "employment", "innovation", "market", "integration"]
FIELDS = {
    "Reviewer": ("TEXT", []),
    "Priority": ("SINGLE_SELECT", ["High", "Normal", "Low"]),
    "Area": ("SINGLE_SELECT", AREA),
    "Start date": ("DATE", []),
    "Due date": ("DATE", []),
    "Effort": ("NUMBER", []),
    "Blocker": ("TEXT", []),
    "Evidence": ("TEXT", []),
}
VIEWS = {
    "전체 업무": ("TABLE_LAYOUT", ""),
    "진행 보드": ("BOARD_LAYOUT", ""),
    "4주 로드맵": ("ROADMAP_LAYOUT", ""),
    "검수·승인": ("TABLE_LAYOUT", 'status:Review,Approval'),
    "장애 업무": ("TABLE_LAYOUT", 'label:blocked'),
}
SEEDS = {
    5: "Ready", 6: "In Progress", 7: "In Progress", 8: "In Progress",
    9: "In Progress", 10: "In Progress", 11: "In Progress",
    **{n: "Backlog" for n in range(12, 21)}, 21: "Done",
}
FIELD_SELECT = """... on ProjectV2FieldCommon {id name dataType}
... on ProjectV2SingleSelectField { options {id name color description} }"""
VIEW_SELECT = "id name layout filter"
PROJECT_SELECT = """id number title url closed public viewerCanUpdate
repositories(first:100){pageInfo{hasNextPage} nodes{id nameWithOwner}}
fields(first:100){pageInfo{hasNextPage} nodes{""" + FIELD_SELECT + """}}
views(first:100){pageInfo{hasNextPage} nodes{""" + VIEW_SELECT + """}}
items(first:100){pageInfo{hasNextPage} totalCount nodes{id content{... on Issue{id number repository{nameWithOwner}}}}}
"""

def plan():
    return {"organization": ORG, "repository": f"{ORG}/{REPO}", "title": TITLE,
            "statuses": STATUS, "custom_fields": FIELDS, "views": VIEWS,
            "initial_issue_statuses": SEEDS,
            "manual": ["Confirm project visibility/team permissions",
                       "Configure roadmap dates, board grouping and native auto-add workflow",
                       "Review assigned owners, dates, blocker/evidence fields and existing items"]}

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
        raise ValueError("Issue is outside the approved initial scope")
    labels = [x["name"] for x in nodes(issue["labels"])]
    area = [x.split(": ",1)[1] for x in labels if x.startswith("area: ")]
    priority = [x.split(": ",1)[1].capitalize() for x in labels if x.startswith("priority: ")]
    if len(area) != 1 or area[0] not in AREA or len(priority) != 1 or priority[0] not in FIELDS["Priority"][1]:
        raise ValueError(f"Issue #{n} requires unambiguous area/priority labels")
    status = "Done" if issue["state"] == "CLOSED" else SEEDS[n]
    if issue["state"] != "CLOSED" and status == "Done":
        status = "Ready"
    return {"Status": status, "Area": area[0], "Priority": priority[0]}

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

def apply(api, resume_number=None):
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
    if resume_number is None:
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
        if not p or p["title"]!=TITLE or p["closed"] or not p["viewerCanUpdate"]:
            raise ValueError("Project identity or write access not confirmed")
        return p
    p=inspect()
    pid=p["id"]
    linked=nodes(p["repositories"])
    if any(x["id"]!=repo["id"] for x in linked):
        raise ValueError("Unexpected linked repository; stop")
    if not linked:
        api.mutation("linkProjectV2ToRepository","LinkProjectV2ToRepositoryInput",{"projectId":pid,"repositoryId":repo["id"]},"repository{id}")
    fields=index_unique(nodes(p["fields"]),"name")
    if "Status" not in fields:
        raise ValueError("Default Status field missing")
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
    linked=nodes(p["repositories"])
    verified=index_unique(nodes(p["fields"]),"name")
    verified_views=index_unique(nodes(p["views"]),"name")
    actual={x["content"]["id"] for x in nodes(p["items"]) if x.get("content") and x["content"].get("id")}
    if not any(x["id"]==repo["id"] for x in linked) or not set(FIELDS)<=set(verified) or not set(VIEWS)<=set(verified_views) or not {x["id"] for x in issues.values()}<=actual:
        raise ValueError("Final existence verification failed")
    print(json.dumps({"url":p["url"],"number":number,"issues_verified":len(issues),
        "fields_verified":list(FIELDS),"views_verified":list(VIEWS),
        "visibility":"public" if p["public"] else "private",
        "manual_verification_remaining":plan()["manual"]},ensure_ascii=False,indent=2))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--apply",action="store_true")
    parser.add_argument("--resume-number",type=int)
    args=parser.parse_args()
    if not args.apply:
        print(json.dumps(plan(),ensure_ascii=False,indent=2))
    else:
        apply(GitHub(os.getenv("SUB_STUDY_PROJECT_TOKEN")),args.resume_number)
