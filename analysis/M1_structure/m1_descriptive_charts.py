from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

ROOT = Path(__file__).resolve().parents[2]
OUT_TABLES = ROOT / "outputs" / "M1_structure" / "tables"
OUT_FIGS = ROOT / "outputs" / "M1_structure" / "figures"
OUT_FIGS.mkdir(parents=True, exist_ok=True)


def main() -> None:
    # F8: Overall 5-year sales/operating profit & operating margin/debt ratio
    d1 = pd.read_csv(OUT_TABLES / "D1_overall_derived_metrics_2020_2024.csv")
    d1 = d1[d1["year"].astype(str).str.isdigit()].copy()
    d1["year"] = d1["year"].astype(int)
    yrs = d1["year"].tolist()
    x = np.arange(len(yrs))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=200)
    w = 0.36
    b1 = ax1.bar(x - w / 2, d1["sales_billion_krw"] / 1000.0, w, label="매출액 (조원)", color="#1f4e79")
    b2 = ax1.bar(x + w / 2, d1["operating_profit_billion_krw"] / 1000.0, w, label="영업이익 (조원)", color="#ed7d31")
    for b in b1:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 18, f"{b.get_height():.0f}", ha="center", fontsize=7.5)
    for b in b2:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 18, f"{b.get_height():.1f}", ha="center", fontsize=7.5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(yrs)
    ax1.set_ylim(0, 1220)
    ax1.set_ylabel("금액 (조원, 명목)")
    ax1.set_title("전체 매출액 및 영업이익 추이 (2020~2024)", fontsize=10.5, fontweight="bold")
    ax1.legend(frameon=False, loc="upper left")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    ax2.plot(yrs, d1["operating_margin_pct"], marker="o", linewidth=2.2, color="#ed7d31", label="영업이익률 (%)")
    for xv, yv in zip(yrs, d1["operating_margin_pct"]):
        ax2.annotate(f"{yv:.2f}%", (xv, yv), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5, color="#c55a11")
    ax2_r = ax2.twinx()
    ax2_r.plot(yrs, d1["debt_ratio_pct"], marker="s", linestyle="--", linewidth=2.0, color="#2e75b6", label="부채비율 (%)")
    for xv, yv in zip(yrs, d1["debt_ratio_pct"]):
        ax2_r.annotate(f"{yv:.2f}%", (xv, yv), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.5, color="#1f4e79")
    ax2.set_xticks(yrs)
    ax2.set_ylim(3.5, 7.2)
    ax2_r.set_ylim(44.5, 51.0)
    ax2.set_ylabel("영업이익률 (%)")
    ax2_r.set_ylabel("부채비율 (%)")
    ax2.set_title("영업이익률 및 부채비율 추이 (D1)", fontsize=10.5, fontweight="bold")
    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2_r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc="upper right", fontsize=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("전체 중견기업 외형·수익성·재무구조 5년 추이 (DT_14217MBS_001·002)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(OUT_FIGS / "F8_overall_5yr_trend_and_margin.png", dpi=200)
    plt.close(fig)

    # F9: Concentration CR2, CR5, HHI (2020-2024 sales)
    conc = pd.read_csv(OUT_TABLES / "D2_D3_concentration_CR_HHI.csv")
    cs = conc[conc["metric"] == "sales_billion_krw"].copy()
    ind_c = cs[cs["scope"] == "산업14"].sort_values("year")
    mfg_c = cs[cs["scope"] == "제조업중분류25"].sort_values("year")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5), dpi=200)
    ax1.plot(ind_c["year"], ind_c["cr2_pct"], marker="o", label="산업14 CR2", color="#1f4e79")
    ax1.plot(ind_c["year"], ind_c["cr5_pct"], marker="s", label="산업14 CR5", color="#2e75b6")
    ax1.plot(mfg_c["year"], mfg_c["cr2_pct"], marker="o", linestyle="--", label="제조업25 CR2", color="#c55a11")
    ax1.plot(mfg_c["year"], mfg_c["cr5_pct"], marker="s", linestyle="--", label="제조업25 CR5", color="#ed7d31")
    ax1.set_xticks(yrs)
    ax1.set_ylim(15, 100)
    ax1.set_ylabel("상위 집중도 (%)")
    ax1.set_title("매출액 CR2·CR5 집중도 추이", fontsize=10.5, fontweight="bold")
    ax1.legend(frameon=False, ncol=2, fontsize=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    ax2.plot(ind_c["year"], ind_c["hhi"], marker="o", linewidth=2.2, label="산업14 HHI", color="#1f4e79")
    ax2.plot(mfg_c["year"], mfg_c["hhi"], marker="s", linewidth=2.2, linestyle="--", label="제조업중분류25 HHI", color="#ed7d31")
    for xv, yv in zip(ind_c["year"], ind_c["hhi"]):
        ax2.annotate(f"{yv:,.0f}", (xv, yv), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5)
    for xv, yv in zip(mfg_c["year"], mfg_c["hhi"]):
        ax2.annotate(f"{yv:,.0f}", (xv, yv), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5)
    ax2.set_xticks(yrs)
    ax2.set_ylim(500, 3600)
    ax2.set_ylabel("HHI 지수 (0~10,000)")
    ax2.set_title("매출액 HHI 집중도 추이", fontsize=10.5, fontweight="bold")
    ax2.legend(frameon=False, fontsize=8.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("산업 14개 vs 제조업 중분류 25개 매출 집중도 추이 (2020~2024)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(OUT_FIGS / "F9_concentration_hhi_cr_2020_2024.png", dpi=200)
    plt.close(fig)

    # F10: 2024 Criteria per-firm average sales & workers
    d4 = pd.read_csv(OUT_TABLES / "D4_buckets_and_criteria_summary_stats.csv")
    cr = d4[d4["axis"] == "판정기준"].copy()
    order = ["규모기준", "피출자기업", "관계기업", "공시기업"]
    cr["ord"] = cr["category"].map({k: i for i, k in enumerate(order)})
    cr = cr.sort_values("ord")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), dpi=200)
    colors = ["#1f4e79", "#2e75b6", "#ed7d31", "#70ad47"]
    b1 = ax1.bar(cr["category"], cr["sales_per_firm_2024_bkrw"], color=colors, width=0.58)
    for b in b1:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 6, f"{b.get_height():.1f}", ha="center", fontsize=8.5, fontweight="bold")
    ax1.set_ylim(0, 380)
    ax1.set_ylabel("기업당 평균 매출액 (십억원)")
    ax1.set_title("판정기준별 기업당 평균 매출액 (2024)", fontsize=10.5, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    b2 = ax2.bar(cr["category"], cr["workers_per_firm_2024"], color=colors, width=0.58)
    for b in b2:
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 10, f"{b.get_height():.1f}", ha="center", fontsize=8.5, fontweight="bold")
    ax2.set_ylim(0, 610)
    ax2.set_ylabel("기업당 평균 종사자 수 (명)")
    ax2.set_title("판정기준별 기업당 평균 종사자 수 (2024)", fontsize=10.5, fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("2024년 판정기준 4범주별 집계 기반 기업당 규모 비교 (DT_14217MBS_010)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(OUT_FIGS / "F10_criteria_per_firm_avg_2024.png", dpi=200)
    plt.close(fig)

    print("F8_F9_F10_SAVED_OK")


if __name__ == "__main__":
    main()