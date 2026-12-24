"""M1 전용 다중 페이지 Streamlit 대시보드의 첫 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib은 Python 기본 라이브러리로 앱 폴더와 프로젝트 경로를 찾는다.
from pathlib import Path
import sys

# Streamlit은 결과를 웹 화면으로 표시하는 외부 패키지다.
import streamlit as st

# 공통 화면 도구를 이 M1 대시보드 폴더에서 가져온다.
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from ui_helpers import FIGURE_DIR, ORIGINAL_CSV_DIR, PROCESSED_DIR, TABLE_DIR, load_table

# 브라우저 탭과 화면 폭을 M1 대시보드에 맞춘다.
st.set_page_config(
    page_title="M1 경영기획·기업구조",
    page_icon="📊",
    layout="wide",
)

st.title("M1 경영기획 · 기업구조")
st.caption("중견기업 통계를 바탕으로 산업·규모·업력 구조를 살펴봅니다.")
st.info(
    "왼쪽 메뉴에서 데이터·전처리 현황이나 분석 주제별 화면을 선택하세요. "
    "이 앱은 결과를 읽기만 하며 원본·정제 자료를 수정하지 않습니다."
)

# 준비된 자료와 산출물 수를 보여주되 없는 자료를 임의로 채우지 않는다.
metrics = st.columns(4)
metrics[0].metric("원본 CSV", f"{len(list(ORIGINAL_CSV_DIR.glob('*.csv')))}개")
metrics[1].metric("정제 CSV", f"{len(list(PROCESSED_DIR.glob('*_clean.csv')))}개")
metrics[2].metric("결과표", f"{len(list(TABLE_DIR.glob('*.csv')))}개")
metrics[3].metric("그림", f"{len(list(FIGURE_DIR.glob('F*.png')))}개")

# 핵심 연도별 기초통계표가 있으면 첫 화면에서 바로 확인할 수 있다.
overview = load_table("B1_annual_overview.csv")
if overview is not None:
    st.subheader("연도별 기초통계")
    st.dataframe(overview, use_container_width=True, hide_index=True)
else:
    st.warning(
        "핵심 분석 결과가 없습니다. 저장소 루트에서 preprocess.py와 analysis.py를 "
        "실행한 뒤 이 화면을 새로고침하세요."
    )

st.subheader("분석 흐름")
st.markdown(
    "1. `preprocess.py`가 원본을 보존하고 정제 CSV를 만듭니다.\n"
    "2. `analysis.py`가 분석 표·그림·보고자료를 생성합니다.\n"
    "3. 이 앱은 생성된 결과를 주제별 메뉴에서 보여줍니다."
)
