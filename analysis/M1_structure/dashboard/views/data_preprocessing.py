"""M1 원본·정제 파일과 검증 결과를 확인하는 화면."""

# 실행 (저장소 루트 PowerShell): uv run --no-sync python -m streamlit run analysis\M1_structure\dashboard\app.py
# pathlib·sys는 Python 기본 라이브러리로 파일 목록과 앱 경로를 다룬다.
from pathlib import Path
import sys

# pandas는 파일 대응표를 만들고, Streamlit은 읽기 전용 화면을 구성한다.
import pandas as pd
import streamlit as st

# 페이지에서도 M1 대시보드의 공통 경로와 표 표시 함수를 사용한다.
APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from ui_helpers import ORIGINAL_CSV_DIR, PROCESSED_DIR, TABLE_DIR, show_table

st.title("데이터·전처리 현황")
st.caption("원본은 보존하고, 정제 자료와 검증 결과는 읽기 전용으로 확인합니다.")

# 원본 CSV마다 대응하는 정제 파일이 있는지 파일명 기준으로 표시한다.
raw_files = sorted(ORIGINAL_CSV_DIR.glob("*.csv"))
clean_files = {path.name for path in PROCESSED_DIR.glob("*_clean.csv")}
rows = []
for raw_path in raw_files:
    clean_name = f"{raw_path.stem}_clean.csv"
    rows.append({
        "원본 CSV": raw_path.name,
        "정제 CSV": clean_name,
        "정제 파일 상태": "있음" if clean_name in clean_files else "아직 없음",
    })

metrics = st.columns(2)
metrics[0].metric("원본 CSV", f"{len(raw_files)}개")
metrics[1].metric("정제 CSV", f"{len(clean_files)}개")
if rows:
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
else:
    st.warning("M1 원본 CSV를 찾지 못했습니다.")

# 핵심 분석 검증표를 표시하고, 추가 원본 구조표가 생성됐으면 함께 보여준다.
show_table(
    "V_data_validation.csv",
    "정합성 검증",
    "합계·세부항목·결측 표시를 확인한 결과입니다.",
)
if (TABLE_DIR / "T0_validation_summary.csv").is_file():
    show_table(
        "T0_validation_summary.csv",
        "원본 표 구조 요약",
        "보조 검증 스크립트가 생성한 표 구조·연도·대시 개요입니다.",
    )

st.info(
    "이 화면은 자료를 보여주기만 합니다. 실제 변환은 "
"`analysis/M1_structure/preprocess.py`가 수행합니다. `-`와 빈칸은 "
"0으로 바꾸지 않고 결측 상태로 구분합니다."
)
