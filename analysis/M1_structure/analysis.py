"""M1 EDA 결과를 생성한다.

지표 정의, 결측 처리, 결합 기준과 해석 범위는
analysis/M1_structure/eda_plan.md 및 eda_spec.md를 따른다.
"""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\analysis.py
# pathlib·subprocess·sys는 Python 기본 라이브러리로 경로와 실행을 관리한다.
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
# 스크립트 직접 실행 시 저장소 내부 공통 모듈을 찾도록 루트를 추가한다.
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# matplotlib·numpy·pandas는 requirements.txt로 설치하는 외부 패키지다.
import matplotlib
# GUI 창 없이 그림 파일만 생성해 자동 실행에서도 동작하게 한다.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# src와 같은 폴더의 모듈은 저장소 내부 공통·전처리·보고서 코드다.
from src.data import safe_merge
from preprocess import PROCESSED_DIR, TABLES
from reporting.report_materials import write_report_materials

OUTPUT_DIR = ROOT / "outputs" / "M1_structure"
TABLE_DIR = OUTPUT_DIR / "tables"
FIGURE_DIR = OUTPUT_DIR / "figures"
REPORT_DIR = OUTPUT_DIR / "reports"
YEARS = (2020, 2021, 2022, 2023, 2024)
COUNT_METRICS = ("firm_count", "worker_count")
AMOUNT_METRICS = (
    "sales_billion_krw",
    "operating_profit_billion_krw",
    "assets_billion_krw",
    "liabilities_billion_krw",
)
DEFAULT_METRICS = ("firm_count", "worker_count", "sales_billion_krw")
TOLERANCE_AMOUNT = 3.0
TOLERANCE_WORKER_EXCEPTION = {
    ("DT_14217MBS_004", 2022): 1,
}
TOTAL_LABELS = {table["table_id"]: table["total_label"] for table in TABLES}


def _clean_file(table_no):
    """표 번호에 대응하는 M1 정제 CSV의 경로를 반환한다."""
    table = next(item for item in TABLES if item["table_no"] == table_no)
    return PROCESSED_DIR / f"{Path(table['filename']).stem}_clean.csv"


def M1_processed_table(table_no):
    """검토된 M1 정제 CSV를 읽고 원본과 분리된 깊은 복사본을 반환한다."""
    path = _clean_file(table_no)
    if not path.is_file():
        raise FileNotFoundError(
            f"M1 정제 표가 없습니다: {path}. 먼저 preprocess.py를 실행하세요."
        )
    frame = pd.read_csv(path, encoding="utf-8-sig").copy(deep=True)
    if frame.empty:
        raise ValueError(f"M1 정제 표가 비어 있습니다: {path.name}")
    return frame


def _numeric_for_reconciled_sum(frame, metric):
    """표 간 정합성 검증을 통과한 뒤 대시 셀만 합계 계산용 0으로 바꾼다.

    원래 수치 열과 *_is_dash 열은 바꾸지 않는다. 대시 코드가 없는 빈칸은
    대치하지 않는다.
    """
    raw_values = pd.to_numeric(frame[metric], errors="raise").copy()
    dash_mask = frame[f"{metric}_is_dash"].fillna(False).astype(bool)
    unexplained_missing = raw_values.isna() & ~dash_mask
    if unexplained_missing.any():
        raise ValueError(
            f"{metric}에 확인된 대시 코드가 없는 빈값·결측값이 있습니다."
        )
    return raw_values.mask(dash_mask & raw_values.isna(), 0)


def _wide_values(frame, metrics, dimensions):
    """지정한 차원·지표만 복사하고 정합성 계산용 숫자 열을 만든다."""
    selected = frame[dimensions + list(metrics)].copy(deep=True)
    for metric in metrics:
        selected[metric] = _numeric_for_reconciled_sum(frame, metric).to_numpy()
    return selected


def _compare_values(
    left,
    right,
    metric,
    keys,
    tolerance=0,
    record_differences=False,
    include_within_tolerance=False,
):
    """짝이 맞는 값을 비교해 최대 차이와 허용 범위 초과 행을 반환한다."""
    paired = left[keys + [metric]].merge(
        right[keys + [metric]],
        on=keys,
        how="outer",
        suffixes=("_left", "_right"),
        indicator=True,
        validate="one_to_one",
    )
    if not paired["_merge"].eq("both").all():
        raise ValueError(f"{metric} 비교 키가 서로 맞지 않습니다: {keys}")
    differences = (
        pd.to_numeric(paired[f"{metric}_left"], errors="coerce")
        - pd.to_numeric(paired[f"{metric}_right"], errors="coerce")
    ).abs()
    if differences.isna().any():
        raise ValueError(f"{metric} 정합성 비교 중 결측값이 발견됐습니다.")
    out_of_tolerance = differences > tolerance
    if out_of_tolerance.any() and not record_differences:
        raise ValueError(
            f"{metric} 정합성 검증에 실패했습니다. 허용오차={tolerance}, "
            f"차이 사례={paired.loc[out_of_tolerance, keys].to_dict(orient='records')[:5]}"
        )
    report_mask = differences.gt(0) if include_within_tolerance else out_of_tolerance
    mismatches = paired.loc[report_mask, keys].copy()
    if not mismatches.empty:
        mismatches["left_value"] = paired.loc[mismatches.index, f"{metric}_left"]
        mismatches["right_value"] = paired.loc[mismatches.index, f"{metric}_right"]
        mismatches["absolute_difference"] = differences.loc[mismatches.index]
    return (
        float(differences.max()) if not differences.empty else 0.0,
        mismatches.to_dict(orient="records"),
    )


