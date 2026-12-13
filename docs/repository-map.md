# sub_study 저장소 구조 안내 (6인 팀 소스)

이 문서는 현행 Git 활성 트리 및 전체 파일 색인을 기준으로 한다. 폴더명은 기계적으로 참조되는 내부 코드이며, 사용자 화면의 직무명은 `config/team.json`에서 관리한다.

## 루트 및 공통 설정

| 경로 | 역할 |
|---|---|
| `AGENTS.md` | 저장소 전체 AI·협업·데이터·승인 규칙 |
| `README.md` | 팀원이 처음 보는 프로젝트 소개 및 실행 링크 |
| `CONTRIBUTING.md` | Issue→Branch→PR→Review→CI 절차 |
| `config/` | 프로젝트·팀·데이터 스키마·시각화 설정 |
| `.python-version`, `requirements.txt`, `pyproject.toml` | 기본 Python, 의존성, 테스트/정적 설정 |
| `.github/` | Issue/PR 양식, 15개 프로젝트 스킬, CI 및 수동 계획 Workflow |
| `ai/` | AI 프롬프트·사례·검수 체크리스트·스킬 색인 |

## 데이터 및 코드

| 경로 | 역할 |
|---|---|
| `data/original/01_structure`~`06_finance` | 팀원이 확보한 원본 CSV를 보존하는 직무별 위치. 원본 수정 금지 |
| `data/metadata/` | catalog, dictionary, manifest, merge_registry, 137개 KOSIS 분류·상세검토·수집 진행 대장 |
| `data/reference/` | 6개 직무별 통계표 mapping YAML 및 공통 템플릿 |
| `analysis/00_data_setup.py` | 단일 PC에서 137개 통계표 상태 조회 및 실제 원본 CSV 미리보기 |
| `data/processed/` | 검수·승인된 표준 CSV만 저장. 실제 자료는 팀원이 적재 |
| `.work/candidates/` | Git 추적하지 않는 비공개 후보 CSV/JSON |
| `src/` | 공통 Python 코드: 설정, 팀 계약, 수집, 표준화, 승인/조회, 시각화, 6개 직무 분류 후보, CSV 백업·복원 |
| `scripts/` | 환경 설치, 실행, 데이터 후보 생성, 검수, 로컬 Tracking 계획 |
| `tests/` | 스키마·권리·해시·병합·Dashboard·환경·팀 계약 회귀 테스트. 테스트 입력은 코드 내부 또는 임시 디렉터리에서 생성 |

## 분석 및 전달

| 경로 | 역할 |
|---|---|
| `analysis/00_environment.py` | Python 환경 확인 |
| `analysis/01_structure` | 경영기획 담당 분석 Python 스크립트 |
| `analysis/02_management` | 경영관리 담당 분석 Python 스크립트 |
| `analysis/03_employment` | 인사 담당 분석 Python 스크립트 |
| `analysis/04_innovation` | 전략기획 담당 분석 Python 스크립트 |
| `analysis/05_market` | 마케팅 담당 분석 Python 스크립트 |
| `analysis/06_finance` | 재무·회계·총무 담당 분석 Python 스크립트 |
| `analysis/99_integration` | 검수된 결과만 연결하는 통합 Python 스크립트 |
| `analysis/members/member_01`~`member_06` | 개인별 실습·개인 모듈 작업 공간 |
| `dashboard/app.py` | 통합 현황 및 데이터 준비 상태 |
| `dashboard/pages/` | 직무별 독립 화면 6개 |
| `outputs/01_structure`~`06_finance`, `99_integration` | 검수된 표·그림·보고서 산출물 |
| `portfolio/member_01`~`member_06` | 실제 개인 기여 증거·AI 활용·리뷰 기록 |
| `portfolio/team/` | 팀 통합 성과·공개 가능한 증거 |

## 실제 사용 순서

1. 저장소 Clone 및 `scripts/setup` 실행.
2. `python scripts/setup_data_workspace.py init`으로 6개 직무 원본/매핑 폴더와 137개 수집 대장을 준비한다.
3. `analysis/00_environment.py`로 Python·패키지·폰트 환경을 확인한다.
4. `analysis/00_data_setup.py` 및 통합 Dashboard의 수집 작업대에서 통계표 후보와 원본 수령 상태를 확인한다.
5. 팀원이 공식 KOSIS 원본 CSV를 data/original의 해당 표 폴더에 저장하고, 원문 확인 후 mapping YAML을 완성한다.
6. 원본과 mapping을 보존하며 `.work/candidates/`에 표준화 후보를 생성한다.
7. 사람 검수 후 catalog 승인, 해시/manifest 등록.
8. 승인 데이터만 Python 스크립트·Dashboard에서 조회.
9. 결과는 `outputs/`에 저장하고 portfolio에 Issue/PR/테스트 증거 연결.

`TEAM_CONTRIBUTIONS_ARCHIVE.zip`은 역사적 개인 연습 파일 보존용 별도 자료이며, 위 실행용 SOURCE_TEAM에 자동 복사하지 않는다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
