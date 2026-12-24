"""M1 분석 결과를 보고서 작성용 표와 요약 자료로 정리한다.

Python 기본 라이브러리 datetime·pathlib와 외부 패키지 pandas를 사용한다.
pandas는 저장소 루트의 requirements.txt로 설치하며, preprocess 모듈은
상위 M1 분석 폴더의 프로젝트 코드다.
"""
# 직접 실행하지 않는 보조 모듈입니다. 보고서 자료 생성은 analysis.py에서 실행합니다:
# uv run --no-sync python analysis\M1_structure\analysis.py
# datetime·pathlib는 기본 라이브러리, pandas는 외부 패키지다.
from datetime import datetime
from pathlib import Path

import pandas as pd

# 같은 폴더의 전처리 코드에서 실제 원본 표 목록을 재사용한다.
from preprocess import TABLES
from question_plan import read_question_plan

ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = ROOT / "outputs" / "M1_structure"
TABLE_DIR = OUTPUT_DIR / "tables"
REPORT_DIR = OUTPUT_DIR / "reports"

QUESTION_ROWS = (
    {
        "question_id": "Q1",
        "output_tables": "T1_criteria_definition_summary.csv",
        "output_figures": "해당 없음",
        "status": "부분 확인; 2020~2024 시행령 연혁·공시기업 정의·범주 중복은 미확인",
        "interpretation_limit": "법 제2조와 2024년 기준은 1차 확인; 연도별 시행령 연혁·공시기업 정의·범주 배정 규칙은 미확인",
        "source_references": "outputs/M1_structure/tables/T1_criteria_definition_summary.csv; data/reference/M1_structure/04_law_policy/law_policy_reference.md",
    },
    {
        "question_id": "Q2",
        "output_tables": "B1_annual_overview.csv; T2_industry_structure.csv",
        "output_figures": "F2_industry_share_heatmap.png",
        "status": "내부 자료 산출 완료",
        "interpretation_limit": "중견기업 내부 집계이며 기업 단위 추적이나 인과 분석이 아님",
        "source_references": "-",
    },
    {
        "question_id": "Q3",
        "output_tables": "T2_industry_structure.csv",
        "output_figures": "F1_industry_share_scatter.png",
        "status": "내부 자료 산출 완료",
        "interpretation_limit": "분모는 각 표·연도의 공표 총계이며 국가 산업 전체 비중이 아님",
        "source_references": "-",
    },
    {
        "question_id": "Q4",
        "output_tables": "T2_industry_structure.csv",
        "output_figures": "F8_industry_change_scatter.png",
        "status": "탐색적 내부 비교 산출 완료",
        "interpretation_limit": "산업별 집계 변화의 시각 비교이며 상관·인과·유의성 결론이 아님",
        "source_references": "-",
    },
    {
        "question_id": "Q5",
        "output_tables": "T3_size_distribution.csv",
        "output_figures": "F3_size_share_gaps.png",
        "status": "내부 자료 산출 완료",
        "interpretation_limit": "매출·종사자·자산 구간표 간 기업별 이동은 확인할 수 없음",
        "source_references": "-",
    },
    {
        "question_id": "Q6",
        "output_tables": "T7_manufacturing_structure.csv",
        "output_figures": "F7_manufacturing_bubble.png",
        "status": "내부 분석 완료; 제조업 관련 외부 시계열·연구 미확보",
        "interpretation_limit": "제조업 전체의 국민경제 기여나 고용 효과를 이 자료만으로 단정하지 않음",
        "source_references": "data/reference/M1_structure/05_macro_context/macro_context_note.md; data/reference/M1_structure/03_press_releases/README.md (참고 후보, 분석 미사용)",
    },
    {
        "question_id": "Q7",
        "output_tables": "호환 가능한 외부자료 확보 후 추가",
        "output_figures": "호환성 확인 후 결정",
        "status": "후보 출처만 기록; 비교용 외부 KOSIS CSV 미다운로드·호환성 미확인",
        "interpretation_limit": "기업체·사업체 단위, 기간, 분류, 단위와 분모를 맞춰야 함",
        "source_references": "data/reference/M1_structure/01_firm_size_structure/source_card.md; data/reference/M1_structure/02_industry_denominator/source_card.md; data/reference/M1_structure/99_mappings/ksic_mapping_note.md (후보만)",
    },
    {
        "question_id": "Q8",
        "output_tables": "B1_annual_overview.csv; T2_industry_structure.csv; T3_size_distribution.csv; T7_manufacturing_structure.csv",
        "output_figures": "해당 분석의 근거 그림 참조",
        "status": "내부 근거 종합 완료; Q1·Q6·Q7 보완 필요",
        "interpretation_limit": "자료가 보여주는 사실과 정책 효과·기업 전략 판단을 구분함",
        "source_references": "Q1·Q6·Q7의 출처 및 확보 상태 참고",
    },
    {
        "question_id": "S1",
        "question": "업력 구간 및 산업별 평균 업력 보조 분석",
        "output_tables": "T4_business_age.csv",
        "output_figures": "별도 그림 없음",
        "status": "내부 자료 산출 완료",
        "interpretation_limit": "평균 업력과 재무 특성의 상관분석은 수행하지 않음",
        "source_references": "-",
    },
    {
        "question_id": "S2",
        "question": "판정기준별 기업 수·고용·매출 구성 보조 분석",
        "output_tables": "T5_eligibility_criteria.csv",
        "output_figures": "F4_criteria_firm_count_trend.png; F5_criteria_share_scatter.png",
        "status": "내부 자료 산출 완료",
        "interpretation_limit": "표에 공표된 기준별 집계 비교이며 기업별 원인 분석이 아님",
        "source_references": "-",
    },
    {
        "question_id": "S3",
        "question": "2023~2024년 집계 범주별 기업 수 증감 보조 분석",
        "output_tables": "T6_firm_count_change_decomposition.csv",
        "output_figures": "F6_criteria_change_2023_2024.png",
        "status": "내부 자료 산출 완료",
        "interpretation_limit": "집계 범주의 증감 기여이며 기업별 진입·이동 분석이 아님",
        "source_references": "-",
    },
    {
        "question_id": "S4",
        "question": "전년 대비 급변값 확인 목록",
        "output_tables": "T8_spike_review.csv",
        "output_figures": "해당 없음",
        "status": "확인 후보 산출 완료",
        "interpretation_limit": "변화 원인은 별도 원자료·공식 설명 확인 전까지 미확인",
        "source_references": "-",
    },
)