def validate_source_totals(tables):
    """대시 코드를 합계 계산에 사용하기 전에 원문 총계를 검증한다."""
    summary = []
    for table_no in ("001", "004", "005", "006", "007"):
        total = tables[table_no].loc[tables[table_no]["is_total"]].copy(deep=True)
        expected = (5526, 5480, 5576, 5868, 6474)
        observed = tuple(
            int(value)
            for value in total.sort_values("year")["firm_count"].tolist()
        )
        if observed != expected:
            raise ValueError(
                f"표 {table_no}의 연도별 기업 수 총계가 예상과 다릅니다: {observed}"
            )
    summary.append({
        "check": "V-01_annual_firm_totals",
        "status": "passed",
        "max_abs_difference": 0,
        "tolerance": 0,
        "note": "001·004-007 공표 총계가 명세의 연도별 기준값과 일치",
    })

    simple_tables = ("001", "002", "003", "004", "005", "006", "007")
    for table_no in simple_tables:
        frame = tables[table_no].copy(deep=True)
        total = frame.loc[frame["is_total"]].copy(deep=True)
        detail = frame.loc[~frame["is_total"]].copy(deep=True)
        if len(total) != len(YEARS):
            raise ValueError(f"표 {table_no}에 연도별 총계 행이 하나씩 있어야 합니다.")
        for metric in frame.columns:
            if metric not in COUNT_METRICS + DEFAULT_METRICS + AMOUNT_METRICS:
                continue
            if metric == "avg_age_years":
                continue
            total_values = _wide_values(total, (metric,), ["year"])
            detail_values = _wide_values(detail, (metric,), ["year"])
            detail_sums = detail_values.groupby("year", as_index=False)[metric].sum()
            tolerance = 0 if metric in COUNT_METRICS else TOLERANCE_AMOUNT
            paired = total_values.merge(
                detail_sums,
                on="year",
                suffixes=("_total", "_detail"),
                validate="one_to_one",
            )
            delta = (
                paired[f"{metric}_total"] - paired[f"{metric}_detail"]
            ).abs()
            notes = []
            for _, row in paired.iterrows():
                year = int(row["year"])
                table_id = str(frame["table_id"].iloc[0])
                local_tolerance = (
                    TOLERANCE_WORKER_EXCEPTION.get((table_id, year), 0)
                    if metric == "worker_count"
                    else tolerance
                )
                if delta.loc[row.name] > local_tolerance:
                    raise ValueError(
                        f"총계와 세부 합계가 맞지 않습니다: 표={table_no}, "
                        f"지표={metric}, 연도={year}, 차이={delta.loc[row.name]}"
                    )
                if delta.loc[row.name] > 0:
                    notes.append(
                        f"{year}: 총계 {row[f'{metric}_total']:g}, "
                        f"세부합 {row[f'{metric}_detail']:g}, "
                        f"차이 {delta.loc[row.name]:g}"
                    )
            summary.append({
                "check": f"{table_no}_detail_vs_total_{metric}",
                "status": "review_note" if notes else "passed",
                "max_abs_difference": float(delta.max()),
                "tolerance": tolerance,
                "note": "; ".join(notes),
            })

    finance = tables["002"].copy(deep=True)
    sales_by_range = tables["004"].copy(deep=True)
    finance_total = finance.loc[finance["is_total"]].copy(deep=True)
    range_total = sales_by_range.loc[sales_by_range["is_total"]].copy(deep=True)
    finance_total_sales = _wide_values(
        finance_total, ("sales_billion_krw",), ["year"]
    )
    range_total_sales = _wide_values(
        range_total, ("sales_billion_krw",), ["year"]
    )
    max_difference, differences = _compare_values(
        finance_total_sales,
        range_total_sales,
        "sales_billion_krw",
        ["year"],
        tolerance=TOLERANCE_AMOUNT,
        include_within_tolerance=True,
    )
    summary.append({
        "check": "V-05_002_total_sales_vs_004_total",
        "status": "review_note" if differences else "passed",
        "max_abs_difference": max_difference,
        "tolerance": TOLERANCE_AMOUNT,
        "note": f"관측 차이: {differences[:5]}" if differences else "",
    })

    finance_manufacturing = finance.loc[
        finance["category"].eq("제조업")
    ].copy(deep=True)
    manufacturing_total = tables["003"].loc[
        tables["003"]["is_total"]
    ].copy(deep=True)
    finance_manufacturing_sales = _wide_values(
        finance_manufacturing, ("sales_billion_krw",), ["year"]
    )
    manufacturing_total_sales = _wide_values(
        manufacturing_total, ("sales_billion_krw",), ["year"]
    )
    max_difference, differences = _compare_values(
        finance_manufacturing_sales,
        manufacturing_total_sales,
        "sales_billion_krw",
        ["year"],
        tolerance=TOLERANCE_AMOUNT,
        include_within_tolerance=True,
    )
    summary.append({
        "check": "V-05_002_manufacturing_sales_vs_003_total",
        "status": "review_note" if differences else "passed",
        "max_abs_difference": max_difference,
        "tolerance": TOLERANCE_AMOUNT,
        "note": f"관측 차이: {differences[:5]}" if differences else "",
    })

    criteria_pairs = (("008", "004"), ("009", "005"), ("010", "001"), ("011", "003"))
    for criteria_no, base_no in criteria_pairs:
        criteria = tables[criteria_no].copy(deep=True)
        base = tables[base_no].copy(deep=True)
        metrics = [
            metric for metric in DEFAULT_METRICS
            if metric in criteria.columns and metric in base.columns
        ]
        dimensions = ["category", "year"]
        grouped = _wide_values(criteria, metrics, dimensions + ["criterion_code"])
        grouped = grouped.groupby(dimensions, as_index=False)[metrics].sum()
        base_values = _wide_values(base, metrics, dimensions)
        for metric in metrics:
            tolerance = 0 if metric in COUNT_METRICS else TOLERANCE_AMOUNT
            max_difference, mismatches = _compare_values(
                grouped,
                base_values,
                metric,
                dimensions,
                tolerance=tolerance,
                record_differences=metric in COUNT_METRICS,
            )
            summary.append({
                "check": f"{criteria_no}_criteria_sum_vs_{base_no}_{metric}",
                "status": "review_note" if mismatches else "passed",
                "max_abs_difference": max_difference,
                "tolerance": tolerance,
                "note": (
                    "KOSIS 메타데이터는 표본조사 가중치 적용으로 합계가 다를 수 있다고 명시. "
                    f"관측 차이: {mismatches[:5]}"
                    if mismatches
                    else ""
                ),
            })

    for table_no in ("008", "009", "010", "011"):
        frame = tables[table_no].copy(deep=True)
        metrics = [
            metric for metric in DEFAULT_METRICS if metric in frame.columns
        ]
        for criterion_code, group in frame.groupby("criterion_code"):
            total = group.loc[group["is_total"]].copy(deep=True)
            detail = group.loc[~group["is_total"]].copy(deep=True)
            for metric in metrics:
                tolerance = 0 if metric in COUNT_METRICS else TOLERANCE_AMOUNT
                total_values = _wide_values(total, (metric,), ["year"])
                detail_values = _wide_values(detail, (metric,), ["year"])
                detail_sums = detail_values.groupby(
                    "year", as_index=False
                )[metric].sum()
                max_difference, mismatches = _compare_values(
                    total_values,
                    detail_sums,
                    metric,
                    ["year"],
                    tolerance=tolerance,
                    record_differences=metric in COUNT_METRICS,
                )
                summary.append({
                    "check": f"{table_no}_{criterion_code}_detail_vs_total_{metric}",
                    "status": "review_note" if mismatches else "passed",
                    "max_abs_difference": max_difference,
                    "tolerance": tolerance,
                    "note": (
                        "KOSIS 메타데이터는 표본조사 가중치 적용으로 합계가 다를 수 있다고 명시. "
                        f"관측 차이: {mismatches[:5]}"
                        if mismatches
                        else ""
                    ),
                })

    industry_criteria = tables["010"].copy(deep=True)
    finance = tables["002"].copy(deep=True)
    total_criteria = industry_criteria.loc[industry_criteria["is_total"]].copy(deep=True)
    grouped_sales = _wide_values(
        total_criteria,
        ("sales_billion_krw",),
        ["year", "criterion_code"],
    ).groupby("year", as_index=False)["sales_billion_krw"].sum()
    finance_total = finance.loc[finance["is_total"]].copy(deep=True)
    finance_sales = _wide_values(
        finance_total,
        ("sales_billion_krw",),
        ["year"],
    )
    max_difference, mismatches = _compare_values(
        grouped_sales,
        finance_sales,
        "sales_billion_krw",
        ["year"],
        tolerance=TOLERANCE_AMOUNT,
    )
    summary.append({
        "check": "010_total_criteria_sales_vs_002_total",
        "status": "review_note" if mismatches else "passed",
        "max_abs_difference": max_difference,
        "tolerance": TOLERANCE_AMOUNT,
        "note": f"관측 차이: {mismatches[:5]}" if mismatches else "",
    })

    summary.append({
        "check": "V-08_average_age_not_summed",
        "status": "not_applicable",
        "max_abs_difference": 0,
        "tolerance": 0,
        "note": "avg_age_years는 평균 지표이므로 총계·세부 합산 검증에서 제외",
    })

    expected_dash_counts = {
        "001": 0, "002": 0, "003": 18, "004": 0, "005": 0,
        "006": 0, "007": 0, "008": 153, "009": 21, "010": 36,
        "011": 276,
    }
    for table_no, expected in expected_dash_counts.items():
        frame = tables[table_no]
        actual = sum(
            int(frame[column].sum())
            for column in frame.columns
            if column.endswith("_is_dash")
        )
        if actual != expected:
            raise ValueError(
                f"표 {table_no}의 대시 셀 수가 예상과 다릅니다: "
                f"확인값 {actual}, 예상값 {expected}"
            )
    summary.append({
        "check": "V-09_dash_counts",
        "status": "passed",
        "max_abs_difference": 0,
        "tolerance": 0,
        "note": "정제본의 지표별 대시 셀 수가 명세와 일치",
    })

    preservation_checks = []
    decimal_count = 0
    negative_profit_count = 0
    for frame in tables.values():
        for metric in (
            column for column in frame.columns
            if column.endswith("_raw") and column[:-4] in AMOUNT_METRICS
        ):
            numeric = pd.to_numeric(frame[metric], errors="coerce")
            parsed = pd.to_numeric(frame[metric[:-4]], errors="coerce")
            if not np.array_equal(
                numeric.to_numpy(dtype=float, na_value=np.nan),
                parsed.to_numpy(dtype=float, na_value=np.nan),
                equal_nan=True,
            ):
                raise ValueError(
                    f"원문 금액이 정제 과정에서 보존되지 않았습니다: {metric}"
                )
            decimal_count += int((numeric.dropna() % 1 != 0).sum())
        if "operating_profit_billion_krw" in frame:
            negative_profit_count += int(
                (pd.to_numeric(frame["operating_profit_billion_krw"], errors="coerce") < 0).sum()
            )
    if decimal_count == 0 or negative_profit_count == 0:
        raise ValueError("소수 금액 또는 음수 영업이익이 정제본에 보존되지 않았습니다.")
    summary.append({
        "check": "V-12_decimal_and_negative_amount_preservation",
        "status": "passed",
        "max_abs_difference": 0,
        "tolerance": 0,
        "note": (
            f"원문 금액과 정제값 일치; 소수 금액 {decimal_count}건, "
            f"음수 영업이익 {negative_profit_count}건 보존"
        ),
    })

    for table_no, frame in tables.items():
        if set(pd.to_numeric(frame["year"], errors="raise").astype(int)) != set(YEARS):
            raise ValueError(
                f"표 {table_no}의 분석 기간이 예상과 다릅니다. 예상 기간: 2020-2024"
            )
    summary.append({
        "check": "V-24_analysis_period",
        "status": "passed",
        "max_abs_difference": 0,
        "tolerance": 0,
        "note": "전체 입력 표가 2020-2024년으로 구성됨",
    })
    return pd.DataFrame(summary).copy(deep=True)


