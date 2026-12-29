"""Q1~Q8의 관찰·해석 범위와 M1 분석 결과표를 화면에 표시한다."""

import pandas as pd
import streamlit as st

from charts import compare_shares, ranking, scatter, trend
from planning.management_actions import ACTION_COLUMNS, REVIEW_ORDER
from reporting.evidence_stats import describe_metrics, growth_associations
from ui_helpers import load_table, show_figure, show_recommendation

# CSV의 영문 컬럼명은 유지하고, 화면에는 지표 이름과 단위를 한국어로 표시한다.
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
INDUSTRY_PERIOD_COLUMNS = {
    *(f"delta_2020_2024_{key}" for key in INDUSTRY_METRICS),
    *(f"pct_change_2020_2024_{key}" for key in INDUSTRY_METRICS if key != "avg_age_years"),
    *(f"pct_change_reason_{key}" for key in INDUSTRY_METRICS if key != "avg_age_years"),
    *(f"delta_pp_2020_2024_share_{key}" for key in INDUSTRY_METRICS if key != "avg_age_years"),
}
TABLE_COLUMNS = {
    "B1_annual_overview.csv": {"year", *INDUSTRY_METRICS},
    "T1_criteria_definition_summary.csv": {"category", "definition", "source", "status"},
    "T2_industry_structure.csv": {
        "category", "year", "is_total", "worker_per_firm", "sales_per_firm_billion_krw",
        *INDUSTRY_METRICS, *INDUSTRY_PERIOD_COLUMNS, *SHARES,
    },
    "T3_size_distribution.csv": {
        "category", "year", "category_order", "source_table_no", "is_total",
        "gap_pp_worker", "gap_pp_sales", *METRICS, *SHARES,
        *(f"delta_pp_2020_2024_{key}" for key in SHARES),
    },
    "T7_manufacturing_structure.csv": {
        "category", "year", "is_total", *SHARES, *(f"base_{key}" for key in METRICS),
        *(f"delta_2020_2024_{key}" for key in METRICS),
    },
    "Q7_published_context_2024.csv": {"year", "population", "firm_count", "worker_count", "source"},
}


def _show_frame(frame, labels, download_name=None):
    """원본 데이터프레임의 컬럼명을 바꾸지 않고 한국어 제목으로 표를 표시한다."""
    visible = frame.rename(columns=labels)
    st.dataframe(visible, hide_index=True, use_container_width=True)
    if download_name:
        st.download_button("현재 표 CSV 받기", visible.to_csv(index=False, lineterminator="\n").encode("utf-8-sig"),
                           file_name=download_name, mime="text/csv", key=download_name)


def _show_descriptives(frame, labels, scope):
    """총계를 제외한 선택 범위의 분포표를 표시한다."""
    st.markdown("**기초통계**")
    st.caption(scope + " · 분류별 관측값의 분포입니다. 표준편차는 표본 표준편차입니다.")
    _show_frame(describe_metrics(frame, labels), {})


def _show_published_descriptives(filename):
    """보고서에서 생성한 보조 기술통계의 범위와 지표를 확인한다."""
    with st.expander("보고서용 기술통계 원표"):
        frame = load_table(filename)
        if frame is not None:
            st.caption("표의 범위에는 연도별 단면과 여러 연도를 모은 기술통계가 분리되어 있습니다.")
            _show_frame(frame, {
                "scope": "분석 범위", "metric": "지표", "unit": "단위", "n": "유효 관측 수",
                "mean": "평균", "std": "표준편차", "median": "중앙값",
                "min": "최솟값", "q1": "하위 25%", "q3": "상위 25%", "max": "최댓값", "skew": "왜도",
            })


