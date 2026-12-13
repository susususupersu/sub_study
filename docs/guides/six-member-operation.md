# 6인 공동개발 운영설명서

## 회사 직무 기반 팀 구조

| 팀원 | 담당 직무 | 분석 범위 | 내부 코드 |
|---|---|---|---|
| 01 | 경영기획 | 기업구조·기업 현황·규모·유형 | `structure` |
| 02 | 경영관리 | 경영활동·운영 현황·경영성과 | `management` |
| 03 | 인사 | 고용·인력·인재·조직 구성 | `employment` |
| 04 | 전략기획 | 투자·혁신·연구개발·신사업 | `innovation` |
| 05 | 마케팅 | 시장·성장·시장 진출·경쟁력 | `market` |
| 06 | 재무·회계·총무 | 재무구조·회계·자금·일반관리 | `finance` |

`config/team.json`이 직무명·분석범위·내부 코드·Python 스크립트 경로의 단일 기준이다. 실제 계정은 팀이 배정한다.

## 첫 실행
1. clean-start PR이 main에 반영된 뒤 GitHub Desktop에서 저장소 Clone한다. PR 검토 중에는 전용 작업 브랜치에서만 검수한다.
2. VS Code로 루트를 열고 Windows는 `scripts/setup.bat`, Linux는 `bash scripts/setup.sh` 실행. Python 3.12를 기본으로 하고 3.13도 지원한다.
3. `.venv` Python 인터프리터 선택. `scripts/check_environment.py`와 `python -m pytest` 실행.
4. `analysis/00_environment.py`로 환경만 확인한 뒤 본인 `analysis/members/member_XX`와 담당 직무 Python 스크립트에서 작업한다. 공통 실습 데이터는 저장소에 두지 않는다.
5. `config/team.json`의 개인 `branch_prefix` 값과 일치하는 고정 브랜치 `work/member-XX`를 checkout하고 최신 main을 병합한다. 브랜치를 새로 만들거나 하위 이름을 붙이지 않는다. 직무별 Python 스크립트은 Issue별 단일 작성자만 수정하고, 공통 `src` 변경은 별도 Issue/PR로 분리한다.
6. `scripts/run_dashboard.bat` 또는 `bash scripts/run_dashboard.sh` 실행. 통합 첫 화면과 6개 직무 페이지를 확인한다. 승인 데이터가 없으면 실제 수치가 표시되지 않는 것이 정상이다.

## 데이터 흐름
KOSIS 원문 → catalog 메타데이터·권리 검수 → `.work/candidates` → 표준화·해시·동료 검수 → 승인 CSV → Python 스크립트 및 Dashboard. 원본은 불변이며 비공개 자료는 공개 Git에 올리지 않는다. 병합은 `merge_registry.csv`의 일치하는 승인 행이 있을 때만 수행한다.

관측값의 `table_id`는 KOSIS 원래 통계표 ID이며, 관리대장의 `dataset_id`는 `org_id:table_id` 형식의 표준 식별자다. 두 ID를 혼용하지 않는다. CSV/Python 자료 백업·복원은 docs/guides/backup-restore.md를 따른다.

## Git/AI
Issue → 본인 `work/member-XX` → 최신 main 반영 → 작업 → 로컬 테스트 → PR → 다른 팀원 리뷰 → CI → 승인 후 병합 → 고정 브랜치 유지 및 최신 main 반영. 현재 승인된 clean-start 작업은 별도 작업 브랜치에서만 반영한다. main 직접 push와 이력 재작성은 금지한다. 팀원 ID 및 Review owner는 실제 담당자와 다른 사람으로 기록한다. AI는 `ai/skill-index.md`의 15개 스킬 중 필요한 것만 읽고 결과·오류·사람 검수 증빙을 남긴다.

## Projects
`python scripts/bootstrap_tracking.py --dry-run` 및 `python scripts/bootstrap_org_project.py`는 로컬 계획만 확인하며, 이 스크립트 실행만으로 원격 Issue나 Project가 자동 변경되지는 않는다. 6인 × 4종 개인별 업무 제안 24개는 중복 여부를 검토할 초안이며, 별도 승인 전에는 신규 Issue로 생성하지 않는다. 2026-12-11 승인 범위에서 기존 Issue #7, #8, #9, #11~#20과 신규 #45는 별도 정비되었다. Organization Project #1의 View·Field·Workflow·카드는 이번 승인 범위에 포함되지 않아 변경하지 않았다. 2026-12-09 UI에서 5개 View·8개 사용자 정의 필드·6개 Status가 관측되었으나, 개별 Workflow·View 필터·권한은 최신 재검수가 남아 있다.

## 오류 대응
설치 실패는 기존 `.venv`를 삭제하지 말고 로그와 Python 경로를 확인한다. Python 스크립트 충돌은 담당자와 Python 코드 변경 단위로 비교 후 재실행한다. 데이터 권리·해시·병합 승인 충돌은 조회를 중지하고 증거를 검수한다. 직접 main push 및 force push 금지.

## 완료 기준
6인 협업 검증 증거(실제 PC별 검수가 가능하면 우선, 불가능하면 단일 PC 시뮬레이션과 제한사항 기록), 구성원별 분석 질문·모듈·PR·리뷰·기여 증빙, 팀원이 수행한 실제 데이터 수집·파일 적재·분석, 통합 Dashboard, 보고·발표, 최종 Release 승인. 단일 PC 시뮬레이션은 실제 GitHub 계정 권한과 사람의 동료 리뷰를 대체하지 않는다.

팀 회의에서 계정 배정이 끝나면 config/team.json의 6개 assignee를 실제 GitHub 계정으로 입력하고 assignment_status를 confirmed로 변경한다. 실제 배정 전에는 null을 유지한다. 자동 검수는 확정된 계정도 허용한다.


## 단일 PC 사전 검증과 실제 팀 운영의 구분
- 실제 팀 운영은 각 팀원이 자신의 PC와 GitHub 계정으로 수행한다.
- 팀원 PC를 사용할 수 없는 경우 scripts/simulate_six_member_pc.py로 단일 Windows PC 안에 6개 독립 Clone·가상 Git identity·로컬 branch/push/merge를 재현한다. Python 3.12/3.13 공통 가상환경 2개를 각 3개 Clone에 Junction 연결하며, 이는 실제 팀원별 독립 환경을 의미하지 않는다.
- 이 시뮬레이션은 실제 사용자 계정 권한, 다른 PC의 환경 차이, 네트워크 부하, 실제 사람의 동료 리뷰를 검증하지 않는다.
- 실행·결과·제한사항은 docs/guides/single-pc-six-member-validation.md를 따른다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