def _merge_industry_tables(tables):
    """표 001·002를 산업·연도 기준으로 1:1 결합하고 행 수를 확인한다."""
    firms = tables["001"].copy(deep=True)
    finance = tables["002"].copy(deep=True)
    expected_keys = set(zip(firms["year"], firms["category"]))
    finance_keys = set(zip(finance["year"], finance["category"]))
    if expected_keys != finance_keys:
        raise ValueError("표 001과 002의 산업·연도 키가 서로 다릅니다.")
    left = firms[
        ["table_id", "table_no", "category", "category_order", "is_total", "year",
         "firm_count", "firm_count_is_dash", "worker_count", "worker_count_is_dash",
         "avg_age_years"]
    ].copy(deep=True)
    right = finance[
        ["sales_billion_krw", "operating_profit_billion_krw",
         "assets_billion_krw", "liabilities_billion_krw",
         "sales_billion_krw_is_dash", "operating_profit_billion_krw_is_dash",
         "assets_billion_krw_is_dash", "liabilities_billion_krw_is_dash",
         "category", "year"]
    ].copy(deep=True)
    merged = safe_merge(
        left,
        right,
        on=["year", "category"],
        how="outer",
        validate="one_to_one",
    ).copy(deep=True)
    if len(merged) != 75 or merged[["firm_count", "sales_billion_krw"]].isna().any().any():
        raise ValueError("표 001×002 결합 결과가 예상한 75개 행과 다르거나 값이 비어 있습니다.")
    return merged.sort_values(["category_order", "year"]).reset_index(drop=True).copy(deep=True)


def _add_shares(frame, metrics, total_columns=("year",)):
    """각 지표를 같은 연도·분류 조건의 공표 총계로 나눈 내부 비중을 추가한다."""
    result = frame.copy(deep=True)
    for metric in metrics:
        values = _numeric_for_reconciled_sum(result, metric)
        result[f"share_{metric}"] = np.nan
        total = result.loc[result["is_total"]].copy(deep=True)
        denominator_columns = list(total_columns)
        denominator = _wide_values(total, (metric,), denominator_columns)
        if denominator.duplicated(denominator_columns).any():
            raise ValueError(f"{metric}의 분모 행이 중복됩니다.")
        denominator = denominator.rename(columns={metric: f"denominator_{metric}"})
        result = result.merge(
            denominator,
            on=denominator_columns,
            how="left",
            validate="many_to_one",
        )
        denominator_values = pd.to_numeric(
            result[f"denominator_{metric}"], errors="coerce"
        )
        result[f"share_{metric}"] = values.to_numpy() / denominator_values.where(
            denominator_values.ne(0)
        ).to_numpy()
        result = result.drop(columns=[f"denominator_{metric}"])
    return result.copy(deep=True)


