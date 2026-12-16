"""Idempotent repository-only setup; never deletes or changes existing definitions."""
import json
import sys


def configure_console_encoding():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


try:
    from scripts.team_plan import team_plan, proposed_issues
except ModuleNotFoundError:
    from team_plan import team_plan, proposed_issues

REPO = "susususupersu/sub_study"
BASE = "https://api.github.com/repos/" + REPO
MILESTONES = [
    ("M0. 프로젝트 초기 구축", "기획 및 팀 구성"),
    ("M1. 공통 실행환경", "6인 Python·VS Code·Git 실행환경"),
    ("M2. 데이터 수집", "분석에 필요한 KOSIS 표 선택·수동 수집"),
    ("M3. 데이터 표준화", "CSV 인코딩·정제·품질 확인"),
    ("M4. 직무별 분석", "6개 직무별 독립 분석 및 선택적 교차 검토"),
    ("M5. 종합 분석", "6개 직무 간 교차 분석"),
    ("M6. 최종 결과물", "대시보드·보고서·발표"),
    ("M7. 최종 검수", "재현성·포트폴리오·Release"),
]
# Initial issues only; subsequent issues are manually classified.
ISSUES = {
    5: (0, "task", "common"), 6: (0, "task", "common"),
    7: (1, "task", "common"), 8: (1, "research", "common"),
    9: (2, "data", "common"), 10: (2, "data", "common"),
    11: (3, "data", "common"), 12: (4, "analysis", "structure"),
    13: (4, "analysis", "management"), 14: (4, "analysis", "employment"),
    15: (4, "analysis", "innovation"), 16: (4, "analysis", "market"),
    17: (5, "analysis", "integration"), 18: (6, "task", "integration"),
    19: (6, "docs", "integration"), 20: (7, "review", "common"),
}
LABELS = {
    **{"type: " + x: "1d76db" for x in ("task","data","analysis","bug","review","research","docs","ai")},
    **{"area: " + x: "0e8a16" for x in ("common","structure","management","finance","employment","innovation","market","integration")},
    "priority: critical": "b60205", "priority: high": "d93f0b",
    "priority: normal": "fbca04", "priority: low": "c5def5",
    "blocked": "b60205",
}


def main():
    configure_console_encoding()
    import argparse
    parser = argparse.ArgumentParser(description="Read-only tracking plan")
    parser.add_argument("--dry-run", action="store_true")
    parser.parse_args()
    print(json.dumps({
        "milestones": MILESTONES,
        "issues": ISSUES,
        "labels": LABELS,
        "team": team_plan(),
        "proposed_issues": proposed_issues(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
