"""분석 질문별 진행 상태와 보고서 근거를 보여주는 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib·sys는 Python 기본 라이브러리로 이 앱의 공통 표시 도구를 찾는다.
from pathlib import Path
import sys

# Streamlit은 화면을 구성하고, 공통 함수는 M1 결과를 읽어 표시한다.
import streamlit as st

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from ui_helpers import show_report, show_table

st.title("보고서와 해석 범위")
st.caption("분석 질문의 진행 상태, 근거 자료와 해석 한계를 함께 확인합니다.")

st.info(
    "질문표의 'source_references'는 출처 노트와 후보 표를 가리킵니다. "
    "후보 노트는 다운로드된 데이터가 아니며, 호환성을 확인하기 전까지 "
    "외부 비교 수치는 계산하지 않습니다."
)

show_table(
    "R1_question_output_map.csv",
    "분석 질문과 산출물 연결",
    "외부자료가 필요한 질문은 확보 상태를 확인하고, 미확인 결과를 추정하지 않습니다.",
)
show_report("M1_structure_analysis_report.md", "M1 최종 보고서")
show_report("eda_run_summary.md", "실행 기록과 검증 요약")
show_report("analysis_report_materials.md", "보고서 작성 자료")

st.warning(
    "현재 M1 내부 집계만으로 경제 전체 기여율, 기업 단위 이동, "
    "정책·경영 효과의 인과관계를 결론 내릴 수 없습니다."
)