def _add_period_changes(frame, metrics):
    """분류별 기간 변화량과 변화율, 비중 변화 및 미산출 사유를 기록한다."""
    result = frame.copy(deep=True)
    baseline = result.loc[result["year"].eq(2020)].set_index("category", verify_integrity=True)
    final = result.loc[result["year"].eq(2024)].set_index("category", verify_integrity=True)
    if baseline.empty or not baseline.index.equals(final.index):
        raise ValueError("2020년과 2024년의 분류 항목이 서로 다릅니다.")

    # 관측값이 있는 때만 절대 차이를 계산하고 평균 업력은 년 단위로 설명한다.
    for metric in metrics:
        start = pd.to_numeric(baseline[metric], errors="coerce")
        end = pd.to_numeric(final[metric], errors="coerce")
        result[f"delta_2020_2024_{metric}"] = result["category"].map(end - start)
        if metric == "avg_age_years":
            continue
        # 적자 또는 적자 전환에 증가율을 붙이면 변화 방향을 오해할 수 있다.
        valid = start.gt(0) & end.ge(0)
        result[f"pct_change_2020_2024_{metric}"] = result["category"].map(
            (end / start.where(valid) - 1) * 100
        )
        reason = pd.Series("", index=start.index, dtype="string")
        reason.loc[start.le(0).fillna(False)] = "기준값 0 이하"
        reason.loc[end.lt(0).fillna(False)] = "종료값 음수"
        reason.loc[start.isna() | end.isna()] = "기준값 또는 종료값 결측"
        result[f"pct_change_reason_{metric}"] = result["category"].map(reason)
        share_column = f"share_{metric}"
        if share_column in frame:
            share_delta = (final[share_column] - baseline[share_column]) * 100
            result[f"delta_pp_2020_2024_share_{metric}"] = result["category"].map(share_delta)
    return result.copy(deep=True)


def build_industry_table(tables):
    """산업별 기업 수·고용·재무지표·내부 비중과 기간 변화를 만든다."""
    frame = _merge_industry_tables(tables)
    metrics = (
        "firm_count", "worker_count", "sales_billion_krw",
        "operating_profit_billion_krw", "assets_billion_krw", "liabilities_billion_krw",
    )
    result = _add_period_changes(_add_shares(frame, metrics), (*metrics, "avg_age_years"))
    result["worker_per_firm"] = pd.to_numeric(
        result["worker_count"], errors="coerce"
    ) / pd.to_numeric(result["firm_count"], errors="coerce").where(
        pd.to_numeric(result["firm_count"], errors="coerce").ne(0)
    )
    result["sales_per_firm_billion_krw"] = pd.to_numeric(
        result["sales_billion_krw"], errors="coerce"
    ) / pd.to_numeric(result["firm_count"], errors="coerce").where(
        pd.to_numeric(result["firm_count"], errors="coerce").ne(0)
    )
    return result.sort_values(["category_order", "year"]).reset_index(drop=True).copy(deep=True)


def build_distribution_table(tables, table_nos=("004", "005", "006")):
    """매출·종사자·자산 구간별 지표와 내부 비중 차이를 만든다."""
    sections = []
    for table_no in table_nos:
        frame = tables[table_no].copy(deep=True)
        metrics = [metric for metric in DEFAULT_METRICS if metric in frame.columns]
        frame["source_table_no"] = table_no
        frame = _add_shares(frame, metrics)
        if "share_worker_count" in frame and "share_firm_count" in frame:
            frame["gap_pp_worker"] = (
                frame["share_worker_count"] - frame["share_firm_count"]
            ) * 100
        if "share_sales_billion_krw" in frame and "share_firm_count" in frame:
            frame["gap_pp_sales"] = (
                frame["share_sales_billion_krw"] - frame["share_firm_count"]
            ) * 100
        sections.append(_add_period_changes(frame, metrics))
    result = pd.concat(sections, ignore_index=True, sort=False).copy(deep=True)
    return result


def build_age_table(tables):
    """업력 구간 분포와 산업별 평균 업력을 한 결과표로 묶는다."""
    grouped = build_distribution_table(tables, ("007",)).copy(deep=True)
    grouped["analysis_section"] = "business_age_group"
    industry_age = tables["001"][
        ["table_id", "table_no", "category", "category_order", "is_total", "year", "avg_age_years"]
    ].copy(deep=True)
    industry_age["analysis_section"] = "industry_average_age"
    result = pd.concat([grouped, industry_age], ignore_index=True, sort=False).copy(deep=True)
    return result


def build_criteria_table(tables, table_nos=("008", "009", "010")):
    """판정기준별 표의 공표 총계를 분모로 구성비와 비중 차이를 계산한다."""
    sections = []
    for table_no in table_nos:
        frame = tables[table_no].copy(deep=True)
        metrics = [metric for metric in DEFAULT_METRICS if metric in frame.columns]
        total_rows = frame.loc[frame["is_total"]].copy(deep=True)
        denominator_rows = _wide_values(
            total_rows,
            metrics,
            ["year", "criterion_code"],
        ).groupby(["year"], as_index=False)[list(metrics)].sum()
        frame = _wide_values(
            frame,
            metrics,
            ["table_id", "table_no", "category", "category_order", "is_total",
             "year", "eligibility_criterion", "criterion_code"] + [
                 f"{metric}_raw" for metric in metrics
             ] + [
                 f"{metric}_is_dash" for metric in metrics
             ] + [
                 f"{metric}_missing_reason" for metric in metrics
             ],
        )
        for metric in metrics:
            denom = denominator_rows[["year", metric]].rename(
                columns={metric: f"denominator_{metric}"}
            )
            frame = frame.merge(denom, on="year", how="left", validate="many_to_one")
            frame[f"share_{metric}"] = frame[metric] / frame[f"denominator_{metric}"].where(
                frame[f"denominator_{metric}"].ne(0)
            )
            # 비중 계산에 사용한 임시 0을 공개 절대값에 남기지 않는다.
            frame[metric] = frame[metric].mask(frame[f"{metric}_is_dash"])
            frame = frame.drop(columns=[f"denominator_{metric}"])
        if "share_worker_count" in frame:
            frame["gap_pp_worker"] = (
                frame["share_worker_count"] - frame["share_firm_count"]
            ) * 100
        if "share_sales_billion_krw" in frame:
            frame["gap_pp_sales"] = (
                frame["share_sales_billion_krw"] - frame["share_firm_count"]
            ) * 100
        sections.append(frame.assign(source_table_no=table_no))
    return pd.concat(sections, ignore_index=True, sort=False).copy(deep=True)


