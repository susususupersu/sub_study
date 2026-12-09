# 01. Repository Map — 폴더·파일 구조 안내서

기준 커밋 `64fa3b85b3f1af8c7c4ccb420b35932fcb570f19`의 Git tree를 재귀 조회하여 확인한 구조입니다. **파일 192개, 디렉터리 82개**이며, 빈 폴더가 아닌 실제 파일 경로를 아래에 모두 정리했습니다. 디렉터리 수에는 중첩 폴더가 포함됩니다.

## 1. 전체 시스템 한눈에 보기

```text
sub_study/
├─ README.md / CONTRIBUTING.md / AGENTS.md   프로젝트 진입·협업·AI 규칙
├─ .github/                                  이슈·PR 양식, AI 스킬, 자동화
├─ ai/                                       AI 프롬프트·사례·검수표
├─ config/                                   데이터·시각화·프로젝트 설정
├─ data/                                     원본·메타데이터·중간·가공·참조 데이터
├─ database/                                 PostgreSQL 스키마·fixture·SQL
├─ docs/                                     명세·가이드·결정기록·템플릿·검수
├─ notebooks/                                환경·합성실습·5개 분야·종합 분석
├─ src/                                      수집·공통·전처리·통합·시각화 코드
├─ dashboard/                                단일 Streamlit 앱과 5개 분야 페이지
├─ scripts/                                  설치·검사·수집·전처리·DB·실행 스크립트
├─ tests/                                    단위·통합·회귀 테스트와 합성 fixture
├─ outputs/                                  표·통계·그래프·보고서 산출물
└─ portfolio/                                팀원별 개인 기여 증빙
```

## 2. 최상위 파일

| 경로 | 역할 | 수정 판단 |
|---|---|---|
| `.editorconfig` | 편집기 간 들여쓰기·줄바꿈 기본값 | 팀 합의 후 |
| `.env.example` | 로컬 환경변수 이름 예시. 실제 키/비밀번호는 넣지 않음 | 변수명 변경 시 코드와 동시 검토 |
| `.gitattributes` | Git의 파일 형식·줄바꿈 처리 | 공통 영향 검토 |
| `.gitignore` | venv, 비밀정보, 임시/생성물의 Git 제외 규칙 | 데이터 유실·공개 위험 검토 |
| `.python-version` | 프로젝트 Python 버전 후보 지정 | 5인 호환성 합의 후 |
| `AGENTS.md` | AI 에이전트의 저장소 공통 작업 규칙 | 팀 승인 필요 |
| `README.md` | 프로젝트 소개·첫 참여자 안내·핵심 링크 | 간결한 진입 페이지 유지 |
| `CONTRIBUTING.md` | Issue/Branch/PR/Review/Merge 협업 규칙 | 협업 규칙 변경 시 |
| `pyproject.toml` | Python 프로젝트·도구 설정 및 패키지 메타데이터 | 의존성·테스트 도구 변경 시 |
| `requirements.in` | 직접 의존성의 상위 입력 목록 | 새 라이브러리 추가 시 |
| `requirements.txt` | 설치 가능한 고정/해석 의존성 목록 | 입력 목록 변경 후 재생성·검수 |

## 3. GitHub 운영·AI 지침: `.github/`

### 이슈 및 PR 양식

| 파일 | 역할 |
|---|---|
| `.github/ISSUE_TEMPLATE/analysis.md` | 분석 질문·데이터·방법·결과·한계가 포함된 분석 Issue 양식 |
| `.github/ISSUE_TEMPLATE/bug.md` | 재현 환경·기대/실제 동작·로그를 기록하는 오류 양식 |
| `.github/ISSUE_TEMPLATE/data.md` | 원본 출처·표 ID·단위·모집단·권리·수집 증빙 양식 |
| `.github/ISSUE_TEMPLATE/task.md` | 일반 업무의 목적·범위·완료 조건 양식 |
| `.github/PULL_REQUEST_TEMPLATE.md` | 변경 내용·영향 파일·테스트·리스크·연결 Issue 기록 |
| `.github/copilot-instructions.md` | GitHub Copilot 등 코드 보조 도구에 전달할 저장소 규칙 |

