# QA 및 검수 이력

> **중요:** 이 문서는 과거 작업의 검수·변경 기록을 보존하는 역사 대장입니다. 아래의 3.12/3.13 병행, 4개 CI, 동료 승인 필수, 137개 사전 목록, Notebook, 복잡한 승인 대장 등의 기록은 당시 상태를 설명할 뿐 현재 운영 지침이 아닙니다.
>
> **현재 운영 기준(2026-12-16):** Python 3.13.8 단일 버전, 수동 KOSIS 수집, 실제 수집 표만 기록하는 최소 메타데이터, CI·tests 제거, PR 작성자 직접 Merge입니다. 현재 절차는 [팀 사용 설명서](team-manual.md), [README](../README.md), [첫 시작](start-here.md), [Git 협업](guides/git-workflow.md)을 따릅니다. 아래 pytest·Ruff·CI 실행 기록은 과거에 실제 수행한 역사적 증거이며 현재 실행 요구사항이 아닙니다.
>
> 과거 기록은 감사·이력 보존을 위해 삭제하지 않았습니다.

# 팀 검수 대장

> **현재 운영 스냅샷(2026-12-14):** main `e46190ec`. `work/member-01`은 문서 정비 PR #47 진행 브랜치이며, `work/member-02`~`work/member-06`은 main `e46190ec` 기준이다. 별도 문서 브랜치 `docs/onboarding-governance-cleanup`은 PR #48로 열려 있다. recovery/member-02~04 원격 refs는 검증된 관리자 백업 이후 삭제되어 현재 0개. PR #47/#48은 미병합. Project #1은 19개 카드(Backlog 9 / In Progress 7 / Done 3), 5개 View, 7개 Workflow(활성 4), 열린 업무 일정 표시 16/16. KOSIS 137개는 후보 목록이며 실제 원본 수집·권리·최신성·분석 승인은 아직 완료되지 않음.
>
> **이번 문서 정비의 독립 검수 한계:** 실제 6대 PC, 계정별 권한, 사람의 동료 리뷰, Project Workflow 개별 트리거는 검증하지 않았다. recovery/member-02~04의 578개 Git blob은 독립 복원·ZIP CRC·파일 SHA256·Git blob ID 대조 후 원격 refs만 삭제했다. 관리자 PC의 history.bundle 및 직무별 exact Git blob ZIP은 별도 보존되며 원격 recovery 재생성은 금지한다. PR #47/#48 모두 실제 동료 리뷰는 아직 없다.


## 2026-12-14 PR #47 — 6인 착수·운영 문서 및 시각 가이드 최종 정비

