"""Idempotent repository-only setup; never deletes or changes existing definitions."""
import json
import os
from urllib.request import Request, urlopen

REPO = "susususupersu/sub_study"
BASE = "https://api.github.com/repos/" + REPO
MILESTONES = [
    ("M0. 프로젝트 초기 구축", "기획 및 팀 구성"),
    ("M1. 공통 실행환경", "5인 Python 및 DB 실행"),
    ("M2. 데이터 수집", "전체 통계표 목록 및 담당자"),
    ("M3. 데이터 표준화", "전처리·DB 적재·품질검수"),
    ("M4. 분야별 분석", "5인 분석 및 동료 리뷰"),
    ("M5. 종합 분석", "분야 간 교차 분석"),
    ("M6. 최종 결과물", "대시보드·보고서·발표"),
    ("M7. 최종 검수", "재현성·포트폴리오·Release"),
]
# Initial issues only; subsequent issues are manually classified.
ISSUES = {
    5: (0, "task", "common"), 6: (0, "task", "common"),
    7: (1, "task", "common"), 8: (1, "research", "common"),
    9: (2, "data", "common"), 10: (2, "data", "common"),
    11: (3, "data", "common"), 12: (4, "analysis", "structure"),
    13: (4, "analysis", "finance"), 14: (4, "analysis", "employment"),
    15: (4, "analysis", "innovation"), 16: (4, "analysis", "market"),
    17: (5, "analysis", "integration"), 18: (6, "task", "integration"),
    19: (6, "docs", "integration"), 20: (7, "review", "common"),
}
LABELS = {
    **{"type: " + x: "1d76db" for x in ("task","data","analysis","bug","review","research","docs","ai")},
    **{"area: " + x: "0e8a16" for x in ("common","structure","finance","employment","innovation","market","integration")},
    "priority: critical": "b60205", "priority: high": "d93f0b",
    "priority: normal": "fbca04", "priority: low": "c5def5",
    "blocked": "b60205",
}

def api(path, method="GET", payload=None):
    """GitHub REST API 호출 래퍼. 토큰은 환경변수에서만 읽습니다."""
    req = Request(BASE + path, method=method,
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json",
                 "X-GitHub-Api-Version": "2022-11-28"},
        data=None if payload is None else json.dumps(payload).encode())
    with urlopen(req, timeout=30) as response:
        return json.load(response)

def paginated(path):
    """100개 단위 페이지를 끝까지 읽어 기존 정의를 빠짐없이 확인합니다."""
    page = 1
    while True:
        rows = api(path + ("&" if "?" in path else "?") + f"per_page=100&page={page}")
        yield from rows
        if len(rows) < 100:
            break
        page += 1

def main():
    """저장소 라벨·마일스톤을 추가하되 기존 분류와 우선순위는 보존합니다."""
    if os.getenv("GITHUB_REPOSITORY") != REPO or os.getenv("GITHUB_REF") != "refs/heads/main":
        raise SystemExit("Only approved repository main is allowed")
    known = {x["name"] for x in paginated("/labels")}
    for name, color in LABELS.items():
        if name not in known:
            api("/labels", "POST", {"name": name, "color": color})
    known_ms = {x["title"]: x for x in paginated("/milestones?state=all")}
    for title, desc in MILESTONES:
        if title not in known_ms:
            known_ms[title] = api("/milestones", "POST", {"title": title, "description": desc})
    for number, (stage, kind, area) in ISSUES.items():
        item = api(f"/issues/{number}")
        if not item["title"].startswith(f"[M{stage}]") or "pull_request" in item:
            raise RuntimeError(f"Unexpected issue #{number}; no overwrite")
        if not item.get("milestone"):
            api(f"/issues/{number}", "PATCH", {"milestone": known_ms[MILESTONES[stage][0]]["number"]})
        current = {x["name"] for x in item["labels"]}
        # 기존 분류·우선순위가 있으면 유지하고, 비어 있는 항목에만 기본값을 보충합니다.
        desired = []
        for prefix, name in [("type:", f"type: {kind}"), ("area:", f"area: {area}"), ("priority:", "priority: normal")]:
            if not any(x.startswith(prefix) for x in current):
                desired.append(name)
        if desired:
            api(f"/issues/{number}/labels", "POST", {"labels": desired})
    print("Repository labels and milestones processed; existing definitions preserved.")

if __name__ == "__main__":
    main()
