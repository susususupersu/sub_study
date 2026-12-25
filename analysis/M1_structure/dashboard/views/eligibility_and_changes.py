"""판정기준별 구성과 집계 변화 결과를 보여주는 화면."""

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

st.title("판정기준과 변화")
st.caption("보조 질문 S2~S4: 판정기준 구성, 2023→2024년 변화와 급변 후보")

show_table("T5_eligibility_criteria.csv", "판정기준별 구성")
show_table(
    "T6_firm_count_change_decomposition.csv",
    "기업 수 변화 분해",
    "집계 범주의 변화이며 기업별 진입·이동을 추적한 결과가 아닙니다.",
)
show_table(
    "T8_spike_review.csv",
    "급변값 확인 목록",
    "급변 후보의 원인은 별도 자료로 확인하기 전까지 미확인입니다.",
)
show_figure("F4_criteria_firm_count_trend.png", "판정기준별 기업 수 추이")
show_figure("F5_criteria_share_scatter.png", "판정기준별 기업 수와 고용·매출 비중")
show_figure("F6_criteria_change_2023_2024.png", "판정기준별 기업 수 증감")