def _industry_view(question_id, filename, frame):
    """같은 산업 자료를 Q2의 추이, Q3의 구성비, Q4의 변화율로 표시한다."""
    if filename.startswith("B1"):
        with st.expander("전체 공표 총계 · 2020~2024년"):
            _show_frame(frame[["year", *INDUSTRY_METRICS]], {"year": "연도", **INDUSTRY_METRICS})
        return
    # 총계는 B1에서 보여주고 산업별 비교에는 세부 산업만 사용한다.
    detail = frame.loc[~frame["is_total"]]
    if detail.empty:
        st.info("비교할 세부 산업이 없습니다.")
        return
    if question_id == "Q2":
        st.subheader("산업별 추이")
        controls, filters = st.columns([1, 2])
        metric = controls.selectbox("산업별 추이 지표", list(INDUSTRY_METRICS), format_func=INDUSTRY_METRICS.get)
        categories = detail["category"].drop_duplicates().tolist()
        default = [name for name in ("제조업", "도소매업", "사업서비스업") if name in categories] or categories[:3]
        selected = filters.multiselect("그래프에 표시할 산업", categories, default=default, max_selections=8)
        trend(detail.loc[detail["category"].isin(selected)], "category", "산업", metric, INDUSTRY_METRICS[metric])
        # 조회한 지표의 기간 차이와 증감률을 각각의 단위로 보여준다.
        period_labels = {"category": "산업", f"delta_2020_2024_{metric}": f"절대 변화 · {INDUSTRY_METRICS[metric]}"}
        if metric != "avg_age_years":
            period_labels[f"pct_change_2020_2024_{metric}"] = "변화율 (%)"
            period_labels[f"pct_change_reason_{metric}"] = "변화율 미산출 사유"
            period_labels[f"delta_pp_2020_2024_share_{metric}"] = "내부 비중 변화 (%p)"
        st.subheader("2020→2024년 변화")
        st.caption("그래프의 산업 선택은 추이 그래프에 적용됩니다. 아래 표는 전체 산업을 비교합니다.")
        _show_frame(detail.loc[detail["year"].eq(2024), list(period_labels)].round(2), period_labels, "Q2_industry_changes.csv")
        stats_year = st.selectbox("기초통계 기준연도", sorted(detail.year.unique(), reverse=True), key="q2-stats-year")
        _show_descriptives(detail.loc[detail.year.eq(stats_year)], INDUSTRY_METRICS, f"{stats_year}년 세부 산업")
        _show_published_descriptives("D2_industry_descriptive_stats.csv")
        with st.expander("산업별 연도 수치 전체 보기"):
            labels = {"year": "연도", "category": "산업", **INDUSTRY_METRICS}
            _show_frame(detail[list(labels)], labels)
    elif question_id == "Q3":
        st.subheader("기업 수 비중과 고용·매출 비중 비교")
        left, right = st.columns(2)
        year = left.selectbox("비교 연도", sorted(detail["year"].unique(), reverse=True))
        outcomes = {"share_worker_count": "종사자 수 비중", "share_sales_billion_krw": "명목 매출 비중"}
        outcome = right.radio("비교할 비중", list(outcomes), format_func=outcomes.get, horizontal=True)
        shares = detail.loc[detail["year"].eq(year), ["category", *SHARES, "worker_per_firm", "sales_per_firm_billion_krw"]].copy()
        # CSV의 소수 비율을 백분율로 변환한 뒤, 비중 차이는 퍼센트포인트로 계산한다.
        shares[list(SHARES)] *= 100
        shares["worker_gap"] = shares["share_worker_count"] - shares["share_firm_count"]
        shares["sales_gap"] = shares["share_sales_billion_krw"] - shares["share_firm_count"]
        st.caption(f"{year}년 · 점을 클릭하면 산업이 강조됩니다. 점선 위는 선택한 비중이 기업 수 비중보다 큰 산업입니다.")
        scatter(shares, "share_firm_count", outcome, SHARES["share_firm_count"], SHARES[outcome], "산업", guide="parity")
        gap = "worker_gap" if outcome == "share_worker_count" else "sales_gap"
        per_firm = "worker_per_firm" if gap == "worker_gap" else "sales_per_firm_billion_krw"
        per_label = "기업당 종사자 (명/개)" if gap == "worker_gap" else "기업당 명목 매출 (십억원/개)"
        with st.expander("집계 기반 기업당 지표 순위"):
            ranking(shares, "category", "산업", per_firm, per_label)
        _show_frame(shares.sort_values(gap, ascending=False).round(2), {
            "category": "산업", **SHARES, "worker_per_firm": "기업당 종사자 (명/개)",
            "sales_per_firm_billion_krw": "기업당 명목 매출 (십억원/개)",
            "worker_gap": "고용−기업 수 (%p)", "sales_gap": "매출−기업 수 (%p)",
        }, "Q3_industry_shares.csv")
        _show_descriptives(shares, {**SHARES, per_firm: per_label}, f"{year}년 세부 산업")
        with st.expander("산업 분류별 쏠림 · 상위 2개·5개 및 HHI"):
            concentration = load_table("D2_D3_concentration_CR_HHI.csv")
            required = {"scope", "year", "metric", "cr2_pct", "cr5_pct", "hhi"}
            if concentration is not None and required.issubset(concentration.columns):
                annual = concentration.loc[concentration["scope"].eq("산업14") & concentration.year.eq(year)].copy()
                if annual.empty:
                    st.caption("보조 집중도 표에는 이 연도 결과가 없습니다.")
                else:
                    annual["metric"] = annual["metric"].map(METRICS)
                    _show_frame(annual[["metric", "cr2_pct", "cr5_pct", "hhi"]], {
                        "metric": "지표", "cr2_pct": "상위 2개 산업 비중 (%)",
                        "cr5_pct": "상위 5개 산업 비중 (%)", "hhi": "HHI (0~10,000 기준)",
                    })
                    st.caption("중견기업의 산업 구성 쏠림을 나타냅니다. 업종 안에서 개별 기업의 시장집중도를 뜻하지 않습니다.")
    else:
        # 2020→2024년 변화율이 각 연도 행에 반복되므로 마지막 연도 행만 표시한다.
        latest = detail.loc[detail["year"].eq(2024), ["category", *CHANGES]]
        x, worker, sales = CHANGES
        outcomes = {worker: "종사자 수", sales: "명목 매출"}
        st.subheader("2020→2024년 산업별 변화")
        selected = st.radio("기업 수 변화와 비교할 지표", list(outcomes), format_func=outcomes.get, horizontal=True)
        st.caption("가로·세로 점선은 변화율 0%입니다. 산업 점을 클릭해 강조할 수 있습니다.")
        scatter(latest, x, selected, CHANGES[x], CHANGES[selected], "산업", guide="zero")
        # 0축을 기준으로 기업 수와 선택 지표의 변화 방향이 반대인 산업을 찾는다.
        opposite = ((latest[x] > 0) & (latest[selected] < 0)) | ((latest[x] < 0) & (latest[selected] > 0))
        filter_opposite = st.checkbox(f"기업 수와 {outcomes[selected]} 변화 방향이 반대인 산업만 표에 표시",
                                     key="q4-opposite")
        visible = latest.loc[opposite] if filter_opposite else latest
        if visible.empty:
            st.info("선택한 조건에 해당하는 산업이 없습니다.")
        else:
            _show_frame(visible.sort_values(x, ascending=False).round(2), {"category": "산업", **CHANGES},
                        "Q4_industry_growth.csv")
        _show_descriptives(latest, CHANGES, "2020→2024년 전체 세부 산업")
        st.markdown("**변화율의 탐색적 상관**")
        _show_frame(growth_associations(latest, x, outcomes), {}, "Q4_growth_associations.csv")
        st.caption("산업당 2020→2024년 변화율 한 쌍을 사용합니다. 한쪽이 미산출이면 제외합니다. "
                   "Pearson은 선형 관계, Spearman은 순위 관계를 요약합니다. 표의 필터는 상관계수에 적용되지 않습니다. "
                   "계수는 산업 집계의 기술적 요약입니다.")
        st.caption("기준값이 0 이하이거나 종료값이 음수이거나 두 값 중 결측이 있으면 변화율을 계산하지 않습니다.")


