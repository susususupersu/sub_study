"""공표 산업·제조업·규모 자료를 선택한 기간과 지표로 비교한다."""

import pandas as pd
import streamlit as st

from charts import ranking, trend
from ui_helpers import load_table

COMPARISON_METRICS = {
    "firm_count": ("기업 수", "개"),
    "worker_count": ("종사자 수", "명"),
    "sales_billion_krw": ("명목 매출", "십억원"),
    "avg_age_years": ("평균 업력", "년"),
    "operating_profit_billion_krw": ("영업이익", "명목 십억원"),
    "assets_billion_krw": ("자산", "명목 십억원"),
    "liabilities_billion_krw": ("부채", "명목 십억원"),
}
STRUCTURE_METRICS = {key: COMPARISON_METRICS[key] for key in ("firm_count", "worker_count", "sales_billion_krw")}
SHARE_METRICS = {f"share_{key}": (f"{label} 비중", "%") for key, (label, _) in STRUCTURE_METRICS.items()}
SIZE_TABLES = {
    "004": "매출액 규모 구간",
    "005": "종사자 규모 구간",
    "006": "자산 규모 구간",
}
COMPARISON_SCOPES = ("산업", "제조업 중분류", *SIZE_TABLES.values())


def comparison_source(scope, industry):
    """한 화면 안에서 동일 표와 집계 기준의 세부 행만 반환한다."""
    if scope == "산업":
        return industry, COMPARISON_METRICS, "Q2", "KOSIS DT_14217MBS_001·002 · T2", "산업"
    metrics = {**STRUCTURE_METRICS, **SHARE_METRICS}
    if scope == "제조업 중분류":
        filename = "T7_manufacturing_structure.csv"
        frame = load_table(filename)
        required = {"category", "year", "is_total", *SHARE_METRICS,
                    *(f"base_{key}" for key in STRUCTURE_METRICS)}
        if frame is not None and required.issubset(frame.columns):
            # 표 011의 판정기준 때문에 반복되는 표 003 기본 집계만 한 번씩 보존한다.
            frame = frame[list(sorted(required))].drop_duplicates().rename(
                columns={f"base_{key}": key for key in STRUCTURE_METRICS},
            )
        return frame, metrics, "Q6", "KOSIS DT_14217MBS_003 · T7 기본 집계 · 비중 분모는 공표 제조업 합계", "중분류"
    table_no = next(key for key, label in SIZE_TABLES.items() if label == scope)
    frame = load_table("T3_size_distribution.csv")
    if frame is not None and "source_table_no" in frame:
        ids = frame["source_table_no"].astype(str).str.zfill(3)
        frame = frame.loc[ids.eq(table_no)]
    elif frame is not None:
        st.warning("규모 구간 표에 출처 표 번호가 없습니다. M1 분석을 다시 실행하세요.")
        frame = None
    return frame, metrics, "Q5", f"KOSIS DT_14217MBS_{table_no} · T3 · 비중 분모는 해당 구간표 공표 총계", "규모 구간"


def build_comparison(frame, categories, metric, start, end):
    """선택 기간의 관측과 분류별 시작·종료 값 및 변화량을 반환한다."""
    subset = frame.loc[
        frame.category.isin(categories) & frame.year.between(start, end),
        ["category", "year", metric],
    ].copy()
    if subset.duplicated(["category", "year"]).any():
        raise ValueError("선택한 분류·연도의 결과 행이 중복됐습니다.")
    try:
        subset[metric] = pd.to_numeric(subset[metric], errors="raise")
    except (TypeError, ValueError) as exc:
        raise ValueError("선택한 지표에 읽을 수 없는 공표 숫자가 있습니다.") from exc
    # 내부 비중의 CSV 저장값은 소수 비율이므로 화면과 비교표에서만 퍼센트로 바꾼다.
    is_share = metric.startswith("share_")
    if is_share:
        subset[metric] *= 100
    # 연도가 통째로 없는 분류도 결측으로 명시하고, 중복 행은 합치지 않는다.
    full_index = pd.MultiIndex.from_product((categories, range(start, end + 1)), names=("category", "year"))
    observations = subset.set_index(["category", "year"], verify_integrity=True).reindex(full_index).reset_index()
    values = observations.pivot(index="category", columns="year", values=metric).reindex(categories)
    base = values[start]
    final = values[end]
    summary = pd.DataFrame({
        "분류": categories,
        f"{start}년": base.to_numpy(),
        f"{end}년": final.to_numpy(),
        "비중 변화 (%p)" if is_share else "절대 변화": (final - base).to_numpy(),
    })
    if metric != "avg_age_years" and not is_share:
        eligible = base.gt(0) & final.ge(0)
        reason = pd.Series("", index=base.index, dtype="string")
        reason.loc[base.le(0).fillna(False)] = "기준값 0 이하"
        reason.loc[final.lt(0).fillna(False)] = "종료값 음수"
        reason.loc[base.isna() | final.isna()] = "양 끝 값 중 결측"
        summary["변화율 (%)"] = ((final / base.where(eligible) - 1) * 100).to_numpy()
        summary["변화율 미산출 사유"] = reason.to_numpy()
    return observations, summary


