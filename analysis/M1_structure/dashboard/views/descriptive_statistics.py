"""기술통계와 산업 집중도 보조 결과를 보여주는 화면."""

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

st.title("기술통계와 집중도")
st.caption("평균·분포·기업당 집계값과 CR2·CR5·HHI 보조 지표")
st.info(
    "이 화면의 D 표와 F8~F10 그림은 선택 보고서 보조 스크립트가 생성합니다. "
    "파일이 없다면 reporting 안내의 실행 순서를 확인하세요."
)

show_table("D1_overall_derived_metrics_2020_2024.csv", "전체 연도별 파생지표")
show_table("D2_industry_descriptive_stats.csv", "산업별 기술통계")
show_table("D3_mfg_division_descriptive_stats.csv", "제조업 중분류 기술통계")
show_table("D2_D3_concentration_CR_HHI.csv", "CR2·CR5·HHI 집중도")
show_table("D4_buckets_and_criteria_summary_stats.csv", "구간·판정기준별 기술통계")
show_figure("F8_overall_5yr_trend_and_margin.png", "전체 외형·수익성·재무구조 추이")
show_figure("F9_concentration_hhi_cr_2020_2024.png", "산업·제조업 매출 집중도")
show_figure("F10_criteria_per_firm_avg_2024.png", "판정기준별 집계 기반 기업당 값")
