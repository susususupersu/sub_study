"""M1 전용 다중 페이지 Streamlit 대시보드의 첫 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib은 Python 기본 라이브러리로 앱 폴더와 프로젝트 경로를 찾는다.
from pathlib import Path
from functools import partial
from runpy import run_path
import sys

# Streamlit은 결과를 웹 화면으로 표시하는 외부 패키지다.
import streamlit as st

# 공통 화면 도구를 이 M1 대시보드 폴더에서 가져온다.
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))
if str(APP_DIR.parent) not in sys.path:
    sys.path.insert(0, str(APP_DIR.parent))

from question_plan import read_question_plan
from question_pages import render_question
from ui_helpers import show_table

# 브라우저 탭과 화면 폭을 M1 대시보드에 맞춘다.
st.set_page_config(
    page_title="M1 경영기획·기업구조",
    page_icon="📊",
    layout="wide",
)

integrated, questions = read_question_plan()


def show_home():
    st.title("M1 기업구조 분석 방향")
    st.markdown(f"> {integrated}")
    show_table("B1_annual_overview.csv", "연도별 공표 총계", "KOSIS DT_14217MBS_001·002, 2020~2024년. 개·명·년·명목 십억원.")
    for question_id, question in questions.items():
        st.page_link(question_pages[question_id], label=f"{question_id}. {question}")


menu_labels = (
    "중견기업 판정 요건", "산업별 구조와 추이", "기업 수 대비 고용·매출",
    "산업별 변화 비교", "규모 구간별 구성", "제조업 중분류",
    "외부 통계 비교", "종합 및 후속 질문",
)
question_pages = {
    question_id: st.Page(
        partial(render_question, question_id, question),
        title=f"{question_id}. {label}",
        url_path=question_id.lower(),
    )
    for (question_id, question), label in zip(questions.items(), menu_labels, strict=True)
}


def existing_page(filename, title, route):
    """Run an existing M1 screen on each visit with the same navigation as Q1–Q8."""
    return st.Page(partial(run_path, str(APP_DIR / "pages" / filename)), title=title, url_path=route)


page = st.navigation({
    "개요": [
        st.Page(show_home, title="분석 개요", default=True),
        existing_page("1_data_preprocessing.py", "데이터·전처리", "data"),
    ],
    "핵심 분석 질문": list(question_pages.values()),
    "보조 분석과 보고서": [
        existing_page("3_size_and_business_age.py", "S1. 업력", "age"),
        existing_page("4_eligibility_criteria_and_changes.py", "S2~S4. 판정기준·급변 후보", "criteria"),
        existing_page("6_descriptive_statistics_and_concentration.py", "기술통계·집중도", "descriptive"),
        existing_page("7_report_and_interpretation.py", "보고서", "report"),
    ],
})
page.run()
