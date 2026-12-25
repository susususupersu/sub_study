"""공표 데이터를 읽기 쉬운 추이·순위·비교 그래프로 그린다."""

import altair as alt
import pandas as pd
import streamlit as st

INK = "#153548"
TEAL = "#007E78"
BLUE = "#2C5BB4"
ORANGE = "#A8531C"
PALETTE = [TEAL, BLUE, ORANGE, "#7752A3", "#596B17", "#AF4267", "#486C83", "#795A42"]


def trend(frame, group, group_label, metric, label):
    """연도별 추이와 관측값을 표시한다. 결측 연도는 선에서 끊어 보인다."""
    if frame.empty or frame[metric].notna().sum() == 0:
        st.info("선택한 범위에 표시할 관측값이 없습니다.")
        return
    hover = alt.selection_point(
        fields=["year", group], on="pointerover", clear="pointerout", empty=False,
    )
    chart = alt.Chart(frame).mark_line(strokeWidth=2.5, invalid="break-paths-filter-domains").encode(
        x=alt.X("year:O", title="연도", axis=alt.Axis(labelAngle=0)),
        y=alt.Y(metric, type="quantitative", title=label, scale=alt.Scale(zero=False)),
        color=alt.Color(group, type="nominal", title=group_label,
                        scale=alt.Scale(range=PALETTE), legend=alt.Legend(orient="bottom")),
        tooltip=[alt.Tooltip(group, type="nominal", title=group_label),
                 alt.Tooltip("year:O", title="연도"),
                 alt.Tooltip(metric, type="quantitative", title=label, format=",.2f")],
    )
    # 보이는 점의 툴팁은 추세선과 동일한 원자료 행을 사용한다.
    points = chart.mark_circle().encode(
        size=alt.condition(hover, alt.value(125), alt.value(48))
    ).add_params(hover)
    st.altair_chart((chart + points).properties(height=300), use_container_width=True)


def ranking(frame, category, category_label, metric, label, *, signed=False):
    """선택한 지표를 큰 값부터 그리고 양·음수에는 0 기준선을 표시한다."""
    visible = frame.dropna(subset=[metric])
    if visible.empty:
        st.info("선택한 지표에 표시할 관측값이 없습니다.")
        return
    color = (
        alt.condition(alt.datum[metric] < 0, alt.value(ORANGE), alt.value(TEAL))
        if signed else alt.value(TEAL)
    )
    bars = alt.Chart(visible).mark_bar(cornerRadius=3).encode(
        x=alt.X(metric, type="quantitative", title=label),
        y=alt.Y(category, type="nominal", title=category_label, sort="-x",
                axis=alt.Axis(labelLimit=250)),
        color=color,
        tooltip=[alt.Tooltip(category, type="nominal", title=category_label),
                 alt.Tooltip(metric, type="quantitative", title=label, format=",.2f")],
    )
    zero = alt.Chart(pd.DataFrame({"origin": [0]})).mark_rule(color=INK, opacity=.45).encode(
        x="origin:Q",
    )
    chart = bars + zero if signed else bars
    st.altair_chart(chart.properties(height=max(160, len(visible) * 28)), use_container_width=True)


def compare_shares(frame, share_labels):
    """같은 규모 구간에서 기업 수·고용·매출의 내부 구성비를 나란히 표시한다."""
    order = frame.sort_values("category_order")["category"].tolist()
    chart_frame = frame.melt(
        id_vars="category", value_vars=list(share_labels), var_name="metric", value_name="share",
    )
    chart_frame["metric"] = chart_frame["metric"].map(share_labels).str.replace(" (%)", "", regex=False)
    chart = alt.Chart(chart_frame).mark_bar().encode(
        x=alt.X("share:Q", title="공표 총계 대비 구성비 (%)"),
        y=alt.Y("category:N", title="규모 구간", sort=order, axis=alt.Axis(labelLimit=250)),
        yOffset=alt.YOffset("metric:N"),
        color=alt.Color("metric:N", title=None, scale=alt.Scale(range=PALETTE[:3]),
                        legend=alt.Legend(orient="bottom")),
        tooltip=[alt.Tooltip("category:N", title="규모 구간"), alt.Tooltip("metric:N", title="지표"),
                 alt.Tooltip("share:Q", title="구성비 (%)", format=".2f")],
    )
    st.altair_chart(chart.properties(height=max(210, len(order) * 52)), use_container_width=True)


def scatter(frame, x, y, x_label, y_label, category_label, *, guide, size=None, size_label=None):
    """같은 비중의 대각선 또는 변화율 0축과 관측별 상세 정보를 표시한다."""
    fields = [x, y] + ([size] if size else [])
    visible = frame.dropna(subset=fields)
    if visible.empty:
        st.info("선택한 지표에 두 축을 모두 확인할 수 있는 관측값이 없습니다.")
        return
    selection = alt.selection_point(fields=["category"], on="click", clear="dblclick", empty=True)
    tooltip = [
        alt.Tooltip("category:N", title=category_label),
        alt.Tooltip(x, type="quantitative", title=x_label, format=",.2f"),
        alt.Tooltip(y, type="quantitative", title=y_label, format=",.2f"),
    ]
    point_encoding = {
        "x": alt.X(x, type="quantitative", title=x_label),
        "y": alt.Y(y, type="quantitative", title=y_label),
        "color": alt.condition(selection, alt.value(TEAL), alt.value("#AAB7BF")),
        "tooltip": tooltip,
    }
    if size:
        tooltip.append(alt.Tooltip(size, type="quantitative", title=size_label, format=","))
        point_encoding["size"] = alt.Size(size, type="quantitative", title=size_label,
                                          scale=alt.Scale(range=[45, 700]))
    points = alt.Chart(visible).mark_circle(size=95, opacity=.85).encode(**point_encoding).add_params(selection)
    origins = alt.Chart(pd.DataFrame({"origin": [0]})).mark_rule(color=INK, opacity=.4, strokeDash=[4, 3])
    if guide == "parity":
        # 두 축의 범위를 같게 두어 같은 비중의 대각선을 정확히 읽을 수 있게 한다.
        maximum = max(1, float(visible[[x, y]].max().max()) * 1.08)
        scale = alt.Scale(domain=[0, maximum], nice=False)
        points = points.encode(
            x=alt.X(x, type="quantitative", title=x_label, scale=scale),
            y=alt.Y(y, type="quantitative", title=y_label, scale=scale),
        )
        diagonal = alt.Chart(pd.DataFrame({x: [0, maximum], y: [0, maximum]})).mark_line(
            color=INK, opacity=.45, strokeDash=[5, 4],
        ).encode(x=alt.X(x, type="quantitative", title=x_label),
                 y=alt.Y(y, type="quantitative", title=y_label))
        chart = diagonal + points
    elif guide == "zero":
        chart = origins.encode(x="origin:Q") + origins.encode(y="origin:Q") + points
    else:
        chart = points
    st.altair_chart(chart.properties(height=370), use_container_width=True)