def _size_view(frame):
    """사용자가 선택한 공표표의 규모 구간별 구성비와 추이를 표시한다."""
    groups = {4: "매출액 구간 (004)", 5: "종사자 구간 (005)", 6: "자산 구간 (006)"}
    st.subheader("규모 구간별 구성과 변화")
    left, right = st.columns(2)
    group = left.selectbox("규모 기준", list(groups), format_func=groups.get)
    # CSV를 읽는 방식에 따라 표 번호가 4 또는 '004'가 될 수 있다.
    source_ids = frame["source_table_no"].astype(str).str.zfill(3)
    detail = frame.loc[source_ids.eq(f"{group:03d}") & ~frame["is_total"]].copy()
    if detail.empty:
        st.info("이 규모 기준의 결과가 없습니다.")
        return
    detail[list(SHARES)] *= 100
    year = right.selectbox("구성 비교 연도", sorted(detail["year"].unique(), reverse=True))
    current = detail.loc[detail["year"].eq(year)]
    composition, history = st.tabs(["선택 연도 비교", "2020~2024년 추이"])
    labels = {"year": "연도", "category": "규모 구간", **METRICS, **SHARES,
              "gap_pp_worker": "고용−기업 수 (%p)", "gap_pp_sales": "매출−기업 수 (%p)"}
    with composition:
        graph = st.radio("구성 비교 방식", ("세 지표 구성비", "기업 수 대비 비중 차이"), horizontal=True)
        if graph == "세 지표 구성비":
            compare_shares(current, SHARES)
        else:
            comparisons = {"gap_pp_worker": "고용−기업 수", "gap_pp_sales": "매출−기업 수"}
            gap = st.radio("기업 수 비중과 비교할 항목", list(comparisons), format_func=comparisons.get, horizontal=True)
            ranking(current, "category", "규모 구간", gap, labels[gap], signed=True)
            st.caption(f"{year}년 · 0 오른쪽은 고용 또는 매출 비중이 기업 수 비중보다 큰 구간입니다.")
        _show_frame(current[list(labels)].round(2), labels, "Q5_size_composition.csv")
        _show_descriptives(current, {**SHARES, "gap_pp_worker": labels["gap_pp_worker"],
                                    "gap_pp_sales": labels["gap_pp_sales"]},
                           f"{year}년 {groups[group]} · 구간별 비중")
    # 같은 구간표에서 2024년 구성비와 2020년 구성비의 차이를 비교한다.
    period_labels = {"category": "규모 구간", **{
        f"delta_pp_2020_2024_{column}": label.replace("(%)", "변화 (%p)")
        for column, label in SHARES.items()
    }}
    with history:
        metric = st.selectbox("구성비 추이 지표", list(SHARES), format_func=SHARES.get)
        options = detail["category"].drop_duplicates().tolist()
        chosen = st.multiselect("추이를 볼 규모 구간", options, default=options[-4:], max_selections=8,
                                key=f"q5-trend-{group}")
        trend(detail.loc[detail.category.isin(chosen)], "category", "규모 구간", metric, SHARES[metric])
        st.subheader("2020→2024년 구성비 변화")
        _show_frame(detail.loc[detail["year"].eq(2024), list(period_labels)].round(2), period_labels)
    with st.expander("보고서용 규모 구간 보조표 · 2020년과 2024년"):
        summary = load_table("D4_buckets_and_criteria_summary_stats.csv")
        columns = {"category": "규모 구간", "firm_2020": "2020년 기업 수 (개)",
                   "firm_2024": "2024년 기업 수 (개)", "share_firm_chg_pp": "기업 수 비중 변화 (%p)",
                   "share_worker_2024": "2024년 고용 비중 (%)", "share_sales_2024": "2024년 매출 비중 (%)"}
        if summary is not None and {"axis", *columns}.issubset(summary.columns):
            axes = {4: "매출구간", 5: "종사자구간", 6: "자산구간"}
            _show_frame(summary.loc[summary.axis.eq(axes[group]), list(columns)], columns)


