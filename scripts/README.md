# 실행 스크립트

## 일반 팀원이 자주 쓰는 명령

| 명령 | 용도 |
|---|---|
| `scripts/setup.bat` / `bash scripts/setup.sh` | Python 3.13.8 환경 설치 |
| `.\\.venv\\Scripts\\python.exe scripts/check_environment.py` | Python·필수 패키지 확인 |
| `.\\.venv\\Scripts\\python.exe scripts/setup_data_workspace.py init` | 6개 직무 데이터 폴더와 빈 메타데이터 양식 준비 |
| `.\\.venv\\Scripts\\python.exe scripts/setup_data_workspace.py status` | 원본·정제 CSV와 메타데이터 기록 수 확인 |
| `.\\.venv\\Scripts\\python.exe scripts/convert_csv.py --input ... --output ...` | CSV 인코딩 확인 및 UTF-8 변환 |
| `.\\.venv\\Scripts\\python.exe scripts/run_all.py --mode starter` | 공통 시작 파일 9개 실행 확인 |
| `.\\.venv\\Scripts\\python.exe -m streamlit run dashboard/app.py` | Dashboard 실행 |

## 관리자·선택형 스크립트

- `team_plan.py`: `config/team.json`의 6인 설정과 제안 업무를 로컬에서 출력합니다.
- `bootstrap_tracking.py`: GitHub Milestone·Issue·Label 계획을 출력합니다.
- `bootstrap_org_project.py`: 조직 GitHub Project 설정 도구입니다. 기본 실행은 계획 출력, `--check`는 읽기 전용, `--apply`는 GitHub에 실제 변경을 수행하므로 별도 승인 없이 실행하지 않습니다.

## 종료된 구형 진입점 — 실행하지 않음

기존 KOSIS API 자동 목록 수집, 137개 표 자동 분류, 복잡한 승인 대장, 백업·복원, 6-PC 시뮬레이션은 기본 업무 흐름에서 제외합니다. 파일은 Git 이력과 구조 검토를 위해 보존되어 있을 수 있습니다.

- KOSIS 자동 탐색·수집: `collect_catalog.py`, `discover_kosis_scope.py`
- 후보 분류·승인 대장: `build_domain_candidates.py`, `build_kosis_domain_review_register.py`, `audit_catalog_completeness.py`, `import_candidate.py`
- 과거 후보 처리: `prepare_data.py`
- 백업·스냅샷: `backup_restore_csv.py`, `verify_snapshot.py` (별도 백업 프로젝트)
- 6-PC 가상 시뮬레이션: `simulate_six_member_pc.py`

새 팀원은 종료된 파일을 실행하지 말고 위의 일반 명령만 사용합니다.