def show_comparison_workspace(pages):
    """비교 작업대의 선택값과 연결된 그래프·표·CSV를 보여준다."""
    # 조건은 화면을 떠날 때 정리되는 위젯 키와 별도로 보관한다.
    st.session_state.setdefault("workbench_scope", st.session_state.get("comparison_scope", COMPARISON_SCOPES[0]))
    scope = st.selectbox("비교할 집계 범위", COMPARISON_SCOPES, key="workbench_scope")
    st.session_state["comparison_scope"] = scope
    industry = load_table("T2_industry_structure.csv") if scope == "산업" else None
    frame, metrics, question_id, source, category_label = comparison_source(scope, industry)
    if frame is None:
        return
    if not {"category", "year", "is_total", *metrics}.issubset(frame.columns):
        st.warning("결과표의 형식이 최신 명세와 다릅니다. M1 분석을 다시 실행하세요.")
        return
    detail = frame.loc[~frame.is_total]
    years = sorted(int(year) for year in detail.year.dropna().unique())
    categories = detail.category.dropna().drop_duplicates().tolist()
    if len(years) < 2 or not categories:
        st.info("세부 분류와 두 개 이상의 관측 연도가 필요합니다.")
        return
    saved_filters = st.session_state.setdefault("comparison_filters", {})
    saved_metric, saved_period, saved_categories = saved_filters.get(scope, (None, None, None))
    metric_options = list(metrics)
    metric_key = f"workbench_metric_{scope}"
    years_key = f"workbench_years_{scope}"
    categories_key = f"workbench_categories_{scope}"
    st.session_state.setdefault(metric_key, saved_metric if saved_metric in metrics else metric_options[0])
    metric_col, years_col = st.columns(2)
    metric = metric_col.selectbox("비교 지표", metric_options, format_func=lambda key: metrics[key][0], key=metric_key)
    period = saved_period if saved_period and all(year in years for year in saved_period) else (years[0], years[-1])
    st.session_state.setdefault(years_key, period)
    start, end = years_col.select_slider("비교 기간", options=years, value=(years[0], years[-1]), key=years_key)
    defaults = [name for name in ("제조업", "도소매업", "사업서비스업") if name in categories] or categories[:3]
    if saved_categories is not None:
        defaults = [name for name in saved_categories if name in categories]
    st.session_state.setdefault(categories_key, defaults)
    selected = st.multiselect(f"비교할 {category_label}", categories,
                              max_selections=5, key=categories_key, help="최대 5개까지 선택할 수 있습니다.")
    saved_filters[scope] = (metric, (start, end), selected)
    if not selected or start == end:
        st.info("분류를 하나 이상 선택하고 시작·종료 연도를 다르게 지정하세요.")
        return
    try:
        observations, summary = build_comparison(detail, selected, metric, start, end)
    except ValueError as exc:
        st.warning(f"{exc} M1 분석을 다시 실행하세요.")
        return
    label, unit = metrics[metric]
    summary = summary.rename(columns={"분류": category_label})
    st.caption(f"{start}~{end}년 · {label} ({unit}) · {source}")
    change = "비중 변화 (%p)" if metric.startswith("share_") else "절대 변화"
    if summary[change].notna().sum() >= 2:
        timeline, changes = st.columns([3, 2], gap="medium")
        with timeline, st.container(border=True):
            st.subheader("연도별 추이")
            trend(observations, "category", category_label, metric, f"{label} ({unit})")
        with changes, st.container(border=True):
            st.subheader("어디가 많이 변했나")
            ranking(summary, category_label, category_label, change,
                    "비중 변화 (%p)" if metric.startswith("share_") else f"절대 변화 ({unit})", signed=True)
    else:
        st.subheader("연도별 추이")
        trend(observations, "category", category_label, metric, f"{label} ({unit})")
    st.subheader("시작·종료 수치와 변화")
    st.dataframe(summary.round(2), hide_index=True, use_container_width=True)
    if metric.startswith("share_"):
        st.caption("비중 변화는 종료연도와 시작연도의 구성비 차이(%p)입니다. 분모는 같은 표의 해당 연도 공표 총계입니다.")
        if scope == "제조업 중분류":
            st.caption("공표값이 대시(-)인 셀은 내부 구성비를 계산할 때만 0으로 반영하며, 절대 수치에서는 결측으로 표시합니다.")
    else:
        st.caption("절대 변화는 종료값−시작값입니다. 기준값이 0 이하이거나 종료값이 음수이거나 관측값이 없으면 변화율을 계산하지 않습니다. "
                   "평균 업력은 년 단위 절대 변화만 제시합니다.")
    # CSV를 단독으로 열어도 선택한 지표·단위와 출처를 알 수 있게 기록한다.
    export = summary.assign(집계_범위=scope, 지표=label, 단위=unit, 출처=source)
    suffix = f"{COMPARISON_SCOPES.index(scope) + 1}_{metric}_{start}_{end}.csv"
    summary_col, annual_col = st.columns(2)
    with summary_col:
        st.download_button("현재 비교 CSV 받기", export.to_csv(index=False, lineterminator="\n").encode("utf-8-sig"),
                           file_name=f"M1_{suffix}", mime="text/csv")
    # 그래프가 읽는 값과 결측 행을 그대로 내보낸다. 비중은 그래프와 같은 % 단위다.
    annual = observations.rename(columns={"category": category_label, "year": "연도", metric: "값"})
    annual = annual.assign(집계_범위=scope, 지표=label, 단위=unit, 출처=source)
    with annual_col:
        st.download_button("연도별 그래프 데이터 CSV 받기",
                           annual.to_csv(index=False, lineterminator="\n").encode("utf-8-sig"),
                           file_name=f"M1_annual_{suffix}", mime="text/csv")
    st.page_link(pages[question_id], label=f"결론과 한계 보기 · {pages[question_id].title}")
