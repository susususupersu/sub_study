# sub_study — 6인 중견기업 데이터 분석 프로젝트

6명이 KOSIS 중견기업 통계를 각자 직무 관점에서 분석하고, 비교 가능한 결과를 모아 Dashboard·보고서·포트폴리오를 만드는 프로젝트입니다.

## 1. 처음 시작할 때

Windows 기준:

1. Python **3.13.8**과 VS Code를 설치합니다.
2. GitHub에서 `susususupersu/sub_study`를 Clone합니다.
3. 저장소 루트에서 `.\\scripts\\setup.bat`을 실행합니다.
4. `.venv` Python을 VS Code 인터프리터로 선택합니다.
5. `.\\.venv\\Scripts\\python.exe scripts/setup_data_workspace.py init`을 실행합니다.

설치와 실행은 [첫 시작 안내](docs/start-here.md)를 따르세요.

> **2026-12-16 버전 전환 주의:** GitHub main은 아직 Python 3.12입니다. Python 3.13.8 전환은 `work/member-01`의 PR #56에 반영되어 있으며, CI 53개 테스트 통과 후 Merge 대기 중입니다. main이 갱신되기 전까지 팀 전체가 3.13.8 전환 완료 상태라고 보면 안 됩니다.

## 2. 공통 개발환경

- VS Code + Python **3.13.8**
- CSV + Python
- Git + GitHub
- Streamlit
- AI는 선택 사항이며, 무료 AI 또는 AI 없이도 모든 작업을 수행할 수 있습니다.

Jupyter, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML은 사용하지 않습니다.

## 3. 6개 직무

| 멤버 | 직무 | 분석 영역 |
|---|---|---|
| M1 | 경영기획 | 기업구조 |
| M2 | 경영관리 | 경영 |
| M3 | 인사 | 고용·인재 |
| M4 | 전략기획 | 투자·혁신 |
| M5 | 마케팅 | 시장·성장 |
| M6 | 재무·회계·총무 | 재무·회계 |

직무·폴더·고정 브랜치의 기준은 `config/team.json`입니다. GitHub 계정과 담당자는 팀 합의 전까지 임의로 지정하지 않습니다.

## 4. 데이터 흐름

1. 각자 필요한 KOSIS 통계표를 선택합니다.
2. KOSIS에서 CSV를 직접 내려받아 `data/original/01_structure` 등 본인 영역에 보관합니다.
3. 실제로 내려받은 표만 `data/metadata/dataset_register.csv`에 기록합니다.
4. `scripts/convert_csv.py`로 필요한 경우 UTF-8 CSV로 변환합니다.
5. Python으로 정제·분석하고 결과를 `data/processed/`와 `outputs/`에 저장합니다.
6. Dashboard와 포트폴리오에 결과를 반영합니다.

137개 또는 117개 후보를 미리 채워 넣지 않습니다. 선택한 통계표만 기록하며, 원본 CSV는 로컬에 보존합니다. 재배포 권리가 확인되지 않은 데이터는 GitHub에 올리지 않습니다.

## 5. 자주 쓰는 명령

~~~powershell
# 데이터 폴더와 메타데이터 양식 준비
.\\.venv\\Scripts\\python.exe scripts/setup_data_workspace.py init

# 현재 데이터 파일 현황
.\\.venv\\Scripts\\python.exe scripts/setup_data_workspace.py status

# CSV를 UTF-8로 변환해 processed 폴더에 저장
.\\.venv\\Scripts\\python.exe scripts/convert_csv.py --input data/original/01_structure/source.csv --output data/processed/01_structure/source.csv

# 기본 실행 파일 점검
.\\.venv\\Scripts\\python.exe scripts/run_all.py --mode starter

# Dashboard 실행
.\\.venv\\Scripts\\python.exe -m streamlit run dashboard/app.py
~~~

## 6. GitHub 협업

- 각자 고정 브랜치 `work/member-01`~`work/member-06`만 사용합니다.
- main 직접 Push는 금지하고 PR을 통해 통합합니다.
- 작성자는 자기 PR을 직접 Merge할 수 있습니다. 동료 승인이나 CI 성공은 필수 병합 조건이 아닙니다.
- CI는 오류를 미리 알려주는 참고 검사입니다.
- Force Push, 공유 이력 재작성, 타인 브랜치 삭제는 금지합니다.

자세한 절차는 [Git 협업 안내](docs/guides/git-workflow.md)를 확인하세요.

## 7. 구조와 코드 사용 안내

- [저장소 구조 지도](docs/repository-map.md): 큰 폴더별 역할과 실제 사용 시점
- [시각 자료](docs/visuals/README.md): 폴더·데이터·Dashboard·Git 흐름도
- [코드 읽기·import 안내](docs/code-reading-guide.md): `from src import` 사용과 공통 함수 설명

## 8. 주요 폴더

| 경로 | 용도 |
|---|---|
| `config/` | 6인 직무·프로젝트 설정 |
| `data/original/` | KOSIS 원본 CSV, 로컬 보존 |
| `data/metadata/` | 실제 수집한 표만 기록하는 간단한 목록 |
| `data/reference/` | 출처 정의·분류 참고자료 및 선택적 매핑 |
| `data/processed/` | 정제된 CSV |
| `src/` | 공통 데이터 로더·병합·분석 함수 |
| `scripts/` | 설치·데이터 준비·실행 자동화 |
| `analysis/` | 6개 직무별 분석과 통합 확인 |
| `dashboard/` | Streamlit Dashboard |
| `outputs/` | 표·그래프·보고서 |
| `portfolio/` | 개인별 기여와 팀 결과물 |
| `docs/` | 시작·데이터·코드·협업 설명서 |
| `tests/` | 핵심 기능·회귀 검수 |

기존 자동 수집·137개 사전 분류·승인 대장·백업/복원 기능은 기본 작업 흐름에서 제외되어 있습니다. 과거 모듈의 물리적 삭제는 의존성 검토와 별도 결정 후 진행합니다.
