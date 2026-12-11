# Clean Start v3.4 — 2026-12-11

## 사용자 승인
2026-12-11 사용자는 GitHub 원격 저장소 수정 권한을 부여하고, 전날 실험 목적으로 추가된 임시 테스트 자료는 정리해도 된다고 승인했다.

## 작업 범위
- `main`에서 분기한 전용 작업 브랜치에서 6인 직무 체계의 활성 소스 정리.
- 임시 합성 데이터 Notebook 및 Dashboard 데모 제거.
- 자동화 테스트의 입력값은 테스트 코드 내부 또는 `.work` 임시 디렉터리에서 생성하고 실행 후 정리.
- 기존 팀원 연습 파일, 구형 5인·SQL/PostgreSQL 운영 파일은 활성 트리에서 제거하되, 커밋 이력은 보존. 2026-12-10 최신 결정에 따라 SQL/PostgreSQL 운영·학습·적재 체계는 재도입하지 않는다.
- 기존 팀원 개인 기여는 기존 Git 커밋·브랜치 이력과 사용자 PC의 검증된 Git bundle 백업에 보존하며 활성 분석 코드로 오인하지 않는다. 별도 `TEAM_CONTRIBUTIONS_ARCHIVE.zip`은 이 SOURCE_TEAM 패키지에 포함되어 있지 않다. 과거 경로 탐색은 [역사 기록 색인](archive/README.md)을 이용한다.

## 유지 대상
- Python 자동화 테스트 코드와 CI.
- KOSIS 137개 통계표 후보 목록 및 공식 출처 메타데이터. 이는 관측 데이터가 아니며 모두 검수 대기 상태다.
- `data/metadata/kosis_web_inventory_partial.csv` 등 과거 조사 증거는 출처·시점이 있는 메타데이터 이력으로 유지한다.
- 테스트는 합성값을 코드·임시 파일에서 사용하되, 합성 데이터 CSV/Notebook/Dashboard 데모를 사용자 작업 공간에 두지 않는다.

## 원격 Git 경계
- 허용: clean-start 작업 브랜치 생성, 브랜치 내 파일 수정·삭제·추가, 커밋·push, PR 생성 및 CI 확인.
- 불허: main 직접 push, force push, reset/rebase로 원격 이력 재작성, 기존 팀원·복구 브랜치 삭제, 기존 PR 임의 병합·닫기, 권한·Project·Release 변경.
- 기존 Issue #23은 closed/completed QA 이력으로 유지한다. Project 카드가 남아 있으면 Issue 이력은 유지하고 Project item만 제거할 수 있다.
- 실제 KOSIS 수집·적재·분석은 팀원이 수행한다.

## 검수 기준
- `python -m pytest -q`, `python -m compileall`, Bash 문법 검사.
- 14개 Notebook 전체 clean execution.
- Dashboard 7개 화면에서 미승인 수치/합성 데모가 노출되지 않는지 검수.
- `.work` 임시 파일의 정상 정리 및 원본 CSV 불변 확인.
- Git diff에서 기존 팀원 코드가 제거되는 경우 그 원본이 history 또는 인수인계 아카이브에 보존되는지 확인.


## 패키지 무결성 및 검수 메모
- SOURCE_TEAM v3.4 원본 ZIP SHA256: `1e201ab9d6ec03892ca97fac6862e1ec9e57d6c64d6e9d0385ca0be6556fcd46` (212개 파일).
- v3.4.2는 역사 기록 permalink 색인 및 검수 문구를 보완한 213개 파일 패키지다. 개별 파일 SHA256은 배포 manifest로, 소스 ZIP SHA256은 외부 checksum sidecar로 검증한다. 소스 내부 문서에는 자기 자신의 아카이브 해시를 기록하지 않는다.
- v3.4.2 ZIP CRC 검사 통과, manifest 파일 경로 213개와 일치.
- `pytest`: 64 passed / 3 skipped. Skip 3건은 검수 컨테이너에 Streamlit이 없어 발생했으며, Dashboard UI 통과로 계산하지 않는다.
- `compileall` 및 Bash 문법 검사 통과. 내부 Markdown 링크 누락 0건.
- 14개 starter Notebook JSON 검증 및 개별 실행 통과. 통합 `run_all.py` 프로세스의 정상 종료는 격리 런타임의 커널 정리 문제로 별도 미확인.
- Dashboard 실제 UI, Windows v3.4 설치, 실제 6인 PC 실행은 미완료.
- `data/original/` 및 `data/processed/`에는 안내 README만 포함한다. 137개 catalog 및 KOSIS 목록은 관측값이 아닌 메타데이터 후보다.

## 2026-12-12 후속 결정 — Python-only 실행환경으로 대체

이 문서의 2026-12-11 검수 기준 중 Notebook 14개 실행 항목은 당시 환경의 역사적 검수 기준이다. 2026-12-12 사용자 결정에 따라 현재 공통·개인 실행환경에서는 Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI를 제외한다. 기존 `notebooks/` 파일은 역사적 원본으로 보존하되 실행하지 않는다. 현재 실행·회귀 검수는 `analysis/` 아래 Python 스크립트 15개와 Python 3.12/3.13 기반 CI를 기준으로 한다. 기존 검수 기록과 Git 이력은 삭제하거나 재작성하지 않는다.