INTERNAL_SCOPE = "KOSIS 「중견기업 기본통계」의 중견기업 공표 집계, 2020~2024년"
QUESTION_SCOPE = {
    "Q1": "법령·공식 안내와 2024년 지정기준 참고. 2020~2024년 전체 시행령 연혁은 미확인. 수치 비교 분모는 해당 없음.",
    "Q2": "DT_14217MBS_001·002. 기업 수(개), 종사자 수(명), 평균 업력(년), 재무 금액(명목 십억원). 비중 분모는 같은 표·연도 공표 총계.",
    "Q3": "DT_14217MBS_001·002. 내부 구성비(%), 비중 차이(%p), 종사자 수/기업 수(명/개), 매출/기업 수(명목 십억원/개). 구성비 분모는 같은 표·연도 공표 총계.",
    "Q4": "DT_14217MBS_001·002. 산업별 2020→2024년 상대 변화율(%). 분모는 동일 산업·지표의 2020년 공표값. 매출은 명목액.",
    "Q5": "DT_14217MBS_004·005·006. 기업 수(개), 종사자 수(명), 명목 매출(십억원), 구성비(%), 비중 차이(%p). 분모는 해당 구간표·연도의 공표 총계.",
    "Q6": "DT_14217MBS_003의 제조업 중분류 공표값. T7에서 011 판정기준별 행에 반복된 기본 집계는 중분류·연도당 한 번만 사용. 단위는 개·명·명목 십억원. 구성비의 분모는 003 제조업 공표 합계.",
    "Q7": "외부 비교 CSV 미확보. 비교 기간, 모집단, 기업체/사업체 단위, KSIC 분류, 지표 단위와 전체 분모는 원문 확인 후 확정.",
    "Q8": "Q1~Q7의 확인 범위와 출처를 따름. 내부 근거는 001~006의 중견기업 집계이며 추가 기여율·공통 분모는 적용하지 않음.",
}

ANNUAL_COLUMNS = (
    "year",
    "firm_count",
    "worker_count",
    "avg_age_years",
    "sales_billion_krw",
    "operating_profit_billion_krw",
    "assets_billion_krw",
    "liabilities_billion_krw",
)


