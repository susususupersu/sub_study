# Python·CSV 데이터 처리 및 승인 흐름

> 공통 Python 설치·버전·환경 검수는 [공통 실행환경 가이드](setup.md)를 따릅니다. 이 문서는 데이터 작업 절차만 설명합니다.

실제 KOSIS 원본 수집·파일 적재·분석은 담당 팀원이 수행합니다. AI는 처리 환경과 검수 도구를 준비할 뿐 실제 통계값을 생성하거나 원본을 대신 수집하지 않습니다.

## 1. 전체 파이프라인

```mermaid
flowchart TD
    A["공식 KOSIS 원문"] --> B["data/original · 원본 불변"]
    B --> C["data/reference · YAML 매핑"]
    C --> D["prepare_data.py"]
    D --> E[".work/candidates · CSV + JSON"]
    E --> F["행 수·스키마·단위·결측·SHA256 검수"]
    F --> G{"사람 승인"}
    G -->|반려/보완| C
    G -->|승인| H["catalog + data/processed"]
    H --> I["manifest 등록"]
    I --> J["직무별 Python 분석"]
    J --> K["Dashboard·보고서·통합"]
```

## 2. 작업대 준비

```powershell
python scripts/setup_data_workspace.py init
python scripts/setup_data_workspace.py status
```

원본 CSV는 `data/original/<직무폴더>/<table_id>/source.csv`에 보존합니다. 원본 파일을 덮어쓰거나 줄바꿈·인코딩을 임의 정규화하지 않습니다. 실제 헤더·주석·단위를 확인한 뒤 YAML 매핑을 작성합니다.

## 3. 표준화 후보 생성

```powershell
python scripts/prepare_data.py --input data/original/01_structure/<table_id>/source.csv --mapping data/reference/01_structure/<table_id>.yaml --output-name <table_id>_v001.csv
```

- `dataset_id`는 `org_id:table_id`, `constants.table_id`는 원문 KOSIS 표 ID입니다.
- 후보 CSV와 JSON 증거는 .work/candidates/에 생성하며 기존 파일을 덮어쓰지 않고 새 버전명을 사용합니다.
- 행 수·열·자료형·단위·분모·결측·중복·원본/매핑/후보 SHA256을 대조합니다.
- 0과 결측을 구분하고 총계와 세부항목을 중복 합산하지 않습니다.
- data/processed/에 게시하기 전 명시적 승인과 권리 확인이 필요합니다.
- 게시 후 manifest.csv에 dataset_id, 상대 경로, 출처 URL, SHA256을 등록해야 승인 조회가 가능합니다.

## 4. 병합 승인

`merge_registry.csv`에는 좌·우 dataset_id, 키, 모집단, 집계 수준, 분류, 단위, 분모, cardinality, status, reviewer, reason을 기록합니다. `checked_merge()`는 승인 행과 좌·우 ID·키가 정확히 일치해야 실행합니다. 허용 cardinality는 `one_to_one`, `one_to_many`, `many_to_one`이며 `many_to_many`는 차단합니다.

## 5. 금지·중단 기준

- 원본·권리 미확정 자료를 공개 Git에 올리지 않습니다.
- 미승인 후보를 Dashboard나 실제 분석 경로에 연결하지 않습니다.
- 모집단·단위·분모·집계 수준이 다른 표를 임의로 결합하지 않습니다.
- 합성 데이터는 테스트 코드 또는 임시 폴더에서만 생성합니다.
- 데이터 검수에 실패하면 조회·분석을 중지하고 원인과 증거를 기록합니다.

[데이터 수집 가이드](data-acquisition.md) · [데이터 명세](../specification/data.md) · [시각적 데이터 수명주기](../visuals/data-lifecycle.md)