### 16개 프로젝트 스킬

스킬 파일은 전문가 관점의 작업 절차를 제공하는 문서입니다. 파일이 있다는 사실만으로 AI가 자동 호출되거나 작업이 검증되었다는 뜻은 아닙니다.

| 스킬 파일 | 적용 업무 |
|---|---|
| `.github/skills/automation-engineering/SKILL.md` | 반복 업무 자동화·효과 측정 |
| `.github/skills/business-analysis/SKILL.md` | 경영 관점 해석·의사결정 |
| `.github/skills/career-portfolio/SKILL.md` | 개인 기여·포트폴리오 증빙 |
| `.github/skills/dashboard-development/SKILL.md` | Streamlit·Plotly 대시보드 |
| `.github/skills/data-engineering/SKILL.md` | 수집·전처리·표준화·데이터 품질 |
| `.github/skills/data-visualization/SKILL.md` | 그래프 설계·시각화 검수 |
| `.github/skills/documentation/SKILL.md` | 보고서·발표·문서 작성 |
| `.github/skills/eda-analysis/SKILL.md` | 탐색적 데이터 분석 |
| `.github/skills/git-collaboration/SKILL.md` | Git 협업·리뷰·충돌 해결 |
| `.github/skills/learning-coach/SKILL.md` | 학습·코드 설명·실습 |
| `.github/skills/project-planning/SKILL.md` | 기획·범위·일정·완료 기준 |
| `.github/skills/project-qa/SKILL.md` | 독립 검수·오류 재현·회귀 테스트 |
| `.github/skills/python-development/SKILL.md` | Python 구현·디버깅 |
| `.github/skills/source-research/SKILL.md` | 공식 원문·통계 메타데이터 조사 |
| `.github/skills/sql-database/SKILL.md` | SQL·PostgreSQL·DB 운영 |
| `.github/skills/statistical-analysis/SKILL.md` | 통계 방법·가정·결과 검증 |

### GitHub Actions 워크플로

| 파일 | 역할 | 실행 방식/주의 |
|---|---|---|
| `.github/workflows/validate.yml` | Python 환경·테스트 등 기본 검증 | PR/Push 이벤트 기준은 YAML 확인 |
| `.github/workflows/integration.yml` | PostgreSQL 등 통합 테스트 | CI 격리 DB. 실제 공동 DB 아님 |
| `.github/workflows/snapshot.yml` | 소스 스냅샷 및 재현용 산출물 생성 | 성공 실행의 artifact/manifest 확인 |
| `.github/workflows/bootstrap-tracking.yml` | Issue·Label·Milestone 추적 기반 초기화 | 기존 값 변경 가능성 확인 후 수동 실행 |
| `.github/workflows/bootstrap-org-project.yml` | Organization Project 초기화 계획/수행 | apply와 조직 권한은 별도 승인 대상 |
| `.github/workflows/publish-starter-v0.1.0.yml` | 초기 v0.1.0 스타터 배포 워크플로 | 버전 고정 배포 |
| `.github/workflows/publish-starter-v0.1.1.yml` | v0.1.1 개선 스타터 배포 워크플로 | 버전 고정 배포 |

## 4. AI 사용 자산: `ai/`

| 파일 | 역할 |
|---|---|
| `ai/skill-index.md` | 16개 스킬의 적용 상황과 산출물 색인 |
| `ai/prompts/analysis.md` | 분석 질문·해석·한계 작성에 사용하는 프롬프트 |
| `ai/review_checklists/analysis.md` | AI 분석 결과의 근거·수치·해석 검수 체크리스트 |
| `ai/examples/README.md` | 예시 자료 안내 |
| `ai/examples/source-research-web-inventory.md` | 공개 KOSIS 웹 목록 조사 사례 |
| `ai/examples/verified-case-template.md` | 검증된 사례 기록 템플릿 |

