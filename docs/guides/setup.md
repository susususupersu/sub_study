# 공통 실행 환경
초기 후보 Python 3.12 (팀원 OS 및 호환성 시험 후 정확한 패치 버전 확정). 기존 Python 삭제/전역 설치 금지.
1. GitHub Desktop, VS Code, Python 3.12, PostgreSQL(16 계열 후보), DBeaver를 공식 사이트에서 설치.
2. 저장소 Clone, 루트에서 Windows scripts\setup.bat 또는 bash scripts/setup.sh 실행. Windows에서 3.12 미탐색 시 설치 경로 확인; Mac/Linux python3.12 필요.
3. VS Code Python/Jupyter 확장 설치, .venv 인터프리터 및 커널 선택. 터미널 활성화 오류 시 Windows .venv\Scripts\python.exe, macOS/Linux .venv/bin/python 직접 호출.
4. Python 환경 검사, pytest, 00_environment 노트북 Restart & Run All.
5. DB는 별도 [가이드](database.md). .env는 로컬에서만 복사/작성. 비밀번호 Git 금지.
6. 환경 증빙을 Issue에 기록: OS, python --version, pip check, 커널, 폰트, 테스트 결과. 개인정보/절대경로/비밀번호 제외.
설치 링크: https://www.python.org/downloads/ , https://code.visualstudio.com/ , https://desktop.github.com/ , https://www.postgresql.org/download/ , https://dbeaver.io/download/

