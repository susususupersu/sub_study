"""보고서 작성용 M1 보조 표와 그림을 원본 CSV에서 생성한다.

Python 기본 라이브러리 pathlib·sys와 외부 패키지 numpy·pandas·matplotlib가
필요하다. 외부 패키지는 저장소 루트의 requirements.txt로 준비한다.
"""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_generate_remaining_outputs.py
from __future__ import annotations

# 수치 계산·자료 조작에는 numpy와 pandas, 그림에는 matplotlib를 사용한다.
import sys
from pathlib import Path

import matplotlib
# 화면 창 없이 PNG 그림을 저장하는 백엔드를 선택한다.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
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


def load_long(tno: str) -> pd.DataFrame:
    """표 번호에 해당하는 원본 CSV를 긴 형식으로 읽는다.

    대시와 빈칸은 수치 결측으로 남기고, 대시 여부를 별도 열에 보존한다.
    """
    tid, fname, nh = TABLE_FILES[tno]
    raw = pd.read_csv(ORIG_CSV / fname, header=list(range(nh)), dtype=str, encoding="utf-8-sig")
    cats = raw[raw.columns[0]].astype(str).str.strip()
    rows = []
    for col in raw.columns[1:]:
        yr = int(str(col[0]).strip())
        metric = METRIC_MAP.get(str(col[1]).strip(), str(col[1]).strip())
        crit = str(col[2]).strip() if nh == 3 else None
        for idx, vraw in enumerate(raw[col].astype(str)):
            v = vraw.strip()
            is_dash = v == "-"
            num = None if is_dash or v == "" else float(v.replace(",", ""))
            rows.append({
                "table_no": tno, "table_id": tid,
                "category": cats.iloc[idx], "category_order": idx, "is_total": idx == 0,
                "year": yr, "criterion": crit, "metric": metric,
                "value": num, "is_dash": is_dash,
            })
    return pd.DataFrame(rows)


def write_criteria_summary() -> None:
    """확인한 판정기준과 미확인 정의를 T1에 기록한다."""
    t1 = pd.DataFrame([
        ("규모기준", "주된 업종별 평균매출액등 규모기준 초과 또는 자산총액 5천억 원 이상", "중견기업법 제2조, 한국중견기업연합회 안내", "검증 완료"),
        ("피출자기업", "자산총액 5,000억 원 이상 법인(외국법인 포함)이 주식 30% 이상을 직·간접 소유하며 최다출자자인 기업", "중견기업법 시행령, 한국중견기업연합회 안내", "검증 완료"),
        ("관계기업", "외부감사 대상 기업이 국내 기업을 지배하는 관계기업 집단에서 출자비율 합산으로 규모기준 충족", "중견기업법 시행령, 한국중견기업연합회 안내", "검증 완료"),
        ("공시기업", "통계표의 공시기업이 공시대상기업집단 소속회사에 어떻게 대응하는지 미확인", "법령 참고 노트, eda_plan.md", "미확인"),
        ("중복 배정 우선순위", "공표 집계에서 범주별 합을 대조할 수 있으며, 기업 단위 범주 중복 여부와 배정 순서는 미확인", "KOSIS 메타데이터(.txt) 미기재", "미확인"),
    ], columns=["category", "definition", "source", "status"])
    t1.to_csv(OUT_TABLES / "T1_criteria_definition_summary.csv", index=False, encoding="utf-8-sig", lineterminator="\n")


