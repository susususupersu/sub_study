"""M1 KOSIS CSV 전처리: 원본은 보존하고 정제본만 data/processed에 저장."""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\preprocess.py
# pathlib와 sys는 Python 기본 라이브러리이며 별도 설치가 필요 없다.
# pandas는 requirements.txt로 설치하며 CSV 읽기·정제·저장에 사용한다.
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
# 스크립트 직접 실행 시 저장소 내부의 src 모듈을 찾도록 루트를 추가한다.
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

RAW_DIR = ROOT / "data" / "original" / "M1_structure" / "csv_xlsx"
PROCESSED_DIR = ROOT / "data" / "processed" / "M1_structure"
YEARS = {2020, 2021, 2022, 2023, 2024}

METRIC_LABELS = {
    "기업수 (개)": ("firm_count", "Int64"),
    "종사자수 (명)": ("worker_count", "Int64"),
    "매출액 (십억원)": ("sales_billion_krw", "Float64"),
    "평균업력 (년)": ("avg_age_years", "Float64"),
    "영업이익 (십억원)": ("operating_profit_billion_krw", "Float64"),
    "자산 (십억원)": ("assets_billion_krw", "Float64"),
    "부채 (십억원)": ("liabilities_billion_krw", "Float64"),
}

CRITERION_CODES = {
    "규모기준": "scale",
    "피출자기업": "invested",
    "관계기업": "related",
    "공시기업": "disclosed",
}

TABLES = (
    {
        "table_no": "001",
        "table_id": "DT_14217MBS_001",
        "filename": "by_industry_firms_workers_avg_age.csv",
        "header_rows": 2,
        "total_label": "전체",
    },
    {
        "table_no": "002",
        "table_id": "DT_14217MBS_002",
        "filename": "finance_by_industry_sales_operating_profit_assets_liabilities.csv",
        "header_rows": 2,
        "total_label": "전체",
    },
    {
        "table_no": "003",
        "table_id": "DT_14217MBS_003",
        "filename": "by_manufacturing_division_firms_workers_sales.csv",
        "header_rows": 2,
        "total_label": "제조업",
    },
    {
        "table_no": "004",
        "table_id": "DT_14217MBS_004",
        "filename": "by_sales_firms_workers_sales.csv",
        "header_rows": 2,
        "total_label": "합계",
    },
    {
        "table_no": "005",
        "table_id": "DT_14217MBS_005",
        "filename": "by_employee_count_firms_workers_sales.csv",
        "header_rows": 2,
        "total_label": "합계",
    },
    {
        "table_no": "006",
        "table_id": "DT_14217MBS_006",
        "filename": "by_asset_firms_workers_sales.csv",
        "header_rows": 2,
        "total_label": "합계",
    },
    {
        "table_no": "007",
        "table_id": "DT_14217MBS_007",
        "filename": "by_business_age_firms_workers_sales.csv",
        "header_rows": 2,
        "total_label": "합계",
    },
    {
        "table_no": "008",
        "table_id": "DT_14217MBS_008",
        "filename": "by_sales_criteria_firms_workers_sales.csv",
        "header_rows": 3,
        "total_label": "합계",
    },
    {
        "table_no": "009",
        "table_id": "DT_14217MBS_009",
        "filename": "by_employee_count_criteria_firms_workers_sales.csv",
        "header_rows": 3,
        "total_label": "합계",
    },
    {
        "table_no": "010",
        "table_id": "DT_14217MBS_010",
        "filename": "by_industry_criteria_firms_workers_sales.csv",
        "header_rows": 3,
        "total_label": "전체",
    },
    {
        "table_no": "011",
        "table_id": "DT_14217MBS_011",
        "filename": "by_manufacturing_division_criteria_firms_workers_sales.csv",
        "header_rows": 3,
        "total_label": "제조업",
    },
)


