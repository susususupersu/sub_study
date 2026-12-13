# sub_study 팀원 통합 사용 설명서

> 6인 · 4주 · KOSIS 중견기업 기본통계 · VS Code + Python + CSV + GitHub + Streamlit
>
> 2026-12-13 최초 main 통합 완료 기준. 실제 팀 업무 착수는 역할·계정·검수자 합의 후. 이 문서는 구축된 기능의 사용 안내이며 실제 분석 완료를 뜻하지 않는다.

## 1. 프로젝트 목적과 현재 상태

6명이 기업구조, 경영, 고용·인재, 투자·혁신, 시장·성장, 재무·회계를 독립 분석하고 검수된 결과만 통합한다. 개인 분석 질문, 공통 재사용 모듈 1개 이상, 코드·PR·동료 리뷰·검수·포트폴리오 증거를 각자 남긴다. 데이터 분석, 엔지니어링, 자동화, AI 활용, Git 협업 및 결과 전달 역량이 목표다.

구축한 것은 공통 인프라다. 137개 통계표는 후보 메타데이터이며 실제 관측값이나 승인 완료 건수가 아니다. 담당 팀원이 공식 원문·권리·정의·최신성을 확인하고 원본 수집 및 분석을 직접 수행한다. 초기 ML, Jupyter, SQL, PostgreSQL, Ollama, 로컬 AI는 현행 스터디 환경에서 제외한다. AI 및 유료 구독은 필수 조건이 아니다.

## 2. 6인 역할과 독립 작업공간

| 팀원 | 회사 직무 / 분석 범위 | 내부 코드 | 후보 표 | 분석 경로 | Issue |
|---|---|---|---:|---|---|
| 01 | 경영기획 / 기업구조 | structure | 18 | analysis/01_structure | #12 |
| 02 | 경영관리 / 경영 | management | 19 | analysis/02_management | #13 |
| 03 | 인사 / 고용·인재 | employment | 19 | analysis/03_employment | #14 |
| 04 | 전략기획 / 투자·혁신 | innovation | 41 | analysis/04_innovation | #15 |
| 05 | 마케팅 / 시장·성장 | market | 27 | analysis/05_market | #16 |
| 06 | 재무·회계·총무 / 재무·회계 | finance | 13 | analysis/06_finance | #45 |
| 전체 | 검수 및 통합 | integration | — | analysis/99_integration | #17~#20 |

후보 수는 확정 분석 대상이나 업무량이 아니다. 각자 analysis/members/member_XX/와 portfolio/member_XX/를 사용한다. config/team.json은 역할·분석범위·경로·브랜치 이름공간의 기준이며 실제 계정은 팀 합의 전 null이다. [직무 명세](specification/domain-proposal.md) · [6인 운영](guides/six-member-operation.md).

## 3. 첫날 설치 및 검수

