# 초보자용 코드 읽기 순서

[저장소 구조도](repository-map.md) · [시각 가이드](visuals/README.md) · [첫날 시작](start-here.md) · [공통 Python 실행환경](guides/setup.md)

1. `config/team.json`: 6인 직무명, 분석 범위, 내부 코드, 페이지 경로를 확인한다.
2. `src/team.py`: 팀 설정을 검증하고 직무명과 내부 코드를 연결한다.
3. `dashboard/components/overview.py`: 팀 설정을 읽어 6개 직무 페이지와 승인 KPI를 만든다.
4. `src/data.py`: 원본 구조를 명시적으로 표준화하고, merge_registry 승인 없이 병합하지 않는다.
5. `src/repository.py`: 후보 CSV/증거의 해시, catalog 승인, manifest를 확인한 뒤 읽기 전용 조회한다.
6. `scripts/prepare_data.py`: mapping에 따라 후보 CSV+JSON을 생성한다. 원본을 수정하지 않는다.
7. `src/domain_assignment.py`와 `scripts/build_domain_candidates.py`: 137개 KOSIS 표를 6개 직무 분류 후보로 연결한다. 원본 inventory/catalog를 수정하지 않고 후보 상태를 유지한다.
8. `src/backup_restore.py`와 `scripts/backup_restore_csv.py`: 승인된 CSV·메타데이터를 로컬 백업·검증·복원한다. raw 원본과 비공개 후보는 기본 제외한다.
9. `scripts/ci_validate.py`: pip check, 환경 검사, pytest, Python 스크립트 starter, 구문 검사, 합성 후보 생성/정리를 수행한다.
10. `dashboard/app.py`: 통합 현황과 직무별 페이지를 표시한다. 승인 자료가 없으면 실제 수치를 표시하지 않는다.

실제 KOSIS 데이터를 수집하거나 분석하는 것은 이 코드 읽기 실습의 범위가 아니다. 실제 자료는 담당 팀원이 별도 검수 절차로 처리한다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.

## 2026-12-13 현재 Python 함수 실습

아래 예제는 PR #33의 과거 설명을 현재 `src/data.py` 계약으로 재작성한 학습용 코드다. 모든 입력은 합성 fixture이며 실제 KOSIS 통계가 아니다. 저장소 루트에서 활성화된 Python 환경으로 각 블록을 독립 실행한다. 원본·catalog·manifest·merge_registry·Dashboard·산출물에 합성 데이터를 쓰지 않는다. 두 번째 예제의 임시 파일은 실행 종료 시 정리된다.

### 1. 기초 CSV 표준화 — 숫자 0과 결측 구분

```python
from io import StringIO
from decimal import Decimal
import pandas as pd
from src.data import standardize

frame = pd.read_csv(
    StringIO('year,industry,number\n2024,A,"1,200"\n2024,B,0\n2024,C,-\n'),
    dtype="string", keep_default_na=False,
)
mapping = {"year": "year", "dimension_key": "industry", "value": "number"}
constants = {
    "table_id": "TEST_ONLY", "population_code": "synthetic",
    "classification_version": "test", "grain": "industry",
    "metric_code": "test_metric", "unit": "test_unit",
}
result = standardize(frame, mapping, constants, {"-": "fixture_missing"})
assert result.loc[0, "value"] == Decimal("1200")
assert result.loc[1, "value"] == Decimal("0")
assert pd.isna(result.loc[2, "value"])
assert result.loc[2, "missing_reason"] == "fixture_missing"
print(result[["year", "dimension_key", "value", "missing_reason"]])
```

쉼표가 있는 숫자는 Decimal로 변환되고 0은 관측값으로 유지된다. 결측 표시는 정의된 사유와 함께 저장된다.

### 2. 다중 헤더 연도형 CSV 세로 변환

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from src.data import read_source, reshape_annual

with TemporaryDirectory() as directory:
    path = Path(directory) / "fixture.csv"
    path.write_text("industry,annual,annual\ncode,2023,2024\nA,10,20\nB,0,-\n",
                    encoding="utf-8")
    frame = read_source(path, "utf-8", header_rows=2)
    long = reshape_annual(
        frame, ["industry | code"],
        {"annual | 2023": 2023, "annual | 2024": 2024},
    )
    assert len(long) == 4
    assert set(long["__year"]) == {"2023", "2024"}
    print(long)
```

헤더 두 줄을 결합하고 연도 열을 행으로 전환한다. 실제 표의 헤더 수와 단위는 원문 검수 후 명시해야 한다.

### 3. 승인 없는 병합 차단

```python
import pandas as pd
from src.data import checked_merge

left = pd.DataFrame({"year": [2024], "a": [1]})
right = pd.DataFrame({"year": [2024], "b": [2]})
try:
    checked_merge(left, right, ["year"])
except ValueError as error:
    assert "Human approval" in str(error)
    print("BLOCKED:", error)
else:
    raise AssertionError("Unapproved merge was allowed")
```

키가 같아도 사람 승인 및 일치하는 merge_registry 근거가 없으면 병합되지 않는다. 실자료에서는 단순히 approved=True를 전달해 통과시키지 않는다.

### 4. 서로 다른 지표의 행 결합

```python
import pandas as pd
from src.data import standardize, combine_observations

frame = pd.DataFrame({"year": ["2024"], "industry": ["A"], "n": ["10"]})
mapping = {"year": "year", "dimension_key": "industry", "value": "n"}
base = {
    "table_id": "TEST_ONLY", "population_code": "synthetic",
    "classification_version": "test", "grain": "industry",
}
a = standardize(frame, mapping, {**base, "metric_code": "count", "unit": "test_count"}, {})
b = standardize(frame, mapping, {**base, "metric_code": "amount", "unit": "test_money"}, {})
combined = combine_observations([a, b])
assert len(combined) == 2
assert set(combined["unit"]) == {"test_count", "test_money"}
print(combined[["metric_code", "unit", "value"]])
```

서로 다른 지표·단위는 행으로 결합하되 합산하지 않는다. 동일 관측 키가 중복되면 검수 함수가 차단한다.
