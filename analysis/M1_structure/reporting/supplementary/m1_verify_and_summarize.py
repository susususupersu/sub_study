"""M1 원본 표의 구조·합계 검증과 보조 요약표·그림을 생성한다.

Python 기본 라이브러리 pathlib·sys와 외부 패키지 pandas·matplotlib가 필요하다.
외부 패키지는 저장소 루트의 requirements.txt로 준비한다.
"""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_verify_and_summarize.py
from __future__ import annotations

# 표 읽기·집계에는 pandas, 보조 그림에는 matplotlib를 사용한다.
import sys
from pathlib import Path

import matplotlib
# 화면 창 없이 PNG 그림을 저장하는 백엔드를 선택한다.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

# 콘솔 출력에 한글이 깨지지 않도록 UTF-8 인코딩을 사용한다.
sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

ROOT = Path(__file__).resolve().parents[4]
ORIG_CSV = ROOT / "data" / "original" / "M1_structure" / "csv_xlsx"
OUT_TABLES = ROOT / "outputs" / "M1_structure" / "tables"
OUT_FIGS = ROOT / "outputs" / "M1_structure" / "figures"
OUT_TABLES.mkdir(parents=True, exist_ok=True)
OUT_FIGS.mkdir(parents=True, exist_ok=True)

TABLE_FILES = {
    "001": ("DT_14217MBS_001", "by_industry_firms_workers_avg_age.csv", 2),
    "002": ("DT_14217MBS_002", "finance_by_industry_sales_operating_profit_assets_liabilities.csv", 2),
    "003": ("DT_14217MBS_003", "by_manufacturing_division_firms_workers_sales.csv", 2),
    "004": ("DT_14217MBS_004", "by_sales_firms_workers_sales.csv", 2),
    "005": ("DT_14217MBS_005", "by_employee_count_firms_workers_sales.csv", 2),
    "006": ("DT_14217MBS_006", "by_asset_firms_workers_sales.csv", 2),
    "007": ("DT_14217MBS_007", "by_business_age_firms_workers_sales.csv", 2),
    "008": ("DT_14217MBS_008", "by_sales_criteria_firms_workers_sales.csv", 3),
    "009": ("DT_14217MBS_009", "by_employee_count_criteria_firms_workers_sales.csv", 3),
    "010": ("DT_14217MBS_010", "by_industry_criteria_firms_workers_sales.csv", 3),
    "011": ("DT_14217MBS_011", "by_manufacturing_division_criteria_firms_workers_sales.csv", 3),
}

METRIC_MAP = {
    "기업수 (개)": "firm_count",
    "종사자수 (명)": "worker_count",
    "매출액 (십억원)": "sales_billion_krw",
    "평균업력 (년)": "avg_age_years",
    "영업이익 (십억원)": "operating_profit_billion_krw",
    "자산 (십억원)": "assets_billion_krw",
    "부채 (십억원)": "liabilities_billion_krw",
}


def parse_table(tno: str, tid: str, fname: str, n_hdr: int) -> tuple[pd.DataFrame, dict]:
    """원본 CSV를 긴 형식 데이터와 표 구조 정보로 변환한다.

    대시와 빈칸은 숫자 0으로 바꾸지 않고 원문 상태를 별도 표시한다.
    """
    path = ORIG_CSV / fname
    raw = pd.read_csv(path, header=list(range(n_hdr)), dtype=str, encoding="utf-8-sig")
    cat_col = raw.columns[0]
    cats = raw[cat_col].astype(str).str.strip()
    rows = []
    dash_count = 0
    years = set()
    for col in raw.columns[1:]:
        yr = int(str(col[0]).strip())
        years.add(yr)
        metric_raw = str(col[1]).strip()
        metric = METRIC_MAP.get(metric_raw, metric_raw)
        crit = str(col[2]).strip() if n_hdr == 3 else None
        for idx, val_raw in enumerate(raw[col].astype(str)):
            v = val_raw.strip()
            is_dash = v == "-"
            if is_dash:
                dash_count += 1
            num = None if is_dash or v == "" else float(v.replace(",", ""))
            rows.append({
                "table_no": tno,
                "table_id": tid,
                "category": cats.iloc[idx],
                "category_order": idx,
                "is_total": idx == 0,
                "year": yr,
                "criterion": crit,
                "metric": metric,
                "value": num,
                "raw": v,
                "is_dash": is_dash,
            })
    long_df = pd.DataFrame(rows)
    info = {
        "table_no": tno,
        "table_id": tid,
        "file_name": fname,
        "encoding": "utf-8-sig",
        "header_rows": n_hdr,
        "data_rows": len(raw),
        "cols": len(raw.columns),
        "years": ",".join(str(y) for y in sorted(years)),
        "dash_cells": dash_count,
        "total_label": cats.iloc[0],
        "file_bytes": path.stat().st_size,
    }
    return long_df, info


