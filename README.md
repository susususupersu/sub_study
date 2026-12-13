# sub_study — 공동개발 환경
6인 / 4주 / KOSIS 중견기업 통계 후보 137개. 실제 데이터 미검수.
원본 및 권리 검수 후 Git 기반 CSV/Python 사용. SQL 언어·쿼리·학습과 PostgreSQL/관계형 DB 운영은 전면 제외.
## 시작하기
**[팀원 통합 사용 설명서](docs/team-manual.md)** · [전체 파일 색인](docs/repository-file-index.md) · [관리자 정리 체크리스트](docs/guides/clean-start-checklist.md)
[팀원 첫날 시작](docs/start-here.md) · [첫 회의 체크리스트](docs/guides/first-meeting.md) · [Git 협업 가이드](docs/guides/git-workflow.md)
**2026-12-13 최초 통합 완료:** 이제 main을 Clone 또는 Fetch/Pull하여 시작합니다. 기존 개인 변경사항은 먼저 보존하세요. [최초 통합 검수 기록](https://github.com/susususupersu/sub_study/pull/44). 이후 모든 PR은 일반 동료 승인·CI 규칙을 따릅니다.

## 실행
Windows: scripts/setup.bat; Linux: bash scripts/setup.sh
가상환경에서 python scripts/setup_data_workspace.py init 및 python scripts/setup_data_workspace.py status로 6개 직무 데이터 작업대를 준비·확인합니다.
그 다음 python scripts/check_environment.py, python -m ruff check src scripts dashboard analysis tests, python -m pytest -q, python scripts/run_all.py --mode starter를 실행합니다.
Dashboard: python -m streamlit run dashboard/app.py
## 6인 직무
경영기획 · 경영관리 · 인사 · 전략기획 · 마케팅 · 재무·회계·총무. 상세 분석 범위와 내부 코드는 [직무 매핑](docs/specification/domain-proposal.md) 참조.

## 구조
data/original 직무별 원본(로컬 전용), data/reference 직무별 YAML 매핑, data/processed 승인 데이터, data/metadata 관리대장 및 137개 수집 대장, .work/candidates 비공개 후보.
src 공통 데이터·승인·분류·백업 모듈, analysis 6개 회사 직무별 분석, dashboard 통합 1+직무별 6페이지, outputs 직무별 산출물, portfolio 기여 기록.
승인된 데이터만 공개. 후보 CSV 및 JSON 생성 후 사람이 검수하고 manifest를 등록한다.
작업 브랜치의 변경·push·PR은 승인 범위 내에서만 진행한다. main 병합, Project/권한 변경, Release는 별도 승인 대상이며 기존 PR/브랜치를 보존한다.

[6인 운영설명서](docs/guides/six-member-operation.md) · [6개 직무 데이터 셋업](docs/guides/data-workspace.md) · [CSV 백업·복원](docs/guides/backup-restore.md) · [KOSIS 137개 직무 분류 후보](docs/guides/kosis-domain-classification.md) · [Project 운영 현황](docs/guides/project-board.md) · [KOSIS 137개 직무 분류 검토 대장](docs/guides/kosis-domain-review-register.md) · [직무 매핑](docs/specification/domain-proposal.md) · [저장소 구조](docs/repository-map.md) · [코드 읽기](docs/code-reading-guide.md) · [검수 대장](docs/qa.md)

## 테스트·데이터 정리 원칙
실제 통계값은 아직 적재되지 않았습니다. 합성 데모 Python 스크립트과 Dashboard 샘플은 제거했습니다. 자동화 테스트의 최소 입력은 코드 내부 또는 `.work` 임시 폴더에서만 생성하고 실행 후 정리합니다. KOSIS 137개 목록은 관측값이 아닌 메타데이터 후보이며 모두 검수 대기입니다.

[역사 기록 색인](docs/decisions/archive/README.md) · [Clean-start 결정 및 검수](docs/decisions/2026-12-11-clean-start-v3.4.md)


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
