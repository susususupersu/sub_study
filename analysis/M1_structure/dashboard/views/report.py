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


def download_report(extension, label, mime):
    """지정한 형식을 내려받고 파일이 없을 때 안내한다."""
    path = REPORT_DIR / f"M1_structure_analysis_report.{extension}"
    try:
        payload = path.read_bytes()
    except OSError:
        st.caption(f"{label} 파일이 없습니다.")
    else:
        st.download_button(f"{label} 받기", payload, file_name=path.name, mime=mime)


st.title("보고서")
st.caption("대한민국 중견기업의 산업·규모 구조와 변화 · 2020~2024년")
download_report("pdf", "최종 보고서 PDF", "application/pdf")
show_report("M1_structure_analysis_report.md", "이 화면에서 보고서 읽기")
with st.expander("다른 파일 형식과 근거표"):
    download_report("html", "HTML", "text/html")
    download_report("md", "Markdown", "text/markdown")
    show_table("R1_question_output_map.csv", "질문별 표·그림·출처")
