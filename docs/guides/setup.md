# 공통 Python 실행환경 가이드

> 이 문서는 Python 설치·실행·검수만 다룹니다. 팀원 첫 착수 순서는 [첫날 시작](../start-here.md)을 따릅니다.

[시각적 착수 흐름](../visuals/README.md) · [첫날 시작](../start-here.md)

## 1. 지원 환경

- Python 3.13.8: 유일한 공통 표준 버전(패치 버전까지 고정)
- IDE: VS Code + Python 확장
- 데이터: CSV + Python
- Dashboard: Streamlit
- Jupyter/Notebook/커널, SQL/PostgreSQL, Ollama/공통 로컬 AI는 사용하지 않습니다.

설치 스크립트는 저장소 안의 `.venv`에 Python 3.13.8 의존성을 설치하고 `pip check`를 수행합니다. 전역 PATH, 기존 Python 설치, 기존 `.venv`를 자동 삭제·변경하지 않습니다.

기존 `.venv`가 Python 3.12 등 다른 버전이면 설치 스크립트는 이를 덮어쓰지 않고 중단합니다. 기존 폴더를 `.venv-py312-backup`처럼 이름을 바꿔 보존한 뒤 다시 설치하고, 새 환경 검수 완료 전에는 백업을 삭제하지 마세요.

## 2. 설치

Windows PowerShell, 저장소 루트:

```powershell
uv python find 3.13.8  # 설치된 정확한 버전 경로 확인
.\scripts\setup.bat
```

Linux/macOS:

```bash
uv python find 3.13.8  # 설치된 정확한 버전 경로 확인
bash scripts/setup.sh
```

VS Code에서 Python 인터프리터를 저장소의 `.venv`로 선택합니다. PowerShell 실행 정책을 변경하지 말고 아래처럼 가상환경 Python을 직접 호출할 수 있습니다.

## 3. 검수 명령

Windows:

```powershell
.\.venv\Scripts\python.exe scripts\check_environment.py
.\.venv\Scripts\python.exe -m ruff check src scripts dashboard analysis tests
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts\run_all.py --mode starter
```

Linux/macOS:

```bash
.venv/bin/python scripts/check_environment.py
.venv/bin/python -m ruff check src scripts dashboard analysis tests
.venv/bin/python -m pytest -q
.venv/bin/python scripts/run_all.py --mode starter
```

- Ruff는 정적 검사, pytest는 회귀 테스트, Starter는 유지관리 대상 Python 시작 스크립트 15개를 확인합니다.
- 실제 KOSIS 통계의 정의·모집단·권리 적합성이나 팀원의 실제 분석 결과를 대신 검증하지 않습니다.
- 실패 시 명령·오류 전문·Python 버전·현재 브랜치를 기록합니다. 테스트를 통과시키기 위해 검수 조건을 임의로 완화하지 않습니다.

## 4. Dashboard 실행

Windows:

```powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

Linux/macOS:

```bash
.venv/bin/python -m streamlit run dashboard/app.py
```

통합 홈과 직무별 6개 페이지를 확인합니다. 승인된 데이터가 없으면 실제 KPI가 표시되지 않는 것이 정상입니다. 본인이 실행한 서버는 `Ctrl+C`로 종료합니다.

## 5. 데이터 작업대 준비

최초 1회:

```bash
python scripts/setup_data_workspace.py init
```

이후 상태 확인:

```bash
python scripts/setup_data_workspace.py status
```

원본 CSV 수집·매핑·표준화·승인 절차는 [6개 직무 데이터 셋업](data-workspace.md)과 [데이터 처리·승인 흐름](data-processing.md)을 따릅니다.

## 6. 오류·복구 원칙

- 기존 `.venv`, 원본 CSV, 개인 작업 폴더를 먼저 삭제하지 않습니다.
- Python 경로와 버전을 확인한 뒤 오류를 재현합니다.
- 공유 환경을 임의로 변경하지 말고 팀에 장애와 해결 방법을 기록합니다.
- 과거 Notebook 실행 결과는 [QA 대장](../qa.md)의 날짜별 역사 기록에만 남아 있으며 현재 실행·검수 요구사항이 아닙니다.
