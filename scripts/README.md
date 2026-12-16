# 실행 스크립트

| 명령 | 용도 |
|---|---|
| `scripts/setup.bat` / `bash scripts/setup.sh` | Python 3.13.8 환경 설치 |
| `.\.venv\Scripts\python.exe scripts/check_environment.py` | Python·필수 패키지 확인 |
| `.\.venv\Scripts\python.exe scripts/setup_data_workspace.py init` | 6개 직무 데이터 폴더와 빈 메타데이터 양식 준비 |
| `.\.venv\Scripts\python.exe scripts/setup_data_workspace.py status` | 원본·정제 CSV와 메타데이터 기록 수 확인 |
| `.\.venv\Scripts\python.exe scripts/convert_csv.py --input ... --output ...` | CSV 인코딩 확인 및 UTF-8 변환 |
| `.\.venv\Scripts\python.exe scripts/run_all.py --mode starter` | 시작용 Python 파일 실행 확인 |
| `.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py` | Dashboard 실행 |

기존 KOSIS API 자동 목록 수집, 137개 표 자동 분류, 복잡한 승인 대장, 백업·복원, 6-PC 시뮬레이션은 기본 업무 흐름에서 제외합니다. 관련 구형 파일은 구조 검토가 끝날 때까지 보존되어 있을 수 있으나 신규 팀원은 실행하지 않습니다.


## Retired entry points — 실행하지 않음

아래 스크립트는 과거 자동 수집·승인 대장·백업·6-PC 시뮬레이션의 진입점이었습니다. 현재 기본 작업 흐름에서 제외했으며 파일은 혼동 방지를 위한 종료 안내만 남깁니다. 과거 구현은 Git 이력에 보존되어 있습니다.

- KOSIS 자동 탐색·수집: `collect_catalog.py`, `discover_kosis_scope.py`
- 137개 자동 분류·승인 대장: `build_domain_candidates.py`, `build_kosis_domain_review_register.py`, `audit_catalog_completeness.py`, `import_candidate.py`
- 후보 증거 파이프라인: `prepare_data.py`
- 백업·스냅샷: `backup_restore_csv.py`, `verify_snapshot.py` (별도 백업 프로젝트)
- 6-PC 가상 시뮬레이션: `simulate_six_member_pc.py`

새 팀원은 위 파일을 실행하지 말고 이 문서의 활성 스크립트만 사용합니다.