def parse_source_table(table):
    """검증된 KOSIS 연간 내보내기 파일 하나를 자료형이 지정된 표로 변환한다.

    원문 분류명과 값은 category 및 *_raw 열에 보존한다. 대시는 결측으로
    유지하며 숫자 0으로 조용히 바꾸지 않는다.
    """
    source_path = RAW_DIR / table["filename"]
    if not source_path.is_file():
        raise FileNotFoundError(f"M1 원본 CSV 파일이 없습니다: {source_path}")

    # 깊은 복사본에서 처리해 원본 데이터프레임을 변경하지 않는다.
    raw_frame = pd.read_csv(
        source_path,
        header=None,
        dtype="string",
        encoding="utf-8-sig",
        keep_default_na=False,
    ).copy(deep=True)
    header_rows = table["header_rows"]
    if len(raw_frame) <= header_rows or raw_frame.shape[1] < 2:
        raise ValueError(
            f"예상하지 못한 CSV 형식입니다: 표 {table['table_id']}, "
            f"크기 {raw_frame.shape}"
        )

    headers = raw_frame.iloc[:header_rows].copy(deep=True)
    body = raw_frame.iloc[header_rows:].copy(deep=True).reset_index(drop=True)
    if headers.isna().any().any() or body.empty:
        raise ValueError(f"헤더 또는 데이터 행이 없습니다: {source_path.name}")

    column_specs = []
    for column_index in range(1, raw_frame.shape[1]):
        year_raw = str(headers.iat[0, column_index]).strip()
        if not year_raw.isdigit() or int(year_raw) not in YEARS:
            raise ValueError(
                f"예상하지 못한 연도 헤더입니다: {source_path.name}, "
                f"열 {column_index + 1}, 값 {year_raw!r}"
            )
        metric_label = str(headers.iat[1, column_index]).strip()
        if metric_label not in METRIC_LABELS:
            raise ValueError(
                f"지표 헤더를 매핑할 수 없습니다: {source_path.name}, 값 {metric_label!r}"
            )
        criterion = None
        if header_rows == 3:
            criterion = str(headers.iat[2, column_index]).strip()
            if criterion not in CRITERION_CODES:
                raise ValueError(
                    f"판정기준 헤더를 매핑할 수 없습니다: "
                    f"{source_path.name}, 값 {criterion!r}"
                )
        column_specs.append(
            (column_index, int(year_raw), METRIC_LABELS[metric_label][0], criterion)
        )

    categories = body.iloc[:, 0].astype("string").str.strip()
    if categories.isna().any() or categories.eq("").any():
        raise ValueError(f"분류 항목이 비어 있습니다: {source_path.name}")
    if categories.duplicated().any():
        raise ValueError(f"원본 분류 항목이 중복됩니다: {source_path.name}")
    if categories.iloc[0] != table["total_label"]:
        raise ValueError(
            f"총계 행이 예상과 다릅니다: {source_path.name}, "
            f"예상 {table['total_label']!r}, 확인값 {categories.iloc[0]!r}"
        )

    records = {}
    for column_index, year, metric, criterion in column_specs:
        key = (year, criterion)
        for category_order, category in enumerate(categories):
            record_key = (category_order, year, criterion)
            if record_key not in records:
                record = {
                    "table_id": table["table_id"],
                    "table_no": table["table_no"],
                    "category": category,
                    "category_order": category_order,
                    "is_total": category_order == 0,
                    "year": year,
                }
                if header_rows == 3:
                    record["eligibility_criterion"] = criterion
                    record["criterion_code"] = CRITERION_CODES[criterion]
                records[record_key] = record

            value_raw = str(body.iat[category_order, column_index]).strip()
            is_dash = value_raw == "-"
            if value_raw == "" or is_dash:
                value = pd.NA
                missing_reason = "dash_unresolved" if is_dash else "blank"
            else:
                try:
                    value = float(value_raw.replace(",", ""))
                except ValueError as exc:
                    raise ValueError(
                        f"숫자로 변환할 수 없는 값입니다: {source_path.name}, "
                        f"행 {category_order + header_rows + 1}, "
                        f"열 {column_index + 1}, 값 {value_raw!r}"
                    ) from exc
                missing_reason = ""

            record = records[record_key]
            if f"{metric}_raw" in record:
                raise ValueError(
                    f"같은 지표가 중복됩니다: {source_path.name}, "
                    f"지표 {metric!r}, 기준 {key}"
                )
            record[metric] = value
            record[f"{metric}_raw"] = value_raw
            record[f"{metric}_is_dash"] = is_dash
            record[f"{metric}_missing_reason"] = missing_reason

    required_metrics = {
        METRIC_LABELS[str(headers.iat[1, column_index]).strip()][0]
        for column_index in range(1, raw_frame.shape[1])
    }
    expected_criteria = set(CRITERION_CODES) if header_rows == 3 else {None}
    expected_cells = {
        (year, criterion, metric)
        for year in YEARS
        for criterion in expected_criteria
        for metric in required_metrics
    }
    observed_cells = {
        (year, criterion, metric)
        for _, year, metric, criterion in column_specs
    }
    if observed_cells != expected_cells:
        raise ValueError(
            f"연도·지표·판정기준 열이 누락되거나 중복됩니다: {source_path.name}"
        )

    cleaned = pd.DataFrame(records.values()).copy(deep=True)
    for metric in required_metrics:
        dtype = next(value_type for _, (name, value_type) in METRIC_LABELS.items() if name == metric)
        cleaned[metric] = pd.array(cleaned[metric], dtype=dtype)
        cleaned[f"{metric}_raw"] = cleaned[f"{metric}_raw"].astype("string")
        cleaned[f"{metric}_is_dash"] = cleaned[f"{metric}_is_dash"].astype("boolean")
        cleaned[f"{metric}_missing_reason"] = cleaned[
            f"{metric}_missing_reason"
        ].astype("string")

    sort_columns = ["category_order", "year"]
    if header_rows == 3:
        sort_columns.append("criterion_code")
    cleaned = cleaned.sort_values(sort_columns).reset_index(drop=True).copy(deep=True)
    key_columns = ["table_id", "category", "year"]
    if header_rows == 3:
        key_columns.append("criterion_code")
    if cleaned.duplicated(key_columns).any():
        raise ValueError(
            f"정제 데이터의 키가 중복됩니다: {source_path.name}, 기준 {key_columns}"
        )
    if set(cleaned["year"].unique()) != YEARS:
        raise ValueError(f"필요한 연도가 모두 있지 않습니다: {source_path.name}")

    expected_rows = len(categories) * len(YEARS) * len(expected_criteria)
    if len(cleaned) != expected_rows:
        raise ValueError(
            f"정제 행 수가 예상과 다릅니다: 표 {table['table_id']}, "
            f"확인값 {len(cleaned)}, 예상값 {expected_rows}"
        )
    return cleaned


def preprocess_all():
    """11개 원본 CSV를 읽고 정제 CSV를 생성한다.

    원본은 수정하지 않는다. 반환값은 표 번호, 저장 경로, 정제 행 수의
    튜플 목록이다.
    """
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    for table in TABLES:
        cleaned = parse_source_table(table).copy(deep=True)
        target = PROCESSED_DIR / f"{Path(table['filename']).stem}_clean.csv"
        cleaned.to_csv(target, index=False, encoding="utf-8-sig", lineterminator="\n")
        results.append((table["table_no"], target, len(cleaned)))
        print(f"정제 완료: {target.relative_to(ROOT)} ({len(cleaned):,}행)")
    return results


if __name__ == "__main__":
    preprocess_all()