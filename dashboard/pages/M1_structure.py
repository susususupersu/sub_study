"""M1 EDA 결과를 읽기 전용으로 보여주는 페이지."""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run dashboard\app.py
# pandas는 결과 CSV를 읽고, streamlit은 표·그림·상태 안내를 화면에 표시한다.
# 두 외부 패키지는 저장소 루트의 requirements.txt로 설치한다.
import pandas as pd
import streamlit as st

# src.config.ROOT는 저장소 루트 경로를 제공하는 프로젝트 내부 모듈이다.
from src.config import ROOT

OUTPUT_DIR = ROOT / "outputs" / "M1_structure"
TABLE_DIR = OUTPUT_DIR / "tables"
FIGURE_DIR = OUTPUT_DIR / "figures"
REPORT_PATH = OUTPUT_DIR / "reports" / "eda_run_summary.md"
REPORT_MATERIALS_PATH = OUTPUT_DIR / "reports" / "analysis_report_materials.md"

TABLES = (
    (
        "B1_annual_overview.csv",
        "연도별 기초통계",
        "출처: KOSIS DT_14217MBS_001·002; 기간: 2020-2024년; "
        "기업 수·고용은 개·명, 평균 업력은 년, 금액은 십억원.",
    ),
    (
        "T2_industry_structure.csv",
        "산업별 구조",
        "출처: KOSIS DT_14217MBS_001·002; 기간: 2020-2024년; "
        "비중 분모: 각 표·연도의 공표 총계. 재무 금액 단위: 십억원.",
    ),
    (
        "T3_size_distribution.csv",
        "규모 구간별 분포",
        "출처: KOSIS DT_14217MBS_004-006; 기간: 2020-2024년; "
        "비중 분모: 각 표·연도의 공표 총계.",
    ),
    (
        "T4_business_age.csv",
        "업력 구간 및 산업별 평균 업력",
        "출처: KOSIS DT_14217MBS_001·007; 기간: 2020-2024년; "
        "평균 업력 단위: 년.",
    ),
    (
        "T5_eligibility_criteria.csv",
        "판정기준별 구성",
        "출처: KOSIS DT_14217MBS_008-010; 기간: 2020-2024년; "
        "비중 분모: 각 표의 연도별 판정기준 공표 총계 합.",
    ),
    (
        "T6_firm_count_change_decomposition.csv",
        "기업 수 변화 분해",
        "출처: KOSIS DT_14217MBS_004·008·010; 기간: 2023→2024년; "
        "변화 기여는 집계 범주 기준이며 기업 단위 추적이 아닙니다.",
    ),
    (
        "T7_manufacturing_structure.csv",
        "제조업 중분류 구조",
        "출처: KOSIS DT_14217MBS_003·011; 기간: 2020-2024년; "
        "기준별 비중 분모: 해당 연도 판정기준 공표 총계.",
    ),
    (
        "T8_spike_review.csv",
        "급변값 확인 목록",
        "출처: KOSIS DT_14217MBS_001-007·010; 전년 대비 25% 이상 변한 "
        "관측값이며 원인은 별도 확인이 필요합니다.",
    ),
)

FIGURES = (
    ("F1_industry_share_scatter.png", "산업별 기업 수 비중과 고용·매출 비중"),
    ("F2_industry_share_heatmap.png", "산업별 내부 구성비 변화"),
    ("F3_size_share_gaps.png", "규모 구간별 기업 수 대비 고용·매출 비중 차이"),
    ("F4_criteria_firm_count_trend.png", "판정기준별 기업 수 추이"),
    ("F5_criteria_share_scatter.png", "판정기준별 기업 수와 고용·매출 비중"),
    ("F6_criteria_change_2023_2024.png", "판정기준별 기업 수 증감"),
    ("F7_manufacturing_bubble.png", "제조업 중분류별 고용·매출·기업 수"),
    ("F8_industry_change_scatter.png", "산업별 기업 수 변화와 고용·매출 변화"),
)

st.title("M1 경영기획 · 기업구조")
st.caption("중견기업의 국가 경제·산업 내 구조를 살펴보는 2020-2024년 EDA")

# 결과가 없을 때는 임의의 표나 그림을 만들지 않고 실행 순서를 안내한다.
if not REPORT_PATH.is_file() and not TABLE_DIR.exists():
    st.info(
        "분석 결과가 아직 없습니다. 먼저 아래 순서로 실행하세요.\n\n"
        "1. `python analysis/M1_structure/preprocess.py`\n"
        "2. `python analysis/M1_structure/analysis.py`"
    )
    st.stop()

# 실행 요약과 보고서 작성 자료는 접을 수 있는 읽기 전용 영역으로 표시한다.
if REPORT_PATH.is_file():
    with st.expander("분석 실행 기록과 해석 한계", expanded=False):
        try:
            st.markdown(REPORT_PATH.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            st.error(f"분석 실행 기록을 읽지 못했습니다: {exc}")
else:
    st.warning("실행 요약 파일이 없습니다. 분석 스크립트를 다시 실행해 주세요.")

if REPORT_MATERIALS_PATH.is_file():
    with st.expander("보고서 작성 자료", expanded=False):
        try:
            st.markdown(REPORT_MATERIALS_PATH.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            st.error(f"보고서 작성 자료를 읽지 못했습니다: {exc}")
else:
    st.warning("보고서 작성 자료가 없습니다. 분석 스크립트를 실행해 주세요.")

# 검증표의 추가 확인 항목을 먼저 알리고 전체 검증표를 표시한다.
validation_path = TABLE_DIR / "V_data_validation.csv"
if validation_path.is_file():
    try:
        validation = pd.read_csv(validation_path, encoding="utf-8-sig")
    except (OSError, UnicodeError, pd.errors.ParserError, ValueError) as exc:
        st.error(f"검증 결과 CSV를 읽지 못했습니다: {exc}")
        st.stop()
    review_notes = validation.loc[validation["status"].eq("review_note")]
    if not review_notes.empty:
        st.warning(
            f"원문 가중치 주석과 함께 확인해야 할 정합성 차이가 "
            f"{len(review_notes)}건 있습니다. 차이를 성공이나 허용오차로 숨기지 않았습니다."
        )
    st.subheader("정합성 검증")
    st.dataframe(validation, use_container_width=True, hide_index=True)
else:
    st.warning("정합성 검증 CSV가 없습니다. 분석 스크립트를 실행해 주세요.")

# 등록된 결과표와 출처·기간·분모 설명을 함께 표시한다.
st.subheader("분석 표")
for filename, title, source_note in TABLES:
    path = TABLE_DIR / filename
    st.markdown(f"#### {title}")
    st.caption(source_note)
    if not path.is_file():
        st.warning(f"결과 파일이 없습니다: {filename}")
        continue
    try:
        frame = pd.read_csv(path, encoding="utf-8-sig")
    except (OSError, UnicodeError, pd.errors.ParserError, ValueError) as exc:
        st.error(f"{filename}을(를) 읽지 못했습니다: {exc}")
        continue
    st.dataframe(frame, use_container_width=True, hide_index=True)

# 파일이 실제로 있는 그림만 표시하고 누락은 화면에 알린다.
st.subheader("분석 그림")
for filename, title in FIGURES:
    path = FIGURE_DIR / filename
    if path.is_file():
        st.image(str(path), caption=title, use_container_width=True)
    else:
        st.warning(f"그림 파일이 없습니다: {filename}")
