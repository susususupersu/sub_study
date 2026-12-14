# sub_study 팀원 통합 착수 가이드

> **기준일:** 2026-12-14  
> **대상:** 6명 전체 팀원  
> **목적:** 저장소와 프로젝트 구조를 이해하고, 첫날 개발환경을 재현한 뒤, 등록된 Milestone·Issue 순서에 따라 실제 업무를 시작한다.

[저장소](https://github.com/susususupersu/sub_study) · [GitHub Project #1](https://github.com/orgs/susususupersu/projects/1) · [첫날 시작](start-here.md) · [팀원 통합 사용 설명서](team-manual.md)

---

## 0. 지금 준비된 환경과 남은 일

### 확정된 공통 개발환경

| 구분 | 표준 |
|---|---|
| IDE | VS Code + Python 확장 |
| Python | 3.13.8 고정 표준 |
| 데이터 | CSV + Python |
| 버전관리·협업 | Git + GitHub + GitHub Desktop |
| Dashboard | Streamlit |
| AI | 선택 사항. 무료 AI만으로도 수행 가능하며 AI 없이도 전 과정 수행 가능 |

**현행 스터디 환경에서 제외:** Jupyter/Notebook 실행·커널, SQL·PostgreSQL·관계형 DB, 공통 Ollama·로컬 AI, 초기 ML. 관리자 개인 로컬 AI는 이 스터디의 공통 개발환경이 아니다.

### 실제 GitHub 상태

- main 기준 커밋은 e46190ec이며, 팀원 고정 브랜치 work/member-01~work/member-06은 모두 원격에 존재한다.
- work/member-01은 문서 정비 PR #47이 진행 중인 브랜치다. 이 PR에는 동료 리뷰가 아직 없으므로, member-01은 별도 Issue의 코드 변경을 이 브랜치에 섞지 말고 PR #47의 리뷰·병합 여부를 먼저 확인한다.
- work/member-02~work/member-06은 확인 당시 main 기준이다.
- PR #47 당시 CI는 Ubuntu/Windows × Python 3.12/3.13 4개 모두 성공했다. 이후 공통 기준을 Python 3.13.8로 통일했으며, 현재 CI는 Ubuntu/Windows × Python 3.13.8 2개 job을 실행한다. 이는 GitHub의 격리된 CI 결과이지 실제 팀원 PC 6대의 설치 검수가 아니다.
- 실제 팀원 GitHub 계정·담당자·리뷰어는 아직 팀 합의 및 배정이 필요하다. config/team.json의 assignee는 비어 있다.
- 실제 팀원 6대 PC에서 Clone·설치·실행·PR까지 완료한 검수도 아직 남아 있다.

### GitHub Project #1

현재 확인된 구조는 카드 19개, View 5개, 전체 필드 21개(사용자 정의 필드 8개), Workflow 7개(활성 4개)다. Status 분포는 Backlog 9 / In Progress 7 / Done 3이며, 실제 팀원의 분석 완료 건수와 같지 않다.

| View | 목적 |
|---|---|
| 전체 업무 | 전체 Issue와 담당·상태·우선순위 확인 |
| 진행 보드 | Backlog → Ready → In Progress → Review → Approval → Done 진행 |
| 4주 로드맵 | Start date / Due date로 주차별 업무 확인 |
| 검수·승인 | Review owner, Evidence, Priority, Due date 중심 확인 |
| 장애 업무 | Blocker, Evidence, 담당·기한 중심 확인 |

Project의 주요 필드는 Status, Assignees, Linked pull requests, Sub-issues progress, Review owner, Blocker, Evidence, Start date, Due date, Effort, Priority, Area다. Issue가 열려 있다는 사실, Project 카드가 Done이라는 사실, 실제 분석이 승인됐다는 사실은 서로 다른 상태다. 실제 검수 증거 없이 완료로 표시하지 않는다.

---

## 1. 이 프로젝트가 만드는 것

6명이 KOSIS 중견기업 기본통계의 공식 원문과 메타데이터를 확인하고, 6개 회사 직무 관점에서 독립 분석한 뒤, 비교 가능한 승인 결과를 통합한다. 최종 산출물은 다음과 같다.

1. 6개 직무별 재현 가능한 Python 분석
2. 공통 Python 처리·품질검수 모듈과 테스트
3. 통합 1개 + 직무별 6개, 총 7개 Streamlit 화면
4. 통합 분석 보고서와 6인 발표자료
5. 개인별 기여 증거와 팀 포트폴리오

**데이터 주의:** KOSIS 137개는 조사·분류 대상인 통계표 후보 목록이다. 실제 관측값 137개나 수집·권리 검수·분석 완료를 뜻하지 않는다. 실제 원본 수집과 파일 적재, 분석은 담당 팀원이 공식 출처·권리·최신성을 확인하며 수행한다. 승인 전 자료나 합성 테스트 값을 실제 분석·Dashboard 성과처럼 사용하지 않는다.

---

## 2. 저장소 구조와 각 폴더의 역할

저장소 루트에서 다음 구조를 기준으로 찾으면 된다.

| 경로 | 역할·기능 | 팀원이 주로 하는 일 |
|---|---|---|
| README.md | 프로젝트 소개와 문서 진입점 | 처음 열기 |
| AGENTS.md | 데이터·AI·협업·승인 공통 규칙 | 작업 전 규칙 확인 |
| CONTRIBUTING.md | Issue·Branch·Commit·PR·Review 규칙 | Git 작업 시 확인 |
| .github/ | Issue/PR 양식, Actions, AI 지침 및 Skills | Issue 작성, PR, 자동 검사 |
| docs/ | 프로젝트 명세·저장소 구조·착수·데이터·Git·검수 문서 | 업무 절차와 기준 확인 |
| ai/ | AI 프롬프트·활용 사례·AI 결과 검수표 | AI를 사용할 때 참고 |
| config/ | 직무·경로·데이터 규격·프로젝트 설정 | 공통 기준 확인. 임의 변경 금지 |
| data/original/ | 담당자가 확보한 원본 CSV 보존 영역 | 원본 보존. 직접 덮어쓰기 금지 |
| data/reference/ | 통계표별 YAML 매핑과 공통 템플릿 | 원문 헤더·단위·결측·분류 매핑 |
| data/metadata/ | catalog, dictionary, manifest, merge registry 등 관리 대장 | 출처·정의·권리·해시·승인 상태 기록 |
| .work/candidates/ | 표준화 후보 CSV+JSON 임시 작업 영역. Git 추적 금지 | 후보 생성·검수 |
| data/processed/ | 검수·승인된 CSV | 승인된 분석 자료만 사용 |
| src/ | 팀 공통 Python 모듈 | 공통 기능을 수정할 때 담당 Issue와 리뷰 진행 |
| scripts/ | 설치·환경 검사·데이터 작업대·처리·검수·백업 실행 도구 | 안내된 명령 실행 |
| analysis/ | 6개 직무별 분석 및 통합 분석 Python 코드 | 본인 직무 분석 |
| dashboard/ | Streamlit 통합 홈과 직무별 6개 페이지 | 분석 결과 시각화·화면 개선 |
| tests/ | 단위·회귀·데이터·권리·품질·Dashboard 검수 | 변경 후 테스트 |
| outputs/ | tables/, figures/, reports/ 결과물 | 검수된 표·그림·보고서 저장 |
| portfolio/ | 개인 6개 작업 기록과 팀 쇼케이스 | 실제 기여·근거·AI 활용 기록 |

### 자주 쓰는 공통 설정·모듈

- config/team.json: 6개 직무, 내부 코드, 개인 작업 경로, Dashboard 페이지, 고정 브랜치의 단일 기준.
- config/data_schema.yaml: 관측 데이터와 병합 규격.
- src/config.py: 경로·설정.
- src/team.py: 팀·직무 계약.
- src/collection.py: 통계표 수집·목록 검수.
- src/data.py: CSV 정제·표준화·병합.
- src/repository.py: 승인·저장·조회.
- src/visualization.py: 시각화.
- src/domain_assignment.py: 통계표의 6개 직무 분류 후보.
- src/backup_restore.py: CSV 백업·검증·복원.

### 6개 직무별 실제 작업 경로

| 팀원 슬롯 | 직무 / 분석 영역 | 내부 코드 | 분석 코드 | Dashboard 페이지 |
|---|---|---|---|---|
| 01 | 경영기획 / 기업구조 | structure | analysis/01_structure/analysis.py | dashboard/pages/1_structure.py |
| 02 | 경영관리 / 경영 | management | analysis/02_management/analysis.py | dashboard/pages/2_management.py |
| 03 | 인사 / 고용·인재 | employment | analysis/03_employment/analysis.py | dashboard/pages/3_employment.py |
| 04 | 전략기획 / 투자·혁신 | innovation | analysis/04_innovation/analysis.py | dashboard/pages/4_innovation.py |
| 05 | 마케팅 / 시장·성장 | market | analysis/05_market/analysis.py | dashboard/pages/5_market.py |
| 06 | 재무·회계·총무 / 재무·회계 | finance | analysis/06_finance/analysis.py | dashboard/pages/6_finance.py |

개인 연습·보조 코드는 analysis/members/member_XX/, 개인 기여 증거는 portfolio/member_XX/에 둔다. 통합 분석은 analysis/99_integration/, 통합 Dashboard 진입점은 dashboard/app.py다.

### 데이터가 이동하는 순서

1. 공식 원문 확인 → 원본 CSV를 data/original/에 보존하고 출처·수령일·SHA256 기록
2. data/reference/에 YAML 매핑 작성
3. .work/candidates/에서 후보 CSV+JSON 생성
4. data/metadata/의 정의·권리·최신성·해시·검수 상태 확인
5. 사람이 승인한 파일만 data/processed/ 및 manifest에 등록
6. 승인된 CSV만 analysis/ → dashboard/ → outputs/로 전달

원본 파일은 수정·덮어쓰기하지 않는다. 원본·권리 미확정 자료·개인정보·비밀정보·후보 파일은 공개 Git에 올리지 않는다. 서로 다른 모집단·기간·단위·분모의 데이터는 근거 없이 합치지 않는다.

---

## 3. Git과 GitHub 기능 — 무엇이고 언제 쓰는가

| 기능 | 뜻 | 우리 프로젝트에서의 사용 |
|---|---|---|
| Repository | 코드·문서·Issue·이력을 모아 두는 저장소 | susususupersu/sub_study 하나를 공동 사용 |
| Clone | 원격 저장소를 내 PC로 복사 | 최초 1회 GitHub Desktop에서 Clone |
| Remote / origin | 원격 저장소의 별칭 | 팀 공용 GitHub 저장소 |
| main | 검수된 변경을 통합하는 기준 브랜치 | 직접 작업·직접 Push 금지 |
| Branch | 기존 이력에서 갈라진 독립 작업 줄기 | 각자 work/member-XX 고정 브랜치 사용 |
| Fetch | 원격의 최신 커밋·브랜치 정보만 가져옴 | 작업 시작 전 원격 상태 확인 |
| Pull | 원격 변경을 가져와 현재 브랜치에 통합(Fetch + Merge) | 본인 브랜치 업데이트 시 사용. 어느 브랜치에서 실행하는지 확인 |
| Commit | 변경 내용을 로컬 Git 이력에 기록 | 작고 목적이 분명한 단위로 자주 기록 |
| Push | 내 로컬 커밋을 GitHub 원격 브랜치에 올림 | 본인 고정 브랜치에만 Push |
| Merge | 한 브랜치의 변경을 다른 브랜치에 통합 | 승인된 PR을 관리자가 main에 병합 |
| Issue | 해야 할 업무·요구사항·완료 기준을 기록 | 한 번에 하나의 담당 Issue 진행 |
| Milestone | 관련 Issue를 단계·목표별로 묶음 | M0~M7 순서로 프로젝트 단계 관리 |
| Project | Issue·담당자·상태·기한·장애를 보드로 관리 | 전체 업무·진행·로드맵·검수·장애 View 확인 |
| Pull Request(PR) | 내 브랜치의 변경을 main에 합쳐 달라고 요청 | base=main, compare=본인 브랜치 |
| Review | 다른 팀원이 변경의 정확성·위험·테스트를 검토 | 다른 팀원 1명 이상 승인 필요 |
| Actions / CI | Push·PR 때 자동으로 실행되는 검사 | Windows/Linux × Python 3.13.8 총 2개 통과 확인 |
| Release / Tag | 특정 버전을 공식 배포 단위로 표시 | 최종 검수와 별도 승인 전 생성·공개하지 않음 |

### GitHub Desktop에서 자주 누르는 기능

- **Fetch origin:** 원격 최신 상태 확인. 내 파일을 자동으로 바꾸는 작업이 아니다.
- **Pull origin:** 현재 선택한 브랜치에 원격 변경을 가져와 통합한다. 현재 브랜치가 본인 것인지 확인한다.
- **Current Branch:** 현재 작업 브랜치 확인. 작업 전 항상 본인 번호인지 확인한다.
- **Commit to work/member-XX:** 변경을 로컬 이력에 저장한다.
- **Push origin:** 내 커밋을 원격의 본인 브랜치에 올린다.
- **Create Pull Request:** 본인 브랜치의 변경을 main에 통합해 달라고 요청한다.

### 우리 팀의 브랜치 규칙

- 본인 고정 브랜치만 사용: work/member-01 ~ work/member-06.
- Issue마다 새 브랜치나 하위 브랜치를 만들지 않는다. 한 번에 하나의 Issue를 본인 브랜치에서 진행한다.
- PR의 대상은 항상 main.
- main 직접 Push, Force Push, 공유 이력 재작성, 타인 브랜치 변경·삭제 금지.
- PR 병합 후에도 개인 고정 브랜치는 삭제하지 않는다. 다음 Issue 전에 최신 main을 반영한다.
- 일반 PR은 다른 팀원 1명 이상의 승인과 CI 4개 통과가 필요하다. CI 성공은 사람 리뷰를 대신하지 않는다.

최초 로컬 연결 예시(member-XX의 XX를 본인 번호로 변경):

    git fetch origin
    git switch --track origin/work/member-XX
    git merge origin/main

다음 작업부터는:

    git switch work/member-XX
    git fetch origin
    git merge origin/main
    git status

충돌이 나면 현재 브랜치·HEAD·미커밋 변경을 기록하고 팀에 공유한다. git reset --hard, Force Push, 임의 Rebase로 해결하지 않는다.

### Commit 메시지 예시

- feat: add employment analysis indicators
- fix: handle missing csv values
- data: add reviewed finance mapping
- docs: clarify first-day workflow
- test: cover csv schema validation

PR 본문에는 변경 목적, 연결 Issue, 수정 파일, 실행한 테스트와 결과, 제한사항, 복구 방법을 적는다. Issue를 실제로 끝내고 종료 승인을 받기 전에는 Closes 대신 Refs로 연결한다.

---

## 4. Milestone·Issue 순서에 따른 4주 업무

아래 Issue 이름은 GitHub에 등록된 공식 제목 그대로다. Project에 입력된 4주 일정은 작업 계획이며, 팀원이 실제로 수행·검수했다는 의미가 아니다.

| 기간 / 단계 | 진행 순서와 공식 Issue | 핵심 결과 |
|---|---|---|
| 12/14~12/20 · M0 | [6인 GitHub 운영환경·Projects·Milestones·Labels 정비](https://github.com/susususupersu/sub_study/issues/6) | 계정·역할·Project·Issue·리뷰 흐름 확인 |
| 12/14~12/20 · M1 | [6인 Python·VS Code·Git 개발환경 재현](https://github.com/susususupersu/sub_study/issues/7) | 6명 각자 Clone·설치·환경·테스트 재현 |
| 12/14~12/20 · M1 | [CSV/Python 공통 데이터 파일 환경 및 백업·복원 검수](https://github.com/susususupersu/sub_study/issues/8) | 원본·후보·승인 CSV 경로, 백업·복원 검증 |
| 12/21~12/27 · M2 | [KOSIS 통계표 전수 목록·메타데이터 및 6개 직무 분류](https://github.com/susususupersu/sub_study/issues/9) | 137개 후보·정의·권리·직무 분류 근거 정리 |
| 12/21~12/27 · M2 | [6개 직무별 KOSIS 원본 수집·메타데이터·CSV 실증](https://github.com/susususupersu/sub_study/issues/10) | 담당 표의 원문·권리·최신성·CSV 처리 실증 |
| 12/21~12/27 · M3 | [공통 CSV 규격·Python 처리·품질검수 인프라](https://github.com/susususupersu/sub_study/issues/11) | CSV 규격·검증 모듈·승인·병합 게이트 |
| 12/28~01/03 · M4 | [직무 1 — 경영기획 / 기업구조 분석](https://github.com/susususupersu/sub_study/issues/12) | 기업구조 분석 |
| 12/28~01/03 · M4 | [직무 2 — 경영관리 / 경영 분석](https://github.com/susususupersu/sub_study/issues/13) | 경영활동·운영·성과 분석 |
| 12/28~01/03 · M4 | [직무 3 — 인사 / 고용·인재 분석](https://github.com/susususupersu/sub_study/issues/14) | 고용·인력·인재 분석 |
| 12/28~01/03 · M4 | [직무 4 — 전략기획 / 투자·혁신 분석](https://github.com/susususupersu/sub_study/issues/15) | 투자·기술혁신·연구개발 분석 |
| 12/28~01/03 · M4 | [직무 5 — 마케팅 / 시장·성장 분석](https://github.com/susususupersu/sub_study/issues/16) | 시장·성장·경쟁환경 분석 |
| 12/28~01/03 · M4 | [직무 6 — 재무·회계·총무 / 재무·회계 분석](https://github.com/susususupersu/sub_study/issues/45) | 재무구조·수익성·비용·자산·부채 분석 |
| 01/04~01/10 · M5 | [6개 직무 결과 통합 및 종합 분석](https://github.com/susususupersu/sub_study/issues/17) | 비교 가능한 승인 결과만 통합 |
| 01/04~01/10 · M6 | [Streamlit 통합 및 6개 직무별 Dashboard](https://github.com/susususupersu/sub_study/issues/18) | 통합 1 + 직무별 6개 화면 |
| 01/04~01/10 · M6 | [통합 보고서 및 6인 발표자료](https://github.com/susususupersu/sub_study/issues/19) | 보고서·발표자료·수치·출처 검수 |
| 01/04~01/10 · M7 | [AI·자동화·6인 포트폴리오 및 최종 Release 검수](https://github.com/susususupersu/sub_study/issues/20) | 개인 기여·AI 활용·백업·최종 검수 |

### 각 Milestone을 통과하는 기준

- **M0:** 실제 계정·역할·Issue 담당·리뷰어 합의. Project와 업무 흐름을 팀원이 이해한다.
- **M1:** 각자 PC에서 Python 환경·테스트를 재현하고 CSV 파일·백업·복원 규칙을 확인한다.
- **M2:** 137개 후보의 원문 식별자·정의·모집단·단위·최신성·권리를 확인하고 실제 수집 대상 표를 팀이 선택한다.
- **M3:** 공통 Python 처리·CSV 규격·품질검수·승인 흐름이 재현된다.
- **M4:** 각 직무가 승인 CSV를 이용해 분석 질문·방법·코드·해석·한계·테스트·기여 증거를 남긴다.
- **M5:** 모집단·기간·단위·분모가 비교 가능한 결과만 통합한다. 비교 부적합 자료를 강제로 병합하지 않는다.
- **M6:** 승인 데이터만 Dashboard·보고서·발표에 사용하고 수치·출처·단위가 일치한다.
- **M7:** 6인 기여·동료 리뷰·교차 실행·AI 활용 근거·백업/복원·Release 후보를 최종 검수한다. Release는 별도 승인 전 생성하지 않는다.

---

## 5. 첫날 실제 작업 순서

첫날의 목표는 분석 수치를 만드는 것이 아니라 **6명 모두 같은 환경에서 저장소를 열고, 본인 브랜치와 Issue를 확인하고, 재현 가능한 검수 결과를 남기는 것**이다.

### 시작 전 관리자 확인

1. 팀원 6명의 GitHub 계정을 확인하고 Organization/Repository 접근 권한을 부여한다.
2. 팀원 슬롯 01~06과 실제 GitHub 사용자 계정을 회의에서 연결한다.
3. 담당 Issue와 서로 다른 팀원 리뷰어를 정한다. 본인 PR을 본인이 승인하지 않는다.
4. config/team.json과 실제 배정표가 일치하는지 확인한다. 계정 배정 전에는 assignee를 임의로 채우지 않는다.

### 팀원 각자 수행

**1단계 — 도구 준비**

- GitHub 계정 및 저장소 접근 확인
- GitHub Desktop 설치
- VS Code 설치 및 Python 확장 활성화
- Python 3.13.8 설치(필수, 공통 고정 버전)
- 유료 AI·API 키·Jupyter·SQL·PostgreSQL·Ollama 설치 불필요

**2단계 — Clone 및 저장소 열기**

1. GitHub Desktop에서 susususupersu/sub_study를 Clone한다.
2. VS Code에서 Clone한 저장소 루트 폴더를 연다.
3. README.md → 이 가이드 → docs/start-here.md 순서로 읽는다.
4. 기존 개인 폴더가 있다면 덮어쓰거나 초기화하지 않는다.

**3단계 — Python 환경 설치**

Windows PowerShell, 저장소 루트에서:

    .\scripts\setup.bat
    .\.venv\Scripts\python.exe scripts\check_environment.py
    .\.venv\Scripts\python.exe -m ruff check src scripts dashboard analysis tests
    .\.venv\Scripts\python.exe -m pytest -q
    .\.venv\Scripts\python.exe scripts\run_all.py --mode starter

Linux/macOS:

    bash scripts/setup.sh
    .venv/bin/python scripts/check_environment.py
    .venv/bin/python -m ruff check src scripts dashboard analysis tests
    .venv/bin/python -m pytest -q
    .venv/bin/python scripts/run_all.py --mode starter

**4단계 — 데이터 작업대 초기화 및 상태 확인**

최초 한 번만 init, 이후에는 status를 사용한다.

    python scripts/setup_data_workspace.py init
    python scripts/setup_data_workspace.py status

이 명령은 각자의 로컬 작업대를 준비한다. 원본 CSV를 새로 수집하거나 공개 저장소에 올리는 명령이 아니다.

**5단계 — Dashboard 실행 확인**

Windows:

    .\.venv\Scripts\python.exe -m streamlit run dashboard/app.py

Linux/macOS:

    .venv/bin/python -m streamlit run dashboard/app.py

통합 홈과 직무별 6개 화면이 열리는지 확인한다. 승인된 실제 데이터가 없으면 KPI가 비어 있거나 준비 상태로 보이는 것이 정상이다. 종료는 본인이 실행한 서버에서 Ctrl+C.

**6단계 — 본인 고정 브랜치 연결**

본인 번호를 확인하고 해당 브랜치만 선택한다.

    git fetch origin
    git switch --track origin/work/member-XX
    git merge origin/main
    git status

이미 로컬 브랜치가 존재하면 git switch work/member-XX 후 git fetch origin → git merge origin/main을 실행한다. git status에서 다른 사람의 변경이나 예상하지 못한 수정이 보이면 진행을 멈추고 관리자에게 알린다.

**중요:** member-01 고정 브랜치는 문서 정비 PR #47이 열려 있다. PR #47의 동료 리뷰·병합 전에는 별도 분석 Issue의 변경을 같은 브랜치에 섞지 않는다. member-02~06은 각자 고정 브랜치를 사용한다.

**7단계 — 담당 Issue 확인 및 첫 업무 기록**

- GitHub Project #1에서 본인 직무 Issue와 완료 기준을 연다.
- 첫날에는 M0/M1의 공통 환경 검수부터 진행한다.
- 본인 Issue에 환경·테스트 결과, 실패한 명령, Python 버전, 현재 브랜치, 장애를 기록한다.
- 팀 회의에서 담당 표·리뷰어·다음 행동이 확정되기 전 실제 분석을 임의로 시작하지 않는다.

### 첫날 종료 체크리스트

- [ ] GitHub 계정으로 저장소 접근 가능
- [ ] GitHub Desktop / VS Code / Python 3.13.8 준비
- [ ] 저장소 Clone 완료
- [ ] .venv 환경 설치 및 Python 인터프리터 선택
- [ ] 환경 검사·Ruff·pytest·Starter 결과 기록
- [ ] 데이터 작업대 init 및 status 확인
- [ ] Streamlit 통합 화면 및 담당 페이지 확인
- [ ] 본인 work/member-XX 브랜치 확인
- [ ] 담당 Issue·리뷰어·다음 행동 확인
- [ ] 원본 CSV·비밀정보·미승인 자료가 Git 변경에 포함되지 않았는지 확인

---

## 6. 매일 작업할 때 지킬 규칙

1. 작업 시작: git status → git fetch origin → 최신 main 반영 여부 확인.
2. Issue 하나를 선택하고 완료 기준을 먼저 읽는다.
3. 본인 고정 브랜치에서만 작업한다.
4. 원본 데이터는 수정하지 않고, 후보·승인 자료를 구분한다.
5. 변경 단위별 Commit을 남기고 Push한다.
6. 작업 결과가 리뷰 가능하면 PR을 열고 Issue를 Refs로 연결한다.
7. 동료 리뷰 1명 이상과 CI 4개를 확인한다.
8. 승인 권한을 가진 관리자가 병합한다.
9. Project의 Status·Evidence·Blocker·다음 행동을 실제 증거에 맞춰 갱신한다.
10. 다음 Issue 전 최신 main을 본인 고정 브랜치에 반영한다.

### PR 전 기본 검사

    python scripts/check_environment.py
    python -m ruff check src scripts dashboard analysis tests
    python -m pytest -q
    python scripts/run_all.py --mode starter
    git diff --check
    git status --short

GitHub Actions에서 아래 네 작업이 모두 성공해야 한다.

- validate (ubuntu-latest, 3.13.8)
- validate (windows-latest, 3.13.8)

테스트 실패를 숨기거나 검수 기준을 낮추지 않는다. 실제 팀원 PC·계정·사람 리뷰·실제 통계 분석은 자동 CI만으로 완료 처리할 수 없다.

---

## 7. 팀원이 막히면 확인할 문서

| 상황 | 기준 문서 |
|---|---|
| 저장소에서 파일을 어디에 둘지 모르겠음 | [저장소 구조도](repository-map.md), [파일 색인](repository-file-index.md) |
| Python 설치·테스트 오류 | [공통 실행환경](guides/setup.md) |
| Branch·Commit·PR·충돌 | [Git 협업 워크플로](guides/git-workflow.md), [CONTRIBUTING](../CONTRIBUTING.md) |
| 본인 직무와 Issue | [6인 직무·책임표](guides/six-member-operation.md) |
| KOSIS 원문·권리·CSV | [데이터 착수](guides/data-acquisition.md), [데이터 작업대](guides/data-workspace.md), [데이터 권리](guides/data-rights.md) |
| Dashboard 실행·표시 | [Dashboard 가이드](guides/dashboard.md) |
| 프로젝트 기준·검수 상태 | [프로젝트 명세](specification/project.md), [QA 대장](qa.md) |
| AI를 사용할 때 | [AI 가이드](guides/ai.md), [스킬 색인](../ai/skill-index.md) |

## 8. 첫날 팀 회의에서 확정할 사항

- 팀원 01~06과 실제 GitHub 계정의 연결
- 각 Issue의 실제 담당자 및 동료 리뷰어
- 각 팀원의 PC 운영체제·Python 버전·설치 결과
- 137개 후보 중 직무별 우선 검토 대상 표와 선정 근거
- 첫 주 공통 업무의 담당자·완료 증거·장애 보고 방식

**계정·담당자·리뷰어·실제 분석 대상은 현재 확정되지 않은 항목이다.** 이 가이드는 그 항목을 임의로 채우지 않고 첫날 회의에서 합의하도록 설계했다.

---

## 공식 링크

- [GitHub Repository](https://github.com/susususupersu/sub_study)
- [GitHub Project #1](https://github.com/orgs/susususupersu/projects/1)
- [GitHub Desktop](https://desktop.github.com/)
- [VS Code](https://code.visualstudio.com/)
- [Python 다운로드](https://www.python.org/downloads/)
- [GitHub Desktop 공식 문서](https://docs.github.com/en/desktop)
- [GitHub Flow 공식 문서](https://docs.github.com/en/get-started/using-github/github-flow)