def _format_number(value):
    """숫자를 천 단위 구분 기호가 있는 보고서용 문자열로 바꾼다."""
    if pd.isna(value):
        return "미확인"
    number = float(value)
    if number.is_integer():
        return f"{int(number):,}"
    return f"{number:,.1f}"


def _format_percent(value):
    """백분율을 부호와 소수점 한 자리 형식으로 표시한다."""
    if pd.isna(value):
        return "계산 불가"
    return f"{float(value):+.1f}%"


def _make_annual_overview(analysis_outputs):
    """T2 총계 행에서 2020~2024년 기초통계표를 만들고 기간을 검증한다."""
    industry = analysis_outputs["T2"]
    annual = industry.loc[industry["is_total"], list(ANNUAL_COLUMNS)].copy(deep=True)
    annual = annual.sort_values("year").reset_index(drop=True)
    expected_years = {2020, 2021, 2022, 2023, 2024}
    if set(pd.to_numeric(annual["year"], errors="raise").astype(int)) != expected_years:
        raise ValueError("보고서 기초통계표의 연도가 2020~2024년과 일치하지 않습니다.")
    annual.insert(
        0,
        "source_table_ids",
        "DT_14217MBS_001; DT_14217MBS_002",
    )
    return annual


def _require_rows(frame, label):
    """보고서 요약에 필요한 행이 없으면 명확한 오류를 발생시킨다."""
    if frame.empty:
        raise ValueError(f"{label} 보고서 요약에 사용할 행이 없습니다.")
    return frame


def _make_size_and_manufacturing_lines(analysis_outputs):
    """2024년 규모·제조업 결과에서 보고서용 상위 항목 문장을 만든다."""
    size = analysis_outputs["T3"].loc[
        analysis_outputs["T3"]["source_table_no"].astype(str).eq("004")
        & analysis_outputs["T3"]["year"].eq(2024)
        & ~analysis_outputs["T3"]["is_total"]
    ].copy(deep=True)
    size = _require_rows(size, "Q5 규모 구간")
    size_line = ", ".join(
        f"{row.category} (기업 수 {_format_number(row.share_firm_count * 100)}%, "
        f"매출 {_format_number(row.share_sales_billion_krw * 100)}%)"
        for _, row in size.nlargest(3, "share_sales_billion_krw").iterrows()
    )

    manufacturing = analysis_outputs["T7"].loc[
        analysis_outputs["T7"]["year"].eq(2024)
        & ~analysis_outputs["T7"]["is_total"]
    ].drop_duplicates("category").copy(deep=True)
    manufacturing = _require_rows(manufacturing, "Q6 제조업 중분류")
    manufacturing_worker_line = ", ".join(
        f"{row.category} {_format_number(row.base_worker_count)}명"
        for row in manufacturing.nlargest(3, "base_worker_count").itertuples(index=False)
    )
    manufacturing_sales_line = ", ".join(
        f"{row.category} {_format_number(row.base_sales_billion_krw)}십억원"
        for row in manufacturing.nlargest(3, "base_sales_billion_krw").itertuples(index=False)
    )
    return size_line, manufacturing_worker_line, manufacturing_sales_line