def main() -> None:
    """판정기준·분포·급변 검토 표와 보고서용 그림을 저장한다."""
    d = {k: load_long(k) for k in TABLE_FILES}
    write_criteria_summary()

    # 표 001·002의 총계 행을 이어 전체 5개년 추이를 만든다.
    o1 = d["001"][d["001"]["is_total"]].pivot(index="year", columns="metric", values="value")
    o2 = d["002"][d["002"]["is_total"]].pivot(index="year", columns="metric", values="value")
    overall = pd.concat([o1, o2], axis=1).reset_index()
    overall.to_csv(OUT_TABLES / "T2_overall_5yr_trend.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print("=== OVERALL 5-YEAR TREND ===")
    print(overall.to_string(index=False))

    # 매출·종사자·자산 구간별 비중과 기업 수 대비 차이를 계산한다.
    t3_parts = []
    for tno, axis_name in (("004", "sales_bucket"), ("005", "worker_bucket"), ("006", "asset_bucket")):
        df = d[tno].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
        tot = df[df["is_total"]].set_index("year")[["firm_count", "worker_count", "sales_billion_krw"]]
        df["axis"] = axis_name
        for m in ("firm_count", "worker_count", "sales_billion_krw"):
            df[f"share_{m}"] = df.apply(lambda r: round(r[m] / tot.loc[r["year"], m] * 100, 2) if pd.notna(r[m]) else np.nan, axis=1)
        df["gap_pp_worker"] = (df["share_worker_count"] - df["share_firm_count"]).round(2)
        df["gap_pp_sales"] = (df["share_sales_billion_krw"] - df["share_firm_count"]).round(2)
        t3_parts.append(df)
    t3 = pd.concat(t3_parts, ignore_index=True)
    t3.to_csv(OUT_TABLES / "T3_size_buckets_2020_2024.csv", index=False, encoding="utf-8-sig", lineterminator="\n")

    # 업력 구간별 기업 수·고용·매출의 내부 비중을 계산한다.
    t4 = d["007"].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
    tot07 = t4[t4["is_total"]].set_index("year")[["firm_count", "worker_count", "sales_billion_krw"]]
    for m in ("firm_count", "worker_count", "sales_billion_krw"):
        t4[f"share_{m}"] = (t4[m] / t4["year"].map(tot07[m]) * 100).round(2)
    t4.to_csv(OUT_TABLES / "T4_age_buckets_2020_2024.csv", index=False, encoding="utf-8-sig", lineterminator="\n")

    # 매출 구간과 판정기준별 기업 수의 2023→2024년 증감을 계산한다.
    f08 = d["008"][(d["008"]["metric"] == "firm_count") & (d["008"]["year"].isin([2023, 2024])) & (~d["008"]["is_total"])].copy()
    f08["val"] = f08["value"].fillna(0).astype(int)
    t6 = f08.pivot(index=["category_order", "category", "criterion"], columns="year", values="val").reset_index()
    t6["delta_23_24"] = t6[2024] - t6[2023]
    t6["contrib_pct"] = (t6["delta_23_24"] / 606.0 * 100).round(2)
    t6.to_csv(OUT_TABLES / "T6_delta_2023_2024_sales_criteria.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print("\n=== T6: TOP 2023->2024 SALES x CRITERIA DELTAS ===")
    print(t6.sort_values("delta_23_24", ascending=False).head(8).to_string(index=False))

    # 제조업 중분류별 기업 수·고용·매출과 제조업 내부 비중을 계산한다.
    t7 = d["003"].pivot(index=["category_order", "category", "is_total", "year"], columns="metric", values="value").reset_index()
    tot03 = t7[t7["is_total"]].set_index("year")[["firm_count", "worker_count", "sales_billion_krw"]]
    for m in ("firm_count", "worker_count", "sales_billion_krw"):
        t7[f"share_mfg_{m}"] = (t7[m].fillna(0) / t7["year"].map(tot03[m]) * 100).round(2)
    t7.to_csv(OUT_TABLES / "T7_manufacturing_divisions_2020_2024.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    t7_24 = t7[(t7["year"] == 2024) & (~t7["is_total"])].sort_values("sales_billion_krw", ascending=False)
    print("\n=== T7: TOP 5 MANUFACTURING DIVISIONS (2024 SALES) ===")
    print(t7_24[["category", "firm_count", "worker_count", "sales_billion_krw", "share_mfg_sales_billion_krw"]].head(5).to_string(index=False))

    # 지정된 표 범위에서 전년 대비 절대 변화율 25% 이상인 값을 표시한다.
    spikes = []
    for tno in ("001", "002"):
        sub = d[tno].loc[
            ~d[tno]["is_total"] & d[tno]["metric"].ne("avg_age_years")
        ].sort_values(["category", "metric", "year"]).copy()
        sub["prev"] = sub.groupby(["category", "metric"])["value"].shift(1)
        sub["pct_chg"] = sub["value"] / sub["prev"].where(sub["prev"].gt(0) & sub["value"].ge(0)) - 1
        for _, r in sub[sub["pct_chg"].abs() >= 0.25].iterrows():
            spikes.append({
                "table_id": r["table_id"], "category": r["category"], "criterion": "",
                "metric": r["metric"], "year": int(r["year"]),
                "prev_value": r["prev"], "value": r["value"],
                "pct_change": round(float(r["pct_chg"]) * 100, 1),
            })
    s10 = d["010"][(d["010"]["is_total"]) & (d["010"]["metric"] == "firm_count")].sort_values(["criterion", "year"]).copy()
    s10["prev"] = s10.groupby("criterion")["value"].shift(1)
    s10["pct_chg"] = s10["value"] / s10["prev"].where(s10["prev"].gt(0) & s10["value"].ge(0)) - 1
    for _, r in s10[s10["pct_chg"].abs() >= 0.25].iterrows():
        spikes.append({
            "table_id": r["table_id"], "category": "전체", "criterion": r["criterion"],
            "metric": "firm_count", "year": int(r["year"]),
            "prev_value": r["prev"], "value": r["value"],
            "pct_change": round(float(r["pct_chg"]) * 100, 1),
        })
    t8 = pd.DataFrame(spikes).sort_values(["year", "table_id", "category"])
    t8.to_csv(OUT_TABLES / "T8_spike_flags_2020_2024.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print(f"\n=== T8 SPIKE FLAGS COUNT: {len(t8)} ===")

    # 2024년 산업별 기업 수·고용·매출 비중 상위 결과를 콘솔에 표시한다.
    i1 = d["001"][(d["001"]["year"] == 2024) & (~d["001"]["is_total"])].pivot(index="category", columns="metric", values="value")
    i2 = d["002"][(d["002"]["year"] == 2024) & (~d["002"]["is_total"])].pivot(index="category", columns="metric", values="value")
    ind24 = pd.concat([i1, i2], axis=1)
    ind24["share_firm"] = ind24["firm_count"] / ind24["firm_count"].sum() * 100
    ind24["share_worker"] = ind24["worker_count"] / ind24["worker_count"].sum() * 100
    ind24["share_sales"] = ind24["sales_billion_krw"] / ind24["sales_billion_krw"].sum() * 100
    print("\n=== TOP 5 INDUSTRIES (2024 SALES SHARE) ===")
    print(ind24[["firm_count", "share_firm", "share_worker", "sales_billion_krw", "share_sales"]].sort_values("share_sales", ascending=False).head(5).round(2).to_string())

    # 산업별 기업 수 비중과 매출 비중을 비교하는 산점도를 그린다.
    fig, ax = plt.subplots(figsize=(8.2, 5.2), dpi=200)
    ax.scatter(ind24["share_firm"], ind24["share_sales"], s=ind24["share_worker"] * 18 + 25, alpha=0.78, color="#1f4e79", edgecolor="white")
    lim = max(ind24["share_firm"].max(), ind24["share_sales"].max()) * 1.12
    ax.plot([0, lim], [0, lim], "--", color="#999999", linewidth=1, label="동일 비중선(y=x)")
    for name, r in ind24.iterrows():
        if r["share_firm"] > 4 or r["share_sales"] > 4:
            ax.annotate(name, (r["share_firm"], r["share_sales"]), textcoords="offset points", xytext=(5, 4), fontsize=8)
    ax.set_title("2024년 산업별 기업 수 비중 vs 매출액 비중 (원 크기: 종사자 비중)", fontsize=11.5, fontweight="bold")
    ax.set_xlabel("기업 수 비중 (%)")
    ax.set_ylabel("매출액 비중 (%)")
    ax.grid(alpha=0.3, linestyle="--")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F1_industry_share_scatter_2024.png", dpi=200)
    plt.close(fig)

    # 연도별 산업 매출 비중을 히트맵으로 비교한다.
    s2 = d["002"][(~d["002"]["is_total"]) & (d["002"]["metric"] == "sales_billion_krw")]
    tot_s = d["002"][(d["002"]["is_total"]) & (d["002"]["metric"] == "sales_billion_krw")].set_index("year")["value"]
    s2 = s2.copy()
    s2["share"] = s2["value"] / s2["year"].map(tot_s) * 100
    hm = s2.pivot(index="category", columns="year", values="share").sort_values(2024, ascending=False)
    fig, ax = plt.subplots(figsize=(8.0, 5.8), dpi=200)
    im = ax.imshow(hm.values, aspect="auto", cmap="Blues")
    ax.set_xticks(range(len(hm.columns)))
    ax.set_xticklabels(hm.columns)
    ax.set_yticks(range(len(hm.index)))
    ax.set_yticklabels(hm.index, fontsize=8.5)
    for i in range(hm.shape[0]):
        for j in range(hm.shape[1]):
            val = hm.values[i, j]
            ax.text(j, i, f"{val:.1f}", ha="center", va="center", fontsize=7.5, color="white" if val > 25 else "#222222")
    ax.set_title("산업별 매출액 비중 변화 히트맵 (2020~2024, %)", fontsize=11.5, fontweight="bold")
    fig.colorbar(im, ax=ax, shrink=0.8)
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F2_industry_sales_share_heatmap.png", dpi=200)
    plt.close(fig)

    # 매출 구간별 기업 수 비중과 매출 비중을 비교한다.
    sb24 = t3[(t3["axis"] == "sales_bucket") & (t3["year"] == 2024) & (~t3["is_total"])].sort_values("category_order")
    x = np.arange(len(sb24))
    w = 0.38
    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=200)
    ax.bar(x - w / 2, sb24["share_firm_count"], w, label="기업 수 비중 (%)", color="#4472c4")
    ax.bar(x + w / 2, sb24["share_sales_billion_krw"], w, label="매출액 비중 (%)", color="#ed7d31")
    ax.set_xticks(x)
    ax.set_xticklabels(sb24["category"], rotation=25, ha="right", fontsize=8)
    ax.set_ylabel("비중 (%)")
    ax.set_title("2024년 매출액 구간별 기업 수 비중 vs 매출액 비중 (DT_14217MBS_004)", fontsize=11.5, fontweight="bold")
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.3, linestyle="--")
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F3_sales_bucket_gap_2024.png", dpi=200)
    plt.close(fig)

    # 판정기준별 기업 수·종사자 수·매출 비중을 비교한다.
    c24 = d["010"][(d["010"]["is_total"]) & (d["010"]["year"] == 2024)].pivot(index="criterion", columns="metric", values="value").fillna(0)
    order = ["규모기준", "피출자기업", "관계기업", "공시기업"]
    c24 = c24.loc[order]
    c24_sh = c24.div(c24.sum(axis=0), axis=1) * 100
    x = np.arange(len(order))
    w = 0.25
    fig, ax = plt.subplots(figsize=(8.0, 4.6), dpi=200)
    ax.bar(x - w, c24_sh["firm_count"], w, label="기업 수 비중 (%)", color="#1f4e79")
    ax.bar(x, c24_sh["worker_count"], w, label="종사자 비중 (%)", color="#2e75b6")
    ax.bar(x + w, c24_sh["sales_billion_krw"], w, label="매출액 비중 (%)", color="#ed7d31")
    for idx, col, off in [(0, "firm_count", -w), (1, "worker_count", 0), (2, "sales_billion_krw", w)]:
        for i, v in enumerate(c24_sh[col]):
            ax.text(i + off, v + 1.2, f"{v:.1f}", ha="center", fontsize=7.5)
    ax.set_xticks(x)
    ax.set_xticklabels(order)
    ax.set_ylim(0, 108)
    ax.set_ylabel("비중 (%)")
    ax.set_title("2024년 판정기준별 기업 수·종사자·매출액 비중 (DT_14217MBS_010)", fontsize=11.5, fontweight="bold")
    ax.legend(frameon=False, ncol=3, loc="upper right")
    ax.grid(axis="y", alpha=0.3, linestyle="--")
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F5_criteria_share_comparison_2024.png", dpi=200)
    plt.close(fig)

    # 제조업 중분류별 기업 수·고용·매출을 버블 차트로 나타낸다.
    m24 = t7_24.dropna(subset=["firm_count", "worker_count", "sales_billion_krw"]).copy()
    fig, ax = plt.subplots(figsize=(8.8, 5.4), dpi=200)
    ax.scatter(m24["firm_count"], m24["worker_count"] / 1000.0, s=m24["sales_billion_krw"] / 120.0 + 18, alpha=0.72, color="#2e75b6", edgecolor="white")
    for _, r in m24.head(8).iterrows():
        lbl = str(r["category"]).split(",")[0][:10]
        ax.annotate(lbl, (r["firm_count"], r["worker_count"] / 1000.0), textcoords="offset points", xytext=(5, 4), fontsize=7.5)
    ax.set_title("2024년 제조업 중분류 구조 버블차트 (원 크기: 매출액, DT_14217MBS_003)", fontsize=11.5, fontweight="bold")
    ax.set_xlabel("기업 수 (개)")
    ax.set_ylabel("종사자 수 (천 명)")
    ax.grid(alpha=0.3, linestyle="--")
    fig.tight_layout()
    fig.savefig(OUT_FIGS / "F7_manufacturing_bubble_2024.png", dpi=200)
    plt.close(fig)

    print("=== ALL REMAINING TABLES & FIGURES GENERATED ===")


if __name__ == "__main__":
    main()
