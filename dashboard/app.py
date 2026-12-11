"""Integrated overview for the five independent analysis workstreams."""
import pandas as pd
import streamlit as st

from dashboard.components.overview import (
    DOMAIN_PAGES,
    load_catalog,
    load_merge_registry,
    summarize_catalog,
)

st.set_page_config(
    page_title="중견기업 종합 분석 대시보드",
    page_icon="📊",
    layout="wide",
)

st.title("대한민국 중견기업 종합 분석 대시보드")
st.caption(
    "KOSIS 중견기업기본통계(2015년 이후) · 5개 분야 독립 분석과 최종 통합을 위한 공통 현황"
)

try:
    catalog = load_catalog()
    merge_registry = load_merge_registry()
    summary = summarize_catalog(catalog, merge_registry)
except (OSError, ValueError, pd.errors.ParserError) as exc:
    st.error("통합 대시보드의 메타데이터를 읽지 못했습니다. catalog.csv와 merge_registry.csv를 확인하세요.")
    st.caption(f"검수 오류: {exc}")
    st.stop()

st.subheader("프로젝트 데이터 준비 현황")
metric_columns = st.columns(4)
metric_columns[0].metric("전체 통계표 목록", f"{summary['total_tables']:,}개")
metric_columns[1].metric(
    "분야 배정",
    f"{summary['assigned_tables']:,} / {summary['total_tables']:,}",
)
metric_columns[2].metric("분석 승인 통계표", f"{summary['approved_tables']:,}개")
metric_columns[3].metric("병합 승인 조합", f"{summary['approved_merges']:,}개")

if summary["unassigned_tables"]:
    st.warning(
        f"현재 {summary['unassigned_tables']:,}개 통계표가 분야에 배정되지 않았습니다. "
        "분야명과 담당자는 팀 합의 후 catalog.csv에 반영해야 합니다."
    )
if summary["unknown_domain_tables"]:
    st.warning(
        f"{summary['unknown_domain_tables']:,}개 통계표의 분야 코드가 등록된 5개 분야와 일치하지 않습니다. "
        "분야 코드를 확인한 뒤 배정해야 합니다."
    )
if summary["approved_tables"] == 0:
    st.info(
        "현재 분석 승인된 통계표가 없습니다. 실제 분석 수치와 종합 KPI는 표시하지 않습니다. "
        "통계표 정의·모집단·단위·이용조건을 검수한 뒤 연결합니다."
    )
elif summary["approved_merges"] == 0:
    st.info("분야별 승인 자료는 있으나 승인된 분야 간 병합 조합이 없어 교차분석 KPI는 표시하지 않습니다.")

st.subheader("분야별 분석 현황")
domain_frame = pd.DataFrame(summary["domains"])
st.dataframe(domain_frame, hide_index=True, use_container_width=True)

st.subheader("분야별 분석 페이지")
st.caption("각 담당자는 아래 독립 페이지에서 분석을 진행합니다. 현재 분야명은 잠정 분류이며 팀 합의 전입니다.")
for start in range(0, len(DOMAIN_PAGES), 3):
    columns = st.columns(3)
    for column, domain in zip(columns, DOMAIN_PAGES[start : start + 3]):
        with column:
            st.page_link(
                domain["page"],
                label=f"{domain['icon']}  {domain['label']} 분석",
                help=domain["focus"],
            )
            st.caption(domain["focus"])

st.subheader("최종 통합 분석 준비 현황")
readiness = pd.DataFrame(
    [
        {
            "통합 조건": "전체 KOSIS 통계표 목록",
            "현재 상태": "확보" if summary["total_tables"] else "미확보",
            "통과 기준": "통계표 ID 기준 목록과 원문 출처 확인",
        },
        {
            "통합 조건": "5개 분야 배정",
            "현재 상태": (
                "대기"
                if summary["unassigned_tables"] or summary["unknown_domain_tables"]
                else "배정 완료"
            ),
            "통과 기준": "팀 합의 후 담당 분야·담당자·분석 대상 확정",
        },
        {
            "통합 조건": "통계표 정의·이용조건 검수",
            "현재 상태": (
                f"{summary['approved_tables']:,}개 승인"
                if summary["approved_tables"]
                else "승인 전"
            ),
            "통과 기준": "모집단·조사 방식·단위·분류·기간·이용조건 확인",
        },
        {
            "통합 조건": "분야 간 병합 적합성",
            "현재 상태": (
                f"{summary['approved_merges']:,}개 승인"
                if summary["approved_merges"]
                else "승인 전"
            ),
            "통과 기준": "merge_registry에 키·카디널리티·검수자 기록",
        },
    ]
)
st.dataframe(readiness, hide_index=True, use_container_width=True)

with st.expander("통합 병합 검수대장"):
    if merge_registry.empty:
        st.info(
            "아직 승인된 분야 간 병합 조합이 없습니다. "
            "모집단·집계 수준·분류 버전·단위·분모를 확인하기 전에는 병합하지 않습니다."
        )
    else:
        st.dataframe(merge_registry, hide_index=True, use_container_width=True)

with st.expander("전체 KOSIS 통계표 목록"):
    search = st.text_input("통계표명 또는 통계표 ID 검색", key="catalog_search")
    status_values = sorted(value for value in catalog["status"].unique() if value)
    status_filter = st.selectbox(
        "검수 상태",
        ["전체", *status_values],
        key="catalog_status_filter",
    )
    filtered = catalog.copy()
    if search.strip():
        mask = (
            filtered["table_name"].str.contains(search.strip(), case=False, regex=False)
            | filtered["table_id"].str.contains(search.strip(), case=False, regex=False)
        )
        filtered = filtered.loc[mask]
    if status_filter != "전체":
        filtered = filtered.loc[filtered["status"].eq(status_filter)]
    display = filtered[
        [
            "dataset_id",
            "table_name",
            "domain",
            "start_year",
            "end_year",
            "unit",
            "usage_rights",
            "status",
            "source_url",
        ]
    ].rename(
        columns={
            "dataset_id": "표준 ID",
            "table_name": "통계표명",
            "domain": "분야",
            "start_year": "시작연도",
            "end_year": "종료연도",
            "unit": "단위",
            "usage_rights": "이용조건",
            "status": "검수 상태",
            "source_url": "KOSIS 원문 URL",
        }
    )
    display["분야"] = display["분야"].replace("", "미배정")
    st.caption(f"검색 결과 {len(display):,}개 / 전체 {len(catalog):,}개")
    st.dataframe(display, hide_index=True, use_container_width=True, height=420)

st.divider()
st.caption(
    "데이터 원칙: 분야별 결과는 공통 관측 규격으로 관리하되, "
    "모집단·분류·집계 수준·단위·분모가 다른 지표는 임의 합산하거나 병합하지 않습니다."
)
st.caption(
    "실제 통계가 승인되기 전까지 이 화면은 준비 현황과 메타데이터만 표시합니다. "
    "합성 테스트 데이터는 실제 통계 KPI에 포함하지 않습니다."
)