def _question_observations(analysis_outputs, annual, size_line,
                           manufacturing_worker_line, manufacturing_sales_line):
    """질문별 관찰 사실을 만들고 표·그림 연결표에 추가한다."""
    first = annual.iloc[0]
    last = annual.iloc[-1]
    industry = analysis_outputs["T2"]
    latest = industry.loc[industry["year"].eq(last["year"]) & ~industry["is_total"]]
    worker_leader = latest.loc[latest["worker_per_firm"].idxmax()]
    sales_leader = latest.loc[latest["sales_per_firm_billion_krw"].idxmax()]
    divergence = latest.loc[
        latest["pct_change_2020_2024_firm_count"].gt(0)
        & latest["pct_change_2020_2024_worker_count"].lt(0)
    ].sort_values("pct_change_2020_2024_worker_count")
    divergence_line = "기업 수 증가와 고용 감소가 함께 나타난 산업은 없습니다."
    if not divergence.empty:
        row = divergence.iloc[0]
        divergence_line = (
            f"{row['category']}의 기업 수는 {_format_percent(row['pct_change_2020_2024_firm_count'])}, "
            f"종사자 수는 {_format_percent(row['pct_change_2020_2024_worker_count'])}, "
            f"명목 매출은 {_format_percent(row['pct_change_2020_2024_sales_billion_krw'])} 변했습니다."
        )
    size = analysis_outputs["T3"]
    sales_bins = size.loc[size["source_table_no"].astype(str).eq("004") & ~size["is_total"]]
    largest_bin = sales_bins.sort_values("category_order").iloc[-1]["category"]
    bin_start = sales_bins.loc[sales_bins["category"].eq(largest_bin) & sales_bins["year"].eq(first["year"])].iloc[0]
    bin_end = sales_bins.loc[sales_bins["category"].eq(largest_bin) & sales_bins["year"].eq(last["year"])].iloc[0]
    sales_share_change = (bin_end["share_sales_billion_krw"] - bin_start["share_sales_billion_krw"]) * 100
    manufacturing_total = analysis_outputs["T7"].loc[
        analysis_outputs["T7"]["is_total"], ["year", "base_worker_count", "base_sales_billion_krw"]
    ].drop_duplicates().set_index("year")
    mfg_start = manufacturing_total.loc[first["year"]]
    mfg_end = manufacturing_total.loc[last["year"]]
    observations = {
        "Q1": (
            "EDA 계획과 법령 참고 노트는 주된 업종의 중소기업 규모 기준과 평균매출액등, "
            "자산총액, 출자·지배 관계에 따른 독립성 요건을 확인 항목으로 정리합니다. "
            "중소기업 유예기간, 공공기관 및 상호출자제한기업집단 소속 등 제외 요건도 함께 확인합니다. "
            "2020~2024년 시행령 전체 연혁, 통계표의 공시기업 정의와 범주 중복 배정 규칙은 미확인입니다."
        ),
        "Q2": (
            f"2020~2024년 공표 총계에서 기업 수는 {_format_number(first['firm_count'])}개에서 "
            f"{_format_number(last['firm_count'])}개, 종사자 수는 "
            f"{_format_number(first['worker_count'])}명에서 {_format_number(last['worker_count'])}명, "
            f"매출액은 {_format_number(first['sales_billion_krw'])}십억원에서 "
            f"{_format_number(last['sales_billion_krw'])}십억원으로 변했습니다."
        ),
        "Q3": ". ".join(
            _top_industries(analysis_outputs["T2"], metric, label).removeprefix("- ")
            for metric, label in (
                ("firm_count", "기업 수"),
                ("worker_count", "종사자 수"),
                ("sales_billion_krw", "매출액"),
            )
        ) + (
            f". 집계 기반 기업당 종사자 수는 {worker_leader['category']} "
            f"{_format_number(worker_leader['worker_per_firm'])}명/개, 기업당 명목 매출은 "
            f"{sales_leader['category']} {_format_number(sales_leader['sales_per_firm_billion_krw'])}십억원/개가 가장 높았습니다."
        ),
        "Q4": (
            f"2020→2024년 {divergence_line} "
            f"기업 수 증가와 고용 감소가 함께 나타난 산업은 {len(divergence)}개입니다."
        ),
        "Q5": (
            f"매출액 {largest_bin} 구간의 2024년 기업 수 비중은 "
            f"{_format_percent(bin_end['share_firm_count'] * 100)}, 명목 매출 비중은 "
            f"{_format_percent(bin_end['share_sales_billion_krw'] * 100)}입니다. "
            f"이 구간의 명목 매출 비중은 2020년 대비 {sales_share_change:+.2f}%p 변했습니다. "
            f"2024년 매출 비중 상위 구간은 {size_line}입니다."
        ),
        "Q6": (
            f"2024년 제조업 중분류별 종사자 수 상위는 {manufacturing_worker_line}, "
            f"매출액 상위는 {manufacturing_sales_line}입니다. 2020→2024년 제조업 공표 합계의 "
            f"고용은 {_format_number(mfg_start['base_worker_count'])}명에서 {_format_number(mfg_end['base_worker_count'])}명으로, "
            f"명목 매출은 {_format_number(mfg_start['base_sales_billion_krw'])}십억원에서 "
            f"{_format_number(mfg_end['base_sales_billion_krw'])}십억원으로 변했습니다. 제조업 외부 통계·연구는 "
            "출처 후보만 기록되어 있고 실제 수치 분석에는 사용하지 않았습니다."
        ),
        "Q7": "DT_BR_A002와 DT_BR_A001 등 비교 후보만 기록되어 있습니다. 외부 KOSIS CSV를 확보하지 않아 중견기업의 상대적 위치는 계산하지 않았습니다.",
        "Q8": (
            f"공표 기업 수는 {_format_number(first['firm_count'])}개에서 {_format_number(last['firm_count'])}개로 늘었고, "
            f"기업 수가 늘면서 고용이 줄어든 산업도 {len(divergence)}개였습니다(Q2~Q4). "
            f"정책 검토에서는 산업별 고용 변화가 신규 편입·이탈, 기존 기업의 고용 변동, 판정기준 중 무엇과 관련되는지 질문할 수 있습니다(Q1·Q4). "
            f"사업구조 검토에서는 {largest_bin} 구간의 기업 수와 매출 비중 차이, 제조업 중분류별 고용·매출 구성이 "
            "개별 기업의 사업 포트폴리오와 어떻게 다른지 확인할 수 있습니다(Q5·Q6). "
            "이를 판단하려면 기업별 장기자료와 내부 사업부 자료가 필요하고, 경제 전체에서의 역할을 판단하려면 Q7의 호환 분모가 필요합니다."
        ),
    }

    age_groups = _require_rows(
        analysis_outputs["T4"].loc[
            analysis_outputs["T4"]["analysis_section"].eq("business_age_group")
            & analysis_outputs["T4"]["year"].eq(2024)
            & ~analysis_outputs["T4"]["is_total"]
        ],
        "S1 업력 구간",
    )
    age_top = age_groups.nlargest(3, "share_firm_count")
    observations["S1"] = "2024년 기업 수 비중 상위 업력 구간: " + ", ".join(
        f"{row.category} {_format_number(row.share_firm_count * 100)}%"
        for row in age_top.itertuples(index=False)
    ) + "."

    criteria = _require_rows(
        analysis_outputs["T5"].loc[
            analysis_outputs["T5"]["source_table_no"].astype(str).eq("010")
            & analysis_outputs["T5"]["year"].eq(2024)
            & analysis_outputs["T5"]["is_total"]
        ],
        "S2 판정기준별 구성",
    )
    criteria_top = criteria.nlargest(3, "share_firm_count")
    observations["S2"] = "2024년 공표 판정기준 범주 중 기업 수 비중 상위: " + ", ".join(
        f"{row.eligibility_criterion} {_format_number(row.share_firm_count * 100)}%"
        for row in criteria_top.itertuples(index=False)
    ) + ". 범주 간 중복·정의는 원문 설명을 확인해야 합니다."

    changes = _require_rows(
        analysis_outputs["T6"].loc[
            analysis_outputs["T6"]["source_table_no"].astype(str).eq("004")
        ],
        "S3 규모 구간별 증감",
    )
    changes_top = changes.nlargest(3, "delta_firm")
    observations["S3"] = "2023~2024년 기업 수 증가 상위 매출액 구간: " + ", ".join(
        f"{row.category} {_format_number(row.delta_firm)}개"
        for row in changes_top.itertuples(index=False)
    ) + ". 집계 구간의 증감이며 기업별 진입·이동을 뜻하지 않습니다."

    spike_count = len(analysis_outputs["T8"])
    observations["S4"] = (
        f"전년 대비 급변 확인 후보 {spike_count}건을 목록화했습니다. "
        "후보 수는 오류 건수나 원인 확인 건수가 아닙니다."
    )

    _, questions = read_question_plan()
    rows = []
    for row in QUESTION_ROWS:
        question_id = row["question_id"]
        scope = QUESTION_SCOPE.get(question_id, "")
        if question_id in {"Q2", "Q3", "Q4", "Q5", "Q6", "Q8"}:
            scope = f"{INTERNAL_SCOPE}. {scope}"
        rows.append({
            **row,
            "question": questions.get(question_id, row.get("question")),
            "current_observation": observations[question_id],
            "data_scope": scope,
        })
    return pd.DataFrame(rows).copy(deep=True)