def build_change_decomposition(tables):
    """2023~2024년 기업 수 변화를 규모구간·판정기준 집계로 분해한다."""
    sections = []
    for table_no in ("004", "008", "010"):
        frame = tables[table_no].copy(deep=True)
        if table_no == "004":
            selected = frame.loc[~frame["is_total"]].copy(deep=True)
            selected["criterion_code"] = pd.NA
            selected["eligibility_criterion"] = pd.NA
            group_columns = ["category"]
            comparison_total = frame.loc[frame["is_total"]].copy(deep=True)
            total_by_year = _numeric_for_reconciled_sum(
                comparison_total, "firm_count"
            ).to_numpy()
            overall_change = float(total_by_year[-1] - total_by_year[-2])
            selected = selected.loc[selected["year"].isin((2023, 2024))].copy(deep=True)
            pivot = selected.pivot(index=group_columns, columns="year", values="firm_count")
            delta = (pivot[2024] - pivot[2023]).rename("delta_firm")
            result = delta.reset_index()
            result["criterion_code"] = pd.NA
            result["eligibility_criterion"] = pd.NA
            result["overall_delta"] = overall_change
            result["contribution_of_net_change_pct"] = np.where(
                overall_change != 0, result["delta_firm"] / overall_change * 100, np.nan
            )
            result["source_table_no"] = table_no
            sections.append(result)
            continue

        total_rows = frame.loc[frame["is_total"]].copy(deep=True)
        total_pivot = total_rows.pivot(
            index="criterion_code", columns="year", values="firm_count"
        )
        selected = frame.loc[
            frame["year"].isin((2023, 2024))
        ].copy(deep=True)
        detail_pivot = selected.pivot(
            index=["category", "criterion_code", "eligibility_criterion"],
            columns="year",
            values="firm_count",
        )
        detail_pivot["delta_firm"] = detail_pivot[2024] - detail_pivot[2023]
        detail = detail_pivot.reset_index()
        total_flags = selected[["category", "criterion_code", "is_total"]].drop_duplicates()
        detail = detail.merge(
            total_flags,
            on=["category", "criterion_code"],
            how="left",
            validate="many_to_one",
        )
        detail["overall_delta"] = detail["criterion_code"].map(
            (total_pivot[2024] - total_pivot[2023]).to_dict()
        )
        detail["contribution_of_net_change_pct"] = np.where(
            detail["overall_delta"].ne(0),
            detail["delta_firm"] / detail["overall_delta"] * 100,
            np.nan,
        )
        detail["source_table_no"] = table_no
        sections.append(detail)
    return pd.concat(sections, ignore_index=True, sort=False).copy(deep=True)


def build_manufacturing_table(tables):
    """제조업 중분류 표와 판정기준 표를 1:다 관계로 연결한다."""
    base = tables["003"].copy(deep=True)
    criteria = tables["011"].copy(deep=True)
    metrics = [metric for metric in DEFAULT_METRICS if metric in base.columns]
    base = _add_period_changes(_add_shares(base, metrics), metrics)
    base_columns = ["category", "year", "category_order", "is_total", *metrics]
    base_columns += [
        column for column in base.columns
        if column.startswith(("share_", "delta_2020_2024_", "delta_pp_", "pct_change_"))
    ]
    base_values = base[base_columns].copy(deep=True)
    criteria_values = _wide_values(
        criteria,
        metrics,
        ["category", "year", "criterion_code", "eligibility_criterion",
         *[f"{metric}_is_dash" for metric in metrics]],
    )
    joined = safe_merge(
        base_values,
        criteria_values,
        on=["category", "year"],
        how="outer",
        validate="one_to_many",
    ).copy(deep=True)
    if len(joined) != 520:
        raise ValueError(
            f"표 003×011 결합 행 수가 예상과 다릅니다: "
            f"확인값 {len(joined)}, 예상값 520"
        )

    total_criteria = joined.loc[joined["is_total"]].copy(deep=True)
    for metric in metrics:
        criterion_metric = f"{metric}_y"
        denominator = total_criteria[
            ["year", "criterion_code", criterion_metric]
        ].rename(columns={criterion_metric: f"denominator_{metric}"})
        joined = joined.merge(
            denominator,
            on=["year", "criterion_code"],
            how="left",
            validate="many_to_one",
        )
        joined[f"criterion_share_{metric}"] = joined[criterion_metric] / joined[
            f"denominator_{metric}"
        ].where(joined[f"denominator_{metric}"].ne(0))
        joined[criterion_metric] = joined[criterion_metric].mask(joined[f"{metric}_is_dash"])
        joined = joined.drop(columns=[f"denominator_{metric}", f"{metric}_is_dash"])
    result = joined.rename(
        columns={f"{metric}_x": f"base_{metric}" for metric in metrics}
        | {f"{metric}_y": f"criterion_{metric}" for metric in metrics}
    )
    return result.sort_values(
        ["category_order", "year", "criterion_code"]
    ).reset_index(drop=True).copy(deep=True)


