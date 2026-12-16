# sub_study 저장소 구조 지도

기준: 2026-12-16 · 대상: `work/member-01` · PR #56 미병합  
GitHub 재귀 트리: **361 entries(파일·폴더 항목 합계)**. 코드 파일 수가 아닙니다.

**버전 전환 상태(2026-12-16):** main은 아직 Python 3.12이며, `work/member-01`의 PR #56에서만 3.13.8 전환이 준비되어 있습니다. PR #56은 열려 있고 CI는 Windows·Python 3.13.8에서 53개 테스트 통과 상태지만 아직 Merge되지 않았습니다. 팀 전체 환경 전환은 PR Merge 후 main을 기준으로 진행합니다.

이 문서는 현재 GitHub 브랜치에 실제 존재하는 경로를 기준으로 합니다.

## 1. 큰 구조: 언제 어느 폴더를 쓰나?

| 작업 구간 | 실제 경로 | 사용하는 시점 |
|---|---|---|
| 프로젝트·환경 설정 | `.python-version`, `requirements.txt`, `pyproject.toml`, `.vscode/`, `config/` | Clone 직후, 환경 설치·설정 변경 |
| 설치·반복 실행 | `scripts/` | Python 환경 준비, 데이터 폴더 준비, CSV 인코딩 변환 |
| 데이터 축적 | `data/original/`, `data/metadata/`, `data/reference/`, `data/processed/` | KOSIS 표 선택부터 분석용 CSV 생성까지 |
| 공통 Python 기능 | `src/` | 여러 직무 코드가 공통 함수 재사용 |
| 실제 직무 분석 | `analysis/01~06/` | M1~M6가 담당 분야의 EDA·통계·시각화 수행 |
| 통합 확인 | `analysis/99_integration/` | 처리 CSV 목록과 비교 가능성 확인; 자동 병합은 하지 않음 |
| 개인 실험 | `analysis/members/member_01~06/` | 개인 초안·실험·향후 재사용 로더 |
| 화면·결과 | `dashboard/`, `outputs/`, `portfolio/` | 분석 결과 조회·정리·증거화 |
| 규칙·검수 | `AGENTS.md`, `CONTRIBUTING.md`, `docs/`, `tests/`, `.github/` | 작업 전 규칙 확인, 변경 후 검수·PR |

`.venv/`는 `scripts/setup.bat` 또는 `scripts/setup.sh`가 각 PC에 만드는 가상환경입니다. GitHub 저장소에 올리지 않으며 팀원마다 별도로 만듭니다.

## 2. 현재 실제 폴더 트리(핵심 경로 주석)

