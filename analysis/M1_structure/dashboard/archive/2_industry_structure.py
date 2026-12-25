"""산업별 구조와 변화 분석 결과를 보여주는 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib·sys는 Python 기본 라이브러리로 이 앱의 공통 표시 도구를 찾는다.
from pathlib import Path
import sys

# Streamlit은 화면을 구성하고, 공통 함수는 M1 결과를 읽어 표시한다.
import streamlit as st

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from ui_helpers import show_figure, show_table

st.title("산업별 구조")
st.caption("분석 질문 Q2~Q4: 산업별 규모와 기업 수·고용·매출 비중 및 변화")

show_table(
    "T2_industry_structure.csv",
    "산업별 기업·고용·재무 구조",
    "기간: 2020~2024년. 비중은 각 표·연도의 공표 총계를 분모로 합니다.",
)
show_figure("F1_industry_share_scatter.png", "산업별 기업 수 비중과 고용·매출 비중")
show_figure("F2_industry_share_heatmap.png", "산업별 내부 구성비 변화")
show_figure("F8_industry_change_scatter.png", "산업별 기업 수 변화와 고용·매출 변화")
st.caption("산업별 집계 비교이며 국가 경제 전체 비중이나 인과관계를 뜻하지 않습니다.")