## 5. 설정: `config/`

| 파일 | 역할 |
|---|---|
| `config/project.yaml` | 프로젝트 공통 범위·분야 등 설정 |
| `config/data_schema.yaml` | 표준 관측값 필수 필드 및 병합 정책 |
| `config/plot_style.yaml` | 그래프 크기·해상도·한글 폰트 후보 |

## 6. 데이터: `data/`

| 경로 | 역할 및 파일 |
|---|---|
| `data/raw/README.md` | 원본 보관 원칙. 원본 덮어쓰기·무단 공개 금지 |
| `data/reference/README.md` | 기준·참조 데이터의 출처·용도 설명 |
| `data/interim/README.md` | 변환 중간 후보의 계보·재현 원칙 |
| `data/processed/README.md` | 검수된 가공 데이터의 기록 원칙 |
| `data/metadata/catalog.csv` | 통계표별 canonical ID·표명·URL·분야·기간·권리·검수상태 카탈로그 |
| `data/metadata/dictionary.csv` | 원본 변수/항목과 표준 변수·정의·단위의 대응 사전 |
| `data/metadata/manifest.csv` | 데이터 파일·버전·해시·출처 등 추적 목록 |
| `data/metadata/merge_registry.csv` | 표 간 병합 키·모집단·집계 수준·단위·분모·카디널리티 검수대장 |
| `data/metadata/kosis_pilot_table_info.csv` | 대표 표의 상세정보 조사 후보/증빙 |
| `data/metadata/kosis_web_inventory_full.csv` | KOSIS 공개 웹에서 확보한 전체 목록 후보 |
| `data/metadata/kosis_web_inventory_partial.csv` | 초기 화면 기반 부분 목록. 후속 전체 목록과 구분 |
| `data/metadata/kosis_web_category_coverage.csv` | 분류별 목록 수집 범위·확인 상태 |

**데이터 폴더 사용 원칙:** raw는 원본 보존, interim은 재생성 가능한 후보, processed는 정의·변환·검수가 확인된 결과, reference는 코드·분류 등 보조 기준입니다. 실제 파일은 이용조건과 추적 증빙 확인 후 배치합니다. 비어 있는 README 폴더는 구조 안내이지 실제 원본 데이터가 있다는 뜻이 아닙니다.

## 7. PostgreSQL: `database/`

| 경로 | 역할 |
|---|---|
| `database/schema/001_init.sql` | meta/staging/core/analysis/mart 스키마 및 초기 테이블·뷰 정의 |
| `database/fixtures/synthetic.sql` | CI/실습용 합성 데이터. 공식 통계가 아님 |
| `database/migrations/README.md` | 순차 마이그레이션 작성·검수 원칙 |
| `database/views/README.md` | 검수된 데이터 계약에 따른 조회 뷰 작성 원칙 |
| `database/queries/01_structure/example.sql` | 기업 구조 분야 SQL 예제 |
| `database/queries/02_finance/example.sql` | 경영·재무 분야 SQL 예제 |
| `database/queries/03_employment/example.sql` | 고용·인재 분야 SQL 예제 |
| `database/queries/04_innovation/example.sql` | 투자·혁신 분야 SQL 예제 |
| `database/queries/05_market/example.sql` | 시장·성장 분야 SQL 예제 |
| `database/queries/practice/01_sql_lab.sql` | SQL 학습 실습 쿼리 |

## 8. 문서: `docs/`

### 결정 기록 — `docs/decisions/`

