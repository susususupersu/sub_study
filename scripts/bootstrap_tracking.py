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
    ("M0. 프로젝트 방향·역할·협업 기반", "프로젝트 목적, 6개 직무, GitHub 협업 방식 정리"),
    ("M1. 개발환경·작업공간", "Python 3.13.8, VS Code, GitHub, CSV 작업공간 준비"),
    ("M2. 데이터 탐색·선정", "KOSIS 통계표 탐색, 분석 질문과 필요한 표 선택"),
    ("M3. 데이터 수집·전처리", "선택한 표 수동 다운로드, 원본 보존, CSV 변환·정리"),
    ("M4. 직무별 데이터 분석", "6개 직무별 EDA·통계 분석과 결과 정리"),
    ("M5. 통합 분석·비교", "직무별 결과 중 비교 가능한 지표를 연결하고 해석"),
    ("M6. Dashboard·보고서·발표", "분석 결과 시각화, Dashboard, 보고서와 발표자료"),
    ("M7. 개인·팀 포트폴리오", "개인 기여와 팀 성과를 실제 증거와 함께 정리"),
]
# Initial issues only; subsequent issues are manually classified.
ISSUES = {
    5: (0, "task", "common"), 6: (0, "task", "common"),
    7: (1, "task", "common"), 8: (1, "research", "common"),
    9: (2, "data", "common"), 10: (3, "data", "common"),
    11: (3, "data", "common"), 12: (4, "analysis", "structure"),
    13: (4, "analysis", "management"), 14: (4, "analysis", "employment"),
    15: (4, "analysis", "innovation"), 16: (4, "analysis", "market"),
    17: (5, "analysis", "integration"), 18: (6, "task", "integration"),
    19: (6, "docs", "integration"), 20: (7, "portfolio", "common"),
    21: (1, "bug", "common"), 45: (4, "analysis", "finance"),
}
LABELS = {
    **{"type: " + x: "1d76db" for x in ("task","data","analysis","bug","research","docs","ai","portfolio")},
    **{"area: " + x: "0e8a16" for x in ("common","structure","management","finance","employment","innovation","market","integration")},
    "priority: critical": "b60205", "priority: high": "d93f0b",
    "priority: normal": "fbca04", "priority: low": "c5def5",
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