~~~text
sub_study/
├── .editorconfig                    # 편집기 기본 형식
├── .env.example                     # 비밀값 입력 예시; 현재 수동 KOSIS 수집에는 API 키 불필요
├── .gitattributes                   # Git 텍스트·줄바꿈 처리
├── .gitignore                       # 가상환경·원본 데이터·비밀값 등 추적 제외
├── .python-version                  # Python 3.13.8 고정
├── .vscode/                         # VS Code 프로젝트 설정
├── AGENTS.md                        # AI·코드·데이터·협업 공통 규칙
├── CONTRIBUTING.md                  # 브랜치·Commit·PR 협업 기준
├── README.md                        # 프로젝트 소개와 첫 실행
├── requirements.in                  # 의존성 이름 목록
├── requirements.txt                 # 설치에 사용하는 버전 고정 목록
├── pyproject.toml                   # Ruff·pytest 설정
│
├── config/
│   ├── team.json                    # M1~M6 직무·분석 코드·고정 브랜치
│   ├── project.yaml                 # 프로젝트 기본 설정
│   ├── data_schema.yaml             # 데이터 필드 참고 규격
│   └── plot_style.yaml              # 그래프 표시 기본값
│
├── scripts/                         # [환경 구축·반복 작업]
│   ├── setup.bat / setup.sh         # Python 3.13.8 가상환경·패키지 설치
│   ├── check_environment.py         # Python 버전·필수 패키지 검사
│   ├── setup_data_workspace.py      # 직무별 폴더·빈 수집 목록 준비 및 현황
│   ├── convert_csv.py               # 원본을 보존하고 processed에 UTF-8 새 파일 생성
│   ├── run_all.py                    # 공통 시작 스크립트 9개 실행; 개인 초안 제외
│   ├── run_dashboard.bat / .sh      # Streamlit 실행 편의
│   ├── team_plan.py                 # 6인 설정을 읽는 로컬 계획 출력
│   ├── bootstrap_tracking.py        # GitHub 운영 항목 계획 출력
│   ├── bootstrap_org_project.py     # 조직 Project 설정; --apply는 별도 승인 필요
│   └── 과거 진입점                  # README에 종료 표시; 일반 작업에서 실행하지 않음
│
├── data/                            # [데이터 축적]
│   ├── original/01~06/              # KOSIS 원본 CSV; 로컬 보존·수정 금지·Git 제외
│   ├── metadata/
│   │   ├── README.md                # 실제 수집 표만 기록하는 방법
│   │   ├── dataset_register_template.csv # 빈 헤더 양식
│   │   └── dataset_register.csv     # init 실행 시 로컬 생성; 현재 GitHub 트리에는 없음
│   ├── reference/
│   │   ├── mapping.template.yaml    # 특수 헤더·연도 가로형 등 필요할 때 복사
│   │   └── 01~06/                   # 직무별 표 정의·선택적 매핑 설명
│   └── processed/01~06/             # 분석용 CSV; 이용조건 확인 후에만 공유
│
├── src/                             # [공통 Python 패키지]
│   ├── config.py                    # ROOT: 저장소 최상위 경로
│   ├── console.py                   # 한국어 콘솔 출력 인코딩 보정
│   ├── team.py                      # load_team_config(), member_for_domain()
│   ├── data.py                      # load_csv(), safe_merge() 등
│   ├── analysis.py                  # preview_domain(): 직무별 CSV 미리보기
│   ├── visualization.py             # configure(): 한글 그래프 폰트 설정
│   └── 과거 모듈 5개                # 자동수집·승인·백업 잔존; 신규 코드에서 import 금지
│
├── analysis/
│   ├── 00_environment.py            # 환경 검사 진입점
│   ├── 00_data_setup.py             # 데이터 수집·정제 현황 출력
│   ├── 01_structure/analysis.py     # M1 경영기획·기업구조
│   ├── 02_management/analysis.py    # M2 경영관리·경영
│   ├── 03_employment/analysis.py    # M3 인사·고용·인재
│   ├── 04_innovation/analysis.py    # M4 전략기획·투자·혁신
│   ├── 05_market/analysis.py        # M5 마케팅·시장·성장
│   ├── 06_finance/analysis.py       # M6 재무·회계·총무
│   ├── 99_integration/integration.py # 처리 CSV 목록 확인; 자동 병합하지 않음
│   └── members/member_01~06/        # README·__init__·practice.py; 개인 실험 공간
│
├── dashboard/
│   ├── app.py                       # 통합 홈 1개
│   ├── components/common.py         # domain_page(): CSV 조회·기초 요약
│   ├── components/overview.py       # DOMAIN_PAGES·workspace_summary()
│   └── pages/1~6_*.py               # 직무별 화면 6개
│
├── outputs/
│   ├── 01~06/                       # 직무별 tables/ · figures/ · reports/
│   └── 99_integration/              # 통합 tables/ · figures/ · reports/
├── portfolio/
│   ├── member_01~06/README.md       # 개인 질문·방법·결과·기여·증거
│   ├── team/project-showcase.md     # 팀 통합 쇼케이스
│   └── template.md                 # 개인 기록 양식
├── ai/                              # 선택형 프롬프트·검토 예시·품질 체크리스트
├── docs/                            # 시작·데이터·Git·코드·시각 설명
├── tests/                           # 환경·데이터·Dashboard·분석 회귀 테스트
└── .github/
    ├── ISSUE_TEMPLATE/              # analysis·bug·data·task
    ├── PULL_REQUEST_TEMPLATE.md     # PR 작성 양식
    ├── copilot-instructions.md      # AI 보조 코딩 규칙
    ├── skills/01~05/                # 선택형 직무·개발 스킬 문서
    └── workflows/
        ├── validate.yml             # Windows + Python 3.13.8 + Ruff + pytest
        └── bootstrap-*.yml          # GitHub 초기 설정 보조
