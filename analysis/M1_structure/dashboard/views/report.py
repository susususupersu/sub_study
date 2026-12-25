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

from ui_helpers import REPORT_DIR, show_report, show_table

st.title("보고서와 해석 범위")
st.caption("분석 질문의 진행 상태, 근거 자료와 해석 한계를 함께 확인합니다.")

for column, extension, label, mime in zip(
    st.columns(3), ("md", "html", "pdf"), ("Markdown", "HTML", "PDF"),
    ("text/markdown", "text/html", "application/pdf"), strict=True,
):
    # 팀 앱과 무관하게 M1 최종 보고서의 세 형식을 내려받을 수 있게 한다.
    path = REPORT_DIR / f"M1_structure_analysis_report.{extension}"
    with column:
        try:
            payload = path.read_bytes()
        except OSError:
            st.caption(f"{label} 보고서가 없습니다.")
        else:
            st.download_button(f"{label} 보고서 받기", payload, file_name=path.name, mime=mime,
                               use_container_width=True)

show_report("M1_structure_analysis_report.md", "M1 최종 보고서")
show_report("eda_run_summary.md", "실행 기록과 검증 요약")
show_report("analysis_report_materials.md", "보고서 작성 자료")
with st.expander("질문별 표·그림·출처 연결표"):
    show_table("R1_question_output_map.csv", "질문별 근거",
               "출처 노트와 후보 표의 확보·비교 가능 상태는 각 질문의 해석 범위에서 확인할 수 있습니다.")

st.warning(
    "현재 M1 내부 집계만으로 경제 전체 기여율, 기업 단위 이동, "
    "정책·경영 효과의 인과관계를 결론 내릴 수 없습니다."
)
