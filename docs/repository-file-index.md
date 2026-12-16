# 저장소 빠른 파일 안내

전체 구조는 [저장소 구조도](repository-map.md), 실제 사용 순서는 [첫 시작](start-here.md)을 확인하세요.

| 경로 | 용도 |
|---|---|
| README.md | 프로젝트 소개와 시작 명령 |
| AGENTS.md | 공통 작업·데이터·AI 규칙 |
| config/team.json | 6인 직무·브랜치·분석 경로 |
| data/original/ | 원본 CSV, 로컬 보존 |
| data/metadata/ | 실제 수집 표의 최소 메타데이터 |
| data/processed/ | 정제 CSV |
| src/README.md | 활성 Python 모듈과 과거 모듈 구분 |
| src/data.py | CSV 로딩·정제·안전한 병합 |
| src/analysis.py | 직무별 분석 시작 도우미 |
| scripts/setup.bat | Python 3.13.8 환경 설치 |
| scripts/setup_data_workspace.py | 데이터 폴더·메타데이터 양식 준비 |
| scripts/convert_csv.py | CSV 인코딩 변환 |
| analysis/ | 직무별 6개 분석과 통합 |
| dashboard/ | Streamlit 홈·직무별 페이지 |
| outputs/ | 표·그래프·보고서 |
| portfolio/ | 개인·팀 포트폴리오 |
| tests/ | 핵심 기능과 회귀 테스트 |
| .github/workflows/validate.yml | 단일 CI 작업 |

기존 자동 수집·137개 사전 분류·승인 대장·백업/복원 기능은 기본 작업 흐름에서 제외되어 있습니다. 과거 소스는 Git 이력 및 구조 검토를 위해 남아 있을 수 있습니다.
