"""Integrated overview for the six independent analysis workstreams."""
import pandas as pd
import streamlit as st

from dashboard.components.common import domain_page
from dashboard.components.overview import DOMAIN_PAGES, load_catalog, load_merge_registry, summarize_catalog
from src.repository import approved_catalog
from src.data_workspace import workspace_status

st.set_page_config(page_title="중견기업 종합 분석 대시보드", page_icon="📊", layout="wide")
st.title("대한민국 중견기업 종합 분석 대시보드")
st.caption("KOSIS 중견기업기본통계(2015년 이후) · 6개 회사 직무별 독립 분석과 최종 통합을 위한 공통 현황")

try:
    catalog = load_catalog()
    merge_registry = load_merge_registry()
    # The same canonical approval gate is used by imports and read-only CSV previews.
    approved = approved_catalog()
    summary = summarize_catalog(catalog, merge_registry, approved)
except (OSError, ValueError, pd.errors.ParserError) as exc:
    st.error("분석 승인 기준을 검증하지 못했습니다. 안전을 위해 승인 KPI와 분석 연결을 중단했습니다.")
    st.caption(f"검수 오류: {exc}")
    st.stop()

st.subheader("프로젝트 데이터 준비 현황")
metric_columns = st.columns(4)
metric_columns[0].metric("전체 통계표 목록", f"{summary['total_tables']:,}개")
metric_columns[1].metric("분석영역 배정", f"{summary['assigned_tables']:,} / {summary['total_tables']:,}")
metric_columns[2].metric("검증된 분석 승인 통계표", f"{summary['approved_tables']:,}개")
metric_columns[3].metric("병합 승인 조합", f"{summary['approved_merges']:,}개")

st.subheader("KOSIS 137개 통계표 데이터 셋업")
try:
    intake = workspace_status()
except (OSError, ValueError, KeyError) as exc:
    st.warning(f"데이터 셋업 대장을 읽지 못했습니다: {exc}")