def _top_industries(industry, metric, label):
    """2024년 중견기업 내부 비중 상위 산업 3개를 문자열로 만든다."""
    year_data = industry.loc[
        industry["year"].eq(2024) & ~industry["is_total"]
    ].copy(deep=True)
    share_column = f"share_{metric}"
    top_rows = year_data.nlargest(3, share_column)
    values = ", ".join(
        f"{row['category']} {_format_number(row[share_column] * 100)}%"
        for _, row in top_rows.iterrows()
    )
    return f"- 2024년 {label} 비중 상위 산업(중견기업 내부): {values}"


def _report_markdown(source_tables, analysis_outputs, validation, annual, question_map,
                     size_line, manufacturing_worker_line, manufacturing_sales_line):
    """데이터·기초통계·질문별 근거·검증 한계를 Markdown으로 작성한다."""
    generated_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M")
    source_lines = [
        f"| {table['table_no']} | `{table['table_id']}` | "
        f"{len(source_tables[table['table_no']]):,} |"
        for table in TABLES
    ]
    annual_lines = []
    for row in annual.to_dict(orient="records"):
        annual_lines.append(
            "| "
            + " | ".join(
                str(int(row["year"]))
                if column == "year"
                else _format_number(row[column])
                for column in ANNUAL_COLUMNS
            )
            + " |"
        )

    first = annual.iloc[0]
    last = annual.iloc[-1]
    change_lines = []
    for metric, label in (
        ("firm_count", "기업 수"),
        ("worker_count", "종사자 수"),
        ("sales_billion_krw", "매출액"),
        ("operating_profit_billion_krw", "영업이익"),
        ("assets_billion_krw", "자산"),
        ("liabilities_billion_krw", "부채"),
    ):
        start = float(first[metric])
        end = float(last[metric])
        percent = (end / start - 1) * 100 if start else float("nan")
        change_lines.append(
            f"- {label}: {_format_number(start)}에서 {_format_number(end)}로 "
            f"{_format_number(end - start)} 변화 ({_format_percent(percent)})."
        )

    industry = analysis_outputs["T2"]
    question_lines = [
        "| "
        + " | ".join(
            str(getattr(row, column)).replace("|", "\\|")
            for column in (
                "question_id",
                "question",
                "output_tables",
                "output_figures",
                "status",
                "data_scope",
                "interpretation_limit",
                "source_references",
            )
        )
        + " |"
        for row in question_map.itertuples(index=False)
    ]
    review_notes = validation.loc[validation["status"].eq("review_note")]
    validation_lines = [
        f"- `{row.check}`: 최대 차이 {_format_number(row.max_abs_difference)}, "
        f"허용오차 {_format_number(row.tolerance)}. {row.note or '세부 내용은 검증표 참조'}"
        for row in review_notes.itertuples(index=False)
    ]
    if not validation_lines:
        validation_lines = ["- `review_note` 항목이 없습니다."]

    return "\n".join([
        "# M1 보고서 작성용 분석 자료",
        "",
        f"> 자동 생성 시각: {generated_at}. 이 문서는 최종 보고서가 아니라 표·그림·관찰을 연결하는 작성 자료입니다. 분석을 다시 실행하면 갱신됩니다.",
        "",
        "## 1. 데이터 개요",
        "",
        "실제 확보된 KOSIS 「중견기업 기본통계」 11개 표를 사용했습니다. 기간은 2020~2024년이며, 아래 행 수는 정제본 기준입니다.",
        "",
        "| 표 | KOSIS 표 ID | 정제 행 수 |",
        "| --- | --- | ---: |",
        *source_lines,
        "",
        "주요 단위는 기업 수(개), 종사자 수(명), 평균 업력(년), 금액(십억원)입니다. 저장된 원문에서 확인되지 않은 모집단·이용조건은 추측하지 않습니다. 현재 이 분석에는 외부 비교자료가 포함되지 않았습니다.",
        "",
        "## 2. 전처리·분석 기준",
        "",
        "- 원본은 읽기만 하고 정제본은 `data/processed/M1_structure/`에 별도로 저장합니다.",
        "- 숫자 형식·연도·분류·중복 키를 확인하며, `-`와 빈칸은 결측 사유를 구분해 보존합니다. 통계적 대치는 하지 않습니다.",
        "- 합계 대조와 표 내부 비중 계산에서만 검증 후 대시 셀을 임시 0으로 계산하며, 정제 데이터의 원문값은 바꾸지 않습니다.",
        "- 표 001과 002는 연도·산업으로 결합합니다. 기업 식별자가 없어 기업 단위 분석으로 해석하지 않습니다.",
        "- 비중은 각 표·연도의 공표 총계를 분모로 사용합니다. 외부 산업 전체 분모와 호환성이 확인되기 전까지 산업 내 중견기업 비율이나 경제 전체 기여율을 계산하지 않습니다.",
        "",
        "## 3. 기초통계 요약",
        "",
        "아래 표는 산업별 총계 행을 연도별로 정리한 기초 집계입니다. 금액은 명목 십억원이며, 평균 업력은 합계가 아닌 공표 평균입니다.",
        "",
        "| 연도 | 기업 수(개) | 종사자 수(명) | 평균 업력(년) | 매출액(십억원) | 영업이익(십억원) | 자산(십억원) | 부채(십억원) |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        *annual_lines,
        "",
        "원본 CSV: [`B1_annual_overview.csv`](../tables/B1_annual_overview.csv)",
        "",
        "## 4. 분석질문별 산출물 연결",
        "",
        "| 번호 | 질문 | 표 | 그림 | 진행 구분 | 출처·기간·단위·분모 | 해석 주의 | 참고 파일 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
        *question_lines,
        "",
        "전체 결과표는 [`tables/`](../tables/)에서, 그림은 [`figures/`](../figures/)에서 확인합니다. `R1_question_output_map.csv`도 함께 생성됩니다.",
        "",
        "## 5. 질문별 현재 관찰과 해석 한계",
        "",
        "| 번호 | 현재 관찰 | 해석·보완 기준 |",
        "| --- | --- | --- |",
        *[
            "| "
            + " | ".join(
                str(getattr(row, column)).replace("|", "\\|")
                for column in (
                    "question_id",
                    "current_observation",
                    "interpretation_limit",
                )
            )
            + " |"
            for row in question_map.itertuples(index=False)
        ],
        "",
        "### 전체 추이와 산업별 내부 비중",
        *change_lines,
        _top_industries(industry, "firm_count", "기업 수"),
        _top_industries(industry, "worker_count", "종사자 수"),
        _top_industries(industry, "sales_billion_krw", "매출액"),
        "",
        "위 수치는 중견기업 표의 공표 총계 변화입니다. 명목 매출 증가를 실질 성장으로 부르지 않으며, 원인이나 전체 경제 기여로 확대 해석하지 않습니다.",
        "",
        "### 규모 구간과 제조업 세부 구조",
        f"- 매출액 구간 표 004의 2024년 매출 비중 상위 구간: {size_line}.",
        f"- 제조업 중분류 2024년 종사자 수 상위: {manufacturing_worker_line}.",
        f"- 제조업 중분류 2024년 매출액 상위: {manufacturing_sales_line}.",
        "",
        "이 내용은 내부 자료에서 계산한 순위·수치의 관찰이며, 외부 산업 전체와 비교한 결과나 정책 효과가 아닙니다. 급변 후보는 [`T8_spike_review.csv`](../tables/T8_spike_review.csv), 질문별 연결은 [`R1_question_output_map.csv`](../tables/R1_question_output_map.csv)에서 확인합니다.",
        "",
        "## 6. 검증 결과와 남은 확인",
        "",
        f"- `review_note` 검증 항목: {len(review_notes)}건. 차이를 성공으로 바꾸거나 원인으로 단정하지 않았습니다.",
        *validation_lines,
        "- 급변값은 확인 후보이며 원인은 별도 공식 자료로 확인해야 합니다.",
        "- Q1은 법 제2조·2024년 기준을 1차 확인했지만, 시행령 연혁과 공시기업 정의·범주 배정은 미확인입니다.",
        "- Q6의 참고 노트에는 ECOS·수출 통계 후보만 있으며, 제조업 비교용 표 ID·CSV는 확보하지 않았습니다.",
        "- Q7의 `DT_BR_A002`·`DT_BR_A001`은 출처 카드에 적힌 후보입니다. 원문 메타데이터·분류·모집단을 확인하고 CSV를 수동 확보하기 전까지 비교 결과를 만들지 않습니다.",
        "",
        "## 7. 보고서 재현 경로",
        "",
        "- 분석 계획: [`eda_plan.md`](../../../analysis/M1_structure/eda_plan.md)",
        "- 처리 명세: [`eda_spec.md`](../../../analysis/M1_structure/eda_spec.md)",
        "- 실행 기록: [`eda_run_summary.md`](./eda_run_summary.md)",
        "- 실행 순서: 원본 처리 승인 후 `preprocess.py` 실행 → `analysis.py` 실행",
        "",
    ])


