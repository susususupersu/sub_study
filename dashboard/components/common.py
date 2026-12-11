"""Shared read-only display helpers; only reviewed local CSV data may be shown."""
import pandas as pd
import plotly.express as px
import streamlit as st


def domain_page(title, domain=None):
    st.title(title)
    st.info("실제 KOSIS 통계가 아직 연결되지 않았습니다. 검수·승인된 자료만 조회할 수 있습니다.")
    st.caption("실제 분석에는 검수된 CSV 데이터와 공식 출처·단위·기준연도가 필요합니다.")

    if st.checkbox("검수된 Git 기반 CSV 통계표 조회", key="local_reviewed"):
        from src.repository import approved_catalog, query_table, series_keys, select_series
        try:
            catalog = approved_catalog(domain=domain)
            if catalog.empty:
                st.info("검수 완료 통계표가 없습니다. 관리대장 및 실제 데이터 적재를 먼저 완료하세요.")
                return
            labels = dict(zip(catalog["dataset_id"], catalog["table_name"]))
            table_id = st.selectbox("검수 통계표", list(labels), format_func=lambda k: labels[k])
            from src.config import ROOT
            data = query_table(ROOT, catalog, table_id)
            keys = series_keys(data)
            if not keys:
                st.info("해당 통계표의 적재된 관측값이 없습니다.")
                return
            key = st.selectbox("동일 모집단·분류·집계·지표·단위 계열", keys,
                               format_func=lambda k: " / ".join(map(str, k[1:])))
            selected = select_series(data, key)
            years = st.multiselect("조회 연도", selected["year"].tolist(),
                                   default=selected["year"].tolist(), key="local_years")
            selected = selected[selected["year"].isin(years)]
            if selected.empty:
                st.info("선택된 데이터가 없습니다.")
                return
            chart_data = selected.copy()
            chart_data["value"] = pd.to_numeric(chart_data["value"], errors="raise")
            st.plotly_chart(px.line(chart_data, x="year", y="value", markers=True,
                                    labels={"year": "연도", "value": key[-1]}),
                            use_container_width=True)
            st.dataframe(selected, hide_index=True)
            row = catalog.loc[catalog["dataset_id"] == table_id].iloc[0]
            st.caption(f"출처: {row['source_url']} / 모집단: {row['population']} / 단위: {key[-1]}")
            st.caption("로컬 분석용 조회. 최종 대시보드 공개 및 해석은 별도 검수.")
        except Exception:
            st.error("조회 실패: CSV 경로·해시·권한·관리대장 및 데이터 계약을 확인하세요. 인증정보는 표시하지 않습니다.")
