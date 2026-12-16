# 데이터 작업공간

```powershell
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py init
.\.venv\Scripts\python.exe scripts/setup_data_workspace.py status
```

초기화 명령은 6개 직무별 `data/original/`·`data/processed/` 폴더를 만들고 빈 `data/metadata/dataset_register.csv`를 준비합니다. 기존 파일은 덮어쓰지 않습니다.

전체 후보 목록을 미리 채우지 않습니다. 본인이 실제로 다운로드한 통계표만 메타데이터에 기록합니다.
