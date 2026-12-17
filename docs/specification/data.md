# 데이터 사용 명세

## 기본 경로
- 원본: `data/original/NN_domain/`
- 최소 메타데이터: `data/metadata/dataset_register.csv`
- 정제: `data/processed/NN_domain/`
- 결과: `outputs/`

## 최소 메타데이터 열
`table_id, table_name, source_url, downloaded_at, period, population, unit, file_path, member, usage_terms, notes`

실제로 다운로드한 표만 한 행으로 기록합니다. 확인되지 않은 값은 추측하지 않습니다.

## 분석·병합
CSV는 `src.data.load_csv()`로 읽습니다. 서로 다른 표를 병합할 때는 모집단·기간·분류·단위·분모를 확인한 뒤 `src.data.safe_merge()`에 Join Key와 cardinality를 명시합니다.

원본은 보존하고, 재배포 권리가 확인된 정제 자료만 Git에 공유합니다.
