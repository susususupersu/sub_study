# 공통 실행환경

## 기준
- Python **3.13.8**만 사용합니다.
- VS Code + Python 확장
- CSV + Python
- Git/GitHub
- Streamlit

Jupyter, SQL/PostgreSQL, Ollama/공통 로컬 AI는 필요하지 않습니다.

## Windows 설치
저장소 루트에서 실행합니다.

```powershell
.\scripts\setup.bat
```

## Linux/macOS 설치
```bash
bash scripts/setup.sh
```

VS Code의 Python 인터프리터를 저장소의 `.venv`로 선택합니다.

## 확인
```powershell
.\.venv\Scripts\python.exe scripts\check_environment.py
.\.venv\Scripts\python.exe -m ruff check src scripts dashboard analysis tests
.\.venv\Scripts\python.exe -m pytest -q
```

기존 `.venv`가 Python 3.13.8이 아니면 설치 스크립트가 중단합니다. 자동 삭제·덮어쓰기는 하지 않습니다.
