# 실행 스크립트 안내

이 저장소의 실행 스크립트는 CSV/Python 기반 운영을 지원한다. SQL, PostgreSQL, 관계형 DB 실행·접속·적재 기능은 포함하지 않는다.

## 공통 환경 및 검수

| 스크립트 | 용도 |
|---|---|
| setup.bat / setup.sh | Python 3.12/3.13 가상환경 구성, requirements 설치, 환경 확인 |
| check_environment.py | Python 버전, 필수 패키지, 한글 폰트 확인 |
| run_all.py --mode starter | 유지관리 대상 Starter Python 스크립트 15개 실행. 실제 데이터 분석을 검증하지 않음 |
| ci_validate.py | 환경·정적 검사·pytest·Starter Python 스크립트 통합 검수 |
| run_dashboard.bat / run_dashboard.sh | 로컬 Streamlit 통합 Dashboard 실행 |
| verify_snapshot.py --output-dir PATH | HEAD raw Git blob ZIP + per-file SHA256; output outside repository; no overwrite |

## CSV/Python 데이터 작업

| 스크립트 | 용도 및 제한 |
|---|---|
| setup_data_workspace.py init | 6개 직무별 원본/매핑 폴더 및 137개 통계표 수집 대장 생성. 기존 파일 덮어쓰기 금지 |
| setup_data_workspace.py status | 로컬 원본·매핑·후보 CSV+JSON 해시 상태를 읽기 전용으로 집계 |
| setup_data_workspace.py refresh --dataset-id ID | 본인 담당 표의 로컬 원본·매핑·후보 상태 및 SHA256만 갱신. 다른 행과 수동 검토 필드 보존. 전체 자료가 한 PC에 있을 때만 --all-local 사용 |
| setup_data_workspace.py mapping-template | 선택한 통계표의 YAML 매핑 초안 생성. 원문 확인 전에는 실행 불가 |
| setup_data_workspace.py inspect | 원본 CSV 헤더·샘플 미리보기. 원본 수정 및 의미 자동 추정 없음 |
| discover_kosis_scope.py / collect_catalog.py | KOSIS 표 목록·메타데이터 후보 탐색. 실제 관측값 수집·승인을 의미하지 않음 |
| build_domain_candidates.py | 공개 웹 목록 137개를 6개 직무 분류 후보로 연결. catalog와 원본 목록은 수정하지 않음 |
| build_kosis_domain_review_register.py | 기존 137개 상세 메타데이터를 직무 분류 후보와 결합한 검토 대장 생성 |
| prepare_data.py | 팀원이 확보한 원본 CSV와 mapping YAML로 비공개 CSV/JSON 후보 생성 |
| import_candidate.py | 명시적 승인 조건을 확인한 후보의 로컬 게시 절차 |
| audit_catalog_completeness.py | 카탈로그 필수 메타데이터 및 승인 준비 상태 점검 |
| backup_restore_csv.py | metadata/reference 및 승인 processed CSV/증거의 로컬 백업·검증·복원. raw/비공개 후보는 기본 제외 |
| simulate_six_member_pc.py | 팀원 PC를 사용할 수 없을 때 단일 Windows PC에서 6개 Clone의 Git 협업 흐름을 로컬 재현. 실제 계정/권한 검증은 아님 |

## 외부 변경이 가능한 관리 스크립트

bootstrap_org_project.py 및 bootstrap_tracking.py는 GitHub Project/Tracking 구성을 변경할 수 있다. 별도 사용자 승인이 없는 한 실행하지 않는다. Project #1은 현재 읽기 전용 확인 대상이다.

## 실행 원칙

- 저장소 루트에서 명령을 실행하고, 기존 .venv·원본·팀원 작업을 덮어쓰지 않는다.
- 실제 KOSIS 원본 수집·파일 적재·분석은 팀원이 수행한다.
- 실제 관측값이 없으면 분석 결과나 Dashboard KPI를 생성하지 않는다.
- 모든 후보는 사람이 검토하고 원문 정의·모집단·단위·권리 확인 후 승인해야 한다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