| 파일 | 기록 주제 |
|---|---|
| `2026-12-08.md` | 초기 통합 구축 의사결정 |
| `2026-12-08-ci-fix.md` | CI 수정 |
| `2026-12-08-data-import.md` | 데이터 후보 적재 |
| `2026-12-08-followup.md` | 후속 작업 |
| `2026-12-08-full-inventory.md` | KOSIS 전체 목록 |
| `2026-12-08-restore.md` | 환경 복원 |
| `2026-12-08-starter-gate.md` | 스타터 배포 검수 게이트 |
| `2026-12-08-training.md` | 팀 교육 |
| `2026-12-08-web-inventory.md` | 웹 화면 목록 조사 |
| `2026-12-08-wide-preview.md` | 가로형 데이터 미리보기 |
| `2026-12-08-windows-discovery.md` | Windows Python 탐색 |

### 가이드 — `docs/guides/`

| 파일 | 역할 |
|---|---|
| `ai.md` | AI 도구 활용·검수 원칙 |
| `cloud-db-comparison.md` | 관리형 DB 후보 비교 |
| `data-processing.md` | 합성 CSV 표준화·가로형 처리·후보 검수·로컬 DB 미리보기 |
| `data-rights.md` | KOSIS 이용조건·공개·출처 표시 |
| `data-start-gate.md` | 실제 데이터 작업 착수 전 승인 게이트 |
| `database.md` | PostgreSQL·DBeaver·백업·복원 안내 |
| `first-meeting.md` | 첫 회의 진행 순서 |
| `git-lab.md` | Git 실습 |
| `git.md` | Branch·Commit·PR·리뷰 협업 절차 |
| `github-admin.md` | 저장소·조직·Projects 관리 UI 체크리스트 |
| `kosis-catalog.md` | KOSIS 전수 목록 수집 절차 |
| `kosis-web-inventory.md` | 실제 KOSIS 화면·분류별 목록 조사 기록 |
| `organization-project.md` | 조직 Projects 초기화·실제 검수 절차 |
| `restore.md` | Starter ZIP·manifest·로컬 복원 |
| `setup.md` | Python·VS Code·Jupyter 설치 및 환경 검사 |
| `sql-lab.md` | SQL 학습 실습 |

### 명세·템플릿·운영 기록

| 경로 | 역할 |
|---|---|
| `docs/specification/project.md` | 프로젝트 목표·범위·의사결정·별도 승인 항목 |
| `docs/specification/data.md` | 원본 보존·표준화·병합·결측 처리 데이터 규격 |
| `docs/specification/domain-proposal.md` | 5개 분야 잠정 분류안 |
| `docs/specification/field-contract.md` | 분야별 분석·통합 제출 계약 |
| `docs/templates/report.md` | 분석 보고서 템플릿 |
| `docs/templates/presentation.md` | 발표자료 템플릿 |
| `docs/releases/v0.1.0.md` | 초기 환경 배포 내역 |
| `docs/releases/v0.1.1.md` | 개선 환경 배포 내역 |
| `docs/start-here.md` | 업무별 첫 시작 안내 |
| `docs/workplan.md` | 4주 업무 대장 |
| `docs/qa.md` | 통과·미완료 검수 대장 |
| `docs/README.md` | 개발·분석·산출물 문서 허브(본 PR 신규) |

## 9. 분석 노트북: `notebooks/`

| 파일 | 역할 |
|---|---|
| `00_environment.ipynb` | Python·라이브러리·커널 환경 확인 |
| `00_synthetic_practice.ipynb` | 합성 데이터로 공통 전처리·시각화 실습 |
| `01_structure/analysis.ipynb` | 기업 구조 분야 분석 공간 |
| `02_finance/analysis.ipynb` | 경영·재무 분야 분석 공간 |
| `03_employment/analysis.ipynb` | 고용·인재 분야 분석 공간 |
| `04_innovation/analysis.ipynb` | 투자·혁신 분야 분석 공간 |
| `05_market/analysis.ipynb` | 시장·성장전략 분야 분석 공간 |
| `99_integration/integration.ipynb` | 검수된 분야 결과의 종합 분석 공간 |

