"""Show question-specific evidence from M1 analysis outputs."""

import streamlit as st

from ui_helpers import load_table, show_figure

METRICS = {
    "firm_count": "기업 수 (개)",
    "worker_count": "종사자 수 (명)",
    "sales_billion_krw": "명목 매출 (십억원)",
}
INDUSTRY_METRICS = {
    **METRICS,
    "avg_age_years": "평균 업력 (년)",
    "operating_profit_billion_krw": "영업이익 (십억원)",
    "assets_billion_krw": "자산 (십억원)",
    "liabilities_billion_krw": "부채 (십억원)",
}
SHARES = {f"share_{key}": f"{label.split(' (')[0]} 비중 (%)" for key, label in METRICS.items()}
CHANGES = {f"pct_change_2020_2024_{key}": f"{label.split(' (')[0]} 변화율 (%)" for key, label in METRICS.items()}


def _show_frame(frame, labels):
    st.dataframe(frame.rename(columns=labels), hide_index=True, use_container_width=True)


def _industry_view(question_id, filename, frame):
    if filename.startswith("B1"):
        _show_frame(frame[["year", *INDUSTRY_METRICS]], {"year": "연도", **INDUSTRY_METRICS})
        return
    detail = frame.loc[~frame["is_total"]]
    if question_id == "Q2":
        metric = st.selectbox("산업별 추이 지표", list(INDUSTRY_METRICS), format_func=INDUSTRY_METRICS.get)
        st.line_chart(detail, x="year", y=metric, color="category", x_label="연도", y_label=INDUSTRY_METRICS[metric])
        labels = {"year": "연도", "category": "산업", **INDUSTRY_METRICS}
        _show_frame(detail[list(labels)], labels)
    elif question_id == "Q3":
        year = st.selectbox("비교 연도", sorted(detail["year"].unique(), reverse=True))
        shares = detail.loc[detail["year"].eq(year), ["category", *SHARES, "worker_per_firm", "sales_per_firm_billion_krw"]].copy()
        shares[list(SHARES)] *= 100
        shares["worker_gap"] = shares["share_worker_count"] - shares["share_firm_count"]
        shares["sales_gap"] = shares["share_sales_billion_krw"] - shares["share_firm_count"]
        _show_frame(shares.round(2), {
            "category": "산업", **SHARES, "worker_per_firm": "기업당 종사자 (명/개)",
            "sales_per_firm_billion_krw": "기업당 명목 매출 (십억원/개)",
            "worker_gap": "고용−기업 수 (%p)", "sales_gap": "매출−기업 수 (%p)",
        })
    else:
        latest = detail.loc[detail["year"].eq(2024), ["category", *CHANGES]]
        _show_frame(latest.round(2), {"category": "산업", **CHANGES})
        st.caption("빈 변화율은 2020년 값이 0이거나 계산에 필요한 값이 결측인 경우입니다.")


def _size_view(frame):
    groups = {4: "매출액 구간 (004)", 5: "종사자 구간 (005)", 6: "자산 구간 (006)"}
    group = st.selectbox("규모 기준", list(groups), format_func=groups.get)
    detail = frame.loc[frame["source_table_no"].eq(group) & ~frame["is_total"]].copy()
    detail[list(SHARES)] *= 100
    metric = st.selectbox("구성비 추이 지표", list(SHARES), format_func=SHARES.get)
    st.line_chart(detail, x="year", y=metric, color="category", x_label="연도", y_label=SHARES[metric])
    labels = {"year": "연도", "category": "규모 구간", **METRICS, **SHARES,
              "gap_pp_worker": "고용−기업 수 (%p)", "gap_pp_sales": "매출−기업 수 (%p)"}
    _show_frame(detail[list(labels)].round(2), labels)


def _manufacturing_view(frame):
    base_columns = {f"base_{key}": label for key, label in METRICS.items()}
    keys = ["year", "category"]
    base = frame[[*keys, "is_total", *base_columns]].drop_duplicates()
    if base.duplicated(keys).any():
        st.error("T7의 같은 제조업 중분류·연도에 기본 집계가 여러 값으로 기록됐습니다.")
        return
    detail = base.loc[~base["is_total"]]
    metric = st.selectbox("제조업 추이 지표", list(base_columns), format_func=base_columns.get)
    categories = detail["category"].drop_duplicates().tolist()
    selected = st.multiselect("추이를 볼 제조업 중분류", categories, default=categories[:3])
    if selected:
        st.line_chart(detail.loc[detail["category"].isin(selected)], x="year", y=metric,
                      color="category", x_label="연도", y_label=base_columns[metric])
    _show_frame(base[[*keys, *base_columns]], {"year": "연도", "category": "중분류", **base_columns})


def _render_table(question_id, filename):
    st.subheader(filename)
    frame = load_table(filename)
    if frame is None:
        return
    if frame.empty:
        st.info("표에 표시할 관측값이 없습니다.")
    elif question_id in {"Q2", "Q3", "Q4"}:
        _industry_view(question_id, filename, frame)
    elif question_id == "Q5":
        _size_view(frame)
    elif question_id == "Q6":
        _manufacturing_view(frame)
    else:
        _show_frame(frame, {})


def render_question(question_id, question):
    st.title(f"{question_id}. {question}")
    mapping = load_table("R1_question_output_map.csv")
    if mapping is None:
        return
    rows = mapping.loc[mapping["question_id"].eq(question_id)]
    if len(rows) != 1 or rows.iloc[0]["question"] != question or "data_scope" not in mapping:
        st.warning("질문 연결표 갱신이 필요합니다. M1 분석을 다시 실행하세요.")
        return
    row = rows.iloc[0]
    st.info(row["status"])
    st.caption(row["data_scope"])
    st.markdown("#### 확인된 관찰")
    st.write(row["current_observation"])
    st.markdown("#### 해석 범위")
    st.write(row["interpretation_limit"])
    if row["source_references"] != "-":
        st.caption(row["source_references"])

    tables = [name for name in row["output_tables"].split("; ") if name.endswith(".csv")]
    if question_id == "Q8":
        st.markdown("#### 종합에 사용한 결과표")
        st.markdown("\n".join(f"- `{name}`" for name in tables))
        st.caption("세부 표와 그림은 Q1~Q7에서 확인할 수 있습니다.")
        return
    for filename in tables:
        _render_table(question_id, filename)
    for filename in row["output_figures"].split("; "):
        if filename.endswith(".png"):
            show_figure(filename, filename)
