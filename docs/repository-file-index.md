# 저장소 빠른 파일 안내

전체 구조는 [저장소 구조도](repository-map.md), 실제 사용 순서는 [첫 시작](start-here.md)을 확인하세요. Python 파일을 처음 읽는 팀원은 [코드 읽기·import 안내](code-reading-guide.md)를 먼저 보세요.

| 경로 | 용도 |
|---|---|
| README.md | 프로젝트 소개와 시작 명령 |
| AGENTS.md | 공통 작업·데이터·AI 규칙 |
| config/team.json | 6인 직무·브랜치·분석 경로 |
| .python-version | Python 3.13.8 기준 |
| requirements.txt | 설치 패키지 버전 |
| data/original/ | 원본 CSV, 로컬 보존 |
| data/metadata/ | 실제 수집 표의 최소 메타데이터 |
| data/reference/ | 원문 정의·선택적 YAML 매핑 |
| data/processed/ | 정제 CSV |
| src/README.md | 활성 Python 모듈과 과거 모듈 구분 |
| src/console.py | 한국어 콘솔 출력 인코딩 보정 |
| src/data.py | CSV 로딩·정제·병합 보조 |
| src/analysis.py | 직무별 분석 미리보기 |
| scripts/setup.bat | Python 3.13.8 환경 설치 |
| scripts/setup_data_workspace.py | 데이터 폴더·메타데이터 양식 준비 |
| scripts/convert_csv.py | CSV 인코딩 변환 |
| scripts/run_all.py | 공통 시작 파일 9개 점검 |
| analysis/ | 직무별 6개 분석과 통합 확인 |
| dashboard/ | Streamlit 홈·직무별 페이지 |
| outputs/ | 직무별·통합 표·그림·보고서 |
| portfolio/ | 개인·팀 포트폴리오 |
| docs/visuals/ | 구조·데이터·Dashboard·Git·로드맵 시각 자료 |
| tests/ | 핵심 기능과 회귀 테스트 |
| .github/workflows/validate.yml | Windows + Python 3.13.8 CI |

현재 기본 흐름에서 제외한 자동수집·사전 후보분류·승인 대장·백업/복원 진입점은 실행하지 않습니다. 과거 소스는 별도 정리 결정 전까지 보존됩니다.
