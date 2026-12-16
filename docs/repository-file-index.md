# 저장소 빠른 파일 안내

전체 구조는 [저장소 구조도](repository-map.md), 실제 사용 순서는 [팀 사용 설명서](team-manual.md)와 [첫 시작](start-here.md)을 확인하세요. Python 파일을 처음 읽는 팀원은 [코드 읽기·import 안내](code-reading-guide.md)를 먼저 보세요.

| 경로 | 용도 |
|---|---|
| README.md | 프로젝트 소개와 첫 안내 |
| AGENTS.md | 공통 작업·데이터·AI 규칙 |
| CONTRIBUTING.md | 협업·Commit·PR 규칙 |
| docs/team-manual.md | GitHub 기능부터 분석·포트폴리오까지 통합 설명 |
| docs/team-checklists.md | 설치·Issue·데이터·분석·PR·포트폴리오 체크리스트 |
| config/team.json | 6인 직무·브랜치·분석 경로 |
| .python-version | Python 3.13.8 기준(현재 PR 작업 브랜치) |
| requirements.txt | 실행 패키지 버전 |
| data/original/ | 원본 CSV, 로컬 보존 |
| data/metadata/ | 실제 수집 표의 최소 메타데이터 |
| data/reference/ | 원문 정의·선택적 매핑 |
| data/processed/ | 변환·정제 CSV |
| src/README.md | 활성 Python 모듈과 과거 모듈 구분 |
| src/data.py | CSV 로딩·정제·병합 보조 |
| src/analysis.py | 직무별 분석 미리보기 |
| src/team.py | 6인 직무·경로 설정 |
| scripts/setup.bat | Python 환경 설치 |
| scripts/check_environment.py | Python·필수 패키지 확인 |
| scripts/setup_data_workspace.py | 데이터 폴더·메타데이터 준비 |
| scripts/convert_csv.py | CSV 인코딩 변환 |
| scripts/run_all.py | 공통 시작 파일 직접 실행 |
| analysis/ | 직무별 6개 분석과 통합 확인 |
| dashboard/ | Streamlit 홈·직무별 페이지 |
| outputs/ | 직무별·통합 표·그림·보고서 |
| portfolio/ | 개인·팀 포트폴리오 |
| docs/visuals/ | 구조·데이터·Dashboard·Git·로드맵 시각 자료 |
| .github/ISSUE_TEMPLATE/ | task·analysis·data·bug 템플릿 |
| .github/PULL_REQUEST_TEMPLATE.md | PR 작성 양식 |
| .github/workflows/ | 관리자용 수동 Actions |
| .github/skills/ | 선택형 AI 스킬 |

2026-12-16 결정으로 tests/, pytest/Ruff 전용 pyproject.toml, validate.yml CI는 제거했습니다. 현재 검수는 변경한 파일을 직접 실행하고 결과를 확인합니다. 과거 QA·CI 기록은 docs/qa.md에서 역사 자료로 보존합니다.
