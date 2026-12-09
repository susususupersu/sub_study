# 08. Code Examples — 함수별 입력·처리·출력 예제

이 문서는 저장소의 **실제 함수 시그니처와 테스트 fixture**를 사용해 코드가 어떤 입력을 받고 어떤 결과를 만드는지 보여줍니다. 아래 예제의 `TEST_ONLY`와 `synthetic` 값은 연습용이며 실제 중견기업 통계가 아닙니다.

## 1. Flat CSV → 표준 관측값

### 입력 파일

`tests/fixtures/synthetic_flat.csv`

```csv
year,industry,number
2023,A,"1,200"
2024,A,0
2023,B,-
2024,B,12.5
```

매핑 파일 `tests/fixtures/synthetic_mapping.yaml`은 다음과 같이 원본 열과 표준 필드를 연결합니다.

| 표준 필드 | 원본 열 또는 고정값 |
|---|---|
| year | 원본 `year` 열 |
| dimension_key | 원본 `industry` 열 |
| value | 원본 `number` 열 |
| table_id | `TEST_ONLY` |
| population_code | `synthetic` |
| classification_version | `test` |
| grain | `industry` |
| metric_code | `synthetic_metric` |
| unit | `test_unit` |
| `-` | 결측 사유 `synthetic_not_available` |

### 실행 코드

저장소 루트에서 실행합니다.

```python
from pathlib import Path
import pandas as pd
import yaml

from src.preprocessing.standardize import standardize

root = Path.cwd()
source = root / "tests/fixtures/synthetic_flat.csv"
mapping_path = root / "tests/fixtures/synthetic_mapping.yaml"

# 1) 원본의 숫자·결측 표시가 자동으로 바뀌지 않도록 문자열로 읽습니다.
raw = pd.read_csv(source, dtype="string", keep_default_na=False)

# 2) YAML 매핑 규칙을 불러옵니다.
config = yaml.safe_load(mapping_path.read_text(encoding="utf-8"))

# 3) 원본 열을 표준 스키마로 변환합니다.
observations = standardize(
    raw,
    config["mapping"],
    config["constants"],
    config["missing_codes"],
)

print(observations[["year", "dimension_key", "value", "missing_reason"]])
```

### 기대 결과

| year | dimension_key | value | missing_reason |
|---:|---|---:|---|
| 2023 | A | 1200 | 비어 있음 |
| 2024 | A | 0 | 비어 있음 |
| 2023 | B | 비어 있음 | synthetic_not_available |
| 2024 | B | 12.5 | 비어 있음 |

- `1,200`은 숫자 1200으로 변환됩니다.
- 숫자 0은 결측이 아니라 실제 숫자값 0으로 유지됩니다.
- `-`는 임의로 0으로 바꾸지 않고 매핑에 적힌 결측 사유를 기록합니다.
- 반환값은 새로운 DataFrame이며 원본 `raw`는 수정하지 않습니다.

이 결과는 `tests/test_standardize.py::test_zero_missing_decimal_and_original`에서 확인하는 기대 동작입니다.

## 2. 다중 헤더 연도형 CSV → 세로형 데이터

### 입력 구조

`tests/fixtures/synthetic_wide.csv`는 헤더가 2행입니다.

```csv
classification,annual,annual
code,2023,2024
A,"1,200",0
B,-,12.5
```

매핑은 `tests/fixtures/synthetic_wide_mapping.yaml`에 명시되어 있습니다. 1행과 2행의 헤더를 합쳐 `classification | code`, `annual | 2023`, `annual | 2024`라는 열 이름으로 사용합니다.

### 실행 코드

```python
from pathlib import Path
import yaml

from src.preprocessing.wide import read_source, reshape_annual
from src.preprocessing.standardize import standardize

root = Path.cwd()
config = yaml.safe_load(
    (root / "tests/fixtures/synthetic_wide_mapping.yaml").read_text(encoding="utf-8")
)

# 1) 두 줄짜리 헤더를 읽습니다.
wide = read_source(
    root / "tests/fixtures/synthetic_wide.csv",
    encoding=config["encoding"],
    header_rows=config["header_rows"],
)

# 2) 연도별 열을 연도/값 행으로 바꿉니다.
long = reshape_annual(
    wide,
    id_columns=config["id_columns"],
    year_columns=config["year_columns"],
)

# 3) 표준 관측 스키마로 변환합니다.
observations = standardize(
    long,
    config["mapping"],
    config["constants"],
    config["missing_codes"],
)
```