~~~

참고: 위는 핵심 경로를 읽기 쉽게 축약한 트리입니다. `outputs/`와 `data/`의 하위 폴더는 M1~M6 및 통합 영역별로 나뉩니다. `.work/`는 현재 Git 트리에 존재하지 않으며 `.gitignore`의 과거 로컬 임시폴더 제외 규칙만 남아 있습니다.

## 3. 환경 구축 폴더와 실제 분석 폴더

### PC 최초 설치 또는 환경 변경 시
1. `.python-version`, `requirements.txt`, `pyproject.toml`로 기준 확인
2. `scripts/setup.bat` 실행 → PC 로컬 `.venv/` 생성·설치
3. `scripts/check_environment.py`로 Python 3.13.8과 패키지 확인
4. `scripts/setup_data_workspace.py init`으로 6개 직무의 원본·정제 폴더와 빈 메타데이터 파일 준비
5. VS Code 인터프리터를 `.venv`로 선택

### 데이터를 모으고 분석할 때
- `data/original/`: 원본 보존
- `data/metadata/dataset_register.csv`: 실제 다운로드한 표의 최소 정보 기록
- `data/reference/`: 특수 구조를 가진 표에만 매핑 참고
- `data/processed/`: 변환·정제본
- `analysis/01~06/`: 직무별 실제 분석 코드
- `outputs/`: 표·그림·보고서
- `dashboard/`: 정제 CSV 미리보기와 기초 요약
- `portfolio/`: 실제 기여와 증거 기록

## 4. 데이터가 쌓이는 순서

1. **질문 정의:** 어떤 직무 문제를 설명할지 먼저 정합니다.
2. **통계표 선택:** KOSIS에서 필요한 표를 직접 선택합니다.
3. **원문 확인:** table_id, 통계표명, 제공기관, 기간, 모집단, 단위, 분류, 조사방법, 이용조건을 확인합니다.
4. **원본 다운로드:** CSV를 `data/original/NN_domain/`에 보관합니다. 원본은 수정·덮어쓰기하지 않습니다.
5. **메타데이터 기록:** 실제 내려받은 표만 `dataset_register.csv`에 한 행 기록합니다.
6. **구조 확인:** 단순 CSV는 바로 읽고, 복수 헤더·연도 가로형 등 복잡한 표만 `mapping.template.yaml`을 복사해 매핑합니다.
7. **인코딩 변환:** 필요할 때 `scripts/convert_csv.py`로 UTF-8 변환본을 `data/processed/`에 새로 만듭니다.
8. **정제·분석:** 결측·중복·단위·분모·기간·분류를 확인하고 직무별 Python 분석을 수행합니다.
9. **결과·기록:** `outputs/`, Dashboard, 개인·팀 포트폴리오에 연결합니다.

`convert_csv.py`는 인코딩 변환 도구입니다. 통계적 의미, 단위, 모집단, 분류, 결측 의미를 자동으로 정하지 않습니다.

## 5. GitHub에 올리는 데이터의 경계

| 자료 | 기본 원칙 |
|---|---|
| 코드·설정·문서·테스트 | PR로 공유 |
| `data/original/` CSV | Git 제외, 원본은 로컬 보존 |
| `data/metadata/` | 실제 수집한 표의 출처 정보만 기록; 개인정보·비공개 정보 금지 |
| `data/reference/` 매핑 | 원문 확인 후 필요한 파일만 공유 |
| `data/processed/` CSV | 현재 .gitignore에서 공유 가능하도록 열려 있으므로, 재배포 권리 확인 후에만 git add/commit |
| `outputs/` | 공개 가능한 집계 결과만 공유 |
| `.venv/`, `.env` | 커밋 금지 |

