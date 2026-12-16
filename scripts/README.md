# 실행 스크립트

| 명령 | 용도 |
|---|---|
| `scripts/setup.bat` / `bash scripts/setup.sh` | Python 3.13.8 환경 설치 |
| `.\.venv\Scripts\python.exe scripts/check_environment.py` | Python·필수 패키지 확인 |
| `.\.venv\Scripts\python.exe scripts/setup_data_workspace.py init` | 6개 직무 데이터 폴더와 빈 메타데이터 양식 준비 |
| `.\.venv\Scripts\python.exe scripts/setup_data_workspace.py status` | 원본·정제 CSV와 메타데이터 기록 수 확인 |
| `.\.venv\Scripts\python.exe scripts/convert_csv.py --input ... --output ...` | CSV 인코딩 확인 및 UTF-8 변환 |
| `.\.venv\Scripts\python.exe scripts/run_all.py --mode starter` | 시작용 Python 파일 실행 확인 |
| `.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py` | Dashboard 실행 |

기존 KOSIS API 자동 목록 수집, 137개 표 자동 분류, 복잡한 승인 대장, 백업·복원, 6-PC 시뮬레이션은 기본 업무 흐름에서 제외합니다. 관련 구형 파일은 구조 검토가 끝날 때까지 보존되어 있을 수 있으나 신규 팀원은 실행하지 않습니다.
