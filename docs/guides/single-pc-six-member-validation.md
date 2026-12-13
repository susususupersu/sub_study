# 단일 Windows PC 6인 협업 검증 가이드

## 목적과 적용 범위

실제 팀원 PC 6대를 동시에 사용할 수 없는 경우, Windows PC 1대 안에 6개의 독립 Clone과 Python 3.12/3.13 버전별 공통 가상환경 2개를 만들어 공동개발 흐름을 사전 검증한다.

이 검증은 6인 운영 구조의 코드·Git·Python·CSV 처리 절차를 재현하는 대체 검수다. 실제 6대 PC 검수와 동일하다고 간주하지 않는다.

## 검증 구조

- 물리 PC: 1대, Windows 사용자 계정 1개.
- 작업공간: member_01~member_06별 별도 Git Clone 6개.
- Git 사용자: Clone마다 별도 로컬 user.name / user.email. 이메일 도메인은 예약된 .invalid를 사용하며 실제 GitHub 계정이 아니다.
- Git 원격: 임시 로컬 bare repository. GitHub에서는 현재 main 및 작업 브랜치를 읽기만 하며, GitHub branch / Issue / PR / Project를 생성·수정하지 않는다.
- 브랜치: config/team.json의 각 branch_prefix를 정확한 고정 브랜치명으로 사용한다. 시뮬레이션은 독립 로컬 origin에서만 수행한다.
- Python: member_01/03/05는 Python 3.12, member_02/04/06은 Python 3.13. 버전별 가상환경 1개씩만 설치하고, 같은 버전의 3개 Clone은 Windows 디렉터리 Junction으로 공통 환경에 연결한다.
- 데이터: 모든 테스트 기여물은 임시 Clone 내부 single_pc_validation/ 아래에만 생성한다. 실제 KOSIS 관측값은 0건이다.

## 검증 항목

1. 최신 원격 작업 브랜치와 로컬 HEAD 일치, 소스 worktree clean 확인.
2. 로컬 bare origin에 main과 승인 작업 브랜치 복제.
3. 6개 독립 Clone, 사용자별 로컬 Git identity, 개인 브랜치 생성.
4. 6개 브랜치 동시 push 및 원격 참조 확인.
5. main 직접 push 차단 및 main SHA 불변 확인.
6. 작성자와 다른 가상 사용자가 변경 파일과 git diff --check를 확인하는 자동 리뷰 흐름.
7. 두 구성원의 동일 파일 수정으로 병합 충돌을 재현하고 해결.
8. non-fast-forward force push 거부 확인.
9. Python 버전별 대표 Clone에서 scripts/setup.bat을 1회씩 실행하고 나머지 4개 Clone은 공통 환경에 Junction 연결, 6개 Clone에서 scripts/ci_validate.py 전체 실행.
10. 6개 Clone의 Git worktree clean 상태 확인 및 로그·JSON·Markdown 보고서 저장.

## 실행 전 조건

- 작업 브랜치 setup/six-role-integration이 최신 원격 HEAD와 일치해야 한다.
- 작업 Clone은 clean 상태여야 한다. 미커밋 변경을 자동 stash/삭제하지 않는다.
- Git, uv, Python 3.12, Python 3.13이 설치되어 있어야 한다.
- 출력 경로는 저장소 밖이어야 하며, 이전 검증 결과를 덮어쓰지 않도록 존재하지 않는 새 폴더를 지정한다.
- Python 버전별 2개 가상환경과 6개 Clone을 위한 수 GB의 여유 디스크 공간이 필요하다.

## 실행 방법 (PowerShell)

먼저 Python 실행 파일 경로를 확인한다.

    $PY312 = uv python find 3.12
    $PY313 = uv python find 3.13
    $PY312
    $PY313

저장소 루트에서 계획만 확인하려면 --execute 없이 실행한다.

    .\.venv\Scripts\python.exe scripts\simulate_six_member_pc.py --output-dir "$env:USERPROFILE\sub_study_single_pc_validation_YYYYMMDD" --python312 "$PY312" --python313 "$PY313"

기존에 준비한 Python 3.12 환경을 재사용하고, Python 3.13 환경은 대표 Clone에 한 번 설치하려면 다음과 같이 실행한다.

    $SHARED312 = "$env:USERPROFILE\sub_study_single_pc_validation_20261211\members\member_01\.venv"
    .\.venv\Scripts\python.exe scripts\simulate_six_member_pc.py --output-dir "$env:USERPROFILE\sub_study_single_pc_validation_YYYYMMDD" --python312 "$PY312" --python313 "$PY313" --shared-python312-env "$SHARED312" --execute

기존 공통 가상환경을 제공하지 않으면 --shared-python312-env 인수를 생략한다. 이 경우 각 Python 버전별 대표 Clone에서 setup.bat을 한 번씩 실행한다.

YYYYMMDD는 실행일에 맞춰 새 경로로 바꾼다. 기존 폴더가 있으면 스크립트는 덮어쓰지 않고 중단한다.

## 결과물

지정한 출력 폴더 아래에 다음 자료가 생성된다.

- local-origin.git/: 테스트 전용 로컬 bare origin 및 보호 hook.
- members/member_01~member_06/: 각 구성원의 독립 Clone과 branch. .venv는 Python 3.12/3.13 공통 환경에 대한 디렉터리 Junction.
- integration/: 6개 브랜치를 통합한 테스트용 Clone.
- logs/: 구성원별 setup 및 전체 CI 로그.
- report.json, report.md: 검증 결과와 제한사항.

테스트용 산출물은 원본 저장소와 분리되어 보존한다. 자동 삭제하지 않는다.

## 검증 결과 해석 및 한계

다음은 이 방식으로 검증할 수 있다.

- 6개 독립 Git 작업공간과 로컬 Git identity.
- branch 생성, 동시 push, fetch, merge, 충돌 해결.
- 로컬 main 보호 hook 및 non-fast-forward 거부.
- Python 3.12/3.13 버전별 공통 가상환경 2개, 6개 Clone의 15개 Python starter 스크립트 및 프로젝트 전체 CI. Jupyter 커널·Notebook 실행은 검수하지 않는다.
- CSV/Python 처리 테스트와 Dashboard AppTest.

다음은 이 방식으로 검증할 수 없다.

- 실제 Windows 사용자 계정별 파일 권한과 보안 경계.
- 서로 다른 PC의 하드웨어·OS 설치 차이·네트워크·동시 사용 부하.
- 6개 실제 GitHub 계정의 초대·권한·인증 및 실제 GitHub branch protection.
- 실제 사람의 동료 코드 리뷰와 승인.
- 실제 KOSIS 원문 수집·권리 검수·관측값 적재·분석.

자동 diff 검사는 사람의 동료 리뷰를 대체하지 않는다. 실제 GitHub PR #44의 동료 리뷰와 사용자 최종 승인은 별도 절차로 유지한다.

## 안전 경계

- GitHub 쓰기 작업 0건을 유지한다. 모든 테스트 push는 임시 로컬 bare origin으로만 보낸다.
- main, 기존 팀원 브랜치, PR, Issue, Milestone, Project, Release를 변경하지 않는다.
- SQL/PostgreSQL/관계형 DB는 사용하지 않는다.
- 실제 데이터·개인정보·인증정보를 생성하거나 복사하지 않는다.
- 이 테스트의 합성 기여 파일은 실제 팀원 기여·포트폴리오 증거로 사용하지 않는다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