[Python](https://www.python.org/downloads/) 3.12 기본 또는 3.13, [VS Code](https://code.visualstudio.com/) Python 확장, [GitHub Desktop](https://desktop.github.com/)을 준비한다. [저장소](https://github.com/susususupersu/sub_study)를 Clone하고 루트를 VS Code로 연다. PR #44는 2026-12-13 병합되었다. main을 Clone 또는 Fetch/Pull하고 기존 개인 변경사항을 보존한 뒤 실제 팀 검수를 진행한다. 기존 환경·PATH를 임의 삭제/변경하지 않는다.

Windows PowerShell (루트):

```powershell
.\scripts\setup.bat
.\.venv\Scripts\python.exe scripts/check_environment.py
.\.venv\Scripts\python.exe -m ruff check src scripts dashboard analysis tests
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/run_all.py --mode starter
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py init
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py status
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

Linux/macOS는 bash scripts/setup.sh 및 .venv/bin/python으로 바꾼다. macOS 실제 검수는 별도이며 CI는 Windows/Linux다. VS Code 인터프리터는 .venv로 선택한다. PowerShell 활성화 제한은 정책 변경 없이 위 직접 호출로 대응한다.

기대 결과: 환경·pytest·15 Starter 통과, Dashboard 통합 1+직무별 6페이지, 승인 자료 없으면 실제 KPI 없음. 본인이 실행한 서버는 Ctrl+C로 종료하고 GitHub Desktop Changes를 확인한다. [설치 가이드](guides/setup.md) · [첫날 체크리스트](start-here.md).

## 4. 저장소 구조와 사용 책임

| 경로 | 기능 | 담당 |
|---|---|---|
| README.md / AGENTS.md / CONTRIBUTING.md | 진입점, AI·협업·데이터 승인 규칙 | 전원 |
| .vscode / requirements.* / pyproject.toml / .python-version | Python 개발환경·의존성·설정 | 전원 |
| config/ | 프로젝트·팀·데이터 스키마·그래프 설정 | 공통 |
| data/metadata/ | 후보 목록·상세 검수·수집 대장·catalog/dictionary/manifest/merge_registry | 전원 |
| data/original/ | 직무별 원본 CSV 로컬 보존, Git 제외 | 표 담당자 |
| data/reference/ | 매핑 YAML 및 공통 템플릿 | 표 담당자 |
| .work/candidates/ | 비공개 표준화 후보 CSV+JSON, Git 제외 | 표 담당자 |
| data/processed/ | 권리·검수 승인 CSV 및 증거 | 담당자·리뷰어 |
| analysis/ | 환경·데이터 준비, 6직무 분석, 통합, 6개 개인 연습 | 전원 |
| src/ | 재사용 공통 Python 모듈 | 공통 기여자 |
| scripts/ | 환경, 처리, 검수, 자동화, 백업 명령 | 전원·관리자 |
| dashboard/ | 통합 홈·6직무 페이지·공통 컴포넌트 | 전원 |
| tests/ | 회귀·품질·승인·환경·UI·협업 자동 검수 | 전원 |
| outputs/ | 직무별 tables, figures, reports 및 99_integration | 전원 |
| portfolio/ | 개인 기록 6개·공통 양식·팀 쇼케이스 | 전원 |
| ai/ 및 .github/skills/ | 선택적 AI 프롬프트·검수표·15개 스킬 | 전원 |
| .github/ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE.md | 업무·데이터·분석·오류·PR 양식 | 전원 |
| .github/workflows/ | CI, snapshot, 관리자 수동 계획/적용 | 전원·관리자 |
| docs/ | 명세·가이드·QA·역사 기록·보고/발표 양식 | 전원 |


[전체 파일 색인](repository-file-index.md)에는 실제 추적 경로별 역할을 기록한다. [구조 상세](repository-map.md) · [코드 읽기](code-reading-guide.md). .venv, .work, 원본, 비공개 후보와 개인 로그는 최종 Git 운영 트리에 넣지 않는다.

## 5. 데이터 처리 및 승인

```mermaid
flowchart TD
    A["KOSIS 137개 후보"] --> B["팀원: 정의·권리·최신성 확인"]
    B --> C["원본 CSV 확보 / 원본 불변"]
    C --> D["YAML 매핑 / 단위·결측"]
    D --> E["비공개 후보 CSV+JSON / SHA256"]
    E --> F{"사람 검수"}
    F -->|보완| D
    F -->|승인| G["catalog + processed + manifest"]
    G --> H["직무별 분석 / Dashboard"]
    H --> I{"병합 승인"}
    I -->|승인| J["통합 결과"]
    I -->|미승인| K["분리 분석 유지"]
    J --> L["보고·발표·PR·포트폴리오"]
```

| 관리 파일 (data/metadata/) | 역할 |
|---|---|
| catalog.csv | ID·표명·출처·기간·정의·모집단·단위·권리·승인 |
| domain_assignment_candidates.csv | 6직무 분류 후보 |
| kosis_domain_review_register.csv | 상세정보와 직무 검토 근거 |
| kosis_acquisition_register.csv | 담당 표 원본·매핑·후보·최신성·수동 검수 |
| dictionary.csv | 원본/표준 열, 지표 정의·단위 |
| manifest.csv | 승인 CSV 경로·출처·해시·버전 |
| merge_registry.csv | 병합 ID·키·모집단·집계·분류·단위·분모·cardinality·승인 |
| kosis_*inventory*, *_metadata_review.csv 등 | 과거 공식 웹 목록과 상세정보 관찰 증거 |

실제 처리:
1. [KOSIS](https://kosis.kr/) 원문에서 표 ID, 조사방법·모집단·지표별 단위·분류·결측·최신성·권리를 확인한다. 최신성 검수는 과거 자료 전송일과 분리한다.
2. 원본을 raw_relative_path에 저장하고 수정하거나 공개 Git에 올리지 않는다. 아래 명령의 ID·경로는 실제 담당 표에 맞게 바꾸고 .venv Python을 사용한다.

```text
python scripts/setup_data_workspace.py status
python scripts/setup_data_workspace.py refresh --dataset-id 115:DT_실제_TABLE_ID
python scripts/setup_data_workspace.py mapping-template --dataset-id 115:DT_실제_TABLE_ID
python scripts/setup_data_workspace.py inspect --dataset-id 115:DT_실제_TABLE_ID
python scripts/prepare_data.py --input data/original/01_structure/DT_실제_TABLE_ID/source.csv --mapping data/reference/01_structure/DT_실제_TABLE_ID.yaml --output-name DT_실제_TABLE_ID_v001.csv
```

3. 원문 확인 후 매핑을 완성한다. table_id(원문 ID)와 dataset_id(org_id:table_id)를 구분한다. 0/결측·혼합 단위·다중 헤더를 추측하지 않는다. 표준 KEY는 table_id, year, population_code, classification_version, grain, dimension_key, metric_code, unit이며 value와 missing_reason은 별도다. 생성 CSV LF, 셀 내부 CR은 거부. 원본·매핑·후보 SHA256과 행 수를 검수한다.
4. 사람 검수와 catalog 승인 및 공개 권리 확인 후에만 로컬 게시한다. --table-id에는 canonical dataset_id를 전달한다.

```text
python scripts/import_candidate.py --csv .work/candidates/DT_실제_TABLE_ID_v001.csv --evidence .work/candidates/DT_실제_TABLE_ID_v001.json --table-id 115:DT_실제_TABLE_ID --reviewed-local-only
```

5. manifest를 별도로 등록해야 조회된다. 승인된 병합 조합만 결합하고 many-to-many는 차단한다. outputs에 결과를 저장하고 공개 가능한 증거만 PR로 공유한다.

다중 PC: refresh는 담당 표 한 건만 갱신한다. --all-local은 실제로 모든 원본을 관리하는 단일 PC에서만 사용한다. 타인 PC의 원본이 내 PC에 없다고 분실 처리하지 않는다. 갱신 직전 변경 검사는 완전한 동시 쓰기 잠금이 아니며 동일 표 단일 작성자와 PR 검수가 필요하다. Dashboard 파일 확보 건수는 현재 PC 기준이다.

[데이터 착수](guides/data-acquisition.md) · [권리](guides/data-rights.md) · [데이터 작업대](guides/data-workspace.md) · [처리](guides/data-processing.md) · [데이터 명세](specification/data.md).

## 6. 공통 Python 모듈

| 모듈 | 실제 기능 |
|---|---|
| src/config.py | 프로젝트 루트·설정 |
| src/team.py | load_team_config, member_for_domain: 6인 계약 및 역할 조회 |
| src/collection.py | discover_scope, inventory, audit_catalog: 목록 탐색과 메타데이터 검수 |
| src/domain_assignment.py | classify_inventory_row, build_domain_candidates: 직무 분류 후보 |
| src/data_workspace.py | initialize_data_workspace, workspace_status, refresh_acquisition_register, create_mapping_template, inspect_source: 데이터 작업대 |
| src/data.py | read_source, reshape_annual, standardize, validate_observations, combine_observations, checked_merge: 전처리·검수·병합 |
| src/repository.py | approved_catalog, read_candidate, verify_provenance, publish_candidate, query_table, series_keys, select_series: 승인·권리·해시·조회 |
| src/visualization.py | configure: 그래프 스타일·한글 폰트 |
| src/backup_restore.py | create_backup, verify_backup, restore_backup: 로컬 CSV 백업·검증·복원 |

공통 모듈은 팀의 재사용 대상이다. 각 직무 파일에 중복 복사하지 말고 공통 변경은 Issue와 PR로 분리한다.

## 7. 실행 스크립트와 자동화 기능

| 실행 파일 (scripts/) | 사용 목적 |
|---|---|
| setup.bat / setup.sh | Python 가상환경·패키지 설치 |
| check_environment.py | Python·패키지·한글 폰트 검사 |
| run_all.py --mode starter | 15개 Python starter 실행 |
| ci_validate.py | pip check·환경·Ruff·pytest·Starter·compileall·임시 후보 생성/정리 |
| run_dashboard.bat / run_dashboard.sh | Streamlit 실행 |
| setup_data_workspace.py | init/status/refresh/mapping-template/inspect |
| discover_kosis_scope.py / collect_catalog.py | KOSIS 목록·후보 조사; 관측값 수집 아님 |
| build_domain_candidates.py / build_kosis_domain_review_register.py | 직무 후보 및 상세 검수 대장 생성 |
| prepare_data.py / import_candidate.py | 비공개 후보 생성 / 승인 후 로컬 게시 |
| audit_catalog_completeness.py | 메타데이터 완성도 읽기 전용 확인 |
| backup_restore_csv.py | CSV 백업 create/verify/restore |
| verify_snapshot.py | Starter 소스 아카이브·경로·해시 검수 |
| team_plan.py | 6인 팀 계약 확인 |
| simulate_six_member_pc.py | 관리자용 6개 로컬 Clone 협업 검수 |
| bootstrap_tracking.py / bootstrap_org_project.py | Issue·Project 계획; 실제 apply 별도 승인 |

[스크립트 안내](../scripts/README.md). API 인증정보는 .env에만 두며 실제 호출은 팀원이 권한 확인 후 수행한다. GitHub 관리용 apply 실행은 별도 승인.

## 8. Dashboard 사용

python -m streamlit run dashboard/app.py. 통합 홈에서 후보·영역 배정·승인·병합 상태, 현재 PC의 수집 작업대, 표 검색과 원문 링크, 6개 직무 페이지를 확인한다. 직무별 페이지는 공통 컴포넌트와 승인 조회 계약을 사용한다. 승인·권리·해시·manifest 검수 실패 시 조회를 중지한다. 초기 실제 KPI가 없는 것은 정상이다. [Dashboard 가이드](guides/dashboard.md).

## 9. GitHub 협업

```mermaid
flowchart LR
    A["승인된 main"] --> B["Issue / 담당·리뷰어"]
    B --> C["단기 branch"]
    C --> D["개발·검수"]
    D --> E["Commit / Push / PR"]
    E --> F["동료 리뷰 + CI"]
    F --> G{"병합 승인"}
    G -->|승인| H["main 통합"]
    G -->|보완| D
```

GitHub Desktop Fetch/Pull 후 config/team.json의 branch_prefix를 확인한다. 현재 고정 브랜치 work/member-01~06을 사용한다(2026-12-14 사용자 정정). branch_prefix는 호환성 필드이며 정확한 브랜치명이다. 한 번에 한 Issue를 진행하고 병합 후 고정 브랜치를 삭제하지 않으며 다음 작업 전 최신 main을 반영한다. 한 Issue의 작성자는 한 명, 리뷰어는 다른 팀원이다. feat/fix/data/docs/test/chore 등의 Commit, Refs #번호 연결, 종료 승인 때만 Closes 사용. main 직접 push, force push, 타인 브랜치 삭제 금지. CI는 사람 리뷰를 대체하지 않는다. main은 GitHub Ruleset에서 PR, 동료 승인 1명 이상, 새 검토 대상 커밋의 기존 승인 무효화 및 CI 4개를 요구한다. 우회 예외 없이 기존 삭제·강제 Push 방지도 유지한다.

Project #1의 5개 View는 업무·진행·로드맵·검수·장애 관리용이다. 2026-12-14 승인된 P1~P4 중 Area/Priority, 검수·장애 View 및 열린 카드 16개의 날짜 입력은 완료했다. 사용자가 로드맵 날짜 필드를 연결했으며 2026-12-14 연결된 화면에서 16/16 일정 표시를 확인했다. 화면의 세션 경고 및 상태 표시 차이는 서버 값으로 대조한다. 실제 팀원 배정은 남아 있다. [Git 협업](guides/git-workflow.md) · [관리자](guides/github-admin.md) · [Project](guides/project-board.md).

## 10. AI·학습 및 포트폴리오

AI 없이 전 과정 실행 가능하다. 무료 AI 사용 시 Issue, AGENTS.md 관련 규칙, 필요한 SKILL.md, 공개 가능한 최소 코드만 제공한다. 파일 접근·실행·스킬 자동 호출을 가정하지 않는다.

| 그룹 | 스킬 |
|---|---|
| 프로젝트 관리 (4) | project-planning, git-collaboration, project-qa, automation-engineering |
| 데이터 엔지니어링 (3) | source-research, data-engineering, python-development |
| 데이터 분석 (4) | eda-analysis, statistical-analysis, data-visualization, business-analysis |
| 결과 전달 (3) | dashboard-development, documentation, career-portfolio |
| 학습 (1) | learning-coach |

[스킬 선택표](../ai/skill-index.md) · [AI 사용](guides/ai.md). 실제 본인의 작업·AI 제안·테스트·리뷰·한계를 구분하여 기록한다. 사용하지 않은 AI/Agent를 사용했다고 기록하지 않는다.

## 11. 검수·백업·복구

| 검수 | 확인 대상 |
|---|---|
| 환경·Ruff·compileall | Python 버전·패키지·구문 |
| pytest | 데이터 규격, 해시, 권리, 승인, 병합, UI, 역할, 스킬, 자동화, 백업 |
| Starter | 유지관리 Python 초기 스크립트 15개 |
| CI | Windows/Linux × Python 3.12/3.13 |
| 단일 PC 6인 | 독립 Clone·로컬 push·diff·병합·충돌·보호 훅 |
| CSV 백업 | metadata/reference/승인 processed 및 증거, raw/후보 기본 제외 |
| 소스 복원 | Git bundle 참조·이력, 소스 ZIP 및 해시 |
| 실제 팀 검수 | 실제 6대 PC·계정·권한·사람 리뷰·실자료·분석 결과 |

```text
python scripts/backup_restore_csv.py create --archive <새로운_저장소밖_백업.zip>
python scripts/backup_restore_csv.py verify --archive <백업.zip>
python scripts/backup_restore_csv.py restore --archive <백업.zip> --destination <새로운_복원폴더>
```

백업은 암호화되지 않으며 기존 파일을 덮어쓰지 않는다. Git bundle 복원은 새 폴더에서 정확한 commit을 checkout하고 테스트한다. Git 백업은 Issue/PR/Project 조직 설정 전체 백업이 아니다. [백업 가이드](guides/backup-restore.md) · [QA 대장](qa.md) · [6인 시뮬레이션](guides/single-pc-six-member-validation.md).

## 12. 4주 운영 및 결과물

사용자 승인 일정은 2026-12-14~2027-01-10(4주)이며 Project의 열린 업무 16개에 입력·검수했다. 팀의 실제 착수 및 진행은 별도로 확인하고, 이후 일정 변경은 합의하여 반영한다.

| 주차 | 활동 | 증거 |
|---|---|---|
| 1 | 킥오프·환경·Git·후보 및 담당 협의 | 6명 환경, Issue·리뷰어 |
| 2 | 원문·권리·정의·최신성 및 원본·매핑·후보 | 출처·해시·dictionary·승인 판단 |
| 3 | 직무별 EDA·적합한 분석·공통 모듈 | 코드·표·그래프·검수·리뷰 |
| 4 | 승인 범위 통합·Dashboard·발표·보고·포트폴리오 | 교차 실행·결과 증빙·Release 승인 |

주 1회 검토와 마일스톤 검수로 진행·장애·후속 작업을 확인한다. 품질 게이트는 생략하지 않는다. [업무 계획](workplan.md) · [보고서](templates/report.md) · [발표](templates/presentation.md) · [개인 기여](../portfolio/template.md) · [팀 쇼케이스](../portfolio/team/project-showcase.md).

## 13. 관리자 착수 전환 및 검수 한계

[관리자 착수 전환·정리 체크리스트](guides/clean-start-checklist.md)에 최초 main 병합·보호 규칙 복원·새 Clone 검수 및 승인된 임시 흔적 정리 결과를 기록했다. 남은 작업은 브라우저 세션 정상화 및 상태 표시 재확인, 실제 팀원 PC 검수, 계정·담당자 합의, 일반 문서 PR 리뷰·병합 및 사용자 최종 승인이다. 기존 팀원 기여·Git 이력·복원 근거와 운영용 테스트는 보존한다. 관리 변경 및 정리의 대상별 승인이 필요하다.

2026-12-13 기준 6개 직무 구조·137개 후보·CSV 처리/승인·Dashboard·AI 스킬·자동화·백업 인프라는 준비했으나 실제 관측값·분석 승인·사람 리뷰·실제 6대 PC 검수는 완료하지 않았다. 커밋별 검수는 [PR #44](https://github.com/susususupersu/sub_study/pull/44)와 [QA](qa.md) 참조. 팀원은 환경 검수 → 담당 표 확인 → 원문 및 권리 → 원본 수집 → 전처리 및 승인 → 분석 → PR·리뷰 → 통합 및 기여 증거를 남긴다.

### 역사적 Notebook 원본 조회
현재 실행용 저장소에는 notebooks/가 없다. 이전 파일 21개는 [보존된 Git 트리](https://github.com/susususupersu/sub_study/tree/d1c4e2b0b399e75cf169641b6b0c0b17f6f4f754/notebooks) 및 관리자 검증 백업에서만 조회한다. 실제 팀원 분석은 analysis/의 Python 파일을 사용한다.
