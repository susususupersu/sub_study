"""합성 자료로 지표별 단위와 연도 가로형 변환의 현재 경계를 검증한다."""
from decimal import Decimal

import pandas as pd
import pytest

from src.preprocessing.standardize import standardize
from src.preprocessing.wide import reshape_annual


def test_flat_rows_keep_metric_specific_units():
    # 공식 통계가 아닌 합성 예시: 같은 연도/산업에 서로 다른 지표와 단위.
    raw = pd.DataFrame({
        "year": ["2024", "2024", "2024"],
        "industry": ["A", "A", "A"],
        "metric": ["companies", "employees", "age"],
        "unit": ["개", "명", "년"],
        "number": ["10", "120", "8.5"],
    })
    original = raw.copy(deep=True)
    result = standardize(
        raw,
        mapping={"year": "year", "dimension_key": "industry",
                 "metric_code": "metric", "unit": "unit", "value": "number"},
        constants={"table_id": "TEST_ONLY", "population_code": "synthetic",
                   "classification_version": "test", "grain": "industry"},
        missing_codes={},
    )
    assert result["metric_code"].tolist() == ["companies", "employees", "age"]
    assert result["unit"].tolist() == ["개", "명", "년"]
    assert result["value"].tolist() == [Decimal("10"), Decimal("120"), Decimal("8.5")]
    pd.testing.assert_frame_equal(raw, original)


def test_annual_adapter_rejects_multiple_metrics_in_same_year():
    # 현재 연도 전용 adapter는 동일 연도에 여러 지표가 있는 열을 추측하지 않는다.
    raw = pd.DataFrame({"industry": ["A"], "companies_2024": ["10"],
                        "employees_2024": ["120"]})
    original = raw.copy(deep=True)
    with pytest.raises(ValueError, match="distinct four-digit"):
        reshape_annual(raw, ["industry"],
                       {"companies_2024": 2024, "employees_2024": 2024})
    pd.testing.assert_frame_equal(raw, original)