else:
    intake_columns = st.columns(4)
    intake_columns[0].metric("수집 대상 후보", f"{intake['total_candidates']:,}개")
    intake_columns[1].metric("원본 CSV 확보", f"{intake['raw_files_received']:,}개")
    intake_columns[2].metric("매핑 YAML 생성", f"{intake['mapping_templates_created']:,}개")
    intake_columns[3].metric("검증된 후보 쌍", f"{intake['valid_candidate_pairs']:,}개")
    currentness = intake["currentness_review_counts"]
    st.caption(
        "최신성 검수 상태 — "
        f"대기 {currentness['pending']:,} / 확인 {currentness['verified']:,} / "
        f"갱신 필요 {currentness['update_required']:,} / "
        f"확인 불가 {currentness['unavailable']:,} / 중단 {currentness['discontinued']:,}"
    )
    st.caption(
        "직무 분류는 잠정 후보입니다. 실제 KOSIS 값은 아직 수집되지 않았으며, "
        "미승인 자료는 분석 KPI에 포함하지 않습니다."
    )
    with st.expander("137개 통계표 수집·매핑 작업대", expanded=False):
        area_options = ["전체"] + [item["proposed_area"] for item in intake["areas"]]
        selected_area = st.selectbox("잠정 직무 분류", area_options, key="intake_area")
        search_text = st.text_input("통계표명 또는 table_id 검색", key="intake_search")
        filtered_records = intake["records"]
        if selected_area != "전체":
            filtered_records = [
                row for row in filtered_records if row["proposed_area"] == selected_area
            ]
        if search_text.strip():
            query = search_text.strip().casefold()
            filtered_records = [
                row for row in filtered_records
                if query in row["table_id"].casefold()
                or query in row["table_name"].casefold()
            ]
        currentness_labels = {
            "pending": "대기",
            "verified": "확인",
            "update_required": "갱신 필요",
            "unavailable": "확인 불가",
            "discontinued": "작성 중단",
        }
        display_rows = [
            {
                "담당 직무(잠정)": row["proposed_job_function"],
                "table_id": row["table_id"],
                "통계표명": row["table_name"],
                "표시 수록기간(기존 메타데이터)": row["period_displayed"],
                "자료 전송일": row.get("transmission_date") or "미기록",
                "최신성 검수": currentness_labels.get(row.get("currentness_review_status", "pending"), "오류"),
                "확인 최신 수록기간": row.get("latest_period_verified") or "미확인",
                "최신성 확인일": row.get("currentness_checked_at") or "미확인",
                "최신성 근거": row.get("currentness_evidence_url") or "",
                "원본 CSV": "확보" if row["raw_file_exists"] else "대기",
                "매핑 YAML": "생성" if row["mapping_exists"] else "대기",
                "후보 CSV+증거": "검증" if row["candidate_pair_valid"] else "대기",
                "분석 승인": "승인" if row["approved_for_analysis"] else "대기",
                "KOSIS 원문": row["source_url"],
            }
            for row in filtered_records
        ]
        st.caption(f"검색 결과 {len(display_rows):,}개 / 전체 {intake['total_candidates']:,}개")
        if display_rows:
            st.dataframe(
                pd.DataFrame(display_rows),
                hide_index=True,
                use_container_width=True,
                height=360,
                column_config={
                    "KOSIS 원문": st.column_config.LinkColumn("KOSIS 원문", display_text="열기"),
                    "최신성 근거": st.column_config.LinkColumn("최신성 근거", display_text="열기"),
                },
            )
            selected_dataset = st.selectbox(
                "작업할 통계표 선택",
                [row["dataset_id"] for row in filtered_records],
                format_func=lambda dataset_id: next(
                    f"{row['table_name']} ({dataset_id})"
                    for row in filtered_records if row["dataset_id"] == dataset_id
                ),
                key="intake_dataset",
            )
            selected_record = next(
                row for row in filtered_records if row["dataset_id"] == selected_dataset
            )
            st.write("원본 CSV 경로", selected_record["raw_relative_path"])
            st.write("매핑 YAML 경로", selected_record["mapping_relative_path"])
            st.link_button("KOSIS 원문 통계표 열기", selected_record["source_url"])
            st.code(
                f"python scripts/setup_data_workspace.py mapping-template --dataset-id {selected_dataset}\n"
                f"python scripts/setup_data_workspace.py inspect --dataset-id {selected_dataset}\n"
                f"python scripts/prepare_data.py --input {selected_record['raw_relative_path']} "
                f"--mapping {selected_record['mapping_relative_path']} "
                f"--output-name {selected_record['table_id']}_v001.csv",
                language="powershell",
            )
        else:
            st.info("조건에 맞는 통계표가 없습니다.")

if summary["unassigned_tables"]:
    st.warning(f"현재 {summary['unassigned_tables']:,}개 통계표가 분석영역에 배정되지 않았습니다. 직무 담당자와 분석영역은 팀 합의 후 catalog.csv에 반영해야 합니다.")
if summary["unknown_domain_tables"]:
    st.warning(f"{summary['unknown_domain_tables']:,}개 통계표의 분야 코드가 등록된 6개 분석영역 코드와 일치하지 않습니다. 내부 코드를 확인한 뒤 배정해야 합니다.")
if summary["approved_tables"] == 0:
    st.info("현재 분석 승인 요건을 모두 통과한 통계표가 없습니다. 실제 분석 수치와 종합 KPI는 표시하지 않습니다. 통계표 정의·모집단·단위·이용조건을 검수한 뒤 연결합니다.")
elif summary["approved_merges"] == 0:
    st.info("직무별 승인 자료는 있으나 승인된 직무 간 병합 조합이 없어 교차분석 KPI는 표시하지 않습니다.")

with st.expander("6인 회사 직무 체계"):
    from scripts.team_plan import team_plan
    team = team_plan()
    st.caption("프로젝트 담당 직무명이며, 세부 분석영역 코드는 데이터·폴더 호환성을 위해 유지합니다. 실제 담당 계정은 팀에서 배정합니다.")
    st.dataframe(pd.DataFrame([{"멤버": m["id"], "담당 직무": m["job_function"], "분석 범위": m["domain_label"], "내부 코드": m["proposed_area"], "작업 경로": m["workspace"]} for m in team["members"]]), hide_index=True)
