"""M1 대시보드의 공통 경로와 읽기 전용 표시 도구."""

# 직접 실행하지 않는 보조 모듈입니다. M1 앱 실행: uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib은 저장소 안의 원본·정제 자료와 결과 파일 경로를 만든다.
from pathlib import Path
import re

# pandas는 결과 CSV를 읽고, Streamlit은 누락·오류와 자료를 화면에 표시한다.
import pandas as pd
import streamlit as st

# 이 파일에서 저장소 루트까지 세 단계 올라가 M1 데이터 경로를 정한다.
ROOT = Path(__file__).resolve().parents[3]
ORIGINAL_CSV_DIR = ROOT / "data" / "original" / "M1_structure" / "csv_xlsx"
PROCESSED_DIR = ROOT / "data" / "processed" / "M1_structure"
OUTPUT_DIR = ROOT / "outputs" / "M1_structure"
TABLE_DIR = OUTPUT_DIR / "tables"
FIGURE_DIR = OUTPUT_DIR / "figures"
REPORT_DIR = OUTPUT_DIR / "reports"


def show_recommendation(row):
    """제안과 후속 확인을 질문 화면과 질의 결과에 같은 형식으로 표시한다."""
    if not row.get("recommendation"):
        return
    st.markdown(f"**제안 · {row['suggested_owner']}**")
    st.write(row["recommendation"])
    st.markdown("**후속 확인**")
    st.write(row["follow_up_check"])


def load_table(filename: str) -> pd.DataFrame | None:
    """결과 CSV를 읽고, 누락·읽기 오류는 화면에 명확히 표시한다."""
    path = TABLE_DIR / filename
    if not path.is_file():
        st.warning(f"결과표가 없습니다: {filename}")
        return None
    try:
        return pd.read_csv(path, encoding="utf-8-sig")
    except (OSError, UnicodeError, pd.errors.ParserError, ValueError) as exc:
        st.error(f"{filename} 파일을 읽지 못했습니다: {exc}")
        return None


def show_table(
    filename: str,
    title: str,
    source_note: str | None = None,
) -> pd.DataFrame | None:
    """표 제목·출처 설명과 함께 결과 CSV를 읽기 전용 표로 보여준다."""
    st.subheader(title)
    if source_note:
        st.caption(source_note)
    frame = load_table(filename)
    if frame is not None:
        st.dataframe(frame, use_container_width=True, hide_index=True)
    return frame


def show_figure(filename: str, caption: str) -> None:
    """실제 파일이 있는 그림만 표시하고 누락은 경고한다."""
    path = FIGURE_DIR / filename
    if not path.is_file():
        st.warning(f"그림 파일이 없습니다: {filename}")
        return
    st.image(str(path), caption=caption, use_container_width=True)


def show_report(filename: str, title: str) -> None:
    """보고서 Markdown을 접을 수 있는 읽기 전용 영역에 표시한다."""
    path = REPORT_DIR / filename
    if not path.is_file():
        st.warning(f"보고서 파일이 없습니다: {filename}")
        return
    with st.expander(title, expanded=False):
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            st.error(f"{filename} 파일을 읽지 못했습니다: {exc}")
            return
        # Markdown의 상대 그림 경로는 브라우저 주소가 아니라 저장소 경로다.
        figure_pattern = r"(?m)^!\[([^\]]*)\]\(\.\./figures/([\w.-]+\.png)\)$"
        offset = 0
        for figure in re.finditer(figure_pattern, content):
            _show_report_text(content[offset:figure.start()])
            show_figure(figure[2], figure[1])
            offset = figure.end()
        _show_report_text(content[offset:])


def _show_report_text(content):
    """외부 출처 링크를 살리고, 웹에서 열 수 없는 상대 링크를 파일명으로 표시한다."""
    relative_link = r"(?<!!)\[([^\]\n]+)\]\(\.{1,2}/[^)\n]+\)"
    if content.strip():
        st.markdown(re.sub(relative_link, r"\1", content))