def _manufacturing_view(frame):
    """판정기준 행에 반복된 기본 집계를 중분류·연도별 한 번씩 표시한다."""
    base_columns = {f"base_{key}": label for key, label in METRICS.items()}
    keys = ["year", "category"]
    shares = {f"share_{key}": f"{label.split(' (')[0]} 비중 (%)" for key, label in METRICS.items()}
    changes = {f"delta_2020_2024_{key}": f"절대 변화 · {label}" for key, label in METRICS.items()}
    base = frame[[*keys, "is_total", *base_columns, *shares, *changes]].drop_duplicates()
    # 같은 중분류·연도의 기본값이 다르면 임의 선택이나 합산을 하지 않는다.
    if base.duplicated(keys).any():
        st.error("T7의 같은 제조업 중분류·연도에 기본 집계가 여러 값으로 기록됐습니다.")
        return
    detail = base.loc[~base["is_total"]]
    if detail.empty:
        st.info("표시할 제조업 중분류가 없습니다.")
        return
    st.subheader("제조업 중분류 비교")
    snapshot, history = st.tabs(["고용·매출 분포", "2020~2024년 추이"])
    with snapshot:
        year = st.selectbox("제조업 비교 연도", sorted(detail["year"].unique(), reverse=True))
        visible = detail.loc[detail.year.eq(year), [*keys, *base_columns, *shares]].copy()
        st.caption(f"{year}년 · 원의 크기는 기업 수입니다. 점을 클릭하면 중분류가 강조됩니다.")
        scatter(visible, "base_worker_count", "base_sales_billion_krw",
                METRICS["worker_count"], METRICS["sales_billion_krw"], "제조업 중분류",
                guide=None, size="base_firm_count", size_label=METRICS["firm_count"])
        visible[list(shares)] *= 100
        _show_frame(visible.sort_values("base_worker_count", ascending=False).round(2),
                    {"year": "연도", "category": "중분류", **base_columns, **shares}, "Q6_manufacturing_snapshot.csv")
        _show_descriptives(visible, base_columns, f"{year}년 제조업 중분류")
        _show_published_descriptives("D3_mfg_division_descriptive_stats.csv")
    with history:
        metric = st.selectbox("제조업 추이 지표", list(base_columns), format_func=base_columns.get)
        categories = detail["category"].drop_duplicates().tolist()
        leaders = detail.loc[detail.year.eq(detail.year.max())].nlargest(3, "base_worker_count")
        selected = st.multiselect("추이를 볼 제조업 중분류", categories, default=leaders.category.tolist(), max_selections=8)
        trend(detail.loc[detail.category.isin(selected)], "category", "중분류", metric, base_columns[metric])
        st.subheader("2020→2024년 절대 변화")
        _show_frame(base.loc[base["year"].eq(2024), ["category", *changes]].round(2), {"category": "중분류", **changes})
    st.caption("절대값 또는 기간 변화의 빈칸은 원문 결측을 의미합니다. 구성비는 표 003의 공표 제조업 합계 기준입니다.")


