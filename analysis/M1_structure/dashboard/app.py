"""M1 전용 다중 페이지 Streamlit 대시보드의 첫 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib은 Python 기본 라이브러리로 앱 폴더와 프로젝트 경로를 찾는다.
from pathlib import Path
from functools import partial
from runpy import run_path
import sys

# Streamlit은 결과를 웹 화면으로 표시하는 외부 패키지다.
import streamlit as st
import pandas as pd

# 공통 화면 도구를 이 M1 대시보드 폴더에서 가져온다.
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))
if str(APP_DIR.parent) not in sys.path:
    sys.path.insert(0, str(APP_DIR.parent))

from planning.question_plan import read_question_plan
from comparison_workspace import show_comparison_workspace
from question_pages import render_question
from question_lookup import show_question_lookup
from charts import trend
from ui_helpers import load_table

# 브라우저 탭과 화면 폭을 M1 대시보드에 맞춘다.
st.set_page_config(
    page_title="M1 경영기획·기업구조",
    page_icon="📊",
    layout="wide",
)

_, questions = read_question_plan()


def show_home():
    """처음 열었을 때 결론과 다음에 열 화면을 보여준다."""
    st.title("중견기업의 산업·규모 구조")
    st.caption("2020~2024년 · KOSIS 중견기업 기본통계")
    for column, target, label in zip(st.columns(2), (comparison_page, report_page),
                                     ("산업·규모 비교하기", "보고서 열기"), strict=True):
        column.page_link(target, label=label)
    overview = load_table("B1_annual_overview.csv")
    if overview is not None and not overview.empty:
        show_overview(overview)


def show_overview(overview):
    """최근 공표 총계와 첫해 대비 변화율을 표시한다."""
    metrics = {
        "firm_count": ("기업 수", "개"),
        "worker_count": ("종사자 수", "명"),
        "sales_billion_krw": ("명목 매출", "십억원"),
    }
    if not {"year", *metrics}.issubset(overview.columns):
        st.warning("공표 총계 표의 필수 열이 없습니다. M1 분석을 다시 실행하세요.")
        return
    overview = overview.sort_values("year")
    initial, current = overview.iloc[0], overview.iloc[-1]
    st.subheader(f"{int(current.year)}년 중견기업")
    if current.year != initial.year:
        st.caption(f"변화율은 {int(initial.year)}년 대비 · KOSIS DT_14217MBS_001·002")
    for column, (key, (label, unit)) in zip(st.columns(3), metrics.items(), strict=True):
        value, base = current[key], initial[key]
        delta = None
        if current.year != initial.year and pd.notna(value) and pd.notna(base) and base > 0:
            delta = f"{(value / base - 1) * 100:+.1f}%"
        with column, st.container(border=True):
            st.metric(label, f"{value:,.0f} {unit}" if pd.notna(value) else "자료 없음", delta, delta_color="off")

    graph, context = st.columns([3, 2], gap="medium")
    with graph, st.container(border=True):
        st.subheader("전체 추이")
        metric = st.radio("추이 지표", list(metrics), format_func=lambda key: metrics[key][0], horizontal=True)
        label, unit = metrics[metric]
        trend(overview.assign(category="중견기업 전체"), "category", "집계 범위", metric, f"{label} ({unit})")
    with context, st.container(border=True):
        st.subheader("무엇이 달라졌나")
        mapping = load_table("R1_question_output_map.csv")
        if mapping is not None and {"question_id", "statistical_conclusion"}.issubset(mapping.columns):
            conclusion = mapping.loc[mapping.question_id.eq("Q8"), "statistical_conclusion"].dropna()
            if not conclusion.empty:
                st.write(conclusion.iloc[0])
        for question_id, label in (
            ("Q4", "기업 수와 고용의 변화 비교"),
            ("Q5", "규모 구간별 매출과 기업 수 비교"),
            ("Q8", "종합 결론과 다음에 확인할 것"),
        ):
            st.page_link(question_pages[question_id], label=label)


def show_analysis():
    """수치 비교와 질문별 근거를 한 메뉴에서 선택한다."""
    st.title("데이터 비교")
    mode = st.radio("보기", ("수치 비교", "분석 주제"), horizontal=True)
    if mode == "수치 비교":
        show_comparison_workspace(question_pages)
    else:
        topic = st.selectbox("확인할 주제", list(questions), index=1, format_func=lambda q: question_pages[q].title)
        render_question(topic, questions[topic], heading=question_pages[topic].title)
    st.page_link(report_page, label="최종 보고서 보기")


def show_question(question_id, question):
    """기존 질문 링크로 열어도 비교와 보고서로 이동할 수 있다."""
    render_question(question_id, question)
    first, second = st.columns(2)
    first.page_link(comparison_page, label="데이터 비교로 이동")
    second.page_link(report_page, label="최종 보고서 보기")


# 사이드바에는 짧은 제목을, 각 화면에는 계획의 질문 원문을 표시한다.
menu_labels = (
    "중견기업 판정 요건", "산업별 구조와 추이", "기업 수 대비 고용·매출",
    "산업별 변화 비교", "규모 구간별 구성", "제조업 중분류",
    "외부 통계 비교", "종합 및 후속 질문",
)
question_pages = {
    question_id: st.Page(
        partial(show_question, question_id, question),
        title=f"{question_id}. {label}",
        url_path=question_id.lower(),
    )
    for (question_id, question), label in zip(questions.items(), menu_labels, strict=True)
}


def existing_page(filename, title, route):
    """기존 화면 스크립트를 열 때마다 실행해 전처리·보조 자료를 표시한다."""
    return st.Page(partial(run_path, str(APP_DIR / "views" / filename)), title=title, url_path=route)


def show_report_page():
    """보고서를 먼저 보여주고 재현에 필요한 화면은 접어서 둔다."""
    run_path(str(APP_DIR / "views" / "report.py"))
    with st.expander("보조 분석과 데이터 검증"):
        for destination in support_pages:
            st.page_link(destination)


home_page = st.Page(show_home, title="요약", default=True)
comparison_page = st.Page(show_analysis, title="데이터 비교", url_path="compare")
report_page = st.Page(show_report_page, title="보고서", url_path="report")
support_pages = [
    existing_page("data_preprocessing.py", "자료·전처리 검증", "data"),
    existing_page("business_age.py", "업력 분포", "age"),
    existing_page("eligibility_and_changes.py", "판정기준별 변화·급변 후보", "criteria"),
    existing_page("descriptive_statistics.py", "기술통계·집중도", "descriptive"),
]
lookup_page = st.Page(partial(show_question_lookup, questions, question_pages), title="질문으로 결과 찾기", url_path="lookup")
main_pages = (home_page, comparison_page, report_page)
page = st.navigation([*main_pages, *question_pages.values(), *support_pages, lookup_page], position="hidden")
for destination in main_pages:
    st.sidebar.page_link(destination)
page.run()
