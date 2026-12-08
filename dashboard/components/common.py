"""Shared display helpers; demo data never presented as official statistics."""
import pandas as pd
import plotly.express as px
import streamlit as st

def domain_page(title):
    st.title(title)
    st.info("실제 KOSIS 통계 미연결. 담당 분석이 검수되면 지표를 연결합니다.")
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