st.subheader("직무별 분석 현황")
st.dataframe(pd.DataFrame(summary["domains"]), hide_index=True, use_container_width=True)
st.subheader("직무별 분석 페이지")
st.caption("각 담당자는 회사 직무명으로 구분된 독립 페이지에서 분석을 진행합니다. 내부 분석영역 코드는 변경하지 않습니다.")
for start in range(0, len(DOMAIN_PAGES), 3):
    columns = st.columns(3)
    for column, domain in zip(columns, DOMAIN_PAGES[start : start + 3]):
        with column:
            st.page_link(domain["page"], label=f"{domain['icon']}  {domain['label']} 분석", help=domain["focus"])
            st.caption(domain["focus"])

st.subheader("최종 통합 분석 준비 현황")
readiness = pd.DataFrame([
    {"통합 조건": "전체 KOSIS 통계표 목록", "현재 상태": "확보" if summary["total_tables"] else "미확보", "통과 기준": "통계표 ID 기준 목록과 원문 출처 확인"},
    {"통합 조건": "6개 직무별 분석영역 배정", "현재 상태": "대기" if summary["unassigned_tables"] or summary["unknown_domain_tables"] else "배정 완료", "통과 기준": "팀 합의 후 담당 직무·분석영역·담당자·분석 대상 확정"},
    {"통합 조건": "통계표 정의·이용조건 검수", "현재 상태": f"{summary['approved_tables']:,}개 승인" if summary["approved_tables"] else "승인 전", "통과 기준": "모집단·조사 방식·단위·분류·기간·이용조건 확인"},
    {"통합 조건": "분야 간 병합 적합성", "현재 상태": f"{summary['approved_merges']:,}개 승인" if summary["approved_merges"] else "승인 전", "통과 기준": "merge_registry에 키·카디널리티·검수자 기록"},
])
st.dataframe(readiness, hide_index=True, use_container_width=True)

with st.expander("통합 병합 검수대장"):
    if merge_registry.empty:
        st.info("아직 승인된 분야 간 병합 조합이 없습니다. 모집단·집계 수준·분류 버전·단위·분모를 확인하기 전에는 병합하지 않습니다.")
    else:
        st.dataframe(merge_registry, hide_index=True, use_container_width=True)

with st.expander("전체 KOSIS 통계표 목록"):
    search = st.text_input("통계표명 또는 통계표 ID 검색", key="catalog_search")
    status_values = sorted(value for value in catalog["status"].unique() if value)
    status_filter = st.selectbox("검수 상태", ["전체", *status_values], key="catalog_status_filter")
    filtered = catalog.copy()
    if search.strip():
        mask = filtered["table_name"].str.contains(search.strip(), case=False, regex=False) | filtered["table_id"].str.contains(search.strip(), case=False, regex=False)
        filtered = filtered.loc[mask]
    if status_filter != "전체":
        filtered = filtered.loc[filtered["status"].eq(status_filter)]
    display = filtered[["dataset_id", "table_name", "domain", "start_year", "end_year", "unit", "usage_rights", "status", "source_url"]].rename(columns={
        "dataset_id": "표준 ID", "table_name": "통계표명", "domain": "분석영역 코드", "start_year": "시작연도",
        "end_year": "종료연도", "unit": "단위", "usage_rights": "이용조건", "status": "검수 상태",
        "source_url": "KOSIS 원문 URL",
    })
    role_labels = {domain["key"]: domain["job_function"] for domain in DOMAIN_PAGES}
    display.insert(2, "담당 직무", display["분석영역 코드"].map(role_labels).fillna("미배정"))
    display["분석영역 코드"] = display["분석영역 코드"].replace("", "미배정")
    st.caption(f"검색 결과 {len(display):,}개 / 전체 {len(catalog):,}개")
    st.dataframe(display, hide_index=True, use_container_width=True, height=420)

st.divider()
st.caption("데이터 원칙: 모집단·분류·집계 수준·단위·분모가 다른 지표는 임의 합산하거나 병합하지 않습니다.")
st.caption("분석 승인 KPI는 데이터 적재 및 조회와 동일한 승인 검증 모듈을 통과한 표만 집계합니다.")

domain_page("통계표 조회")
