# sub_study 공통 작업 규칙

이 문서는 6인 중견기업 데이터 분석 프로젝트의 현재 공통 규칙입니다. 팀원이 실제 사용법을 배울 때는 단일 안내서 [docs/team-guide.html](docs/team-guide.html)을 먼저 읽습니다.

## 1. 프로젝트와 개발환경
- 목표: 6명이 KOSIS 중견기업 통계를 각자의 직무 관점에서 분석하고, 비교·통합해 Dashboard·보고서·발표·포트폴리오를 만듭니다.
- 공통 환경: VS Code + Python 3.13.8 + CSV + Git/GitHub + Streamlit.
- 제외: Jupyter/Notebook, SQL/PostgreSQL, 공통 Ollama·로컬 AI, 초기 ML.
- AI는 선택 사항입니다. AI 없이도 모든 업무를 수행할 수 있어야 하며, AI가 제안한 코드는 작성자가 직접 이해합니다.
- 팀 공통 기준은 Python 3.13.8입니다. 개인 브랜치에 최신 main을 반영한 뒤 버전을 확인하세요.

## 2. 6개 직무와 작업 경로
- M1 경영기획·기업구조: `analysis/01_structure/`, `work/member-01`
- M2 경영관리·경영: `analysis/02_management/`, `work/member-02`
- M3 인사·고용·인재: `analysis/03_employment/`, `work/member-03`
- M4 전략기획·투자·혁신: `analysis/04_innovation/`, `work/member-04`
- M5 마케팅·시장·성장: `analysis/05_market/`, `work/member-05`
- M6 재무·회계·총무: `analysis/06_finance/`, `work/member-06`
- 직무·내부 코드·브랜치·경로의 단일 기준은 `config/team.json`입니다.
- 실제 GitHub 계정은 팀 합의 전까지 임의로 배정하지 않습니다.

## 3. GitHub 업무 관리
- 업무는 Issue로 기록하고, 본인 고정 브랜치 `work/member-01`~`work/member-06`에서 작업합니다.
- 작업 전 현재 브랜치·원격·미커밋 파일을 확인하고 기존 변경을 stash·삭제·초기화하지 않습니다. Issue별 하위 브랜치를 만들지 않습니다.
- main 직접 Push, Force Push, reset/rebase를 통한 공유 이력 재작성, 타인 브랜치 변경·삭제는 금지합니다.
- PR은 base=`main`, compare=본인 고정 브랜치로 만듭니다.
- PR 작성자는 자기 PR을 직접 Merge할 수 있습니다. 동료 리뷰는 선택 사항이며 필수 Approve 단계가 아닙니다.
- Project 진행 상태는 Backlog / In Progress / Done 3개를 목표로 합니다.
- Milestone M0~M7은 기간 없는 대분류이며 Due date를 사용하지 않습니다.
- Project의 목표 View는 전체 업무 / 진척도 보드 / 단계별 로드맵입니다.
- Project의 목표 사용자 정의 필드 8개는 Member, Priority, Area, Work type, KOSIS table ID, Data path, Output link, Note입니다.
- 별도의 검수·승인 단계, 장애 업무 View, Blocker 필드는 사용하지 않습니다. 진행이 막히면 해당 Issue의 Note나 댓글에 간단히 기록합니다.
- Project #1의 실제 UI 변경은 별도 적용 전까지 완료로 간주하지 않습니다. Project 자동화와 Ruleset을 임의로 변경하지 않습니다.
- Project 설정, 조직 계정·권한, Release, 외부 공개, 유료 서비스·비용이 발생하는 변경은 별도 사용자 승인 없이 실행하지 않습니다.
- Project Workflow와 GitHub Actions는 서로 다른 기능입니다. 마지막 확인 기록의 활성 Project Workflow 4개와 관리자용 수동 Actions 2개는 별도 결정 없이 변경하지 않습니다.

