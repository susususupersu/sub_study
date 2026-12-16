# 06_finance — 재무·회계·총무 / 재무·회계 참고·매핑

- 실제 선택한 KOSIS 통계표의 정의·단위·분류·헤더 구조를 확인할 때 필요한 자료만 보관합니다.
- 모든 표에 YAML을 만들 필요는 없습니다.
- 단순 CSV는 data/metadata/dataset_register.csv에 수집 정보를 기록하고 Python으로 읽습니다.
- 복수 헤더, 연도 가로형, 특수 결측 표기 등 별도 구조 매핑이 필요한 경우에만 상위 폴더의 mapping.template.yaml을 복사해 <table_id>.yaml로 작성합니다.
- 현재 scripts/setup_data_workspace.py에는 mapping-template 명령이 없습니다. 템플릿은 파일 복사로 준비합니다.
- 원문에서 확인되지 않은 값은 추측하지 말고 확인 필요로 남깁니다.
