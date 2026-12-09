# 공통 실행 환경

지원 Python: 3.12 및 3.13. Python 3.12를 기본 기준으로 유지하며 3.13은 Windows/Linux CI 호환성 검증 대상으로 함께 지원한다. 정확한 패치 버전은 CI 및 5인 실제 PC 검수 후 고정한다. 기존 Python 삭제/전역 설치 금지.

1. GitHub Desktop, VS Code, Python 3.12 또는 3.13, PostgreSQL(16 계열 후보), DBeaver를 공식 사이트에서 설치.
2. 저장소 Clone 후 루트에서 Windows `scripts\setup.bat` 또는 macOS/Linux `bash scripts/setup.sh` 실행. 설치된 Python을 자동 탐색하며 3.12를 우선하고 3.13을 대체 후보로 사용한다.
3. 자동 탐색이 실패하면 VS Code의 Python: Select Interpreter에서 실제 인터프리터를 확인한 뒤 Windows `scripts\setup.bat "C:\path\to\python.exe"`, macOS/Linux `bash scripts/setup.sh /path/to/python3.13`처럼 전체 경로를 지정한다.
4. VS Code Python/Jupyter 확장 설치, `.venv` 인터프리터 및 `sub_study (.venv)` 커널 선택. 터미널 활성화 오류 시 Windows `.venv\Scripts\python.exe`, macOS/Linux `.venv/bin/python` 직접 호출.
5. Python 환경 검사, `python -m pytest`, `00_environment.ipynb` Restart & Run All.
6. DB는 별도 [가이드](database.md). `.env`는 로컬에서만 복사/작성. 비밀번호 Git 금지.
7. 환경 증빙을 Issue에 기록: OS, Python 버전, `pip check`, 커널, 폰트, 테스트 결과. 개인정보/절대경로/비밀번호 제외.

설치 링크: https://www.python.org/downloads/ , https://code.visualstudio.com/ , https://desktop.github.com/ , https://www.postgresql.org/download/ , https://dbeaver.io/download/

## Windows Python 인식 문제 및 복구

설치되어 있는 Python과 터미널 PATH는 서로 다를 수 있다. uv가 관리하는 Python은 PATH에 등록되지 않을 수 있고, Microsoft Store 실행 별칭이 실제 인터프리터로 인식될 수도 있으므로 단순히 `python` 명령이 존재한다고 설치 성공으로 판단하지 않는다.

`setup.bat`은 유효한 프로젝트 `.venv`를 재사용하고, 새 환경은 uv 관리 인터프리터(설치된 경우), Python Launcher, 일반 설치 경로, PATH 순으로 Python 3.12를 우선 탐색한 뒤 3.13을 대체 후보로 확인한다. `uv python find`는 이미 설치된 인터프리터 경로만 조회하며 Python을 다운로드하거나 설치하지 않는다. WindowsApps 별칭은 제외한다. VS Code의 Python: Select Interpreter에서 실제 실행 파일 경로를 확인한 뒤 아래처럼 직접 지정할 수 있다.

```bat
scripts\setup.bat "C:\path\to\python.exe"
```

위 경로는 예시이며 실제 개인 경로를 사용한다. 기존 Python 3.12/3.13은 삭제하지 않는다. 지원 버전이 없다면 설치 여부는 사용자가 결정한다. 기존 `.venv`가 깨졌거나 지원 버전이 아니면 자동 삭제하지 않고 중단한다. 개인 작업을 보존한 상태에서 별도 이름으로 이동한 후 다시 실행한다. 환경변수/PATH 자동 수정 없음. 실행 후 VS Code에서 `sub_study (.venv)` 또는 `.venv` 커널 선택.

## 호환성 검수

GitHub Actions에서 Windows/Linux × Python 3.12/3.13 네 조합을 각각 검사한다. 자동 테스트 통과는 5인 실제 PC의 Python·Jupyter·한글 폰트·PostgreSQL·DBeaver 연결 검수를 대체하지 않는다.