- [x] README, AGENTS, CONTRIBUTING, Start Here, Team Manual, Repository Map, Workplan 현행화.
- [x] GitHub Project·관리자·착수 전환·QA 운영 문서에서 현행 상태와 과거 이력 구분.
- [x] 시각 가이드 문서 8개 구성: Mermaid 다이어그램 7개와 전체 색인 1개.
- [x] Dashboard·KOSIS 수집·CSV 처리·AI 활용 가이드, 프롬프트, 품질 체크리스트, 발표·보고서·포트폴리오 양식 정비.
- [x] 테스트 파일명 2개 변경: `test_data_setup_notebook.py` → `test_data_setup_read_only.py`, `test_notebook_templates.py` → `test_python_starters.py`. 테스트 로직은 유지.
- [x] PR #47 초기 검수 기준 head `116708b0aed9ec8e47341d79749a869796795e0b`, [PR #47](https://github.com/susususupersu/sub_study/pull/47).
- [x] GitHub Actions run [49244436060](https://github.com/susususupersu/sub_study/actions/runs/49244436060): 위 기준 head에서 Ubuntu/Windows × Python 3.12/3.13 CI 4/4 성공. PR 검수 기록 기준 pytest 124 passed, Python Starter 15개 통과. 후속 문서 통합 커밋의 검수는 최신 PR CI 상태를 별도로 확인한다.
- [x] 기존 테스트 계약 문구 2개 누락을 수정하고 테스트를 유지한 채 재검수 통과.
- [x] 최신 통합 정합성 커밋 `99b4495c28629382c9e737c43f4aa2e2af70e788`, GitHub Actions run [49252135029](https://github.com/susususupersu/sub_study/actions/runs/49252135029) Ubuntu/Windows × Python 3.12/3.13 4/4 성공. 각 환경 pytest 124 passed, Python Starter 15개 통과, Ruff 및 import 검수 성공.
- [x] 257개 tracked file tree 확인. 19개 주요 안내 문서의 상대 링크 92개를 검사해 깨진 링크 0건.
- [x] 비공개 recovery 백업의 로컬 폴더명·경로·아카이브 체크섬은 새 공개 문서에서 제외하고, 독립 복원·CRC·SHA256·Git blob ID 검수의 통과 사실과 검증 건수만 기록.
- [x] PR #48 중복 대조: main 대비 PR #47은 7개 커밋·46개 경로, PR #48은 8개 커밋·24개 경로. PR #48의 24개 경로는 모두 PR #47 변경 경로에 포함되며, 그중 9개 파일 blob은 동일하고 15개 파일은 내용이 다름. 경로 중복만으로 의미 동등성을 단정하지 않으며 두 PR 동시 병합은 금지. PR #48은 별도 승인 전 open 상태로 보존.
- [ ] 동료 리뷰 및 main 병합 대기. main은 변경하지 않음.
- [ ] 실제 6대 PC·팀원별 GitHub 계정/권한·사람의 동료 리뷰·실제 KOSIS 데이터 수집과 분석은 별도 검수.

**검수 한계:** CI는 GitHub Actions의 격리된 Ubuntu/Windows 실행환경 결과다. 실제 팀원 PC, 실제 데이터 승인, 데이터 분석 결과 또는 Project Workflow 개별 트리거를 검증한 것이 아니다.

> **현재 기준(2026-12-14):** main `e46190ec`, PR #44·#46 병합 완료. 최신 main CI는 [4/4 성공](https://github.com/susususupersu/sub_study/actions/runs/49131124315)입니다. 아래 날짜별 검수 기록은 당시 실행 증거로 보존하며, 현재 미완료 항목과 혼동하지 않습니다.

## 현재 완료·미완료 상태

- [x] main 최초 통합 및 운영 문서 PR #46 병합
- [x] 최신 main의 Ubuntu/Windows × Python 3.12/3.13 CI 4개 성공
- [x] 원격 고정 브랜치 `work/member-01`~`work/member-06` 존재 및 `config/team.json`과 이름 일치
- [x] Project #1: 19개 카드, 5개 View, 21개 필드, 7개 Workflow(4개 활성) 확인
- [x] Project P1~P4 정비, 열린 업무 16개 날짜 32개 입력, 실제 로드맵 일정 16/16 표시 확인
- [!] 연결 브라우저 세션 갱신 경고와 일부 상태 접근성 라벨 차이 잔존. 서버 Status는 Backlog 9 / In Progress 7 / Done 3으로 대조됨.
- [ ] 실제 6대 PC·OS·네트워크 환경과 6개 실제 GitHub 계정·권한 검수
- [ ] 실제 팀원 역할·담당 Issue·Review owner 배정 및 사람의 동료 리뷰
- [ ] 137개 후보의 원문 정의·권리·모집단·단위·최신성·원본 해시 확인
- [ ] 실제 원본 CSV 확보·승인·표준화 및 직무별 분석
- [ ] 승인 데이터 기반 Dashboard 7개 페이지, 종합 보고서·발표·포트폴리오 검수
- [ ] 최종 백업·복원 및 Release 승인

> **완료 판단 원칙:** 인프라 구축·CI 성공·Project 일정 입력은 실제 팀원 검수나 실제 데이터 분석 완료를 의미하지 않습니다.

---

## 2026-12-11 독립 재검수 및 실행환경 사전검사 개선
- [x] v3.2 SOURCE_TEAM을 새 작업 디렉터리에 추출하고 파일 구조 재확인.
- [x] `python -m pytest -q`: 55 passed / 3 skipped (변경 전 기준 재현).
- [x] `SUB_STUDY_KERNEL=python3 python scripts/run_all.py --mode starter`: 55 passed / 3 skipped 및 Notebook 15/15 실행 성공. 이 검수 컨테이너에는 `sub_study` 커널이 없어 설치된 `python3`를 명시적으로 선택했다.
- [x] `python -m compileall -q src scripts dashboard tests`: 통과.
- [x] `bash -n scripts/setup.sh scripts/run_dashboard.sh`: 통과.
- [!] `python scripts/check_environment.py`: Streamlit 미설치로 실패. 현재 검수 컨테이너에는 실제 Dashboard UI 실행 환경이 없다.
- [x] Notebook runner에 커널 사전 확인 및 사용 가능한 커널·setup 안내 추가. 자동으로 다른 커널을 선택하지 않는다.
- [x] 환경 검사기가 누락 패키지를 한 번에 안내하고 `sub_study` 커널 등록 여부를 확인하도록 개선.
- [x] 팀 설정의 `branch`를 `branch_prefix`로 명확화. 개인 장기 브랜치가 아니라 Issue별 단기 브랜치 이름공간으로 정의.
- [x] Git workflow 문서 중복/충돌을 단일 Issue→단기 branch→PR→동료 review→CI→승인 병합 절차로 통합.
- [ ] Streamlit 설치 환경에서 7개 화면 AppTest 및 실제 UI 검수.
- [ ] Python 3.12, Windows, 실제 팀원 6대 PC의 clean checkout 및 교차 실행.
- [ ] 원격 Issue/Label/Project/PR 동기화는 사용자 승인 전 미실시.

**검수 한계:** 이 실행은 Linux Python 3.13.5의 격리 작업 폴더에서 수행했다. 사용자 PC의 Python 3.13.8, Windows batch, 실제 조직 권한과 UI는 검증하지 않았다. Notebook 실행은 원본 `.ipynb`를 저장하지 않는 `NotebookClient` 경로로 수행했다.

## 2026-12-11 후속 검수 — v3.3 로컬 운영 규칙 정비
- [x] `python -m pytest -q`: **60 passed / 3 skipped**.
- [x] `python -m compileall -q src scripts dashboard tests`: 통과.
- [x] `bash -n scripts/setup.sh scripts/run_dashboard.sh`: 통과.
- [x] Tracking dry-run: 6명 / 24개 로컬 Issue 후보 / `area: management` label 후보 확인.
- [x] Organization Project dry-run: Area option에 `management` 포함, Issue #13 기대 영역이 `management`로 설정됨. 원격 Issue #13은 여전히 `finance`이므로 동기화 guard가 필요.
- [x] Notebook runner 기본 커널 사전 검사: `sub_study` 미등록 시 설치 스크립트와 현재 커널 목록을 안내하고 중단.
- [x] 환경 검사기: 누락된 필수 패키지를 일괄 안내하도록 개선. 현재 실행환경에서는 Streamlit 미설치가 명확히 표시됨.
- [x] 6인 팀 설정의 `branch` 필드를 `branch_prefix`로 명확화. 장기 개인 브랜치가 아니라 Issue별 단기 브랜치 네임스페이스로 사용.
- [x] Git 협업 문서의 중복·충돌 절차를 단일 워크플로로 정리.
- [!] `SUB_STUDY_KERNEL=python3`로 Notebook 15개 모두 `PASS` 출력까지 확인했으나, ChatGPT 격리 런타임의 Jupyter kernel cleanup 과정에서 `InvalidStateError`가 발생해 runner 종료 코드를 안정적으로 확인하지 못함. 이는 Notebook 셀 실행 실패가 아니라 호스트 런타임 정리 문제로 분리 기록.
- [ ] Streamlit 설치 환경에서 Dashboard AppTest 3개와 실제 UI 7개 화면 검수.
- [ ] 프로젝트 `.venv`에서 setup → `sub_study` 커널 → run_all 정상 종료를 재현.
- [ ] Python 3.12, Windows, 실제 팀원 6대 PC의 clean checkout 및 교차 실행.
- [ ] 원격 Issue/Label/Project/PR 동기화는 사용자 승인 전 미실시.

**검수 환경:** Linux Python 3.13.5, 격리 작업 폴더. 테스트 커널은 설치된 `python3`를 명시 지정했고, 호스트의 전역 `sitecustomize`가 Notebook kernel 시작에 개입하지 않도록 임시 검수 경로를 사용했다. 이 우회 설정은 저장소에 포함하지 않았다. 실제 사용자 PC·Windows·Python 3.12 검증을 대체하지 않는다.


## 2026-12-11 clean-start v3.4 — 진행 중
- [x] 공통 합성 실습 Notebook 및 Dashboard 데모 제거.
- [x] 테스트 CSV/YAML Fixture를 저장소에서 제거하고 테스트 코드/임시 디렉터리에서 생성하도록 변경.
- [x] CI candidate 생성 입력을 `.work` 임시 디렉터리로 이동하고 종료 시 삭제하도록 변경.
- [x] Git 승인 경계 및 main 보호·기존 이력 보존 규칙 문서화.
- [ ] 전체 pytest 및 notebook runner 재검수.
- [ ] Windows Python 3.12/3.13 설치·Dashboard UI·실제 브라우저 검수.
- [ ] GitHub PR CI 및 동료 리뷰.

## 2026-12-11 원격 구축 재개
- 신규 작업 브랜치 `setup/six-role-integration`; 정리 커밋 `f49e2af4fe623fea512cc1ff2fddab60dd152946`; Draft PR #44.
- 기존 Git 연습 파일 6개와 포트폴리오 연습 문구를 원격 작업 브랜치에서만 정리했다. 전체 이전 이력은 검증된 Windows Git bundle에 보존. main 변경 없음.
- 기존 정리 커밋에 대한 Windows/Ubuntu Actions 성공: https://github.com/susususupersu/sub_study/actions/runs/48702288415 . v3.4 자체 CI는 미실시.
- v3.4 로컬 pytest 64 passed / 3 skipped; compileall, Bash syntax, Tracking/Project dry-run 통과.
- 팀 계정 확정 상태 허용 및 중복 검사; 공통 starter 14개와 개인 초안 분리; 실제 데이터 입력 후에도 초기상태 고정 테스트가 오류를 일으키지 않도록 수정.
- UI, 14개 Notebook runner 정상 종료, Windows 6인 PC 실제 검수는 미완료.
- 실제 데이터 수집·적재·분석 없음. 실제 계정은 미배정 상태.


## 2026-12-11 v3.4 독립 소스 검수 보완
- [x] SOURCE_TEAM v3.4 ZIP SHA256 및 manifest 대조: 212개 파일, 중복 경로 0, CRC 오류 0.
- [x] `python -m pytest -q`: 64 passed / 3 skipped. 3건 모두 Streamlit 미설치로 Dashboard UI tests가 skip된 것.
- [x] `python -m compileall -q src scripts dashboard tests`: 통과.
- [x] `bash -n scripts/setup.sh scripts/run_dashboard.sh`: 통과.
- [x] Markdown 내부 상대 링크 누락 0건.
- [x] 14개 starter Notebook 모두 nbformat 검증 통과, 저장된 실행 출력 0건.
- [x] 14개 starter Notebook을 격리된 Python 3.13.5 `python3` kernel로 개별 실행: 14/14 PASS.
- [!] `scripts/run_all.py` 통합 실행의 정상 종료코드는 확인하지 못함. `sub_study` kernel이 없는 검수 컨테이너에서 기본 실행은 예상대로 중단되었고, `SUB_STUDY_KERNEL=python3` 통합 실행은 호스트 kernel cleanup 제한으로 종료 상태 미확인. 개별 Notebook 실행 성공과 runner 종료 검수는 구분한다.
- [!] Streamlit UI 7개 화면은 이 컨테이너에 Streamlit이 없어 미검증. 사용자 PC 기존 `.venv`에는 Streamlit이 설치된 것을 확인했으나, v3.4 소스가 아직 PC Clone에 반영되지 않아 v3.4 UI 통과로 처리하지 않는다.
- [x] 6인 팀 설정: 6개 `job_function`, 6개 독립 workspace, 6개 Dashboard page, 실제 GitHub 계정은 미배정 상태 확인.
- [x] 137개 통계표 목록 및 11+126개 메타데이터 검토 파일 존재 확인. `data/original/` 및 `data/processed/`에는 안내 README만 있으며 실제 관측값 CSV는 없음.
- [x] 인증정보 패턴 검사에서 검출 0건.
- [x] SQL/PostgreSQL 운영·학습·적재 코드와 SQL skill은 활성 SOURCE_TEAM에 포함되지 않음. 과거 CI/PR/Issue 이력은 Git history에 보존.
- [x] 과거 결정 문서 및 Release 문서에 대한 역사 기록 색인 `docs/decisions/archive/README.md` 추가. 원문은 원본 커밋 permalink로 접근한다.

**검수 환경 한계:** Linux Python 3.13.5 격리 컨테이너. 이 검수는 실제 Windows PC의 v3.4 설치·Dashboard 브라우저·6인 교차 실행을 대체하지 않는다.

## 원격 GitHub 현황 (2026-12-11 재확인)
- `main`: `ba98a69bc79611e8fbd142f435e3e34b1fe22ad3` 유지.
- `setup/six-role-integration`: `f49e2af4fe623fea512cc1ff2fddab60dd152946`.
- Draft PR #44 열림, 현재 원격 변경 파일은 정리 파일 7개뿐이며 v3.4 SOURCE_TEAM은 아직 반영되지 않음.
- 정리 커밋의 Windows/Ubuntu CI success. v3.4 자체 CI는 아직 미실시.
- 사용자 PC 기존 Clone의 `.venv`: Python 3.12.16, Streamlit/ipykernel/pytest 설치 확인. 기존 branch baseline `pytest`: 28 passed; `scripts/check_environment.py` 통과. 이 결과는 v3.4 소스 검수가 아니다.
- GitHub Projects 읽기에는 사용자 인증 토큰의 `read:project` scope가 필요함. scope 변경 요청은 실행하지 않았으며 Project/Issue/Label/권한은 수정하지 않음.


## 2026-12-11 SOURCE_TEAM v3.4.2 패키지 무결성 표기 보완
- [x] v3.4의 과거 결정·Release 문서 제거로 인한 탐색성 저하를 보완하기 위해 `docs/decisions/archive/README.md` 추가.
- [x] 원본 결정·배포·PostgreSQL CI 증거·과거 팀원 실습 파일을 삭제하거나 재작성하지 않고 원본 commit permalink로 탐색 가능하게 정리.
- [x] 별도 `TEAM_CONTRIBUTIONS_ARCHIVE.zip`이 v3.4.2 SOURCE_TEAM에 포함되어 있지 않음을 문서에 명시. 팀원 기여 이력은 Git history와 검증된 Git bundle backup에서 보존.
- [x] SOURCE_TEAM v3.4.2: 213개 파일. 개별 파일 SHA256은 배포 manifest로, 소스 ZIP SHA256은 외부 checksum sidecar로 검증한다. 소스 내부 문서에는 자기 자신의 아카이브 해시를 기록하지 않는다.
- [x] stage script에 manifest 파일 수·경로·각 파일 SHA256 검증을 추가. 기본 dry-run, `--apply`도 파일 staging까지만 수행하며 commit/push하지 않는다.
- [ ] 사용자 PC에서 v3.4.2 ZIP 다운로드 확인, dry-run 변경 목록 검토 및 staging.


## 2026-12-11 Windows Python 3.12 v3.4.2 staging 검수
- [x] 외부 배포 ZIP SHA256 54fd6c5c4ac6acd6d755a6ac6e0b3f0a5f802b7c3c630934abd664da0a4ed4ec 확인.
- [x] 내부 SOURCE_TEAM ZIP SHA256 235af2f7d2335350c7f4536233eba7cce05095f092038d661085f3c0907f0433 및 manifest 213개 파일 해시 확인.
- [x] 사용자 PC 전용 작업 브랜치에서 staging 적용: ADD 106 / REPLACE 96 / REMOVE 85. 커밋·Push는 검수 완료 전 보류.
- [x] Windows Python 3.12.16에서 최초 pytest 65 passed / 3 failed. 실패 원인은 Path.read_text()의 Windows 기본 CP949와 UTF-8 한글 문서 충돌.
- [x] tests/test_governance.py의 모든 문서 읽기를 UTF-8 명시 방식으로 수정.
- [x] git diff --cached --check 통과. 신규 소스 3개 파일의 불필요한 EOF 빈 줄도 정리.
- [x] 최종 python -m pytest -q: 68 passed.
- [x] python -m compileall -q src scripts dashboard tests: 통과.
- [x] python scripts/check_environment.py: Python 3.12.16 / Malgun Gothic / import 검사 통과.
- [x] python scripts/run_all.py --mode starter: pytest 68 passed 및 starter Notebook 14/14 실행 PASS, 종료 코드 0.
- [x] Streamlit AppTest에서 통합 화면과 6개 직무 페이지 총 7개 화면 검수 통과. 미승인 데이터가 실제 수치로 표시되지 않는 승인 게이트 확인.
- [ ] 실제 브라우저/HTTP health 확인 및 Python 3.13.8 교차 실행.
- [ ] GitHub Actions 전체 CI, 동료 리뷰, PR 승인.
- [ ] Issue/Label/Organization Project의 6인 전환은 별도 원격 변경 승인 범위로 유지.
- 실제 KOSIS 관측 데이터 수집·적재·분석은 수행하지 않음. 데이터 폴더에는 팀별 README만 유지.
- 실제 GitHub 계정은 6명 모두 미배정이며 config/team.json의 assignee는 null 유지.

Windows 인코딩 수정 근거: Windows 기본 인코딩에 의존하지 않도록 테스트 코드에서 저장소 문서를 UTF-8로 명시적으로 읽는다. 원본 문서 인코딩을 변환하지 않는다.


## 2026-12-11 Windows 교차 환경 최종 회귀 검수 — v3.4.2 staged tree
- [x] Python 3.12.16 전체 CI 진입점 scripts/ci_validate.py 종료 코드 0: pip check, environment, Ruff, pytest, Notebook runner, compileall, flat/wide 임시 후보 생성 및 개별 정리 모두 통과.
- [x] Python 3.13.8 격리 venv 전체 CI 진입점 scripts/ci_validate.py 종료 코드 0: 동일 항목 모두 통과. 3.13 venv는 uv로 만든 임시 환경에 pip를 별도 추가해 실행했으며, 프로젝트 .venv는 변경하지 않았다.
- [x] 두 버전 각각 Ruff 전 파일 검사 통과, pytest 68 passed, starter Notebook 14/14 실행 통과, Dashboard AppTest 7/7 통과.
- [x] Streamlit 서버 실제 시작 후 http://127.0.0.1:8765/_stcore/health 응답 200 / ok 확인. 테스트 서버는 종료했다.
- [x] Windows scripts/setup.bat에 uv-managed Python 3.12/3.13 자동 탐지 추가. py launcher가 없는 PC에서 uv python find 경로를 이용하는 scratch 환경 설치 smoke test 통과, 임시 폴더 삭제 확인.
- [x] Ruff 검사에서 발견한 48개 스타일 경고를 수정하고 전 파일 Ruff check 통과. imports 정리, 중복 import 제거, 테스트 문서 UTF-8 명시, 불필요한 semicolon/unused 변수/lambda 등 수정.
- [x] CI workflow가 Python 3.12/3.13 × Windows/Linux 4-way matrix에서 Ruff를 실행하도록 ci_validate.py에 Ruff gate 추가. 실제 GitHub Actions 원격 matrix 결과는 Push 후 확인한다.
- [x] Git diff --cached --check 통과. 데이터 원본·처리 폴더는 팀별 README만 있으며 관측값 CSV는 없다. CI 합성 후보와 3.13 임시 환경은 별도 .work 아래에서 정리 예정이다.
- [ ] 임시 .work/venv313 및 비어 있는 candidates 폴더 제거 후 최종 staged tree 확인.
- [ ] 커밋·Push 후 GitHub Actions 4-way matrix 결과 확인.


## 2026-12-11 GitHub Actions 원격 4-way matrix 및 Windows 업무계획 CLI 검수
- [x] Commit 0a19e7f에서 GitHub Actions run 48733579208 완료: ubuntu-latest / windows-latest × Python 3.12 / 3.13, 4개 job 모두 success.
- [x] Windows에서 tracking dry-run 최초 실행 시 CP949가 직무 아이콘을 출력하지 못하는 오류 발견. bootstrap_tracking.py 및 bootstrap_org_project.py가 stdout/stderr를 UTF-8로 재설정하도록 수정.
- [x] Windows 사용자 PC에서 bootstrap_tracking.py --dry-run 및 bootstrap_org_project.py plan-only 재실행 통과. 원격 Issue/Project 변경은 0건.
- [x] 계획 산출물: 팀원 6명, 회사 직무 6개, 제안 Issue 24개, 실제 GitHub 계정 배정 0명.
- [x] 수정 후 Ruff 전체 검사 통과, pytest 68 passed.
- [ ] UTF-8 CLI 보완 커밋 Push 후 GitHub Actions 4-way matrix 재실행 결과 확인.

## 2026-12-11 SQL/PostgreSQL 전면 제외 및 GitHub 20개 항목 반영

- [x] 사용자 최종 선택 ②를 현행 운영 범위에 반영: SQL 언어·쿼리·학습, PostgreSQL 및 관계형 DB 운영·접속·적재·백업 체계를 전면 제외하고 Git 기반 CSV/Python으로 전환.
- [x] 기존 Issue #7, #8, #9, #11~#20을 6인 역할 및 CSV/Python 운영 기준으로 정비하고, 신규 Issue #45(직무 6 재무·회계·총무)를 생성: 총 14개 Issue 객체.
- [x] Issue #13의 Area Label을 `area: finance`에서 `area: management`로 정정. #45에는 `area: finance`를 적용.
- [x] Issue #8은 과거 PostgreSQL 실증 기록을 보존하면서 현재 목표를 CSV/Python 파일 환경·백업·복원 검수로 전환하고 OPEN 상태를 유지.
- [x] Milestone #3~#8의 설명 6개를 6인·CSV/Python 기준으로 갱신하고 Milestone #6 제목을 `M4. 직무별 분석`으로 수정: 총 6개 Milestone 객체.
- [x] 승인된 GitHub 항목 총 20개(14 Issues + 6 Milestones) 원격 반영 확인. 기존 번호·상태·댓글·Milestone 연결은 보존.
- [x] 미선택 Issue #10, #21, #23 및 Organization Project #1, 기존 팀원 브랜치·PR·Release, 계정·권한은 변경하지 않음.
- [x] 활성 저장소 트리에서 SQL/PostgreSQL 실행·학습·적재 코드, SQL 스킬, DB 적재 스크립트 및 SQL 파일 제거 상태 확인. 활성 의존성·실행 코드에서 psycopg, SQLAlchemy, PostgreSQL 접속 문자열, sqlite3, .sql 파일 참조 0건. 정책 문서의 '전면 제외' 명시 및 역사 기록은 유지.
- [x] `AGENTS.md`, `README.md`, `docs/specification/project.md`의 제외 범위를 SQL 언어·쿼리·학습 및 PostgreSQL/관계형 DB 운영까지 명확히 확대. `docs/start-here.md`는 #45 포함 6개 직무 Issue 안내로 수정하고, 6인 운영설명서의 Project dry-run과 원격 Issue 정비 범위를 구분.
- [x] Windows Python 3.12.16에서 `scripts/ci_validate.py` 종료 코드 0: pip check, environment, Ruff, pytest, starter Notebook runner, compileall, 임시 flat/wide 후보 생성 및 개별 산출물 정리 통과.
- [x] 전체 pytest: **70 passed**. Starter Notebook **14/14 PASS**. Dashboard 테스트는 pytest에 포함되어 통과.
- [x] 임시 후보 생성 후 후보 CSV/JSON을 정리했으며, 실제 KOSIS 자료 수집·적재·분석은 수행하지 않음.
- [x] 최신 작업 브랜치에서 Streamlit 서버를 실제 시작하고 http://127.0.0.1:8765/_stcore/health HTTP 200 / ok 확인 후 서버를 종료.
- [x] GitHub Actions run 48744619709(01ebf82), 48748792226(2a73a06), 48749811911(77f59c8) 모두 성공. 각 run은 Windows/Linux × Python 3.12/3.13 4개 job 모두 success.
- [!] Notebook 실행 중 Windows Proactor/ZMQ RuntimeWarning 1건이 출력되었으나 14개 Notebook은 모두 PASS하고 전체 CI 종료 코드는 0.
- [ ] 실제 브라우저 UI/HTTP 재확인, 실제 팀원 6대 clean checkout 및 교차 실행.
- [ ] Draft PR #44 동료 리뷰 및 최종 사용자 승인. main 병합·AI 작업 브랜치 정리는 별도 승인 전 미실시.

## 2026-12-11 v3.2 후속 검수 — Windows clean checkout / Dashboard / 운영 증거
- [x] 최신 작업 브랜치 `setup/six-role-integration`의 `daf8d70`를 기준으로 별도 clean checkout 2개를 구성. 기존 Clone은 변경하지 않았고 두 검증 worktree 모두 Git tracked 변경 0건.
- [x] Windows Python 3.12.16: `scripts/setup.bat`가 py launcher 부재 환경에서 uv 관리 Python을 자동 탐색. 가상환경·pip check·환경 검사·Jupyter 커널 등록 통과. `scripts/ci_validate.py` 종료 코드 0.
- [x] Windows Python 3.13.8: `scripts/setup.bat`에 설치된 인터프리터 전체 경로를 명시해 설치. 가상환경·pip check·환경 검사·Jupyter 커널 등록 통과. `scripts/ci_validate.py` 종료 코드 0.
- [x] 두 Python 버전에서 pytest **70 passed**, Ruff, compileall, starter Notebook **14/14 PASS**, 임시 flat/wide 후보 생성 및 개별 정리 통과. `run_all.py --mode starter`의 사전 테스트도 70 passed.
- [!] Windows Jupyter 실행 중 Proactor/ZMQ `add_reader` RuntimeWarning이 한 차례 표시되었으나 Notebook 14개 실행 및 전체 CI 종료 코드에는 영향이 없었다.
- [x] Windows Python 3.12.16 / Streamlit 1.41.1 서버 실제 실행: health endpoint HTTP 200 / `ok`. 통합 화면과 직무별 6개 페이지를 실제 브라우저에서 각각 열어 페이지명·직무·데이터 준비 안내 확인.
- [x] Dashboard 통합 화면은 후보 통계표 137개, 분석영역 배정 0개, 분석 승인 0개를 표시하고 실제 수치를 노출하지 않음. 6개 직무 화면은 실제 KOSIS 통계가 아직 연결되지 않았음을 표시. AppTest의 7개 페이지 실행 및 승인되지 않은 자료 차단 테스트도 전체 pytest에 포함되어 통과.
- [x] 테스트용 Streamlit 서버는 종료. 기존에 실행 중이던 별도 서버는 변경하지 않음. 브라우저 검수는 페이지 DOM/텍스트와 상태 확인 기준이며 픽셀 단위 레이아웃·시각적 접근성 검수는 미완료.
- [x] 활성 소스 스냅샷 214개 파일, `.sql` 파일 0개. 실행 코드·Notebook·설정에서 SQL/PostgreSQL/SQLite 런타임 의존성은 발견되지 않음(제외 정책을 확인하는 테스트 assertion 1건은 의도된 문자열 검사).
- [ ] 나머지 팀원 PC 5대의 clean checkout 및 교차 실행.
- [ ] 실제 KOSIS 원문 선택·권리 검수·CSV 적재·분석은 팀원 수행 후 지원.
- [ ] PR #44 동료 리뷰, 사용자 최종 승인. main 병합 및 기존 브랜치 정리는 별도 승인 전까지 금지.


## 2026-12-11 단일 Windows PC 6인 검증 체계 구축
- [x] 팀원 PC 6대 교차 검수 대신 단일 Windows PC에서 6개 독립 Clone·로컬 Git identity·branch·local bare origin을 재현하는 실행 스크립트 추가: scripts/simulate_six_member_pc.py.
- [x] 가상 구성원별 테스트 branch와 Git identity는 로컬 시뮬레이션 전용이며 .invalid 이메일을 사용. GitHub에는 테스트 branch/PR/Issue를 생성하지 않도록 설계.
- [x] Python 3.12/3.13 버전별 공통 .venv 2개를 만들고 각 3개 Clone에 Windows Junction 연결, 6개 Clone의 전체 CI 실행 기능 구현.
- [x] 동시 로컬 push, main 직접 push 차단 hook, non-fast-forward 거부, 작성자와 다른 자동 diff 검수자, 2개 branch의 병합 충돌 해결 시나리오 포함.
- [x] 테스트 전용 산출물은 저장소 밖 별도 출력 폴더에 보존하며 기존 Clone·원본·팀원 이력은 변경하지 않음.
- [x] 하네스 단위 테스트 9 passed, 6인 시뮬레이션 기준 커밋 CI 79 passed, Starter Notebook 14/14 PASS, Ruff·compileall·환경검사 통과.
- [x] Windows cmd.exe 인수 인용 오류를 재현하고 PowerShell 배치파일 호출 방식으로 수정, 공백·작은따옴표 경로 테스트 추가.
- [x] 실제 Windows Junction 생성·대상 경로 연결·Python 3.12.16 실행을 member_03 임시 Clone에서 확인.
- [x] 최신 커밋 35369eca 기준 6개 격리 Clone 생성, 6개 로컬 branch 동시 push 6/6, 자동 diff 검사 6/6, main 직접 push 차단 및 main SHA 불변, 병합 충돌 해결, force push 거부, worktree clean 6/6.
- [x] Python 3.12.16 3개 Clone 및 3.13.8 3개 Clone 환경 연결. 6개 Clone 모두 전체 CI 79 passed, Starter Notebook 14/14 PASS; 총 84회 Notebook 실행 성공.
- [x] 실증 보고서와 원시 결과 저장: C:\Users\EZ\sub_study_single_pc_validation_20261211_v2\report.md / report.json 및 logs\.
- [!] 실제 6대 PC·Windows 계정별 권한·네트워크 부하·실제 GitHub 계정/PR 권한·사람의 동료 리뷰는 미검증. GitHub 쓰기 0건, 실제 KOSIS 관측값 0건.

## 2026-12-11 CSV/Python 백업·복원 구현 및 실증
- [x] scripts/backup_restore_csv.py와 src/backup_restore.py 구현: 기본은 metadata/reference/manifest 승인 processed CSV+JSON만 포함하며 original raw와 .work/candidates는 제외.
- [x] manifest/catalog 상태·재배포 권리·source_url·SHA256·증거 JSON의 dataset_id/status/output_sha256/행 수 일치 검증.
- [x] 백업 파일 SHA256·크기·CSV 인코딩/행 수/열 구조 검증, UTF-8-SIG/CP949 지원. 원본 data/original CSV는 재인코딩하지 않고 바이트 해시·크기만 검증.
- [x] --include-raw 및 --include-candidates 명시 옵션, 비밀정보 파일 차단, ZIP 경로 traversal/중복/심볼릭 링크 차단, 복원 목적지 덮어쓰기 방지.
- [x] 단위 테스트 14 passed: 승인/권리/해시/행·스키마/경로/비밀정보/복원·원본 보존 및 raw/candidate 선택 포함.
- [x] 현재 저장소 실제 백업·검증·복원 E2E: 25개 파일, 승인 processed CSV 0건, raw/candidate 미포함. catalog 137행·manifest 0행, 핵심 metadata 해시 4/4 일치, 원본 저장소 변경 없음.
- [!] 백업 ZIP은 암호화되지 않음. 원본 또는 비공개 후보를 포함한 ZIP은 로컬 전용으로 보호하고 공개 Git/외부 공개 금지.
- [x] 백업·복원 추가 후 최신 소스 전체 CI 93 passed, Starter Notebook 14/14 PASS, Python 3.12.16 환경·Ruff·compileall 통과.
- [x] 최신 커밋 d45cef8 기준 Python 3.13.8 clean Clone + 공통 환경 Junction에서 전체 CI 93 passed, Starter Notebook 14/14 PASS, worktree clean.

## 2026-12-11 GitHub Project #1 읽기 전용 재검수
- [x] Project #1 카드 19개, View 5개, 필드 13개, Workflows 4 enabled 확인. Project 쓰기 작업 0건.
- [x] 진행 보드 Backlog 9 / Ready 0 / In Progress 7 / Review 0 / Approval 0 / Done 3 확인.
- [x] Sync with issue status Off, Auto-add sub-issues On, Item closed On 확인. 검수·승인 View 0건, blocked View 0건.
- [!] 4주 로드맵은 날짜/Iteration 값이 없어 비어 있음. M1~M6 due date 없음·0% 진행.
- [!] Issue #13 Area=finance(기대 management), Issue #45 Priority/Area 미입력. 사용자 승인 전까지 수정하지 않음.
- [x] 브라우저 Make a copy 로딩 오류 관찰. 복사/생성/수정 실행 없음.


## 2026-12-11 137개 KOSIS 통계표의 6개 직무 분류 후보 생성
- [x] 기존 kosis_web_inventory_full.csv의 137개 dataset_id 및 11개 하위 분류를 유지한 채 domain_assignment_candidates.csv 137행 생성.
- [x] 기존 catalog와 inventory의 137개 ID 집합, org_id, table_id, table_name, source_url 대조 통과. 원본 inventory와 catalog 바이트 해시 전후 동일.
- [x] 6개 직무 후보 집계: 경영기획 18 / 경영관리 19 / 인사 19 / 전략기획 41 / 마케팅 27 / 재무·회계·총무 13.
- [x] 분류 생성기: src/domain_assignment.py 및 scripts/build_domain_candidates.py. 미분류 카테고리·기타 표명·중복 ID·비정상 KOSIS URL·catalog 불일치는 실패 처리.
- [x] 모든 행 review_status=candidate_requires_review. catalog.domain/owner, status, usage_rights는 변경하지 않음. 실제 계정·담당자 확정 없음.
- [x] 단위·경계 규칙 테스트 및 기존 inventory/catalog/backup 회귀 테스트: 11 passed.
- [x] Windows Python 3.12.16 전체 CI: Ruff 통과, pytest 99 passed, Starter Notebook 14/14 PASS, 종료 코드 0.
- [!] Python Proactor/ZMQ RuntimeWarning 1건이 Notebook 실행 중 출력되었으나 14개 Notebook PASS 및 전체 CI 종료 코드 0.
- [!] 137개 원문 상세 정의·모집단·단위·권리의 최종 검수, 경계 분류의 팀 합의, 실제 GitHub 계정 배정은 미완료. Issue #9 OPEN 유지.
- [x] 분류 후보 CSV 포함 실제 백업·검증·복원 E2E: 26개 파일, raw/candidate 원본 제외, 분류 후보 137행 복원, catalog/manifest/dictionary/merge_registry/domain_assignment_candidates SHA256 5/5 일치, 원본 저장소 변경 없음.
- [x] 동일 최신 코드 커밋 f930b8f Python 3.13.8 clean Clone + 공통 가상환경 Junction 전체 CI: pytest 99 passed, Starter Notebook 14/14 PASS, 종료 코드 0. Proactor/ZMQ RuntimeWarning 1건은 통과 결과와 별도 기록.


## 2026-12-11 Dashboard 브라우저·문서 링크 검수
- [x] 로컬 Streamlit 서버 127.0.0.1:8502 기동, health endpoint HTTP 200 / ok 확인 후 종료. 테스트 서버 잔존 프로세스·포트 없음.
- [x] 실제 연결 브라우저에서 통합 Dashboard 1개와 직무별 6개 페이지를 각각 열어 7/7 페이지 로딩 확인. 화면 제목·직무명·초기 상태·데이터 승인 게이트를 확인했고 페이지 예외/Traceback은 표시되지 않음.
- [x] 통합 Dashboard는 전체 후보 137개, 분석영역 배정 0/137, 승인 표 0개, 병합 승인 0개를 표시. 이는 catalog.domain/owner 미승인 상태와 일치하며 실제 KPI/관측값은 표시하지 않음.
- [x] 6개 직무 페이지는 실제 KOSIS 자료 미연결 상태를 표시하고 승인 CSV 조회 체크박스만 제공. 승인 데이터가 없을 때 수치가 생성되지 않는 것을 확인.
- [x] Dashboard AppTest 3 passed. 전체 7페이지 초기 실행 및 미승인 데이터 차단, 검색·빈 결과 상태를 자동 검증.
- [x] README/CONTRIBUTING/AGENTS/docs/scripts Markdown 33개 파일의 내부 링크 점검: 깨진 상대 링크 0건.
- [x] README 실행 명령을 실제 CLI 옵션에 맞춰 명시하고 scripts/README.md의 오래된 local DB fixture 설명을 CSV/Python 실행 안내로 교체. setup/dashboard 가이드의 최신 검증 상태 및 catalog 미승인 상태 설명 갱신.
- [!] 실제 승인 CSV가 연결된 이후의 수치·필터·대용량 데이터 사용성 검수는 미실시. 실제 팀원 6대 PC 교차 검수도 미실시.
- [x] 최신 GitHub Actions run 48807625384 (commit 5d30fbc): Ubuntu/Windows × Python 3.12/3.13 4/4 success.


## 2026-12-11 GitHub 승인 20개 객체·PR 최종 재확인
- [x] 승인 Issue 14개(#7, #8, #9, #11~#20, #45) 모두 OPEN. 제목·labels·milestone 연결은 v3.2 승인 목록과 일치.
- [x] #13 Area=management, #45 Area=finance. Issue #20은 기존 M7 Milestone #9 연결 유지.
- [x] 승인 Milestone #3~#8 모두 OPEN, 제목·설명·연결 Issue 수가 승인 명세와 일치. Due date 미설정, 현재 closed 0건.
- [x] 미선택 Milestone #2/#9 및 Issues #10/#21/#23, Organization Project #1은 변경하지 않음.
- [x] main SHA ba98a69bc79611e8fbd142f435e3e34b1fe22ad3 불변.
- [x] PR #44 OPEN / Draft / not merged. Head f4b577ae02ea645cf53856a6a80f02e84452b74c, 269 files, +7,606 / -2,792.
- [x] PR reviews 0, inline review comments 0, conversation comments 0. 실제 팀원 동료 리뷰는 아직 대기.
- [x] 최신 GitHub Actions run 48809664346: Windows/Linux × Python 3.12/3.13 4/4 success.
- [x] 현재 작업 Clone 및 Python 3.13 검증 Clone 모두 최신 f4b577a, worktree clean.


## 2026-12-12 KOSIS 137개 상세 메타데이터 결합 검토 대장 구축
- [x] 기존 상세정보 파일 11행 + 126행과 직무 분류 후보 137행을 table_id 기준으로 결합하는 scripts/build_kosis_domain_review_register.py 추가.
- [x] 후보·상세정보 ID 집합 137/137 일치, 고유 table_id 137, table_name/source_url 137/137 일치 확인. 원본 inventory/catalog/detail evidence는 읽기 전용으로 처리.
- [x] kosis_domain_review_register.csv 137행 생성. 직무 후보·상세 메타데이터·조사유형·수록기간·차원/항목·주석 플래그·검토자/판정 입력란 포함.
- [x] 단위·모집단·이용권리·직무 분류 승인 칸은 137건 모두 pending. 11행 상세 파일에서 수집하지 않은 주석 플래그는 not_recorded로 구분하여 '미표시'로 오인하지 않게 함.
- [x] 검토 대장 생성기 테스트 4 passed, Ruff·py_compile 통과.
- [!] 기존 상세정보는 2026-12-09 관찰 자료. 원문 최신성·정의·모집단·단위·개정이력·권리 및 6개 직무 분류는 팀 검토 전. Issue #9 OPEN 유지.
- [x] 상세 메타데이터 검토 기준에 맞춰 confidence 경계 규칙 보정: 투자현황 7개 및 기업의 사회적 책임 5개를 medium_low로 조정. 최종 분포 medium 103 / medium_low 34. 6개 직무별 후보 수 18/19/19/41/27/13은 유지.
- [x] 재생성 후 분류 후보·상세 메타데이터 대장·백업 회귀 테스트 24 passed. Windows Python 3.12.16 전체 CI 103 passed, Starter Notebook 14/14 PASS, Ruff·compileall 통과.
- [x] 전체 CI 중 Windows Proactor/ZMQ RuntimeWarning이 표시됐으나 Notebook 14/14와 CI 종료 코드 0에 영향 없음. 최신 커밋 6901d06을 Python 3.13.8 clean Clone에서 재검증: pytest 103 passed, Starter Notebook 14/14 PASS, Ruff·compileall 통과, worktree clean.
- [x] 최신 분류 신뢰도 보정 및 검토 대장 기준 백업·검증·복원 E2E 재실행: 27개 파일, 승인 processed CSV 0건, raw/private candidate 제외, 6개 핵심 metadata/candidate 파일 SHA256 6/6 일치, 원본 저장소 변경 없음.
- [x] GitHub Actions run 48815518909 (commit b9f1d9b): Ubuntu/Windows × Python 3.12/3.13 4/4 success.


## 2026-12-12 단일 PC 6개 직무 데이터 셋업 구축
- [x] 기존 catalog·분류 후보·상세 메타데이터 대장을 ID/표명/원문 URL로 결합해 kosis_acquisition_register.csv 137행 생성. 기존 catalog/inventory/domain candidates/detail review 파일 변경 0건.
- [x] 6개 직무별 원본 경로와 매핑 참조 폴더, 공통 mapping.template.yaml, 통계표별 매핑 생성 CLI, 원본 CSV read-only inspect CLI 구성.
- [x] setup_data_workspace.py init idempotence 확인(재실행 시 기존 register 보존), refresh 137행 반영. 현재 원본 0, 매핑 0, 후보 0, 승인 및 manifest 검증 0.
- [x] refresh는 원본/매핑/후보 상태와 SHA256만 갱신하며 사람 검토 필드 보존. 테스트로 수동 review_notes/rights_review_status 보존 확인.
- [x] 단일 PC 6개 직무 data setup Notebook 신규 작성 및 실제 4개 코드 셀 실행. 저장 Notebook은 미실행 상태 그대로 보존.
- [x] 통합 Streamlit 메인 화면에 137개 통계표 수집·매핑 작업대 추가. 직무/통계표 검색, 원문 링크, 원본/매핑 경로 및 명령 안내 확인. 실제 localhost HTTP 200, AppTest 통과.
- [x] Python 3.12.16: 전체 pytest 111 passed, Starter Notebook 14/14 PASS, Ruff·compileall·pip check 통과. KOSIS 데이터 셋업 관련 Notebook 별도 실행 PASS.
- [x] 실제 KOSIS 관측값 다운로드/생성 0건, .env/API key 미설정. AGENTS.md와 Issue #9/#11의 현행 범위에 따라 실제 수집·적재·통계분석은 팀원 수행으로 유지.
- [!] 실제 원본 CSV 확보 후 표별 매핑 완성, 정의·모집단·단위·권리 검수 및 실제 EDA는 미수행. 실제 6인 PC/계정/동료 리뷰도 추후 팀 작업 단계에서 수행.
- 적용 프로젝트 스킬: source-research, data-engineering, python-development, dashboard-development, project-qa (저장소 내 SKILL.md 원문 확인 후 적용).

## 2026-12-12 resume verification
- Existing worktree at 1c5fc78 preserved; pre-change 245-file hash-verified snapshot and verified Git bundle stored locally.
- Intake register: 137 unique tables, 6 role counts 18/19/19/41/27/13; raw/mapping/candidate/approved data each 0.
- First raw SHA256 remains in raw_sha256; raw_sha256_current records latest observed digest. Changed raw files invalidate candidate pairing. Candidate evidence must match source/mapping paths and hashes, output hash, row count and pending status. Flat CSV uses the same explicit header/delimiter reader as annual-wide CSV.
- Windows Python 3.12.16 and 3.13.8: 111 pytest each; Ruff pass; 15 notebooks each (14 starter plus intake notebook). 3.13 compileall pass in isolated snapshot using existing environment.
- Local CSV backup/create/verify/restore: 36 files, raw and private candidates excluded. No actual KOSIS observations or approvals created. Actual team PCs/accounts/human reviews remain pending.

## 2026-12-12 Python-only 전환 기준
- 이전 f4372d3 기준 단일 PC 6인 전체 CI 6/6, 자동 diff 6/6, 충돌 해결·force push 차단·6인 병합 성공; 기존 Notebook 검수는 역사적 결과이다.
- 신규 명세: 15개 .py 실행, Jupyter 및 AI 필수 의존성 없음. 기존 파일/권한/서비스 및 Git 이력 유지.

- Windows 3.12.16 full CI: 109 pytest, 15 Python starters, Ruff, compileall, pip check, isolated CSV candidate tests passed. Existing environment was reused; fresh install awaits remote matrix.

- Python-only 20d9bc5: remote CI 48843260921 4/4 successful; single-PC six-clone full CI 6/6 (109 pytest and 15 Python starters each), clean 6/6, local push and automated review 6/6, direct main push denied, merge/conflict/force push rejection passed. Existing simulation venvs reused; fresh installation verified in remote CI. No actual team PCs or human reviews. Report SHA256 EAB71F27348A3C0B0FE6D6268886393C4076F88476D3A7A6A2DD8CAC667CCE63.

## Isolated CSV-to-dashboard E2E (Python-only)
- 4d92792 remote CI 48845572087: all four Windows/Linux x 3.12/3.13 jobs passed.
- New tests/test_e2e_pipeline.py verifies semicolon CSV, real prepare_data entry point, provenance, pending rights and catalog blocking, manifest gate, EDA mean, dashboard approved lookup and year filter, tamper rejection, source hash unchanged. All inputs isolated in pytest temporary directories; no live metadata or values created.
- Windows Python 3.12.16 and 3.13.8: 110 pytest each; Ruff pass. Actual KOSIS data still pending.

## 2026-12-12 KOSIS 최신 수록기간 추적 및 승인 게이트
- `kosis_domain_review_register.csv`와 `kosis_acquisition_register.csv`에 최신성 검수 필드 6개를 추가했다. 두 대장 모두 137행·고유 ID 137개이며 기존 필드 값은 보존했다.
- 기존 상세 메타데이터의 `transmission_date`는 137/137건 연결했다. 이는 최신 수록기간 검수일과 다른 의미다.
- `currentness_review_status`는 137건 모두 `pending`, `latest_period_verified` 기입은 0건이다. 최신 수록기간을 실제로 확인하거나 임의 입력하지 않았다.
- 비대기 상태는 ISO 날짜·검수자·대상 통계표의 orgId/table_id가 일치하는 공식 HTTPS KOSIS URL을 요구한다. `verified`/`update_required`는 확인된 최신 수록기간도 필수다.
- 대장 재생성 시 기존 수동 검수·권리·분류 기록을 보존하고, ID 누락·중복 또는 대장 간 ID 불일치는 차단한다.
- GitHub Actions run `48860855628` (commit `711bb72`): Windows/Linux × Python 3.12/3.13 4/4 성공, 각 환경 pytest 116 passed, 15 Python starter 실행, Ruff·compileall·pip check 통과.
- 실제 KOSIS 원본 수집·다운로드·관측값 생성·승인 및 실제 팀원 PC/사람의 검수는 수행하지 않았다. Issue #9는 원문 메타데이터·권리·분류·최신성의 사람 검수가 남아 있어 OPEN 유지한다.
- 최신 PR #44 HEAD에 대한 단일 PC 6-Clone 재실행은 별도 대기 중이다. 이전 20d9bc5의 6/6 결과를 최신 currentness 변경분의 재검수로 간주하지 않는다.

## 2026-12-12 Dashboard 최신성 검수 표시 검수
- 통합 Dashboard에 최신성 검수 상태별 건수와 통계표별 최신성 상태·확인 최신 수록기간·확인일·공식 근거 링크를 표시한다.
- 기존 표시 수록기간(과거 메타데이터 스냅샷)과 최신성 검수로 확인한 최신 수록기간을 별도 열로 구분한다. 자료 전송일도 최신성 확인일과 구분한다.
- `tests/test_dashboard_overview_ui.py`에서 137건 대기 / 0건 확인 상태의 집계 표시를 검증한다.
- GitHub Actions run `48865994425`: Windows/Linux × Python 3.12/3.13 4/4 성공, pytest 116 passed, Python starter 15개 실행 통과.
- 실제 최신 수록기간 확인은 수행하지 않았으며 137개 모두 pending, 실제 KOSIS 관측값 0건을 유지한다.
## 2026-12-12 Windows CSV line-ending normalization and six-clone regression
- Fresh Windows clone inspection found two register CSV Git blobs stored with CRLF while .gitattributes requires *.csv text eol=lf. The worktree bytes matched the original blob, but Git's clean filter reported both as modified. No global Git setting was changed.
- Normalized only data/metadata/kosis_acquisition_register.csv and data/metadata/kosis_domain_review_register.csv to LF. Before/after CSV logical rows were identical; each remains 137 rows with 137 unique table_id values, currentness_review_status=pending 137/137, and latest_period_verified blank 137/137.
- Commit 44012b3c87e6f96ac5ac13ba0336e77e3e3ecc7f contains exactly those two line-ending-only file changes. git diff --ignore-space-at-eol confirmed no logical data changes; both files now report i/lf w/lf attr/text eol=lf, and the worktree is clean.
- Local Windows Python 3.12.16 regression after normalization: environment check passed, Ruff passed, pytest 116 passed, 15 Python starters passed.
- GitHub Actions run 48930583482 for commit 44012b3c87e6f96ac5ac13ba0336e77e3e3ecc7f: Windows/Linux x Python 3.12/3.13, 4/4 success.
- Latest-source single-PC six-clone simulation: source commit 44012b3c87e6f96ac5ac13ba0336e77e3e3ecc7f; 6 independent clones on one Windows PC; members 01/03/05 used Python 3.12.16 and members 02/04/06 used Python 3.13.8, with one shared environment per Python version and junctions for the remaining clones.
- Each of 6 clones passed 116 pytest tests, 15 Python starters, Ruff, and pip check; all 6 worktrees clean. Concurrent local-origin pushes 6/6 and automated diff checks 6/6 passed. Direct main push and force push were rejected; six-member local merge and conflict resolution passed; main SHA remained ba98a69bc79611e8fbd142f435e3e34b1fe22ad3.
- Simulation report: sub_study_six_clone_validation_44012b3_20261212/report.json, SHA256 c2c971f3a04acbc625895ce7a6362c271316bd8157db01f4a7642b50fe5fb846. GitHub writes 0, real KOSIS observations 0, human peer reviews 0. This is a single-PC simulation, not six physical PCs or human reviews.

## 2026-12-13 CSV output LF regression and onboarding
- Reproduced six failures before correction: acquisition register create/refresh, review register create, domain assignment candidate, standardized CSV candidate, and stale Notebook count in the six-clone report.
- Explicit LF output in all five generator modules (six write sites), without modifying tracked metadata or original input. Embedded CR in cell values is rejected before output is written; review notes are not silently rewritten.
- Windows Python 3.12.16 and 3.13.8: 119 pytest tests passed each, 15 Python starters passed each. Ruff passed.
- Isolated copies of the actual three 137-row registers were regenerated and compared: all logical rows/fields identical, LF output, Git raw/filtered blob hashes identical with core.autocrlf=true. Original tracked metadata SHA256 unchanged.
- Catalog candidate test used a mocked inventory, not KOSIS API; no actual observations, rights approvals or classifications created. Candidate publication preserved exact CSV bytes in isolated E2E.
- Corrected the six-clone report generator to count Python starter suites; historical reports preserved. Regression-tested report rendering, not a new full six-clone simulation.
- Expanded docs/start-here.md with per-member setup/check commands, no-AI operation, evidence requirements and draft/merge boundary. Actual team PCs, human review and actual approved data remain pending.
- Local source validation preceded commit; GitHub Actions results and PR head are tracked separately.

## 2026-12-13 six-clone final integration and operating-doc reconciliation
- Source commit 4e756e478cc92cc39767d9c598af199e3361a9e6; GitHub Actions run 49083598842, Windows/Linux x Python 3.12/3.13 4/4 success.
- Single Windows PC full six-clone simulation passed: each of 6 clones, Python 3.12.16 (01/03/05) or 3.13.8 (02/04/06), 119 pytest and 15 Python starters. 714 total repeated test executions, 90 starter executions; not 714 distinct test definitions.
- Local concurrent pushes and automated diff checks 6/6; local six-member merge, conflict resolution and force-push rejection passed; local main SHA unchanged ba98a69bc79611e8fbd142f435e3e34b1fe22ad3. All six worktrees clean. Errors 0, GitHub writes 0, human reviews 0, real observations 0. Shared per-version environments, not six independent hardware/accounts. Report JSON SHA256 3b2571c4ec9f633e9fb314c3929363d1e72328b0883aff3e5a41be91bf9828dd.
- New actual-remote blocker: work/member-03 conflicts with the corresponding slash-separated task branch namespace. Existing branches and unrelated histories preserved. Remote Ruleset only establishes deletion/non-fast-forward protection; branch protection details inaccessible (403). Do not infer that remote direct pushes or missing reviews are blocked.
- Existing 15 open PRs reconciled by changed path and blob equality; archived references in docs/decisions/archive/README.md. #24 has 3/3 identical files; other PRs require semantic review. No existing PR closed/merged or branch deleted.
- Operating docs align the first-day starting point, team meeting, optional free AI, output path, issue closure boundary and namespace collision checks with the existing approved scope. No new runtime feature or actual data added.

## 2026-12-13 restored-source execution and per-dataset refresh regression
- GitHub Actions run 49084369293 for 1f85212: Windows/Linux x Python 3.12/3.13 all 4 passed.
- Existing 1f85212 recovery checkout and raw Git blob ZIP extraction both executed with the existing Python 3.12.16 environment: each 119 pytest and 15 Python starters passed. Clean restored Git checkout verified. No fresh environment installation or actual team-PC execution claimed.
- Reproduced cross-PC register corruption using an isolated two-row fixture: global refresh changed another member's recorded received/generated_valid to missing_after_receipt/missing_after_generation because files were absent locally.
- Added required explicit scope to refresh API and CLI: dataset_id/--dataset-id for one locally managed table, all_local/--all-local only for an explicitly complete single-PC workspace. Untouched rows retain all logical field values. Missing or invalid scope is rejected before writing.
- Added pre-replacement byte comparison; an intervening write is detected and preserved in a regression test. This is an optimistic check, not an exclusive lock across processes or Git clones. Same-table editing remains single-owner and PR-reviewed.
- Local Windows Python 3.12.16 and 3.13.8: 122 tests each passed, Ruff passed, unscoped CLI rejected. Dashboard local-file status label and field-contract output paths corrected. No real KOSIS data or tracked metadata changed.
- Prior full six-clone simulation and full recovery package remain at their recorded commits. Revalidate the new code in CI; do not present the previous six-clone run or ZIP as the new commit's validation.

## 2026-12-13 integrated team manual and clean-start cutover plan
- b2eda7c GitHub Actions run 49090129816: Windows/Linux x Python 3.12/3.13 4/4 success.
- Added team manual (13 sections, actual role and path contract, setup commands, CSV approval flow, shared functions, scripts, dashboard, Git, AI skills, verification, four-week guide), file index covering all 270 tracked paths after additions, and administrator cutover/cleanup checklist.
- Verified 270 unique indexed paths against the tracked and new paths, all relative Markdown links resolve, local Python 3.12 pytest 122 passed, no tracked simulation files, .venv, .work, logs, ZIPs or bundles at the source baseline. Current changes are documentation only.
- Cleanup boundaries: preserve existing teammate contributions and independent recovery history, no remote branch/PR deletion, permission, Project, or main modification. Historical notebooks remain non-active. Actual six-person access, review and final start are pending. Full six-clone simulation is still recorded at 4e756e4; recovery at b2eda7c.

## 2026-12-13 exact starter source snapshot and cutover proposal
- ebb4fab passed GitHub CI run 49092373221 (4/4). Full six-clone simulation at that commit: each 122 pytest and 15 starters, 6 clean worktrees, local push/review/merge/conflict/protection checks, errors 0. Full raw blob ZIP 270/270 and mirror refs 27/27 restored; restored Git pytest 122/122. Report SHA256 9830ae0d1af3bf22afef9ccb939b1720c78aed5e279df35c322248b10da440f1.
- Reproduced git archive conversion under Windows core.autocrlf=true: 155 of 270 tracked source files differed from raw Git blobs. Snapshot now reads the committed tree and regular blobs directly, validates path and secret exclusions, checks all file SHA256 values, refuses overwrite and output inside source, excludes dirty working-tree edits. This is a source-only starter snapshot, not a Git history or organization backup.
- Windows Python 3.12.16/3.13.8: 124 tests each, Ruff passed. Two isolated Git fixture regressions cover exact bytes, manifest, preserved old output, source preservation, private-file rejection. No actual secret or raw data used.
- Administrator cutover checklist now maps all current remote branches/PRs and explicit approval groups A-G. Repository settings rechecked: public, main, auto-delete head on merge on, merge/squash/rebase allowed, Discussions on, Wiki off; actual main ruleset only deletion/non-fast-forward. Detailed protection API 403. No settings, accounts, PR state, branch deletion, main, data or Project mutation.

## 2026-12-13 A-G approved execution and read-only administration audit
- 3b26b71 CI 49112367769 4/4 success. User approved A namespace change and C Issue #6/#10 title/body updates; other mutations require separate approval.
- Replaced six work/member-XX prefixes with tasks/member-XX in team configuration, validation, six-clone branch contract and active instructions. No existing remote branch renamed/deleted. New namespace was unoccupied in local and remote refs before edit.
- Windows Python 3.12 124 pytest passed and Ruff passed. Actual six task ref creation verified separately in a temporary Git repo; no remote test branches created.
- Issue #6 and #10 title/body updated, old body preserved verbatim in details; independent GET confirmed state, labels, milestone, assignees unchanged. Project read-only GraphQL blocked by missing read:project.
- Actual authenticated CLI confirms 6 organization Owners, 6 repository Admins, main effective rules deletion/non_fast_forward only, classic branch protection HTTP 404. Seven old main workflows active versus four files in current integration tree; no workflow dispatched or settings modified.
- 22 remote branch heads restored at identical SHA in prior verified bundle; 21 historical notebooks files exact across source Git blob, mirror and ZIP. Three simulation folders and junction targets inspected. No file deletion, PR closure, branch deletion, Project/permission/main change.

## 2026-12-13 B/E approved actual changes
- d1c4e2b CI run 49114390927: all four jobs passed. Existing rule set 29011117 updated with PR and required status check rules; post-update ruleset and effective main rule GET agree. One approval, stale review dismissal, strict base, four exact successful GitHub Actions check contexts, no bypass actors. Original deletion/non_fast_forward rules preserved. Server default extra approval for unattributed Copilot changes is enabled. No real main push or teammate review performed.
- Approved removal scope: only 21 tracked notebooks/ files. Exact original blob bytes checked against d1c4e2b recovery mirror and source ZIP before removal. Remaining source tree expected 249 tracked paths. Historical refs, tags, original data, team work and prior backups preserved.
- Updated active documentation and file index; governance regression requires absence of notebooks/ in a clean source tree. Original notebook test filenames retained since they now test Python; no additional file removal authorized.

## 2026-12-14 고정 브랜치 운영 기준 — 최신
사용자 정정에 따라 work/member-01~06 고정 브랜치로 운영한다. 기존 tasks 이름공간 기록은 과거 이력이다. 현재 원격 work/member-03 HEAD는 `e46190ec`이며, 과거 독립 커밋 및 관련 이력은 관리자 PC의 비공개 검증 history.bundle에 보존한다. recovery/member-02~04 원격 refs는 578개 Git blob 복원·CRC·SHA256·Git blob ID 검수 후 삭제했으며 재생성하지 않는다. 고정 브랜치는 병합 후 삭제하지 않으며 다음 작업 전 최신 main을 반영한다. 최초 배포의 일시적 리뷰 예외는 종료되었고 일반 PR은 동료 승인 1명과 CI 4개를 요구한다. 실제 팀원 계정·PC·분석 자료 확인은 별도다.


## 2026-12-14 문서 PR·브랜치 현황 재대조 — 최신

- 원격 refs 조회 결과: `main=e46190ec`; `work/member-01`은 PR #47 진행 브랜치; `work/member-02~06=e46190ec`; `docs/onboarding-governance-cleanup`은 PR #48 진행 브랜치; recovery/member-02~04는 원격에 없음.
- PR #47은 최초 40개 문서 변경에 기존 문서 6개(`docs/guides/backup-restore.md`, `data-workspace.md`, `local-release.md`, `single-pc-six-member-validation.md`, `docs/specification/project.md`, `docs/decisions/archive/README.md`)의 최신 변경을 선택 이식해 총 46개 파일을 변경했다. 기준 content head `46824ecd`의 CI run 49247697329는 4/4 성공(각 matrix 124 pytest, 15 Python starters). 이후 QA·착수 체크리스트 정합성만 추가 조정하며 코드·데이터·Project 설정은 바꾸지 않는다.
- PR #48: base main, head docs/onboarding-governance-cleanup, 24개 문서 파일 변경. PR #47과 공통 파일이 많으며 두 브랜치는 분기됨. PR #48은 별도 리뷰·병합 없이 열린 상태로 보존한다.
- 중복 통합 방지: PR #47을 문서 정비의 주 통합 후보로 사용한다. PR #48의 중복 파일을 통째로 병합하지 않았으며, #47에 없던 위 6개 기존 문서만 선택 이식했다. 두 PR을 함께 병합하지 않는다. PR #48 종료·브랜치 삭제는 별도 승인 전 수행하지 않는다.
- recovery 백업: history.bundle의 36 refs와 세 recovery 스냅샷을 독립 복원 검증했다. 총 578개 Git blob의 ZIP CRC·파일 SHA256·Git blob ID 대조 및 git bundle verify·git fsck가 통과했다. 비공개 백업 경로·폴더명·아카이브 체크섬은 관리자 전용 manifest에만 보관하며 공개 저장소에는 기록하지 않는다.
