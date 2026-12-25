"""M1의 검증된 결과표와 질문 연결표에서 질의에 맞는 근거를 찾는다."""

import re
from dataclasses import dataclass

import pandas as pd
import streamlit as st

from planning.management_actions import ACTION_COLUMNS
from ui_helpers import load_table, show_recommendation

TOPIC_TERMS = {
    "Q1": ("판정", "법령", "요건", "정의"),
    "Q2": ("산업별 구조", "업력", "연도별 추이", "영업이익"),
    "Q3": ("산업 비중", "기업당", "매출 비중", "고용 비중"),
    "Q4": ("변화율", "상관", "변화 방향"),
    "Q5": ("규모 구간", "1조원 이상", "자산 구간", "종사자 구간"),
    "Q6": ("제조업 중분류", "제조업 고용", "제조업 매출"),
    "Q7": ("전체 기업", "부가가치", "기여율", "외부 통계"),
    "Q8": ("시사점", "사업구조", "후속 질문", "정책 검토"),
}
LOOKUP_METRICS = {
    "firm_count": (("기업수", "기업체수"), "기업 수", "개"),
    "worker_count": (("종사자수", "고용규모"), "종사자 수", "명"),
    "sales_billion_krw": (("명목매출", "매출액", "매출"), "명목 매출", "십억원"),
}
T2_SOURCE = "중견기업 기본통계 · KOSIS DT_14217MBS_001·002 · T2 산업 구조"


@dataclass(frozen=True)
class NumericAnswer:
    """검증된 직접 조회 결과와 조회에 사용한 공표 행을 함께 전달한다."""

    question_id: str
    message: str
    evidence: pd.DataFrame


def supported_topic(query):
    """명시한 질문 번호 또는 미리 정한 주제 용어가 가리키는 질문을 찾는다."""
    explicit = set(re.findall(r"(?<![a-z0-9])q([1-8])(?![0-9])", query.lower()))
    if explicit:
        return [f"Q{number}" for number in sorted(explicit)]
    compact = re.sub(r"\s+", "", query.lower())
    scores = {
        question_id: max((len(term.replace(" ", "")) for term in terms
                          if term.replace(" ", "") in compact), default=0)
        for question_id, terms in TOPIC_TERMS.items()
    }
    maximum = max(scores.values())
    return [question_id for question_id, score in scores.items() if score == maximum and score > 0]


def lookup_numbers(query, industry):
    """연도·산업·지표가 명확한 경우 T2에서 공표값 또는 기간 변화율을 반환한다."""
    if industry is None or not {"category", "year", "is_total", *LOOKUP_METRICS}.issubset(industry.columns):
        return None
    compact = re.sub(r"\s+", "", query)
    years = list(dict.fromkeys(int(year) for year in re.findall(r"(?<!\d)20\d{2}(?!\d)", compact)))
    metrics = [key for key, (terms, _, _) in LOOKUP_METRICS.items() if any(term in compact for term in terms)]
    if len(metrics) != 1 or not years:
        return None
    # 이 모드는 단일 분류 수치 조회만 지원한다. 다른 모집단·순위·비중은 해당 EDA 질문으로 보낸다.
    unsupported = ("비중", "기여", "순위", "가장", "평균", "구간", "전국", "중소기업",
                   "대기업", "예측", "비교", "전년", "증감", "몇위", "기업당", "산업전체", "제조업중분류")
    if any(term in compact for term in unsupported):
        return None
    categories = [
        name for name in industry.loc[~industry.is_total, "category"].drop_duplicates()
        if str(name).replace(" ", "") in compact
    ]
    overall = "중견기업전체" in compact or "전체중견기업" in compact
    if len(categories) + int(overall) != 1 or ("전체" in compact and not overall):
        return None
    selection = industry.loc[industry.is_total] if overall else industry.loc[industry.category.eq(categories[0])]
    scope = "중견기업 전체" if overall else categories[0]
    key = metrics[0]
    terms, label, unit = LOOKUP_METRICS[key]
    # 연도·집계 대상·지표 외에 기업명이나 추가 조건이 붙은 문장은 직접 수치 조회로 해석하지 않는다.
    residue = re.sub(r"(?<!\d)20\d{2}(?!\d)|변화율", "", compact)
    for token in sorted((*terms, str(scope).replace(" ", ""), "전체중견기업", "중견기업"), key=len, reverse=True):
        residue = residue.replace(token, "")
    residue = re.sub(r"[~∼→\-–—·.,?!()%]|부터|까지|기준|알려주세요|알려줘|얼마인가요|얼마야|몇명이야|"
                     r"몇개야|보여줘|인가요|입니다|연도|년|도의|의|은|는|이|가|을|를", "", residue)
    if residue:
        return None
    # 수치 한 건과 변화율 모두 원래 공표값을 보여 주어 답을 표에서 재확인할 수 있게 한다.
    evidence = selection.loc[selection.year.isin(years), ["year", key]].sort_values("year")
    if evidence.year.tolist() != years:
        return None
    evidence = evidence.rename(columns={"year": "기준연도", key: f"{label} ({unit})"})
    evidence.insert(0, "집계 범위", scope)
    if "변화율" in compact:
        if years != [2020, 2024]:
            return None
        field = f"pct_change_2020_2024_{key}"
        rows = selection.loc[selection.year.eq(2024)]
        if field not in rows or len(rows) != 1:
            return None
        value = rows.iloc[0][field]
        rendered = "미산출" if pd.isna(value) else f"{value:+.2f}%"
        return NumericAnswer("Q4", f"2020→2024년 {scope}의 {label} 변화율은 **{rendered}**입니다.", evidence)
    if len(years) != 1 or not 2020 <= years[0] <= 2024:
        return None
    rows = selection.loc[selection.year.eq(years[0]), key]
    if len(rows) != 1:
        return None
    value = rows.iloc[0]
    rendered = "공표값 없음" if pd.isna(value) else f"{value:,.2f}".rstrip("0").rstrip(".") + f" {unit}"
    return NumericAnswer("Q2", f"{years[0]}년 {scope} · {label} **{rendered}**", evidence)


