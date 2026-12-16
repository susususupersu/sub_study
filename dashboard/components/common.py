"""Simple local CSV preview for each job page."""
import pandas as pd
import streamlit as st

from src.config import ROOT
from src.data import load_csv
from src.team import member_for_domain


def domain_page(title, domain=None):
    st.title(title)
    member = member_for_domain(domain)
    index = int(member["id"][-2:])
    folder = f"{index:02}_{domain}"
    data_dir = ROOT / "data" / "processed" / folder
    files = sorted(data_dir.glob("*.csv")) if data_dir.exists() else []

    st.caption(member["scope"])
    if not files:
        st.info(
            f"정제된 CSV가 아직 없습니다. 원본은 data/original/{folder}/에 보관하고, "
            f"정제 결과를 data/processed/{folder}/에 저장하세요."
        )
        return

    selected_file = st.selectbox(
        "조회할 CSV",
        files,
        format_func=lambda path: path.name,
        key=f"{domain}_csv",
    )
    try:
        frame = load_csv(selected_file)
    except (OSError, ValueError, UnicodeError, pd.errors.ParserError) as exc:
        st.error(f"CSV를 읽지 못했습니다: {exc}")
        return

    left, right = st.columns(2)
    left.metric("행 수", f"{len(frame):,}")
    right.metric("열 수", f"{len(frame.columns):,}")
    st.dataframe(frame, use_container_width=True, hide_index=True)

    numeric_columns = frame.select_dtypes(include="number").columns.tolist()
    if numeric_columns:
        value_column = st.selectbox(
            "간단히 확인할 숫자 열",
            numeric_columns,
            key=f"{domain}_value",
        )
        if "year" in frame.columns:
            chart = frame[["year", value_column]].copy()
            chart["year"] = pd.to_numeric(chart["year"], errors="coerce")
            chart = chart.dropna().groupby("year", as_index=True)[value_column].mean()
            if not chart.empty:
                st.line_chart(chart)
        st.write("기초 통계")
        st.dataframe(frame[numeric_columns].describe().T, use_container_width=True)
