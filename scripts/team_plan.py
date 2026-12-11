"""Local-only six-member plan; no GitHub calls."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.team import load_team_config  # noqa: E402


def team_plan():
    return load_team_config()


def proposed_issues():
    return [
        {
            "key": f"{member['id']}-{kind}",
            "member": member["id"],
            "branch_prefix": member["branch_prefix"],
            "job_function": member["job_function"],
            "domain_label": member["domain_label"],
            "scope": member["scope"],
            "area": member["proposed_area"],
            "milestone": milestone,
            "title": f"{member['id']} · {member['job_function']} · {title}",
            "status": "Backlog",
            "assignee": member["assignee"],
            "review_owner": None,
        }
        for member in team_plan()["members"]
        for kind, milestone, title in [
            ("onboard", 1, "환경·커널 및 Git 검수"),
            ("analysis", 4, "분석 질문 및 동료 리뷰"),
            ("module", 4, "재사용 모듈 및 테스트"),
            ("evidence", 7, "교차 실행 및 기여 증빙"),
        ]
    ]