def show_question_lookup(questions, pages):
    """입력 질문의 공표 수치와 근거를 조회한다."""
    st.title("질문으로 결과 찾기")
    st.caption("2020~2024년 M1 결과표에서 정해진 항목을 조회합니다. 입력은 외부로 전송하지 않습니다.")
    industry = load_table("T2_industry_structure.csv")
    _show_text_query(questions, pages, industry)


def _show_text_query(questions, pages, industry):
    """입력으로 요청한 숫자 또는 연결된 검증 근거를 표시한다."""
    st.caption("예: 2024년 제조업 종사자 수 · 2020~2024년 운수업 기업 수 변화율 · Q7")
    with st.form("m1-evidence-query"):
        query = st.text_input("확인할 질문", max_chars=200)
        submitted = st.form_submit_button("근거 찾기", type="primary")
    # 다른 메뉴에서 돌아와도 마지막으로 제출한 질문과 결과를 유지한다.
    if submitted:
        st.session_state["m1_submitted_query"] = query.strip()
    query = st.session_state.get("m1_submitted_query")
    if query is None:
        return
    if not query:
        st.info("연도와 산업·지표 또는 Q1~Q8 번호를 입력하세요.")
        return
    st.text(f"조회한 질문 · {query}")
    # 명시적인 Q 번호는 숫자 조회보다 우선한다.
    explicit_topic = re.search(r"(?i)(?<![a-z0-9])q[1-8](?![0-9])", query)
    numeric = None if explicit_topic else lookup_numbers(query, industry)
    if numeric is not None:
        with st.container(border=True):
            st.markdown(numeric.message)
            st.caption(T2_SOURCE)
            st.dataframe(numeric.evidence, hide_index=True, use_container_width=True)
            if numeric.question_id == "Q4":
                st.caption("변화율은 (종료값 ÷ 기준값 − 1) × 100입니다. 기준값이 0 이하, 종료값이 음수, 또는 두 값 중 결측이면 미산출입니다.")
        target = pages[numeric.question_id]
        st.page_link(target, label=f"근거 표·그래프 보기 · {target.title}")
        return

    matches = supported_topic(query)
    if not matches:
        st.info("이 입력의 직접 답을 찾지 못했습니다. 예시처럼 연도·산업·지표를 명시하거나 질문 번호를 입력하세요. "
                "여러 산업이나 기간을 함께 볼 때는 데이터 비교 작업대에서 선택하세요.")
        return
    if len(matches) > 1:
        st.info("관련 질문이 여러 개입니다. 확인하고 싶은 질문을 선택하세요.")
        for question_id in matches:
            st.page_link(pages[question_id], label=pages[question_id].title)
        return
    question_id = matches[0]
    mapping = load_table("R1_question_output_map.csv")
    if mapping is None:
        return
    required = {"question_id", "question", "statistical_conclusion", "practical_conclusion",
                "data_scope", "interpretation_limit"}
    if not required.issubset(mapping.columns):
        st.warning("질문 연결표를 갱신하려면 M1 분석을 다시 실행하세요.")
        return
    rows = mapping.loc[mapping.question_id.eq(question_id)]
    if len(rows) != 1 or rows.iloc[0]["question"] != questions[question_id]:
        st.warning("질문 원문과 연결표가 일치하지 않습니다. M1 분석을 다시 실행하세요.")
        return
    row = rows.iloc[0].fillna("")
    with st.container(border=True):
        st.markdown("**관련 질문의 통계적 결론**")
        st.write(row["statistical_conclusion"])
        st.markdown("**실무 해석**")
        st.write(row["practical_conclusion"])
        st.caption("입력 문장 전체에 대한 직접 계산 결과는 아닙니다.")
        st.caption(row["data_scope"])
        st.markdown("**한계**")
        st.write(row["interpretation_limit"])
        if set(ACTION_COLUMNS).issubset(mapping.columns):
            show_recommendation(row)
    st.page_link(pages[question_id], label=f"근거 표·그래프 보기 · {pages[question_id].title}")
