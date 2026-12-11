# 공통 실행 환경

- 기본 Python: 3.12. 추가 지원: 3.13. 프로젝트 기본값은 `.python-version`의 3.12이며, 설치 스크립트와 CI는 3.12/3.13을 모두 검증하도록 구성한다.
- 기존 Python을 삭제하거나 전역 PATH를 변경하지 않는다. `.venv`가 이미 있으면 자동 삭제·재생성하지 않는다.
- GitHub Desktop, VS Code, Python 3.12 또는 3.13을 설치한 뒤 저장소 Clone.
- Windows: `scripts\setup.bat`; Linux/macOS: `bash scripts/setup.sh`. 자동 탐색이 실패하면 설치된 Python 전체 경로를 인수로 전달한다.
- VS Code에서 `.venv` 인터프리터와 `sub_study (.venv)` 커널을 선택한다. 설치 스크립트가 커널을 등록하지 못했다면 `python scripts/run_all.py`는 사용 가능한 커널 목록과 재설치 방법을 안내하고 중단한다.
- `python scripts/check_environment.py`, `python -m pytest -q`, `python scripts/run_all.py --mode starter` 순서로 확인한다.
- SQL 서버는 필요하지 않다. `.env` 및 인증정보는 로컬에만 보관한다.

## Python 지원 근거 및 제한

원격 PR #28의 2026-12-09 CI 기록에서 Windows/Linux × Python 3.12/3.13 네 조합이 성공한 것을 확인했다. 해당 검증은 기존 원격 브랜치의 CI 결과이며, 현재 6인 SOURCE_TEAM의 실제 6개 PC 검증을 대체하지 않는다. 현재 로컬 실행 환경에서 Streamlit이 설치되어 있지 않아 UI 테스트는 별도 미검증이다.

## 복원

검수된 snapshot ZIP을 별도 폴더에 풀고 setup 및 `run_all`을 실행한다. 기존 폴더·개인 작업·가상환경은 덮어쓰지 않는다. 원본 패키지와 해시를 비교한다.

`run_all.py --mode starter`는 유지관리 대상 14개 초기 Notebook만 실행한다. 개인 작업 중인 Notebook은 해당 Issue의 PR 검수에서 별도로 실행·검토한다.
