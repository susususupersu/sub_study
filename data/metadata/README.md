# 데이터 메타데이터

이 폴더에는 **실제로 다운로드한 통계표만** 기록합니다. 137개 또는 117개 후보를 미리 채우지 않습니다.

## 처음 사용할 때
`scripts/setup_data_workspace.py init`을 실행하면 `dataset_register.csv`가 만들어집니다. 이 파일은 비어 있는 헤더만 포함합니다.

## 한 행에 기록할 내용
- `table_id`: KOSIS 통계표 ID
- `table_name`: 통계표명
- `source_url`: KOSIS 원문 URL
- `downloaded_at`: 내려받은 날짜(YYYY-MM-DD)
- `period`: 실제 파일에 포함된 기간
- `population`: 조사·집계 대상
- `unit`: 값의 단위
- `file_path`: 프로젝트 기준 상대 경로
- `member`: 담당자 슬롯(M1~M6)
- `usage_terms`: 공개·재배포 조건 또는 확인 필요
- `notes`: 특이사항

원문에서 확인되지 않은 값은 추측하지 말고 `확인 필요`로 기록합니다. 원본 CSV는 로컬에 보존합니다. 이용조건이 확인되지 않은 자료는 GitHub에 올리지 않습니다.