### 기대 결과

| dimension_key | year | value | missing_reason |
|---|---:|---:|---|
| A | 2023 | 1200 | 비어 있음 |
| A | 2024 | 0 | 비어 있음 |
| B | 2023 | 비어 있음 | synthetic_not_available |
| B | 2024 | 12.5 | 비어 있음 |

표의 위 행은 개념적으로 읽기 쉽게 정리한 것이며, 함수의 실제 행 순서는 `melt()`의 열 기준 변환 순서입니다. `tests/test_wide.py`는 그 순서에 맞춰 값 배열 `[1200, None, 0, 12.5]`를 검증합니다.

이 순서는 `tests/test_wide.py::test_multiline_headers_to_annual`의 실제 테스트 흐름입니다.

**주의:** 모든 원본 열은 식별 열 또는 연도 열로 명시해야 합니다. 매핑하지 않은 열이 있으면 함수가 중단합니다. 단위·분류·모집단은 헤더 이름만으로 추측하지 않습니다.

## 3. 두 데이터 표 병합 — 1:1 키 검증

`checked_merge(left, right, keys, approved=False)`는 승인된 키에 대해서만 병합합니다.

```python
import pandas as pd
from src.preprocessing.validation import checked_merge

left = pd.DataFrame({"year": [2024], "sales": [100]})
right = pd.DataFrame({"year": [2025], "employees": [20]})

# merge_registry에서 통계적 적합성과 키를 검토한 경우에만 True를 전달합니다.
merged = checked_merge(left, right, keys=["year"], approved=True)
print(merged)
```

### 기대 결과의 의미

| year | sales | employees | _merge |
|---:|---:|---:|---|
| 2024 | 100 | 비어 있음 | left_only |
| 2025 | 비어 있음 | 20 | right_only |

- `left_only`: 왼쪽 표에만 있는 연도
- `right_only`: 오른쪽 표에만 있는 연도
- `both`: 양쪽 표에 모두 있는 연도

함수는 키 누락이나 중복이 있으면 중단하고, `validate="one_to_one"`으로 다대다 병합에 따른 행 폭증을 막습니다. `approved=True`는 코드 검사를 우회하는 만능 승인값이 아닙니다. 먼저 모집단·단위·집계수준·분류 버전·관측 단위를 사람이 검토하고 `merge_registry`에 근거를 남겨야 합니다.

근거 테스트: `tests/test_validation.py`.

## 4. 분야별 결과를 종합하는 방법 — JOIN이 아니라 행 방향 결합

서로 다른 통계표를 무조건 JOIN하면 모집단·단위·집계 수준이 섞일 수 있습니다. `combine_observations()`는 표준 관측 스키마가 같은 분야 결과를 위아래로 이어 붙입니다.

```python
from src.integration.results import combine_observations

# structure_result와 finance_result는 각각 standardize()와 검증을 통과한 DataFrame이어야 합니다.
integrated = combine_observations([
    structure_result,
    finance_result,
])
```

예를 들어 구조 분야 표 ID가 `TABLE_A`, 재무 분야 표 ID가 `TABLE_B`라면 두 표의 관측행을 그대로 쌓습니다. 같은 연도라는 이유만으로 두 표의 수치를 한 행으로 합치지 않습니다. 결과에 중복 관측 키가 생기면 함수가 오류를 발생시킵니다.

근거 테스트: `tests/test_integration.py`.

## 5. 후보 파일 만들기 — DB 적재 전 단계

위 예제를 실제 파일로 생성하려면 저장소 루트에서 다음 명령을 사용합니다.

```bash
python scripts/prepare_data.py --input tests/fixtures/synthetic_flat.csv --mapping tests/fixtures/synthetic_mapping.yaml --output-name learning_demo_v2.csv
```

성공하면 다음 파일이 새로 생성됩니다.

| 파일 | 내용 |
|---|---|
| `data/interim/learning_demo_v2.csv` | 표준 관측값 후보 |
| `data/interim/learning_demo_v2.json` | 원본 해시, 매핑 해시, 출력 해시, 행 수, 후보 상태 |

