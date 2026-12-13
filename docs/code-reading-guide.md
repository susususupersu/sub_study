# 초보자용 코드 읽기 순서

1. `config/team.json`: 6인 직무명, 분석 범위, 내부 코드, 페이지 경로를 확인한다.
2. `src/team.py`: 팀 설정을 검증하고 직무명과 내부 코드를 연결한다.
3. `dashboard/components/overview.py`: 팀 설정을 읽어 6개 직무 페이지와 승인 KPI를 만든다.
4. `src/data.py`: 원본 구조를 명시적으로 표준화하고, merge_registry 승인 없이 병합하지 않는다.
5. `src/repository.py`: 후보 CSV/증거의 해시, catalog 승인, manifest를 확인한 뒤 읽기 전용 조회한다.
6. `scripts/prepare_data.py`: mapping에 따라 후보 CSV+JSON을 생성한다. 원본을 수정하지 않는다.
7. `src/domain_assignment.py`와 `scripts/build_domain_candidates.py`: 137개 KOSIS 표를 6개 직무 분류 후보로 연결한다. 원본 inventory/catalog를 수정하지 않고 후보 상태를 유지한다.
8. `src/backup_restore.py`와 `scripts/backup_restore_csv.py`: 승인된 CSV·메타데이터를 로컬 백업·검증·복원한다. raw 원본과 비공개 후보는 기본 제외한다.
9. `scripts/ci_validate.py`: pip check, 환경 검사, pytest, Python 스크립트 starter, 구문 검사, 합성 후보 생성/정리를 수행한다.
10. `dashboard/app.py`: 통합 현황과 직무별 페이지를 표시한다. 승인 자료가 없으면 실제 수치를 표시하지 않는다.

실제 KOSIS 데이터를 수집하거나 분석하는 것은 이 코드 읽기 실습의 범위가 아니다. 실제 자료는 담당 팀원이 별도 검수 절차로 처리한다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