def _final_report(question_map, annual, validation):
    """Write the reader-facing report from the same rows used by the app."""
    integrated, questions = read_question_plan()
    lines = [
        "# 대한민국 중견기업의 산업·규모 구조와 변화",
        "",
        f"> {integrated}",
        "",
        "## 데이터와 검증",
        "",
        "산업통상부 KOSIS 「중견기업 기본통계」 2020~2024년 공표 집계를 사용했습니다. "
        "산업 표 001·002는 연도와 산업으로 일대일 결합했습니다. 비중은 해당 표와 연도의 공표 총계로 계산했습니다. "
        "대시의 원문은 보존했고, 공표 정합성 검증 후 합산·내부 비중 계산에서만 임시 0을 사용했습니다. "
        "공표 총계와 세부 합계 차이는 검증표에 기록했습니다.",
        "",
        f"검증표 기준 통과 {validation['status'].eq('passed').sum()}건, "
        f"검토 메모 {validation['status'].eq('review_note').sum()}건, "
        f"해당 없음 {validation['status'].eq('not_applicable').sum()}건입니다.",
        "",
        "[검증표](../tables/V_data_validation.csv) · [EDA 계획](../../../analysis/M1_structure/eda_plan.md) "
        "· [구현 명세](../../../analysis/M1_structure/eda_spec.md) · [보고서 작성 자료](./analysis_report_materials.md)",
        "",
        "## 질문별 결과",
        "",
    ]
    for row in question_map.itertuples(index=False):
        if row.question_id not in questions:
            continue
        lines.extend([
            f"### {row.question_id}. {row.question}", "",
            f"**진행 상태** · {row.status}", "",
            f"**자료와 분모** · {row.data_scope}", "",
            f"**관찰** · {row.current_observation}", "",
            f"**해석 범위** · {row.interpretation_limit}", "",
        ])
        if row.question_id == "Q2":
            lines.extend([
                "| 연도 | 기업 수(개) | 종사자 수(명) | 평균 업력(년) | 매출(십억원) | 영업이익(십억원) | 자산(십억원) | 부채(십억원) |",
                "| --- | --- | --- | --- | --- | --- | --- | --- |",
                *[
                    "| " + " | ".join([str(int(values[0])), *map(_format_number, values[1:])]) + " |"
                    for values in annual[list(ANNUAL_COLUMNS)].itertuples(index=False, name=None)
                ],
                "",
            ])
        table_links = [
            f"[`{name}`](../tables/{name})"
            for name in row.output_tables.split("; ") if name.endswith(".csv")
        ]
        if table_links:
            lines.extend(["**근거 표** · " + " · ".join(table_links), ""])
        for figure in row.output_figures.split("; "):
            if figure.endswith(".png"):
                lines.extend([f"![{figure}](../figures/{figure})", ""])
        if row.source_references != "-":
            lines.extend([f"**참고** · {row.source_references}", ""])
    lines.extend(["## 보조 분석", ""])
    for row in question_map.itertuples(index=False):
        if row.question_id in questions:
            continue
        lines.extend([
            f"- **{row.question_id}. {row.question}** · {row.current_observation} "
            f"{row.interpretation_limit} [결과표](../tables/{row.output_tables})",
        ])
    lines.extend(["", "[질문·근거 연결표](../tables/R1_question_output_map.csv)", ""])
    return "\n".join(lines)