증빙 JSON의 상태는 `candidate_requires_review`입니다. 파일 생성만으로 분석 승인이나 DB 적재가 되지 않습니다. 같은 이름의 파일이 이미 있으면 덮어쓰지 않고 중단하므로 새 버전 이름을 지정해야 합니다.

## 6. DB 적재·조회 함수는 실행 경계를 먼저 이해하기

### 적재 전 검증

`read_candidate(csv_path, evidence_path)`는 CSV와 JSON 증빙의 해시, 열 순서, 행 수, 연도, 숫자, 관측 키를 검사합니다. 검증을 통과해도 DB 적재 승인은 아닙니다.

`import_local(db, frame, source, approved=False)`는 다음 조건을 모두 검사합니다.

1. 사람이 검토했다는 명시적 `approved=True`
2. PostgreSQL 백엔드
3. DB 호스트가 localhost / 127.0.0.1 / ::1
4. DB 이름이 `mid_enterprise_dev`
5. 원본 표 메타정보와 후보의 table_id 일치
6. 기존 관측값과 충돌하지 않음

기존 행을 갱신·삭제하지 않습니다. 충돌하면 트랜잭션 전체가 롤백됩니다. 실제 데이터에 대한 사용은 별도 검토·승인 후 진행합니다.

### 승인 표 읽기

`approved_catalog(path, domain)`은 `status == approved_for_analysis`인 행만 반환합니다. 미승인 표는 대시보드의 조회 목록에 들어가지 않습니다.

`query_table(db, approved, table_id)`는 로컬 `mid_enterprise_dev`만 허용하고, 조회 트랜잭션을 READ ONLY로 설정합니다. 50,000행 초과 조회는 중단합니다.

`select_series(frame, key)`는 표 ID·모집단·분류 버전·집계수준·차원·지표·단위가 같은 연도 계열을 선택합니다. 연도 중복이 있으면 임의 평균/합계하지 않고 중단합니다.

이 함수들의 DB 연결은 실제 접속 자격정보가 필요한 작업입니다. 이 문서 예제에서는 DB 연결이나 적재를 실행하지 않습니다. 관련 경계 테스트는 `tests/test_local_import.py`, `tests/test_reviewed_query.py`를 참고합니다.

## 7. 자주 만나는 오류와 원인

| 오류 메시지/상황 | 원인 | 먼저 확인할 곳 |
|---|---|---|
| `Map or supply each required field explicitly` | 표준 필수 필드가 매핑 또는 상수에 빠짐 | mapping YAML |
| `Year and value must come from source columns` | 연도 또는 값이 원본 열에서 오지 않음 | mapping YAML |
| `Unexpected numeric token` | 허용되지 않은 숫자 표기/결측 기호 | 원본 값, missing_codes |
| `Unmapped source column` | 원본 열을 ID/연도 열로 지정하지 않음 | wide mapping |
| `Check merge_registry` | 병합 승인 근거 없이 실행 | merge_registry |
| `Candidate checksum mismatch` | CSV가 증빙 생성 후 변경됨 | CSV와 JSON 증빙 |
| `Candidate requires human review` | 적재 승인 인자가 없음 | 검토 기록·승인 절차 |
| `Only local mid_enterprise_dev` | 원격/공동/다른 DB에 적재·조회 시도 | `.env`, DB 대상 |

## 8. 코드 예제와 테스트의 관계

| 예제 | 실제 구현 | 확인할 테스트 |
|---|---|---|
| Flat CSV 표준화 | `src/preprocessing/standardize.py` | `tests/test_standardize.py` |
| 다중 헤더·wide→long | `src/preprocessing/wide.py` | `tests/test_wide.py` |
| 1:1 병합 | `src/preprocessing/validation.py` | `tests/test_validation.py` |
| 후보 검증·로컬 적재 게이트 | `src/common/local_import.py` | `tests/test_local_import.py` |
| 승인 카탈로그·시계열 조회 | `src/common/reviewed_query.py` | `tests/test_reviewed_query.py` |
| 분야 결과 통합 | `src/integration/results.py` | `tests/test_integration.py` |

**검수 기준:** 코드 예제는 실제 함수 시그니처와 테스트 fixture를 바탕으로 작성합니다. 테스트가 확인하지 않는 실제 KOSIS 원문 수치, 공동 DB 접속, 운영 대시보드 동작을 확인했다고 표현하지 않습니다.