def _published_context(frame):
    """전국 공표치와 동일 통계 안에서 계산한 중소기업 비중을 표시한다."""
    st.subheader("2024년 전국 공표치")
    _show_frame(frame, {"year": "기준연도", "population": "공표 집단", **METRICS, "source": "출처"},
                "Q7_published_context.csv")
    # 같은 중기부 통계 안에서만 중소기업과 전체 기업체의 분자·분모를 맞춘다.
    scopes = frame.loc[frame.population.isin(["전체 기업체", "중소기업"])]
    if len(scopes) == 2 and scopes.population.is_unique and scopes.year.nunique() == 1:
        values = scopes.set_index("population")
        ratios = []
        for metric in ("firm_count", "worker_count"):
            total = values.at["전체 기업체", metric]
            count = values.at["중소기업", metric]
            if 0 <= count <= total and total > 0:
                ratios.append({"지표": METRICS[metric], "중소기업": count, "전체": total, "비중 (%)": count / total * 100})
        if ratios:
            comparison = pd.DataFrame(ratios)
            st.subheader("중기부 통계의 중소기업 비중")
            st.caption("분자는 중소기업, 분모는 같은 해 중기부의 전체 기업체 집계입니다.")
            ranking(comparison, "지표", "지표", "비중 (%)", "전체 대비 중소기업 비중 (%)")
            _show_frame(comparison.round(2), {})
    st.markdown("**산업별 중견기업 비중** · 기업체 기준의 호환 분모 확인 필요")
    st.markdown("**부가가치 기여율** · 전체 중견기업을 포괄하는 부가가치 총액 확인 필요")


def _synthesis(mapping):
    """종합 질문에 쓰인 변화 지표와 질문별 근거 상태를 모아 표시한다."""
    st.subheader("구조 리뷰에서 먼저 확인할 과제")
    # R1의 문구를 직접 사용해 질문별 제안과 종합 화면이 동일한 근거를 공유한다.
    for topic, source_id in REVIEW_ORDER:
        evidence = mapping.loc[mapping.question_id.eq(source_id)]
        if len(evidence) != 1:
            continue
        # 제목을 강조해 번호가 Markdown 목록으로 해석되지 않도록 한다.
        with st.expander(f"**{topic} · {source_id}**"):
            show_recommendation(evidence.iloc[0].fillna(""))
    overview = load_table("B1_annual_overview.csv")
    if overview is not None and TABLE_COLUMNS["B1_annual_overview.csv"].issubset(overview.columns):
        st.subheader("종합 판단의 기초 · 중견기업 전체 추이")
        metric = st.selectbox("종합 추이 지표", list(METRICS), format_func=METRICS.get)
        trend(overview.assign(category="중견기업 전체"), "category", "집계 범위", metric, METRICS[metric])
        _show_frame(overview[["year", *METRICS]], {"year": "연도", **METRICS}, "Q8_annual_context.csv")
    st.subheader("질문별로 확인된 범위")
    evidence = mapping.loc[mapping.question_id.isin([f"Q{i}" for i in range(1, 8)])]
    labels = {"question_id": "질문", "status": "근거 상태", "interpretation_limit": "판단의 한계"}
    _show_frame(evidence[list(labels)], labels)


