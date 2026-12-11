# 공통 실행 환경

- 기본 Python: 3.12. 추가 지원: 3.13. 프로젝트 기본값은 `.python-version`의 3.12이며, 설치 스크립트와 CI는 3.12/3.13을 모두 검증한다.
- 기존 Python을 삭제하거나 전역 PATH를 변경하지 않는다. `.venv`가 이미 있으면 자동 삭제·재생성하지 않는다.
- GitHub Desktop, VS Code, Python 3.12 또는 3.13을 준비한 뒤 저장소를 Clone한다.
- Windows: `scripts\setup.bat`; Linux/macOS: `bash scripts/setup.sh`.
- Windows 설치 스크립트는 Python Launcher(`py`), uv가 관리하는 Python(`uv python find`), 일반 설치 경로, PATH 순으로 3.12/3.13을 탐색한다. 자동 탐색이 실패하면 설치된 Python 전체 경로를 인수로 전달한다.
- Linux/macOS 설치 스크립트도 uv 및 일반 설치 경로를 탐색한다. 자동 탐색이 실패하면 설치된 Python 전체 경로를 인수로 전달한다.
- 설치 스크립트는 프로젝트 `.venv`를 만들고 requirements를 설치한 뒤 `pip check`, `ipykernel` 등록, 환경 검사를 수행한다. 전역 Python·PATH는 변경하지 않는다.
- VS Code에서 `.venv` 인터프리터와 `sub_study (.venv)` 커널을 선택한다. 설치 스크립트가 커널을 등록하지 못했다면 `run_all`은 사용 가능한 커널 목록과 재설치 방법을 안내하고 중단한다.
- 검수 순서: `python scripts/check_environment.py` → `python -m ruff check src scripts dashboard tests` → `python -m pytest -q` → `python scripts/run_all.py --mode starter`.
- 파일 기반 CSV와 Python으로 데이터 처리·저장을 수행하며 별도 관계형 데이터베이스 서버는 설치·운영하지 않는다. `.env` 및 인증정보는 로컬에만 보관한다.

## Python 지원 근거 및 제한

- 기존 원격 PR #28의 2026-12-09 CI에서 Windows/Linux × Python 3.12/3.13 네 조합이 성공했다.
- 최신 6인 통합 브랜치 commit `0bddeb333df370864d5f04be206d1914503b2d8b`의 [GitHub Actions run 48750527688](https://github.com/susususupersu/sub_study/actions/runs/48750527688)에서 Windows/Linux × Python 3.12/3.13 네 조합이 모두 성공했다(4/4).
- 최신 [소스 Snapshot run 48754381043](https://github.com/susususupersu/sub_study/actions/runs/48754381043)에서 소스 아카이브, 별도 경로 복원, 설치·테스트, Artifact 업로드가 모두 성공했다.
- Windows Python 3.12.16에서 `scripts/ci_validate.py` 종료 코드 0을 확인했다. pytest 70 passed, Starter Notebook 14/14, Ruff, compileall, pip check, 환경 검사 및 임시 flat/wide 후보 생성·정리 검수가 통과했다.
- 동일 Windows 환경에서 Streamlit 서버 health endpoint HTTP `200` / `ok`를 확인한 뒤 테스트 서버를 종료했다. Dashboard 자동 테스트는 pytest 검수에 포함된다.
- 현재 Windows PC의 Python 3.13 별도 로컬 실행은 확인하지 않았다. Python 3.13은 위 원격 CI에서 검증되었다. 실제 브라우저에서 7개 화면을 육안 검수하는 작업과 나머지 팀원 PC 5대의 clean checkout·교차 실행은 별도 확인이 필요하다.

## 복원

검수된 snapshot ZIP을 별도 폴더에 풀고 setup 및 `run_all`을 실행한다. 기존 폴더·개인 작업·가상환경은 덮어쓰지 않는다. 원본 패키지와 해시를 비교한다.

`run_all.py --mode starter`는 유지관리 대상 14개 초기 Notebook만 실행한다. 개인 작업 중인 Notebook은 해당 Issue의 PR 검수에서 별도로 실행·검토한다.