def build_spike_table(tables):
    """전년 대비 25% 이상 변한 관측을 원인 미확인 검토 목록으로 만든다."""
    rows = []
    for table_no in ("001", "002", "004", "005", "006", "007"):
        frame = tables[table_no].loc[~tables[table_no]["is_total"]].sort_values(
            ["category", "year"]
        ).copy(deep=True)
        metrics = [
            metric for metric in frame.columns
            if metric in COUNT_METRICS + AMOUNT_METRICS + ("avg_age_years",)
        ]
        firm_counts = tables["001"][["category", "year", "firm_count"]].copy(deep=True)
        if table_no in ("001", "002"):
            frame = frame.merge(
                firm_counts,
                on=["category", "year"],
                how="left",
                suffixes=("", "_reference"),
                validate="many_to_one",
            )
        elif "firm_count" not in frame:
            frame = frame.merge(
                firm_counts,
                on=["category", "year"],
                how="left",
                suffixes=("", "_reference"),
                validate="many_to_one",
            )
        for metric in metrics:
            # 급변율은 공표 수치만 사용한다. 결측과 음수 기준값은 계산에서 제외한다.
            frame[f"__calc_{metric}"] = pd.to_numeric(frame[metric], errors="raise")
            frame[f"__previous_{metric}"] = frame.groupby("category")[
                f"__calc_{metric}"
            ].shift(1)
            frame[f"__pct_change_{metric}"] = (
                frame[f"__calc_{metric}"] / frame[f"__previous_{metric}"].where(
                    frame[f"__previous_{metric}"].gt(0) & frame[f"__calc_{metric}"].ge(0)
                ) - 1
            )
            spikes = frame.loc[
                frame[f"__pct_change_{metric}"].abs().ge(0.25)
            ].copy(deep=True)
            for _, observation in spikes.iterrows():
                count_column = "firm_count"
                if count_column not in observation or pd.isna(observation[count_column]):
                    small_n = pd.NA
                else:
                    small_n = int(observation[count_column]) <= 10
                rows.append({
                    "table_id": observation["table_id"],
                    "category": observation["category"],
                    "criterion_code": observation.get("criterion_code", pd.NA),
                    "metric": metric,
                    "year": int(observation["year"]),
                    "prev_value": observation[f"__previous_{metric}"],
                    "value": observation[f"__calc_{metric}"],
                    "pct_change": observation[f"__pct_change_{metric}"] * 100,
                    "small_n": small_n,
                    "co_movement": "미확인",
                    "cause_candidate": "미확인",
                    "status": "원자료·보도자료 확인 필요",
                })
    # 판정기준 총계 행은 네 범주 전체의 변화를 나타낸다.
    criteria_total = tables["010"].loc[tables["010"]["is_total"]].copy(deep=True)
    for criterion_code, group in criteria_total.groupby("criterion_code"):
        group = group.sort_values("year").copy(deep=True)
        for metric in ("firm_count",):
            values = pd.to_numeric(group[metric], errors="raise")
            previous = values.shift()
            changes = values / previous.where(previous.gt(0) & values.ge(0)) - 1
            for position in range(1, len(group)):
                if pd.notna(changes.iloc[position]) and abs(changes.iloc[position]) >= 0.25:
                    observation = group.iloc[position]
                    rows.append({
                        "table_id": observation["table_id"],
                        "category": observation["category"],
                        "criterion_code": criterion_code,
                        "metric": metric,
                        "year": int(observation["year"]),
                        "prev_value": values.iloc[position - 1],
                        "value": values.iloc[position],
                        "pct_change": changes.iloc[position] * 100,
                        "small_n": int(values.iloc[position]) <= 10,
                        "co_movement": "미확인",
                        "cause_candidate": "미확인",
                        "status": "원자료·보도자료 확인 필요",
                    })
    columns = [
        "table_id", "category", "criterion_code", "metric", "year",
        "prev_value", "value", "pct_change", "small_n", "co_movement",
        "cause_candidate", "status",
    ]
    return pd.DataFrame(rows, columns=columns).sort_values(
        ["table_id", "category", "criterion_code", "metric", "year"],
        na_position="first",
    ).reset_index(drop=True).copy(deep=True)


def _save_table(frame, filename):
    """표를 UTF-8-SIG CSV로 저장하고 저장 경로를 반환한다."""
    target = TABLE_DIR / filename
    frame.to_csv(target, index=False, encoding="utf-8-sig", lineterminator="\n")
    return target


def _setup_plot_style():
    """Windows 한글 글꼴과 그림 기본 해상도를 설정한다."""
    plt.rcParams["axes.unicode_minus"] = False
    if sys.platform == "win32":
        plt.rcParams["font.family"] = "Malgun Gothic"
    plt.rcParams["figure.dpi"] = 120


