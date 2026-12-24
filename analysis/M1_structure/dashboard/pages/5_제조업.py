"""제조업 중분류별 분석 결과를 보여주는 화면."""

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

st.title("제조업 구조")
st.caption("분석 질문 Q6: 제조업 중분류별 기업 수·고용·매출 집계")

show_table(
    "T7_manufacturing_structure.csv",
    "제조업 중분류 구조",
    "기간: 2020~2024년. 비중은 해당 연도의 공표 총계를 분모로 합니다.",
)
show_figure("F7_manufacturing_bubble.png", "제조업 중분류별 고용·매출·기업 수")
st.caption("제조업 내부 집계이며 국민경제 전체 기여나 고용 효과를 단정하지 않습니다.")