def main() -> None:
    """표별 정합성 요약과 보조 표·그림을 생성한다."""
    parsed = {}
    infos = []
    for tno, (tid, fname, nh) in TABLE_FILES.items():
        df, info = parse_table(tno, tid, fname, nh)
        parsed[tno] = df
        infos.append(info)

    info_df = pd.DataFrame(infos)
    info_df.to_csv(OUT_TABLES / "T0_validation_summary.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print("=== T0: TABLE STRUCTURE SUMMARY ===")
    print(info_df[["table_no", "table_id", "header_rows", "data_rows", "cols", "years", "dash_cells", "total_label"]].to_string(index=False))

    # 여러 표의 공표 기업 수 총계를 연도별로 나란히 확인한다.
    print("\n=== V-01: FIRM COUNT TOTALS (2020~2024) ===")
    v01 = {}
    for tno in ("001", "004", "005", "006", "007"):
        sub = parsed[tno]
        tot = sub[(sub["is_total"]) & (sub["metric"] == "firm_count")].set_index("year")["value"].astype(int).to_dict()
        v01[tno] = tot
        print(f"  {tno}: {tot}")

    # 평균 업력을 제외하고 세부 항목의 합과 공표 총계 차이를 확인한다.
    print("\n=== V-02/03/04: DETAIL SUM MINUS TOTAL (non-zero diffs) ===")
    diffs = []
    for tno in ("001", "002", "003", "004", "005", "006", "007"):
        sub = parsed[tno]
        for (yr, metric), grp in sub.groupby(["year", "metric"]):
            if metric == "avg_age_years":
                continue
            tot_val = grp[grp["is_total"]]["value"].sum(min_count=1)
            det_val = grp[~grp["is_total"]]["value"].fillna(0).sum()
            if pd.notna(tot_val):
                d = round(det_val - tot_val, 4)
                if d != 0:
                    diffs.append((tno, yr, metric, int(tot_val) if float(tot_val).is_integer() else tot_val, int(det_val) if float(det_val).is_integer() else det_val, d))
    for d in diffs:
        print(f"  {d}")
    print(f"  total non-zero diffs: {len(diffs)}")

    # 판정기준 네 범주의 합을 기준별 비판정 표와 대조한다.
    print("\n=== V-06: CRITERIA 4-SUM VS NON-CRITERIA (non-zero diffs) ===")
    v06_diffs = []
    for c_tno, b_tno in (("008", "004"), ("009", "005"), ("010", "001"), ("011", "003")):
        cs = parsed[c_tno].groupby(["category", "year", "metric"])["value"].apply(lambda s: s.fillna(0).sum()).reset_index(name="csum")
        bs = parsed[b_tno][["category", "year", "metric", "value"]].rename(columns={"value": "bval"})
        m = cs.merge(bs, on=["category", "year", "metric"], how="inner")
        m["diff"] = (m["csum"] - m["bval"].fillna(0)).round(4)
        nz = m[m["diff"] != 0]
        for _, r in nz.iterrows():
            v06_diffs.append((c_tno, b_tno, r["category"], int(r["year"]), r["metric"], r["csum"], r["bval"], r["diff"]))
    for d in v06_diffs:
        print(f"  {d}")
    print(f"  total V-06 non-zero diffs: {len(v06_diffs)}")

    # 표 010의 총계 행에서 판정기준별 기업 수와 합계를 만든다.
    p010 = parsed["010"]
    t5 = p010[(p010["is_total"]) & (p010["metric"] == "firm_count")].pivot(index="criterion", columns="year", values="value").fillna(0).astype(int)
    order = [c for c in ["규모기준", "피출자기업", "관계기업", "공시기업"] if c in t5.index]
    t5 = t5.loc[order]
    t5.loc["합계"] = t5.sum(axis=0)
    t5.to_csv(OUT_TABLES / "T5_criteria_firm_counts_2020_2024.csv", encoding="utf-8-sig", lineterminator="\n")
    print("\n=== V-17: T5 CRITERIA FIRM COUNTS (010 전체) ===")
    print(t5.to_string())

    # 주요 구간의 2024년 값이 원본에 있는지 확인한다.
    p004 = parsed["004"]
    p005 = parsed["005"]
    r_1t = p004[(p004["year"] == 2024) & (p004["category"].str.contains("1조", na=False))].set_index("metric")["value"].to_dict()
    r_1k = p005[(p005["year"] == 2024) & (p005["category"].str.contains("1,000", na=False))].set_index("metric")["value"].to_dict()
    print("\n=== KNOWN VALUES 2024 ===")
    print("  004 1조원 이상:", r_1t)
    print("  005 1,000명 이상:", r_1k)

    # 산업·연도 키로 표 001과 002를 연결해 보조 통합표를 만든다.
    t001_w = parsed["001"].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
    t002_w = parsed["002"].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
    t2 = t001_w.merge(t002_w, on=["category_order", "category", "is_total", "year"], how="inner")
    t2.to_csv(OUT_TABLES / "T2_industry_overview_2020_2024.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print(f"\n=== T2 SAVED: {len(t2)} rows ===")

    # 판정기준별 기업 수의 5개년 추이를 그린다.
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=200)
    years_list = [2020, 2021, 2022, 2023, 2024]
    colors = {"규모기준": "#1f4e79", "피출자기업": "#2e75b6", "관계기업": "#ed7d31", "공시기업": "#70ad47"}
    for crit in order:
        vals = [t5.loc[crit, y] for y in years_list]
        ax.plot(years_list, vals, marker="o", linewidth=2.2, label=crit, color=colors.get(crit))
        for x, v in zip(years_list, vals):
            ax.annotate(f"{v:,}", (x, v), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
    ax.set_title("판정기준별 중견기업 수 추이 (2020~2024, DT_14217MBS_010)", fontsize=12, fontweight="bold")
    ax.set_ylabel("기업 수 (개)")
    ax.set_xticks(years_list)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(frameon=False, ncol=4, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F4_criteria_trend_2020_2024.png", dpi=200)
    plt.close(fig)

    # 판정기준별 2023년에서 2024년까지 기업 수 증감을 그린다.
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=200)
    deltas = [int(t5.loc[c, 2024] - t5.loc[c, 2023]) for c in order]
    bar_colors = ["#1f4e79" if d >= 0 else "#c0504d" for d in deltas]
    bars = ax.bar(order, deltas, color=bar_colors, width=0.55)
    ax.axhline(0, color="#333333", linewidth=0.9)
    for b, d in zip(bars, deltas):
        va = "bottom" if d >= 0 else "top"
        off = 8 if d >= 0 else -12
        ax.annotate(f"{d:+,}", (b.get_x() + b.get_width() / 2, d), textcoords="offset points", xytext=(0, off), ha="center", fontsize=9, fontweight="bold")
    ax.set_title("2023→2024년 판정기준별 중견기업 수 증감 (순증 +606개)", fontsize=12, fontweight="bold")
    ax.set_ylabel("증감 기업 수 (개)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F6_2023_2024_firm_change_by_criteria.png", dpi=200)
    plt.close(fig)
    print("=== CHARTS SAVED: F4, F6 ===")


if __name__ == "__main__":
    main()