## 4. 데이터 사용 원칙
- KOSIS 통계표는 팀원이 직접 탐색·선택하고 수동 다운로드합니다.
- 실제 다운로드한 표만 `data/metadata/dataset_register.csv`에 기록합니다.
- 원본 CSV는 `data/original/NN_domain/`에 보존하고 수정·덮어쓰기하지 않습니다.
- 변환·정제본은 `data/processed/NN_domain/`에 별도 저장합니다.
- table_id, 출처, 기간, 모집단, 단위, 이용조건을 확인합니다. 모르는 값은 추측하지 않습니다.
- 원본·개인정보·비밀정보·재배포 권리가 확인되지 않은 자료는 공개 Git에 올리지 않습니다. API 키와 인증정보는 코드·Issue·로그에 기록하지 않습니다.
- 137개와 117개 후보 목록은 별도 목록으로 보존하고 원본 table_id 대조 전까지 합치거나 확정하지 않습니다.
- 0과 결측을 구분합니다. 모집단·기간·단위·분모·분류가 다른 표를 무리하게 병합하지 않습니다.
- 새로 생성하는 CSV의 레코드 줄바꿈은 LF를 사용합니다. 셀 내부 CR을 자동 수정하지 말고 담당자에게 확인하며 원본 바이트는 변경하지 않습니다.
- 과거 catalog/dictionary/manifest/merge_registry, .work/candidates, 승인형 데이터 게시·병합 게이트는 현재 기본 흐름에 재도입하지 않습니다.

## 5. Python 코드 작성과 재사용
- 공통으로 재사용할 함수는 `src/`, 직무별 실제 분석 코드는 `analysis/01_structure/`~`analysis/06_finance/`에 둡니다.
- 필요한 함수만 명시적으로 import합니다. 예: `from src.data import load_csv, safe_merge`.
- 데이터 로딩 함수명은 `M{멤버 번호}_{파일 특징}` 형식을 따릅니다. 멤버 번호의 앞자리 0은 생략합니다. 예: `work/member-05`의 시장점유율 로딩 함수는 `M5_market_share`.
- 변수명은 값의 의미가 드러나는 영문 `snake_case`로 작성합니다. 예: `market_share_df`, `survey_year`.
- 코드의 주요 처리 단계에는 무엇을 하는지 설명하는 주석을 작성합니다. 처리 기준이나 이유가 코드만으로 드러나지 않으면 주석에 함께 적습니다.
- 공통 함수는 입력·출력·단위·결측 처리 방식을 docstring 또는 주석으로 설명합니다.
- 원본 파일과 기존 미커밋 변경을 보호합니다. 기존 파일을 덮어쓰기 전에 확인합니다.

## 6. 실행과 결과 확인
- 설치: Windows `scripts/setup.bat`, Linux/macOS `bash scripts/setup.sh`.
- Windows Python 실행: `.\.venv\Scripts\python.exe`; Linux/macOS: `.venv/bin/python`.
- 환경 확인: `scripts/check_environment.py`.
- 데이터 폴더 준비: `scripts/setup_data_workspace.py init`; 현황 확인: `status`.
- CSV 변환: `scripts/convert_csv.py`. 원본을 덮어쓰지 않고 새 정제 파일을 만듭니다.
- Dashboard: `python -m streamlit run dashboard/app.py`. 실제 정제 데이터가 없으면 빈 상태를 안내하고 임의의 KPI·그래프를 만들지 않습니다.
- CI와 `tests/`는 2026-12-16 결정으로 제거했습니다. 자동 테스트나 별도 QA·승인 상태를 새로 만들지 않습니다.
- 변경한 Python 파일은 작성자가 직접 실행하고 출력·데이터 구조·Dashboard를 확인합니다.

## 7. 결과물과 포트폴리오
- 분석 질문, 데이터 출처·table_id·기간·모집단·단위, 방법, 결과, 시각화, 한계를 기록합니다.
- 개인 기여와 팀 공동 성과를 구분합니다.
- Issue·Commit·PR·결과 파일 링크를 연결합니다.
- AI 사용 시 도구·목적·제안·직접 검증·수정 내용을 구분합니다.
- 측정하지 않은 시간 절감·정확도·성과 수치를 만들지 않습니다.
- LLM 포트폴리오 자동 생성은 향후 기능이며, 현재 구현된 것으로 간주하지 않습니다.
- 실제로 읽지 않은 스킬이나 사용하지 않은 Agent를 사용했다고 보고하지 않습니다. 필요한 스킬만 선택해 실제 내용을 확인합니다.

## 8. 과거 기능
- KOSIS API 자동 수집·137개 자동 분류·승인형 데이터 게시·복잡한 검수 대장·CSV 백업/복원은 현재 기본 업무 흐름에서 제외합니다.
- 관련 과거 소스는 의존성 확인과 별도 결정 전까지 보존합니다. 신규 코드에서 무조건 import하지 않습니다.
- 백업·복원은 별도 프로젝트에서 관리합니다.

## 9. GitHub 협업 순서
Issue 확인 → 본인 고정 브랜치 → Python/CSV 작업 → 직접 실행 → Commit → Push → main 대상 PR → 작성자 직접 Merge → Issue·Project·Portfolio 기록.