def _save_figure(fig, filename, source_note):
    """출처 메모를 포함해 그림을 저장하고 메모리의 그림 객체를 닫는다."""
    fig.text(0.01, 0.01, source_note, fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    target = FIGURE_DIR / filename
    fig.savefig(target, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return target


def make_figures(tables, outputs):
    """분석 결과에서 핵심 그림 F1~F8을 생성해 M1 그림 폴더에 저장한다."""
    _setup_plot_style()
    industry = outputs["T2"].loc[
        (outputs["T2"]["year"].eq(2024)) & ~outputs["T2"]["is_total"]
    ].copy(deep=True)
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    for axis, y_metric, title in (
        (axes[0], "share_worker_count", "종사자 수 비중"),
        (axes[1], "share_sales_billion_krw", "매출액 비중"),
    ):
        axis.scatter(
            industry["share_firm_count"] * 100,
            industry[y_metric] * 100,
            s=60,
            alpha=0.8,
            color="#276FBF",
        )
        label_categories = set(
            industry.nlargest(3, y_metric)["category"]
        ) | set(industry.nlargest(2, "share_firm_count")["category"])
        labeled_industries = industry.loc[
            industry["category"].isin(label_categories)
        ].reset_index(drop=True)
        for position, row in labeled_industries.iterrows():
            label_left = row["share_firm_count"] * 100 > axis.get_xlim()[1] * 0.9
            axis.annotate(
                row["category"],
                (row["share_firm_count"] * 100, row[y_metric] * 100),
                xytext=(-5 if label_left else 5, 5 + (position % 2) * 8),
                textcoords="offset points",
                fontsize=8,
                ha="right" if label_left else "left",
            )
        axis.set_xlabel("중견기업 내부 기업 수 비중 (%)")
        axis.set_ylabel(f"중견기업 내부 {title} (%)")
        axis.set_title(f"기업 수 비중과 {title} 비교 (2024)")
        axis.grid(alpha=0.25)
    _save_figure(
        fig,
        "F1_industry_share_scatter.png",
        "출처: KOSIS 중견기업 기본통계 DT_14217MBS_001·002; 분모: 각 표 공표 합계; 상위 산업만 표기, 전체는 T2",
    )

    metrics = (
        ("share_firm_count", "기업 수"),
        ("share_worker_count", "종사자 수"),
        ("share_sales_billion_krw", "매출액"),
    )
    fig, axes = plt.subplots(1, 3, figsize=(18, 8))
    detail = outputs["T2"].loc[~outputs["T2"]["is_total"]].copy(deep=True)
    for axis, (metric, label) in zip(axes, metrics):
        pivot = detail.pivot(index="category", columns="year", values=metric) * 100
        image = axis.imshow(pivot.to_numpy(), aspect="auto", cmap="YlGnBu")
        axis.set_title(f"{label} 비중 (%)")
        axis.set_xticks(range(len(pivot.columns)), labels=pivot.columns)
        axis.set_yticks(range(len(pivot.index)), labels=pivot.index, fontsize=8)
        fig.colorbar(image, ax=axis, fraction=0.046, pad=0.04)
    fig.suptitle("산업별 중견기업 내부 구성 변화 (2020-2024)")
    _save_figure(
        fig,
        "F2_industry_share_heatmap.png",
        "분모: 연도별 중견기업 표 공표 합계; 명목 매출 비중",
    )

    distribution = outputs["T3"].loc[
        outputs["T3"]["year"].eq(2024) & ~outputs["T3"]["is_total"]
    ].copy(deep=True)
    fig, axes = plt.subplots(1, 3, figsize=(18, 7))
    for axis, table_no in zip(axes, ("004", "005", "006")):
        subset = distribution.loc[distribution["source_table_no"].eq(table_no)].copy()
        subset = subset.sort_values("gap_pp_worker")
        positions = np.arange(len(subset))
        axis.barh(positions - 0.17, subset["gap_pp_worker"], height=0.32, label="고용 비중 - 기업 수")
        axis.barh(positions + 0.17, subset["gap_pp_sales"], height=0.32, label="매출 비중 - 기업 수")
        axis.axvline(0, color="#555555", linewidth=0.8)
        axis.set_yticks(positions, labels=subset["category"], fontsize=8)
        axis.set_title(f"{table_no} 규모 구간")
        axis.set_xlabel("비중 차이 (%p)")
        axis.grid(axis="x", alpha=0.2)
    axes[0].legend(fontsize=8)
    fig.suptitle("기업 규모 구간의 기업 수 대비 고용·매출 비중 (2024)")
    _save_figure(fig, "F3_size_share_gaps.png", "출처: KOSIS 중견기업 기본통계 DT_14217MBS_004-006")

    criteria = tables["010"].loc[tables["010"]["is_total"]].copy(deep=True)
    fig, axis = plt.subplots(figsize=(10, 6))
    for criterion_code, group in criteria.groupby("criterion_code"):
        group = group.sort_values("year")
        axis.plot(
            group["year"],
            _numeric_for_reconciled_sum(group, "firm_count"),
            marker="o",
            label=group["eligibility_criterion"].iloc[0],
        )
    axis.set_title("판정기준별 중견기업 수 추이")
    axis.set_xlabel("연도")
    axis.set_ylabel("기업 수 (개)")
    axis.set_xticks(YEARS)
    axis.grid(alpha=0.25)
    axis.legend()
    _save_figure(fig, "F4_criteria_firm_count_trend.png", "출처: KOSIS 중견기업 기본통계 DT_14217MBS_010")

    criteria_shares = outputs["T5"].loc[
        outputs["T5"]["source_table_no"].eq("010")
        & outputs["T5"]["is_total"]
        & outputs["T5"]["year"].eq(2024)
    ].copy(deep=True)
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    for axis, y_metric, label in (
        (axes[0], "share_worker_count", "종사자 수"),
        (axes[1], "share_sales_billion_krw", "매출액"),
    ):
        axis.scatter(
            criteria_shares["share_firm_count"] * 100,
            criteria_shares[y_metric] * 100,
            s=90,
            color="#D17A22",
        )
        for _, row in criteria_shares.iterrows():
            axis.annotate(
                row["eligibility_criterion"],
                (row["share_firm_count"] * 100, row[y_metric] * 100),
                xytext=(4, 4),
                textcoords="offset points",
                fontsize=8,
            )
        axis.set_xlabel("판정기준별 기업 수 비중 (%)")
        axis.set_ylabel(f"판정기준별 {label} 비중 (%)")
        axis.grid(alpha=0.25)
    fig.suptitle("판정기준별 기업 수 비중과 고용·매출 비중 (2024)")
    _save_figure(fig, "F5_criteria_share_scatter.png", "분모: 010 공표 총계의 4개 판정기준 합")

    decomposition = outputs["T6"].loc[
        outputs["T6"]["source_table_no"].eq("010")
        & outputs["T6"]["is_total"]
    ].copy(deep=True)
    fig, axis = plt.subplots(figsize=(10, 6))
    labels = decomposition.get(
        "eligibility_criterion", decomposition["criterion_code"]
    ).astype("string")
    axis.bar(labels, decomposition["delta_firm"], color="#2A9D8F")
    axis.axhline(0, color="#555555", linewidth=0.8)
    axis.set_title("판정기준별 기업 수 증감 (2023→2024)")
    axis.set_ylabel("기업 수 증감 (개)")
    axis.tick_params(axis="x", rotation=15)
    _save_figure(fig, "F6_criteria_change_2023_2024.png", "출처: KOSIS 중견기업 기본통계 DT_14217MBS_010")

    manufacturing = tables["003"].loc[
        tables["003"]["year"].eq(2024) & ~tables["003"]["is_total"]
    ].copy(deep=True)
    figure, axis = plt.subplots(figsize=(12, 8))
    firm_sizes = _numeric_for_reconciled_sum(manufacturing, "firm_count")
    workers = _numeric_for_reconciled_sum(manufacturing, "worker_count")
    sales = _numeric_for_reconciled_sum(manufacturing, "sales_billion_krw")
    max_size = max(float(firm_sizes.max()), 1.0)
    points = axis.scatter(
        workers,
        sales,
        s=(firm_sizes / max_size) * 650 + 15,
        alpha=0.65,
        color="#8A4FFF",
        edgecolors="white",
        linewidths=0.5,
    )
    manufacturing_detail = manufacturing.loc[
        manufacturing["category_order"].ne(0)
    ].copy(deep=True)
    label_categories = set(
        manufacturing_detail.nlargest(3, "worker_count")["category"]
    ) | set(manufacturing_detail.nlargest(3, "sales_billion_krw")["category"])
    labeled_manufacturing = manufacturing_detail.loc[
        manufacturing_detail["category"].isin(label_categories)
    ].reset_index(drop=True)
    for position, row in labeled_manufacturing.iterrows():
        label_left = row["worker_count"] > axis.get_xlim()[1] * 0.9
        axis.annotate(
            row["category"],
            (row["worker_count"], row["sales_billion_krw"]),
            xytext=(-4 if label_left else 4, 4 + (position % 3) * 7),
            textcoords="offset points",
            fontsize=7,
            ha="right" if label_left else "left",
        )
    axis.set_title("제조업 중분류별 고용·매출·기업 수 (2024)")
    axis.set_xlabel("종사자 수 (명)")
    axis.set_ylabel("매출액 (십억원, 명목)")
    axis.grid(alpha=0.2)
    axis.text(
        0.99, 0.01, "원 크기 ∝ 기업 수", transform=axis.transAxes,
        ha="right", fontsize=8,
    )
    _save_figure(
        figure,
        "F7_manufacturing_bubble.png",
        "출처: KOSIS 중견기업 기본통계 DT_14217MBS_003; 상위 산업만 표기, 전체는 T7",
    )

    change_data = outputs["T2"].loc[
        outputs["T2"]["year"].eq(2024) & ~outputs["T2"]["is_total"]
    ].copy(deep=True)
    change_metrics = (
        ("pct_change_2020_2024_worker_count", "종사자 수 변화율"),
        ("pct_change_2020_2024_sales_billion_krw", "매출액 변화율"),
    )
    figure, axes = plt.subplots(1, 2, figsize=(16, 7))
    for axis, (y_metric, y_label) in zip(axes, change_metrics):
        x_metric = "pct_change_2020_2024_firm_count"
        axis.axhline(0, color="#555555", linewidth=0.8)
        axis.axvline(0, color="#555555", linewidth=0.8)
        axis.scatter(
            change_data[x_metric],
            change_data[y_metric],
            s=55,
            alpha=0.8,
            color="#276FBF",
        )
        label_indices = sorted(set(
            change_data[x_metric].abs().nlargest(4).index
        ) | set(change_data[y_metric].abs().nlargest(4).index))
        labeled = change_data.loc[label_indices].reset_index(drop=True)
        for position, row in labeled.iterrows():
            axis.annotate(
                row["category"],
                (row[x_metric], row[y_metric]),
                xytext=(4, 4 + (position % 3) * 6),
                textcoords="offset points",
                fontsize=8,
            )
        axis.set_xlabel("기업 수 변화율 (2020→2024, %)")
        axis.set_ylabel(f"{y_label} (2020→2024, %)")
        axis.set_title(f"기업 수와 {y_label} 비교")
        axis.grid(alpha=0.25)
    figure.suptitle("산업별 기업 수 변화와 고용·매출 변화 (2020→2024)")
    _save_figure(
        figure,
        "F8_industry_change_scatter.png",
        "출처: KOSIS 중견기업 기본통계 DT_14217MBS_001·002; 산업별 집계 변화의 탐색적 비교, 인과·유의성 결론 아님; 전체는 T2",
    )


def _write_run_summary(tables, validation, outputs):
    """실행 입력·검증·산출물 수와 해석 한계를 Markdown으로 기록한다."""
    source_lines = [
        f"- 표 {table['table_no']} `{table['table_id']}`: "
        f"{len(tables[table['table_no']]):,}행"
        for table in TABLES
    ]
    validation_lines = [
        f"- {row.check}: {row.status}, 최대 차이 {row.max_abs_difference:g}, "
        f"허용오차 {row.tolerance:g}"
        + (f", 메모: {row.note}" if row.note else "")
        for row in validation.itertuples(index=False)
    ]
    output_lines = [
        f"- {table_name}: {len(frame):,}행"
        for table_name, frame in outputs.items()
    ]
    output_lines.extend([
        "- B1_annual_overview.csv: 2020~2024년 전체 기초통계",
        "- R1_question_output_map.csv: 분석질문·표·그림 연결표",
        f"- V_data_validation.csv: {len(validation):,}개 검증 항목",
    ])
    content = "\n".join([
        "# M1 EDA 실행 기록",
        "",
        "실행 스크립트: `analysis/M1_structure/preprocess.py`, `analysis/M1_structure/analysis.py`",
        "기준 문서: `analysis/M1_structure/eda_plan.md`, `analysis/M1_structure/eda_spec.md`",
        "원본은 수정하지 않았으며 통계적 결측 대치는 수행하지 않았습니다. 각 표의 총계·세부합 검증 후, 합계 대조와 표 내부 비중 산출에서만 dash 셀을 임시 0으로 계산했습니다. 가중치 적용으로 합계가 다를 수 있다는 메타데이터 주석과 실제 대조 차이를 검증 CSV에 구분해 기록했습니다. 원본 dash 표시는 정제 CSV의 `*_raw`, `*_is_dash`, `*_missing_reason`에 남아 있습니다.",
        "",
        "## 정제 데이터 행 수",
        *source_lines,
        "",
        "## 정합성 확인",
        *validation_lines,
        "",
        "## 생성 표",
        *output_lines,
        "",
        "## 보고서 작성 자료",
        "- `reports/analysis_report_materials.md`: 데이터 개요, 기초통계, 질문별 산출물, 내부 관찰 및 검증 메모",
        f"- 분석 그림: {len(list(FIGURE_DIR.glob('F*.png')))}개",
        "",
        "## 해석 한계",
        "- 산업별 값은 집계치이며 기업 단위 추적 자료가 아닙니다.",
        "- 명목 매출은 실질 성장률이 아닙니다.",
        "- 산업별 고용·매출 변화 산점도는 탐색용이며 인과·유의성 검정 결과가 아닙니다.",
        "- 외부자료를 아직 확보하지 않았다면 국가 경제 전체의 중견기업 기여율을 계산하지 않습니다.",
    ])
    (REPORT_DIR / "eda_run_summary.md").write_text(content + "\n", encoding="utf-8")


def run_analysis():
    """정제 데이터 사본을 읽고 검증한 뒤 표와 그림을 생성한다."""
    for directory in (TABLE_DIR, FIGURE_DIR, REPORT_DIR):
        directory.mkdir(parents=True, exist_ok=True)

    plan_path = ROOT / "analysis" / "M1_structure" / "eda_plan.md"
    spec_path = ROOT / "analysis" / "M1_structure" / "eda_spec.md"
    if not plan_path.is_file() or not spec_path.is_file():
        raise FileNotFoundError(
            "분석 전에 eda_plan.md와 eda_spec.md 파일이 모두 있어야 합니다."
        )

    tables = {
        table["table_no"]: M1_processed_table(table["table_no"]).copy(deep=True)
        for table in TABLES
    }
    validation = validate_source_totals(tables)
    outputs = {
        "T2": build_industry_table(tables),
        "T3": build_distribution_table(tables),
        "T4": build_age_table(tables),
        "T5": build_criteria_table(tables),
        "T6": build_change_decomposition(tables),
        "T7": build_manufacturing_table(tables),
        "T8": build_spike_table(tables),
    }
    filenames = {
        "T2": "T2_industry_structure.csv",
        "T3": "T3_size_distribution.csv",
        "T4": "T4_business_age.csv",
        "T5": "T5_eligibility_criteria.csv",
        "T6": "T6_firm_count_change_decomposition.csv",
        "T7": "T7_manufacturing_structure.csv",
        "T8": "T8_spike_review.csv",
        "V": "V_data_validation.csv",
    }
    for key, frame in outputs.items():
        _save_table(frame, filenames[key])
    _save_table(validation, filenames["V"])
    make_figures(tables, outputs)
    write_report_materials(tables, outputs, validation)
    _write_run_summary(tables, validation, outputs)
    portfolio_result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "update_member_portfolio.py")],
        cwd=ROOT,
        check=False,
    )
    if portfolio_result.returncode:
        raise RuntimeError(
            "member_01 포트폴리오 자동 갱신에 실패했습니다. "
            f"종료 코드: {portfolio_result.returncode}"
        )
    for key, frame in outputs.items():
        print(f"{key}: {len(frame):,}행 → outputs/M1_structure/tables/{filenames[key]}")
    print("보고서 작성 자료와 member_01 포트폴리오를 자동 갱신했습니다.")
    print("EDA 표와 그래프 생성 완료.")
    return outputs


if __name__ == "__main__":
    run_analysis()
