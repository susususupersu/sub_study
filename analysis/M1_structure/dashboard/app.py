"""M1 전용 다중 페이지 Streamlit 대시보드의 첫 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib은 Python 기본 라이브러리로 앱 폴더와 프로젝트 경로를 찾는다.
from pathlib import Path
from functools import partial
from html import escape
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

integrated, questions = read_question_plan()


def show_home():
    """통합 질문, 공표 총계, 질문별 이동 링크를 표시한다."""
    # EDA 계획에서 읽은 문장은 HTML에서 텍스트로만 표시한다.
    st.markdown(
        """
        <style>
        .m1-hero {background:#123449;color:#fff;padding:clamp(1.2rem,4vw,2.6rem);
                  border-left:.45rem solid #50d0be;border-radius:.8rem;margin-bottom:1.5rem}
        .m1-hero h1 {color:#fff;font-size:clamp(1.75rem,4vw,2.8rem);margin:0 0 1rem;padding:0}
        .m1-hero p {color:#effbfb;max-width:76ch;margin:0;line-height:1.6}
        .m1-hero strong {color:#a5f3e4}
        </style>
        <section class="m1-hero" aria-labelledby="m1-main-title">
          <h1 id="m1-main-title">중견기업의 산업·규모 구조</h1>
          <p><strong>통합 분석 질문</strong><br>
        """ + escape(integrated) + "</p></section>",
        unsafe_allow_html=True,
    )

    for column, target, label in zip(st.columns(3), (question_pages["Q8"], comparison_page, lookup_page),
                                     ("최종 결론과 제안", "데이터 비교 작업대", "질문으로 결과 찾기"), strict=True):
        with column:
            st.page_link(target, label=label)
    overview = load_table("B1_annual_overview.csv")
    if overview is not None and not overview.empty:
        show_overview(overview)
    st.subheader("질문별 탐색")
    sections = (
        ("범위와 산업 구조", ("Q1", "Q2")),
        ("산업별 비중과 변화", ("Q3", "Q4")),
        ("규모 구간과 제조업", ("Q5", "Q6")),
        ("외부 비교와 종합", ("Q7", "Q8")),
    )
    # 질문은 원래 번호 순서로 읽을 수 있게 두 열로 배치한다.
    for index in range(0, len(sections), 2):
        for column, (title, ids) in zip(st.columns(2), sections[index:index + 2], strict=True):
            with column, st.container(border=True):
                st.markdown(f"**{title}**")
                for question_id in ids:
                    st.page_link(question_pages[question_id], label=question_pages[question_id].title)


def show_overview(overview):
    """선택 연도의 공표 총계와 전년 대비 절대 변화, 5개년 추이를 표시한다."""
    metrics = {
        "firm_count": ("기업 수", "개"),
        "worker_count": ("종사자 수", "명"),
        "sales_billion_krw": ("명목 매출", "십억원"),
    }
    if not {"year", *metrics}.issubset(overview.columns):
        st.warning("공표 총계 표의 필수 열이 없습니다. M1 분석을 다시 실행하세요.")
        return
    st.subheader("중견기업 공표 총계")
    year = st.selectbox("공표 총계 기준연도", sorted(overview.year.unique(), reverse=True))
    current = overview.loc[overview.year.eq(year)].iloc[0]
    previous = overview.loc[overview.year.eq(year - 1)]
    st.caption(f"{year}년 중견기업 공표치 · KOSIS DT_14217MBS_001·002"
               + (" · 변화량은 전년 대비" if not previous.empty else ""))
    for column, (key, (label, unit)) in zip(st.columns(3), metrics.items(), strict=True):
        value = current[key]
        prior = previous.iloc[0][key] if not previous.empty else None
        delta = f"{value - prior:+,.0f} {unit}" if pd.notna(prior) and pd.notna(value) else None
        with column, st.container(border=True):
            st.metric(label, f"{value:,.0f} {unit}" if pd.notna(value) else "자료 없음",
                      delta, delta_color="off")
    metric = st.radio("공표 총계 추이 지표", list(metrics), format_func=lambda key: metrics[key][0], horizontal=True)
    label, unit = metrics[metric]
    trend(overview.assign(category="중견기업 전체"), "category", "집계 범위", metric, f"{label} ({unit})")


def show_question(question_id, question):
    """질문 화면 아래에 번호 순서대로 이동하는 링크를 표시한다."""
    render_question(question_id, question)
    index = list(questions).index(question_id)
    st.divider()
    if question_id == "Q8":
        st.subheader("종합 판단의 근거 다시 보기")
        topics = (("Q2", "산업별 구조"), ("Q4", "산업별 변화"), ("Q6", "제조업 중분류"), ("Q7", "외부 비교와 한계"))
        for column, (source_id, label) in zip(st.columns(4), topics, strict=True):
            with column:
                st.page_link(question_pages[source_id], label=f"{source_id} · {label}")
    previous, following = st.columns(2)
    if index:
        with previous:
            target = question_pages[list(questions)[index - 1]]
            st.page_link(target, label=f"이전 질문 · {target.title}")
    if index < len(questions) - 1:
        with following:
            target = question_pages[list(questions)[index + 1]]
            st.page_link(target, label=f"다음 질문 · {target.title}")
    else:
        with following:
            st.page_link(report_page, label="최종 보고서와 검증 기록")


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


report_page = existing_page("report.py", "보고서", "report")
lookup_page = st.Page(partial(show_question_lookup, questions, question_pages), title="질문으로 결과 찾기", url_path="lookup")
comparison_page = st.Page(partial(show_comparison_workspace, question_pages), title="데이터 비교 작업대", url_path="compare")
page = st.navigation({
    "개요": [
        st.Page(show_home, title="분석 개요", default=True),
        comparison_page,
        lookup_page,
        existing_page("data_preprocessing.py", "데이터·전처리", "data"),
    ],
    "핵심 분석 질문": list(question_pages.values()),
    "보조 분석과 보고서": [
        existing_page("business_age.py", "S1. 업력", "age"),
        existing_page("eligibility_and_changes.py", "S2~S4. 판정기준·급변 후보", "criteria"),
        existing_page("descriptive_statistics.py", "기술통계·집중도", "descriptive"),
        report_page,
    ],
})
page.run()
