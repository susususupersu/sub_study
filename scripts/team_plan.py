"""Local-only six-member plan; no GitHub calls."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.team import load_team_config  # noqa: E402


MILESTONE_TITLES = {
    "M1": "M1. 개발환경·작업공간",
    "M4": "M4. 직무별 데이터 분석",
    "M7": "M7. 개인·팀 포트폴리오",
}


def team_plan():
    return load_team_config()


def proposed_issues():
    """Return candidate tasks only; these are not created GitHub Issues."""
    tasks = [
        ("onboard", "M1", "Python 3.13.8 환경 및 GitHub 사용 준비"),
        ("analysis", "M4", "직무별 분석 질문·EDA·통계 분석"),
        ("module", "M4", "다른 팀원도 재사용할 공통 Python 함수 작성"),
        ("portfolio", "M7", "개인 기여와 팀 성과 기록"),
    ]
    return [
        {
            "key": f"{member['id']}-{kind}",
            "member": member["id"],
            "branch_prefix": member["branch_prefix"],
            "job_function": member["job_function"],
            "domain_label": member["domain_label"],
            "scope": member["scope"],
            "area": member["proposed_area"],
            "milestone_key": milestone_key,
            "milestone_title": MILESTONE_TITLES[milestone_key],
            "title": f"{member['id']} · {member['job_function']} · {title}",
            "status": "Backlog",
            "assignee": member["assignee"],
            "review_owner": None,
            "creation_status": "proposal_only",
        }
        for member in team_plan()["members"]
        for kind, milestone_key, title in tasks
    ]