분야명과 노트북은 초기 설계입니다. 실제 담당자·분석 질문·데이터 계약은 팀 합의 및 원문 조사 후 확정합니다.

## 10. 결과물·포트폴리오

| 경로 | 역할 |
|---|---|
| `outputs/tables/README.md` | 분야별 분석 테이블 보관 규칙 |
| `outputs/statistics/README.md` | 검정·기술통계 결과 보관 규칙 |
| `outputs/figures/README.md` | 그래프·시각화 보관 규칙 |
| `outputs/reports/README.md` | 보고서 산출물 보관 규칙 |
| `portfolio/member_01/README.md` | 팀원 01 기여 증빙·설명 |
| `portfolio/member_02/README.md` | 팀원 02 기여 증빙·설명 |
| `portfolio/member_03/README.md` | 팀원 03 기여 증빙·설명 |
| `portfolio/member_04/README.md` | 팀원 04 기여 증빙·설명 |
| `portfolio/member_05/README.md` | 팀원 05 기여 증빙·설명 |

## 11. 실행 스크립트: `scripts/`

| 파일 | 역할 |
|---|---|
| `README.md` | 실행 스크립트 범위 및 현재 제한 |
| `setup.bat` / `setup.sh` | Windows 및 macOS/Linux 환경 설치 |
| `check_environment.py` | Python 버전 및 필수 라이브러리 import 확인 |
| `run_all.py` | pytest와 전체 Notebook 스타터 실행 검사 |
| `run_dashboard.bat` / `run_dashboard.sh` | 로컬 Streamlit 앱 실행 |
| `prepare_data.py` | 명시적 mapping에 따른 flat/wide CSV 후보 전처리 및 증빙 생성 |
| `collect_catalog.py` | 확인된 KOSIS 하위 분류 ID의 통계표 목록 후보 수집 |
| `discover_kosis_scope.py` | KOSIS 분류 경로 및 대상 ID 탐색 |
| `load_database.py` | 로컬 개발 DB에 합성 fixture 적재 |
| `import_candidate.py` | 사람 검수 후 로컬 PostgreSQL에 후보 CSV 적재 |
| `test_db_import.py` | CI용 중복 적재·충돌·롤백 검사 |
| `test_db_preview.py` | CI용 합성 데이터 조회·시계열 미리보기 검사 |
| `bootstrap_tracking.py` | Issue/Label/Milestone 추적 설정 계획·적용 |
| `bootstrap_org_project.py` | Organization Projects 구성 계획·검수 |
| `ci_validate.py` | CI 초기 환경 및 구조 검증 진입점 |
| `verify_snapshot.py` | 스냅샷 manifest·파일 무결성 검증 |

## 12. Python 소스: `src/`

| 경로 | 책임 |
|---|---|
| `src/collection/kosis.py` | 승인된 KOSIS API endpoint 요청 및 개인 키 로컬 로드 |
| `src/collection/catalog.py` | KOSIS 분류 하위 목록 순회 및 표 ID 목록화 |
| `src/common/paths.py` | 저장소 루트 경로 기준점 |
| `src/common/db.py` | 로컬 DB 환경변수 로드 및 SQLAlchemy 엔진 생성 |
| `src/common/local_import.py` | 해시·스키마·행 수 확인, 로컬 DB 후보 적재 |
| `src/common/reviewed_query.py` | 승인된 카탈로그 기반 읽기 전용 통계 조회 |
| `src/preprocessing/wide.py` | 명시적 헤더/연도 컬럼 지정에 따른 wide→long 변환 |
| `src/preprocessing/standardize.py` | 명시적 mapping 기반 표준 관측 스키마 변환 |
| `src/preprocessing/validation.py` | SHA-256, 키·중복 검사 및 승인된 병합 검증 |
| `src/integration/results.py` | 검증된 관측값의 세로 결합 |
| `src/visualization/style.py` | 한글 폰트 탐색 및 Matplotlib 기본 설정 |
| `src/analysis/__init__.py` | 향후 공통 분석 패키지 진입점 |
| 각 하위 `__init__.py` | Python 패키지 경계 표시 |