## 6. 137개와 117개 통계표 목록 상태

- 현재 브랜치의 `data/metadata/`에는 빈 템플릿과 안내만 있습니다. 137개·117개 후보 목록은 현재 활성 파일로 들어 있지 않습니다.
- PR #49에서 기존 메타데이터 파일 14개가 제거됐습니다. 그 안에는 137개 후보가 들어 있던 `catalog.csv`, `kosis_web_inventory_full.csv`, `domain_assignment_candidates.csv`, `kosis_domain_review_register.csv` 등이 포함됩니다.
- 삭제된 내용은 Git 이력에서 확인할 수 있지만, 공식 원본 인벤토리로 검증된 최신 목록이라고 간주하면 안 됩니다.
- PR #49 이전 기준 commit `e46190e`에서 확인한 과거 파일은 `catalog.csv` 137행, `kosis_web_inventory_full.csv` 137행, `domain_assignment_candidates.csv` 137행, `kosis_acquisition_register.csv` 137행, `kosis_domain_review_register.csv` 137행입니다. `kosis_web_inventory_partial.csv`는 81행, `kosis_remaining_metadata_review.csv`는 126행, `kosis_basic_metadata_review.csv`는 11행이었습니다. 서로 다른 목적의 파일이므로 81·126을 117 목록으로 간주하면 안 됩니다.
- 2026-12-16 현재 Library에서 확인된 `KOSIS 중견기업 기본통계 137개 통계표 직무별 매핑.html`은 137개 행, 11개 원본 카테고리, 직무별 18·19·19·41·27·13개로 표시합니다. 이는 137개 1차 매핑 초안이며 최종 분석량이 아닙니다.
- 최신 `SUB_STUDY_TEAM_PLAYBOOK_20261216_v6.0`은 137개와 117개 목록을 원본 inventory와 대조하도록 명시합니다. 별도 117개 원본 파일은 현재 Project·Library·Drive 검색에서 찾지 못했습니다. 137개 매핑 HTML의 117번 행은 별도 목록의 총량을 의미하지 않습니다.
- 117개 목록의 원본이 확보되면 table_id 기준으로 137개 이력 목록과 대조합니다. 확인 전에는 숫자·분류·담당자를 확정하지 않습니다.

## 7. 활성 기능과 과거 잔존 기능

### 현재 기본 작업에서 사용하는 scripts/
- `setup.bat` / `setup.sh`: 환경 설치
- `check_environment.py`: Python·패키지 검사
- `setup_data_workspace.py`: 데이터 폴더·수집 현황
- `convert_csv.py`: CSV 인코딩 변환
- `run_all.py --mode starter`: 공통 시작 파일 9개 실행 확인
- `run_dashboard.bat` / `run_dashboard.sh`: Dashboard 실행

### 관리자·선택형
- `team_plan.py`: 로컬 6인 설정과 제안 작업 출력
- `bootstrap_tracking.py`: GitHub 추적 항목 계획 출력
- `bootstrap_org_project.py`: GitHub Project 설정 도구. `--apply`는 실제 외부 변경이므로 별도 승인 없이는 실행하지 않습니다.

### 종료된 구형 진입점
`collect_catalog.py`, `discover_kosis_scope.py`, `build_domain_candidates.py`, `build_kosis_domain_review_register.py`, `audit_catalog_completeness.py`, `import_candidate.py`, `prepare_data.py`, `backup_restore_csv.py`, `verify_snapshot.py`, `simulate_six_member_pc.py`는 현재 기본 흐름에서 실행하지 않습니다. 종료 안내만 남아 있는 파일은 실행하면 종료 메시지를 표시합니다.

`src/collection.py`, `src/data_workspace.py`, `src/domain_assignment.py`, `src/repository.py`, `src/backup_restore.py`도 과거 기능 보존용입니다. 신규 분석 코드에서 import하지 않습니다. 삭제 여부는 의존성 확인 후 별도 결정합니다.
