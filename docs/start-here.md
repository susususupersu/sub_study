# 첫날 시작

[팀원 통합 사용 설명서](team-manual.md) · [전체 파일 색인](repository-file-index.md)

1. GitHub Desktop에서 저장소를 Clone하고 VS Code로 루트를 연다. 2026-12-13 PR #44 병합 완료 후에는 main에서 시작한다. 이전 통합 브랜치는 자동 삭제되었으며 기존 개인 변경사항을 먼저 보존한다.
2. Windows는 `scripts/setup.bat`, Linux는 `bash scripts/setup.sh`를 실행한다. Python 3.12를 기본으로 하고 3.13도 지원한다.
3. `scripts/check_environment.py`, `python -m pytest -q`, `analysis/00_environment.py` 순서로 환경을 확인한다.
4. GitHub 업무는 다음 순서와 역할을 기준으로 확인한다.
   - #6 프로젝트 초기 설정, #7 6인 Python·VS Code·Git 환경
   - #8 CSV/Python 공동 파일 환경·백업·복원, #9 KOSIS 137개 후보 목록·메타데이터·6개 직무 분류
   - #10 팀원 직접 원본 수집·KOSIS API 실증, #11 CSV 규격·Python 처리·품질검수 인프라
   - #12 경영기획/기업구조, #13 경영관리/경영, #14 인사/고용·인재
   - #15 전략기획/투자·혁신, #16 마케팅/시장·성장, #45 재무·회계·총무/재무·회계
   - #17 6개 직무 결과 통합, #18 통합 1+직무별 6 Dashboard, #19 통합 보고서·6인 발표, #20 최종 검수·포트폴리오
5. [데이터 착수](guides/data-acquisition.md), [권리 검수](guides/data-rights.md), [전처리](guides/data-processing.md)를 읽는다. 실제 원본 수집·파일 적재·분석은 담당 팀원이 직접 수행한다.
6. 본인 `config/team.json` 작업 경로와 고정 브랜치 `work/member-XX`에서 작업한다. 원본을 수정하지 않고 승인 CSV만 Python 스크립트·Dashboard에서 조회한다.
7. [6인 운영설명서](guides/six-member-operation.md), [Git 협업](guides/git-workflow.md), [AI 운영 규칙](../AGENTS.md)을 따른다.

## 공통 범위 제외

SQL 언어·쿼리, PostgreSQL 및 관계형 DB 운영은 현행 프로젝트에서 전면 제외한다. 데이터 저장·처리·공유·검수는 Git 기반 CSV와 Python으로 수행한다. 기존 DB 실증 기록은 역사적 증거로만 보존한다. 실제 관측 데이터가 없으면 분석 수치나 Dashboard 값을 만들어내지 않는다.

## 현재 승인 경계

Issue #7, #8, #9, #11~#20 및 신규 #45, Milestone #3~#8은 2026-12-11 승인 범위에 따라 정비했다. Organization Project #1, 계정·권한, main 병합, Release 및 외부 공개는 별도 승인 대상이다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.

## 실제 팀원 첫날 검수 체크리스트 (PR #44 병합 후)

- GitHub Desktop에서 Clone 후 현재 브랜치가 main인지 확인하고 Fetch/Pull한다. 본인 작업은 팀 회의에서 담당 Issue와 리뷰어를 합의한 뒤 본인 고정 브랜치 `work/member-XX`를 선택하고 최신 main을 반영한 뒤 시작한다.
- VS Code에서 저장소 루트를 열고 setup.bat(Windows) 또는 bash scripts/setup.sh(Linux/macOS)를 실행한다. 기존 환경 삭제나 전역 설정 변경은 하지 않는다.
- Python 인터프리터를 .venv로 선택하고 아래 명령을 실행한다. PowerShell 활성화가 제한되면 정책을 바꾸지 말고 .venv의 Python을 직접 호출한다.

Windows PowerShell:

    .\.venv\Scripts\python.exe scripts/check_environment.py
    .\.venv\Scripts\python.exe -m pytest -q
    .\.venv\Scripts\python.exe scripts/run_all.py --mode starter
    .\.venv\Scripts\python.exe scripts/setup_data_workspace.py status
    .\.venv\Scripts\python.exe -m streamlit run dashboard/app.py

Linux/macOS는 위 실행 파일 대신 .venv/bin/python을 사용한다.

- 통합 및 6개 직무 페이지를 확인하고 Ctrl+C로 본인이 실행한 서버를 종료한다. 승인 데이터가 없으면 실제 KPI가 표시되지 않는 것이 정상이다.
- GitHub Desktop의 Changes가 비어 있는지 확인한다. 의도하지 않은 변경을 커밋하지 않는다.
- 팀 회의에서 본인 역할과 Issue, 다른 리뷰어를 확인한 후 본인 고정 브랜치를 사용한다. 실제 검수 증빙은 본인 PC에서만 기록한다.
- 제출할 증빙: member ID, OS/Python 버전, 검수 명령과 결과, Dashboard 확인, Git 변경 여부, 오류 및 해결 여부. API 키·개인정보·권리 미확정 원본은 첨부하지 않는다. 무료 AI는 선택이며 AI 없이도 모든 절차를 수행할 수 있다.
