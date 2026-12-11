# 초보자용 코드 읽기 순서

1. `config/team.json`: 6인 직무명, 분석 범위, 내부 코드, 페이지 경로를 확인한다.
2. `src/team.py`: 팀 설정을 검증하고 직무명과 내부 코드를 연결한다.
3. `dashboard/components/overview.py`: 팀 설정을 읽어 6개 직무 페이지와 승인 KPI를 만든다.
4. `src/data.py`: 원본 구조를 명시적으로 표준화하고, merge_registry 승인 없이 병합하지 않는다.
5. `src/repository.py`: 후보 CSV/증거의 해시, catalog 승인, manifest를 확인한 뒤 읽기 전용 조회한다.
6. `scripts/prepare_data.py`: mapping에 따라 후보 CSV+JSON을 생성한다. 원본을 수정하지 않는다.
7. `src/domain_assignment.py`와 `scripts/build_domain_candidates.py`: 137개 KOSIS 표를 6개 직무 분류 후보로 연결한다. 원본 inventory/catalog를 수정하지 않고 후보 상태를 유지한다.
8. `src/backup_restore.py`와 `scripts/backup_restore_csv.py`: 승인된 CSV·메타데이터를 로컬 백업·검증·복원한다. raw 원본과 비공개 후보는 기본 제외한다.
9. `scripts/ci_validate.py`: pip check, 환경 검사, pytest, Notebook starter, 구문 검사, 합성 후보 생성/정리를 수행한다.
10. `dashboard/app.py`: 통합 현황과 직무별 페이지를 표시한다. 승인 자료가 없으면 실제 수치를 표시하지 않는다.

실제 KOSIS 데이터를 수집하거나 분석하는 것은 이 코드 읽기 실습의 범위가 아니다. 실제 자료는 담당 팀원이 별도 검수 절차로 처리한다.
