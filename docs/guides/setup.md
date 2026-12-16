# 공통 실행환경

## 기준

- Python 3.13.8
- VS Code + Python 확장
- CSV + Python
- Git/GitHub
- Streamlit

Jupyter, SQL/PostgreSQL, Ollama/공통 로컬 AI는 사용하지 않습니다.

## Windows 설치

저장소 루트에서 실행합니다.

\`\`\`powershell
.\\scripts\\setup.bat
.\\.venv\\Scripts\\python.exe scripts\\check_environment.py
\`\`\`

## Linux/macOS 설치

\`\`\`bash
bash scripts/setup.sh
.venv/bin/python scripts/check_environment.py
\`\`\`

VS Code의 Python 인터프리터를 저장소 .venv로 선택합니다.

## 수동 실행 확인

- scripts/check_environment.py: Python 3.13.8과 필수 패키지 확인
- scripts/setup_data_workspace.py status: 데이터 폴더·메타데이터 현황
- scripts/run_all.py --mode starter: 공통 시작 파일을 직접 실행

2026-12-16 결정으로 pytest·Ruff·tests/·CI는 제거합니다. 현재는 자동 테스트를 실행하지 않습니다. 필요해지는 시점에 새 기준으로 다시 설계합니다.

기존 .venv가 Python 3.13.8이 아니면 설치 스크립트가 자동 삭제·덮어쓰기하지 않습니다. 기존 환경을 보존하고 관리자에게 문의하세요.

현재 .python-version과 requirements 파일은 저장소 루트에 있습니다. environment 폴더로 이동하는 변경은 별도 결정 전까지 하지 않습니다.