def _render_table(question_id, filename):
    """결과 파일을 읽어서 질문별 표로 연결하고, 빈 표에는 안내를 표시한다."""
    frame = load_table(filename)
    if frame is None:
        return
    # 이전 버전의 CSV가 남아 있으면 화면 오류 대신 재생성 방법을 안내한다.
    missing_columns = TABLE_COLUMNS.get(filename, set()).difference(frame.columns)
    if missing_columns:
        st.warning(f"{filename}의 결과 형식이 최신 명세와 다릅니다. M1 분석을 다시 실행하세요.")
        return
    if frame.empty:
        st.info("표에 표시할 관측값이 없습니다.")
    elif question_id in {"Q2", "Q3", "Q4"}:
        _industry_view(question_id, filename, frame)
    elif question_id == "Q7":
        _published_context(frame)
    elif question_id == "Q5":
        _size_view(frame)
    elif question_id == "Q6":
        _manufacturing_view(frame)
    else:
        st.subheader("통계표 판정 범주와 확인 상태")
        counts = frame["status"].fillna("상태 미기재").value_counts().rename_axis("상태").reset_index(name="항목 수")
        st.caption("T1의 검토 항목 수이며, 기업 수나 판정기준별 기업 비중을 나타내지 않습니다.")
        ranking(counts, "상태", "확인 상태", "항목 수", "검토 항목 수 (건)")
        _show_frame(counts, {})
        statuses = frame["status"].dropna().drop_duplicates().tolist()
        status = st.selectbox("확인 상태", ["전체", *statuses])
        visible = frame if status == "전체" else frame.loc[frame.status.eq(status)]
        _show_frame(visible, {"category": "판정 범주", "definition": "확인 내용", "source": "근거", "status": "확인 상태"},
                    "Q1_criteria_evidence.csv")


def render_question(question_id, question, *, heading=None):
    """질문 원문과 최신 연결표가 일치할 때 관찰·제약·근거 파일을 표시한다."""
    if heading is None:
        st.title(f"{question_id}. {question}")
    else:
        st.header(heading)
        st.caption(question)
    mapping = load_table("R1_question_output_map.csv")
    if mapping is None:
        return
    # 이전 형식이나 손상된 연결표를 읽었을 때 KeyError 대신 갱신 안내를 표시한다.
    required = {
        "question_id", "question", "status", "data_scope", "current_observation",
        "statistical_conclusion", "practical_conclusion",
        "interpretation_limit", "source_references", "output_tables", "output_figures",
    }
    if not required.issubset(mapping.columns):
        st.warning("질문 연결표의 필수 열이 없습니다. M1 분석을 다시 실행하세요.")
        return
    rows = mapping.loc[mapping["question_id"].eq(question_id)]
    if len(rows) != 1 or rows.iloc[0]["question"] != question:
        st.warning("질문 연결표 갱신이 필요합니다. M1 분석을 다시 실행하세요.")
        return
    # 빈 참조 항목은 파일 목록을 나눌 때 문자열로 처리한다.
    row = rows.iloc[0].fillna("")
    with st.container(border=True):
        st.caption(row["status"])
        st.write(row["statistical_conclusion"])
        st.write(row["practical_conclusion"])
    st.caption(row["data_scope"])

    tables = [name for name in row["output_tables"].split("; ") if name.endswith(".csv")]
    if question_id == "Q8":
        _synthesis(mapping)
    else:
        for filename in tables:
            _render_table(question_id, filename)
    with st.expander("한계, 제안, 출처"):
        st.markdown("**한계**")
        st.write(row["interpretation_limit"])
        if set(ACTION_COLUMNS).issubset(mapping.columns):
            show_recommendation(row)
        else:
            st.caption("제안을 보려면 M1 분석을 다시 실행하세요.")
        st.markdown("**세부 관찰**")
        st.write(row["current_observation"])
        if row["source_references"] and row["source_references"] != "-":
            st.markdown(row["source_references"])
        if tables:
            st.caption("결과표 · " + " · ".join(tables))
        for filename in row["output_figures"].split("; "):
            if filename.endswith(".png"):
                show_figure(filename, filename)