## 13. 테스트: `tests/`

| 경로 | 검증 대상 |
|---|---|
| `tests/fixtures/synthetic_flat.csv` | 평탄형 합성 입력 |
| `tests/fixtures/synthetic_mapping.yaml` | 평탄형 합성 데이터 매핑 |
| `tests/fixtures/synthetic_wide.csv` | 연도 가로형 합성 입력 |
| `tests/fixtures/synthetic_wide_mapping.yaml` | 가로형 헤더/연도 컬럼 매핑 |
| `test_catalog.py` | 카탈로그 구조 및 검증 |
| `test_full_web_inventory.py` | 전체 웹 목록 정합성 |
| `test_inventory.py` | KOSIS 목록 탐색 및 중복·누락 |
| `test_web_inventory.py` | 웹 목록 증빙·분류 범위 |
| `test_standardize.py` | 표준화·값·결측 처리 |
| `test_wide.py` | 가로형 헤더·연도 변환 |
| `test_validation.py` | 해시·키·병합 검증 |
| `test_local_import.py` | 후보 적재 및 보호 조건 |
| `test_reviewed_query.py` | 승인 게이트·읽기 전용 조회 |
| `test_integration.py` | 분석 결과 통합 |
| `test_dashboard.py` | Streamlit 페이지 및 UI 동작 |
| `test_notebook_templates.py` | Notebook 구조·실행 가능성 |
| `test_org_project_plan.py` | 조직 Project 구성 계획 |
| `test_skill_contract.py` | 스킬 문서 계약·필수 항목 |

## 14. 개발자가 자주 찾는 수정 위치

| 바꾸려는 것 | 먼저 확인할 파일 | 주의 |
|---|---|---|
| Python 패키지 | `requirements.in`, `pyproject.toml` | lock/설치/CI까지 재검수 |
| 원본 통계표 메타데이터 | `data/metadata/catalog.csv` | 원문·권리·단위·모집단 확인 후 PR |
| 지표 이름·정의·단위 | `data/metadata/dictionary.csv` | 원본 헤더/항목코드와 1:1 대조 |
| 표 간 병합 허용 | `data/metadata/merge_registry.csv` | 모집단·기간·분류·집계수준·단위·분모·카디널리티 검수 |
| 공통 전처리 로직 | `src/preprocessing/` | 기존 합성 fixture와 회귀 테스트 유지 |
| DB 스키마 | `database/schema/`, `database/migrations/` | 공동 DB 적용은 별도 승인 |
| 분야 분석 | `notebooks/<domain>/`, `database/queries/<domain>/` | 담당 분야와 원본 보존 |
| 대시보드 UI | `dashboard/pages/`, `dashboard/components/` | 현재 실제 KOSIS 데이터 미연결 |
| 실행 자동화 | `scripts/`, `.github/workflows/` | 삭제·외부 서비스·비밀정보 영향 검토 |
| 검수 기준 | `tests/`, `docs/qa.md` | 통과 증거와 미검증을 분리 |

## 15. 읽는 방법

- 파일을 수정하기 전 해당 Issue, AGENTS.md, 관련 명세 및 파일 내부 주석을 읽습니다.
- 이 문서는 파일의 역할을 설명하며, 개별 파일의 모든 매개변수·함수 동작을 대체하지 않습니다.
- 폴더에 README만 있고 데이터 파일이 없으면 저장 위치의 규칙만 정의된 상태입니다.
- Git tree는 문서 기준 커밋의 스냅샷입니다. 이후 main에 변경이 병합되면 이 문서의 기준 커밋·파일 수·경로를 갱신해야 합니다.