def write_report_materials(source_tables, analysis_outputs, validation):
    """보고서용 기초통계·질문 연결표·관찰 자료를 생성한다."""
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    annual = _make_annual_overview(analysis_outputs)
    size_line, manufacturing_worker_line, manufacturing_sales_line = (
        _make_size_and_manufacturing_lines(analysis_outputs)
    )
    question_map = _question_observations(
        analysis_outputs,
        annual,
        size_line,
        manufacturing_worker_line,
        manufacturing_sales_line,
    )
    annual.to_csv(
        TABLE_DIR / "B1_annual_overview.csv",
        index=False,
        encoding="utf-8-sig",
        lineterminator="\n",
    )
    question_map.to_csv(
        TABLE_DIR / "R1_question_output_map.csv",
        index=False,
        encoding="utf-8-sig",
        lineterminator="\n",
    )
    report_path = REPORT_DIR / "analysis_report_materials.md"
    report_path.write_text(
        _report_markdown(
            source_tables,
            analysis_outputs,
            validation,
            annual,
            question_map,
            size_line,
            manufacturing_worker_line,
            manufacturing_sales_line,
        ) + "\n",
        encoding="utf-8",
    )
    (REPORT_DIR / "M1_structure_analysis_report.md").write_text(
        _final_report(question_map, annual, validation), encoding="utf-8"
    )
    return annual, question_map, report_path
