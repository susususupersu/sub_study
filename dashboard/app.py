"""Compact home for the six job-specific analysis pages."""
import pandas as pd
import streamlit as st

from dashboard.components.overview import DOMAIN_PAGES, workspace_summary
from src.team import load_team_config

st.set_page_config(page_title="sub_study 중견기업 분석", page_icon="📊", layout="wide")
st.title("sub_study | 중견기업 데이터 분석")
st.caption("6개 직무별 KOSIS CSV 분석 프로젝트")

summary = workspace_summary()
metrics = st.columns(3)
metrics[0].metric("팀원", f"{summary['members']}명")
metrics[1].metric("원본 CSV", f"{summary['raw_csvs']}개")
metrics[2].metric("정제 CSV", f"{summary['processed_csvs']}개")

if summary["processed_csvs"] == 0:
    st.info("아직 정제 CSV가 없습니다. KOSIS에서 필요한 표를 내려받고 Python으로 정제한 뒤 data/processed/에 저장하세요.")

st.subheader("직무별 분석 페이지")
for start in range(0, len(DOMAIN_PAGES), 3):
    columns = st.columns(3)
    for column, domain in zip(columns, DOMAIN_PAGES[start:start + 3]):
        with column:
            column.page_link(
                domain["page"],
                label=f"{domain['icon']} {domain['label']}",
                help=domain["focus"],
            )
            column.caption(domain["focus"])

with st.expander("6인 회사 직무 체계"):
    team = load_team_config()
    st.dataframe(
        pd.DataFrame([
            {
                "멤버": f"M{index}",
                "직무": member["job_function"],
                "분석 영역": member["domain_label"],
                "작업 브랜치": member["branch_prefix"],
                "분석 코드": f"analysis/{index:02}_{member['proposed_area']}/analysis.py",
            }
            for index, member in enumerate(team["members"], start=1)
        ]),
        hide_index=True,
        use_container_width=True,
    )

st.subheader("팀 작업 순서")
st.markdown(
    "\n".join([
        "1. KOSIS 통계표 선택 및 수동 다운로드",
        "2. 실제 수집 자료의 최소 메타데이터 기록",
        "3. Python 정제·EDA·통계 분석",
        "4. 직무별 결과 비교 및 통합",
        "5. 보고서·Dashboard·개인 포트폴리오 완성",
    ])
)
