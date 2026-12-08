# 공통 실행 환경
초기 후보 Python 3.12 (팀원 OS 및 호환성 시험 후 정확한 패치 버전 확정). 기존 Python 삭제/전역 설치 금지.
1. GitHub Desktop, VS Code, Python 3.12, PostgreSQL(16 계열 후보), DBeaver를 공식 사이트에서 설치.
2. 저장소 Clone, 루트에서 Windows scripts\setup.bat 또는 bash scripts/setup.sh 실행. Windows에서 3.12 미탐색 시 설치 경로 확인; Mac/Linux python3.12 필요.
3. VS Code Python/Jupyter 확장 설치, .venv 인터프리터 및 커널 선택. 터미널 활성화 오류 시 Windows .venv\Scripts\python.exe, macOS/Linux .venv/bin/python 직접 호출.
4. Python 환경 검사, pytest, 00_environment 노트북 Restart & Run All.
5. DB는 별도 [가이드](database.md). .env는 로컬에서만 복사/작성. 비밀번호 Git 금지.
6. 환경 증빙을 Issue에 기록: OS, python --version, pip check, 커널, 폰트, 테스트 결과. 개인정보/절대경로/비밀번호 제외.
설치 링크: https://www.python.org/downloads/ , https://code.visualstudio.com/ , https://desktop.github.com/ , https://www.postgresql.org/download/ , https://dbeaver.io/download/


## Windows Python 인식 문제 및 복구
설치되어 있는 Python과 터미널 PATH는 서로 다를 수 있다. Microsoft Store 실행 별칭이 실제 인터프리터로 인식될 수 있으므로 단순히 python 명령이 존재한다고 설치 성공으로 판단하지 않는다.
setup.bat은 유효한 프로젝트 .venv를 재사용하고, 새 환경은 py Launcher, 일반 설치 경로, PATH 순으로 Python 3.12를 검증한다. WindowsApps 별칭은 제외한다. VS Code의 Python: Select Interpreter에서 실제 Python 3.12 실행 파일 경로를 확인한 후 아래처럼 직접 지정할 수 있다.
```bat
scripts\setup.bat "C:\path\to\python.exe"
```
위 경로는 예시이며 실제 개인 경로를 사용한다. 기존 Python 3.13 등은 삭제하지 않는다. Python 3.12가 없다면 설치 여부는 사용자가 결정한다. 기존 .venv가 깨졌거나 버전이 다르면 자동 삭제하지 않고 중단한다. 개인 작업을 보존한 상태에서 별도 이름으로 이동한 후 다시 실행한다. 환경변수/PATH 자동 수정 없음. 실행 후 VS Code에서 sub_study (.venv) 또는 .venv 커널 선택.
