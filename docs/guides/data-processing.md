# 데이터 처리 및 승인 흐름

팀원이 원본을 확보하고, mapping YAML에 원문 구조·단위·분류·결측코드를 명시한 뒤 아래 도구를 실행한다.

```bash
python scripts/prepare_data.py --input data/original/01_structure/source.csv --mapping data/reference/01_structure/mapping.yaml --output-name member01_v001.csv
```

- mapping에는 `dataset_id: "115:DT_..."`와 `constants.table_id: "DT_..."`를 각각 기록한다. `dataset_id`는 `org_id:table_id`, `table_id`는 KOSIS 원문 ID다.
- `.work/candidates/`의 CSV와 JSON은 비공개 후보다. 기존 파일을 덮어쓰지 않고 버전 이름을 새로 사용한다.
- 승인 catalog의 표 ID·출처 URL·조사기간·모집단·정의·단위 및 재배포 권리를 확인하고 원본/매핑/결과 SHA256을 검수한다.
- 검수된 후보만 명시적 승인 플래그로 로컬 `data/processed/`에 게시한다. 게시 뒤 manifest에 `dataset_id`, 상대 경로, 출처 URL, SHA256을 별도로 등록해야 조회할 수 있다.
- 실제 팀 운영에서는 각 후보를 다른 팀원이 검토하고 PR에 근거를 남긴다. 실제 데이터는 이 인수인계 작업에서 수집·적재하지 않는다.

## 병합 승인

`merge_registry.csv`는 좌·우 `dataset_id`, 세미콜론 구분 키, 모집단/집계 수준/분류/단위/분모 검토, cardinality, `status=approved`, reviewer, reason을 포함해야 한다. `checked_merge()`는 해당 행과 좌·우 ID·키가 정확히 일치해야 실행된다. 허용 cardinality는 one_to_one / one_to_many / many_to_one이며 many_to_many는 차단한다.

## 데이터 경로

`data/original/01_structure`~`06_finance`는 직무별 원본 작업 위치다. catalog의 137개 후보는 관측값이 아닌 통계표 목록이다. manifest, dictionary, merge_registry는 빈 계약으로 시작하며 팀원이 실자료 검수 후 채운다. 테스트 값은 테스트 코드·임시 디렉터리에서만 생성하고 추적 CSV/Notebook/Dashboard에는 남기지 않는다.
