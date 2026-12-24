"""기업 규모 구간과 업력 분석 결과를 보여주는 화면."""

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

st.title("규모와 업력")
st.caption("분석 질문 Q5와 보조 질문 S1: 규모·업력별 집계 구성")

show_table(
    "T3_size_distribution.csv",
    "규모 구간별 분포",
    "매출·종사자·자산 구간별 기업 수와 고용·매출 구성입니다.",
)
show_table(
    "T4_business_age.csv",
    "업력 구간 및 산업별 평균 업력",
    "구간별 집계이며 기업별 업력과 재무성과의 관계를 뜻하지 않습니다.",
)
show_figure("F3_size_share_gaps.png", "규모 구간별 기업 수 대비 고용·매출 비중 차이")
