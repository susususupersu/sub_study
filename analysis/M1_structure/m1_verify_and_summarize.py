from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

ROOT = Path(__file__).resolve().parents[2]
ORIG_CSV = ROOT / "data" / "original" / "01_structure" / "csv"
OUT_TABLES = ROOT / "outputs" / "M1_structure" / "tables"
OUT_FIGS = ROOT / "outputs" / "M1_structure" / "figures"
OUT_TABLES.mkdir(parents=True, exist_ok=True)
OUT_FIGS.mkdir(parents=True, exist_ok=True)

TABLE_FILES = {
    "001": ("DT_14217MBS_001", "중견기업 기본현황_중견기업_산업별_기업_수__종사자_수_및_평균_업력.csv", 2),
    "002": ("DT_14217MBS_002", "중견기업_산업별_매출액__영업이익__자산_및_부채_20261222142005.csv", 2),
    "003": ("DT_14217MBS_003", "중견기업 기본현황_중견기업_제조업_중분류__기업_수__종사자_수_및_매출액.csv", 2),
    "004": ("DT_14217MBS_004", "중견기업 기본현황_중견기업_매출액_구간별_기업_수__종사자_수_및_매출액.csv", 2),
    "005": ("DT_14217MBS_005", "중견기업 기본현황_중견기업_종사자_구간별_기업_수__종사자_수_및_매출액.csv", 2),
    "006": ("DT_14217MBS_006", "중견기업 기본현황_중견기업_자산_구간별_기업_수__종사자_수_및_매출액.csv", 2),
    "007": ("DT_14217MBS_007", "중견기업 기본현황_중견기업_업력별_기업_수__종사자_수_및_매출액.csv", 2),
    "008": ("DT_14217MBS_008", "중견기업 기본현황_중견기업_판정기준__매출액_구간별_기업_수__종사자_수_및_매출액.csv", 3),
    "009": ("DT_14217MBS_009", "중견기업 기본현황_중견기업_판정기준__종사자_구간별_기업_수__종사자_수_및_매출액.csv", 3),
    "010": ("DT_14217MBS_010", "중견기업 기본현황_중견기업_판정기준__산업별_기업_수__종사자_수_및_매출액.csv", 3),
    "011": ("DT_14217MBS_011", "중견기업 기본현황_중견기업_판정기준__제조업_중분류__기업_수__종사자_수_및_매출액.csv", 3),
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
    parsed = {}
    infos = []
    for tno, (tid, fname, nh) in TABLE_FILES.items():
        df, info = parse_table(tno, tid, fname, nh)
        parsed[tno] = df
        infos.append(info)

    info_df = pd.DataFrame(infos)
    info_df.to_csv(OUT_TABLES / "T0_validation_summary.csv", index=False, encoding="utf-8-sig")
    print("=== T0: TABLE STRUCTURE SUMMARY ===")
    print(info_df[["table_no", "table_id", "header_rows", "data_rows", "cols", "years", "dash_cells", "total_label"]].to_string(index=False))

    # V-01: Total firm count across 001, 004, 005, 006, 007
    print("\n=== V-01: FIRM COUNT TOTALS (2020~2024) ===")
    v01 = {}
    for tno in ("001", "004", "005", "006", "007"):
        sub = parsed[tno]
        tot = sub[(sub["is_total"]) & (sub["metric"] == "firm_count")].set_index("year")["value"].astype(int).to_dict()
        v01[tno] = tot
        print(f"  {tno}: {tot}")

    # V-02 / V-03 / V-04: Detail sum vs total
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

    # V-06: Criteria 4-sum vs non-criteria table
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

    # V-17: 010 total row 4 criteria firm counts
    p010 = parsed["010"]
    t5 = p010[(p010["is_total"]) & (p010["metric"] == "firm_count")].pivot(index="criterion", columns="year", values="value").fillna(0).astype(int)
    order = [c for c in ["규모기준", "피출자기업", "관계기업", "공시기업"] if c in t5.index]
    t5 = t5.loc[order]
    t5.loc["합계"] = t5.sum(axis=0)
    t5.to_csv(OUT_TABLES / "T5_criteria_firm_counts_2020_2024.csv", encoding="utf-8-sig")
    print("\n=== V-17: T5 CRITERIA FIRM COUNTS (010 전체) ===")
    print(t5.to_string())

    # Known values check
    p004 = parsed["004"]
    p005 = parsed["005"]
    r_1t = p004[(p004["year"] == 2024) & (p004["category"].str.contains("1조", na=False))].set_index("metric")["value"].to_dict()
    r_1k = p005[(p005["year"] == 2024) & (p005["category"].str.contains("1,000", na=False))].set_index("metric")["value"].to_dict()
    print("\n=== KNOWN VALUES 2024 ===")
    print("  004 1조원 이상:", r_1t)
    print("  005 1,000명 이상:", r_1k)

    # T2: Industry 001 x 002 combined table
    t001_w = parsed["001"].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
    t002_w = parsed["002"].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
    t2 = t001_w.merge(t002_w, on=["category_order", "category", "is_total", "year"], how="inner")
    t2.to_csv(OUT_TABLES / "T2_industry_overview_2020_2024.csv", index=False, encoding="utf-8-sig")
    print(f"\n=== T2 SAVED: {len(t2)} rows ===")

    # F4: Criteria trend chart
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

    # F6: 2023->2024 firm count change by criteria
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