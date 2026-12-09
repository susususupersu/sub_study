"""Shared display helpers; demo data never presented as official statistics."""
import pandas as pd
import plotly.express as px
import streamlit as st

def domain_page(title, domain=None):
    """모든 분야 페이지가 공유하는 제목·데모·검수 데이터 조회 화면입니다.

    domain은 catalog.csv의 분야 코드와 일치해야 합니다. 실제 통계는
    승인된 catalog와 로컬 DB 조회 게이트를 통과한 경우에만 표시합니다.
    """
    st.title(title)
    st.info("실제 KOSIS 통계 미연결. 담당 분석이 검수되면 지표를 연결합니다.")
    # 화면 레이아웃 확인용 합성값입니다. 공식 통계나 분석 결과로 인용하면 안 됩니다.
    if st.checkbox("합성 데이터로 화면 기능 실습", key="demo"): 
        st.warning("합성 예시 — 실제 중견기업 통계가 아닙니다.")
        data = pd.DataFrame({"year": [2022, 2023, 2024], "value": [1, 3, 2]})
        years = st.multiselect("연도", data["year"].tolist(), default=data["year"].tolist())
        selected = data[data["year"].isin(years)]
        if selected.empty:
            st.info("선택된 데이터가 없습니다.")
        else:
            st.plotly_chart(px.line(selected, x="year", y="value", markers=True,
                                    labels={"year":"연도","value":"합성 지표"}), use_container_width=True)
            st.dataframe(selected, hide_index=True)
        st.caption("출처: 프로젝트 합성 테스트 데이터")
    st.caption("실제 분석에는 검수된 mart 데이터와 공식 출처·단위·기준연도가 필요합니다.")

    # 실제 자료 조회는 사용자가 명시적으로 선택한 경우에만 시도합니다.
    if st.checkbox("검수된 로컬 PostgreSQL 통계표 조회", key="local_reviewed"): 
        from src.common.db import engine
        from src.common.reviewed_query import approved_catalog, query_table, series_keys, select_series
        try:
            catalog = approved_catalog(domain=domain)
            if catalog.empty:
                st.info("검수 완료 통계표가 없습니다. 관리대장 및 실제 데이터 적재를 먼저 완료하세요.")
                return
            labels = dict(zip(catalog["dataset_id"], catalog["table_name"]))
            table_id = st.selectbox("검수 통계표", list(labels), format_func=lambda k: labels[k])
            # DB 연결은 조회 직전에 만들고, 아래 finally에서 반드시 닫습니다.
            db = engine()
            try:
                data = query_table(db, catalog, table_id)
            finally:
                db.dispose()
            keys = series_keys(data)
            if not keys:
                st.info("해당 통계표의 적재된 관측값이 없습니다.")
                return
            key = st.selectbox("동일 모집단·분류·집계·지표·단위 계열", keys,
                               format_func=lambda k: " / ".join(map(str,k[1:])))
            selected = select_series(data, key)
            years = st.multiselect("조회 연도", selected["year"].tolist(), default=selected["year"].tolist(), key="local_years")
            selected = selected[selected["year"].isin(years)]
            if selected.empty:
                st.info("선택된 데이터가 없습니다.")
                return
            chart_data = selected.copy()
            chart_data["value"] = pd.to_numeric(chart_data["value"], errors="raise")
            st.plotly_chart(px.line(chart_data,x="year",y="value",markers=True,
                                     labels={"year":"연도","value":key[-1]}),use_container_width=True)
            st.dataframe(selected, hide_index=True)
            row = catalog.loc[catalog["dataset_id"] == table_id].iloc[0]
            st.caption(f"출처: {row['source_url']} / 모집단: {row['population']} / 단위: {key[-1]}")
            st.caption("로컬 분석용 조회. 최종 대시보드 공개 및 해석은 별도 검수.")
        # 사용자 화면에 인증정보/서버 내부 오류를 노출하지 않습니다.
        except Exception:
            st.error("조회 실패: 로컬 DB 접속·권한·관리대장 및 데이터 계약을 확인하세요. 인증정보는 표시하지 않습니다.")
