"""Streamlit 단일 앱의 진입점입니다. 분야별 화면은 pages/에서 선택합니다."""
import streamlit as st
from dashboard.components.common import domain_page
st.set_page_config(page_title="중견기업 종합 분석", layout="wide")
domain_page("대한민국 중견기업 종합 분석")
st.write("왼쪽 메뉴에서 분야별 분석 페이지를 확인하세요.")
