"""M1 전체·산업·규모·업력·판정기준의 기술통계 표를 생성한다.

Python 기본 라이브러리 pathlib·sys와 외부 패키지 numpy·pandas가 필요하다.
외부 패키지는 저장소 루트의 requirements.txt로 준비한다.
"""
# 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_stats.py
from __future__ import annotations

# 계산 보조에는 numpy, CSV 처리·기술통계에는 pandas를 사용한다.
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# 콘솔 출력에 한글이 깨지지 않도록 UTF-8 인코딩을 사용한다.
sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[4]
ORIG_CSV = ROOT / "data" / "original" / "M1_structure" / "csv_xlsx"
OUT_TABLES = ROOT / "outputs" / "M1_structure" / "tables"
OUT_TABLES.mkdir(parents=True, exist_ok=True)

TABLE_FILES = {
    "001": ("DT_14217MBS_001", "by_industry_firms_workers_avg_age.csv", 2),
    "002": ("DT_14217MBS_002", "finance_by_industry_sales_operating_profit_assets_liabilities.csv", 2),
    "003": ("DT_14217MBS_003", "by_manufacturing_division_firms_workers_sales.csv", 2),
    "004": ("DT_14217MBS_004", "by_sales_firms_workers_sales.csv", 2),
    "005": ("DT_14217MBS_005", "by_employee_count_firms_workers_sales.csv", 2),
    "006": ("DT_14217MBS_006", "by_asset_firms_workers_sales.csv", 2),
    "007": ("DT_14217MBS_007", "by_business_age_firms_workers_sales.csv", 2),
    "010": ("DT_14217MBS_010", "by_industry_criteria_firms_workers_sales.csv", 3),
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
    """원본 표를 긴 형식으로 읽고 대시 여부를 보존한다."""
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


def safe_div(a, b):
    """분모가 0이거나 결측인 경우 결과를 결측으로 두고 나눗셈한다."""
    return np.where((pd.notna(a)) & (pd.notna(b)) & (b != 0), a / b, np.nan)


def desc_row(s: pd.Series, name: str, scope: str, unit: str) -> dict:
    """결측을 제외한 분포 요약을 단일 결과 행으로 만든다."""
    s_clean = pd.to_numeric(s, errors="coerce").dropna()
    n = int(s_clean.count())
    if n == 0:
        return {"scope": scope, "metric": name, "unit": unit, "n": 0}
    return {
        "scope": scope,
        "metric": name,
        "unit": unit,
        "n": n,
        "mean": round(float(s_clean.mean()), 2),
        "std": round(float(s_clean.std(ddof=1)), 2) if n > 1 else np.nan,
        "min": round(float(s_clean.min()), 2),
        "q1": round(float(s_clean.quantile(0.25)), 2),
        "median": round(float(s_clean.median()), 2),
        "q3": round(float(s_clean.quantile(0.75)), 2),
        "max": round(float(s_clean.max()), 2),
        "skew": round(float(s_clean.skew()), 2) if n > 2 else np.nan,
    }


def concentration_metrics(values: pd.Series) -> dict:
    """양의 합계가 있는 값에서 CR2·CR5·HHI를 계산한다."""
    v = pd.to_numeric(values, errors="coerce").fillna(0)
    tot = v.sum()
    if tot <= 0:
        return {"cr2_pct": np.nan, "cr5_pct": np.nan, "hhi": np.nan}
    shares = (v / tot).sort_values(ascending=False)
    return {
        "cr2_pct": round(float(shares.head(2).sum() * 100), 2),
        "cr5_pct": round(float(shares.head(5).sum() * 100), 2),
        "hhi": round(float((shares * 100).pow(2).sum()), 1),
    }


def main() -> None:
    """기초 파생지표와 기술통계·집중도 보조표를 저장한다."""
    d = {k: load_long(k) for k in TABLE_FILES}

    # 전체 총계에서 기업당 지표·재무비율·전년 대비 변화를 계산한다.
    o1 = d["001"][d["001"]["is_total"]].pivot(index="year", columns="metric", values="value")
    o2 = d["002"][d["002"]["is_total"]].pivot(index="year", columns="metric", values="value")
    d1 = pd.concat([o1, o2], axis=1).sort_index()
    d1["sales_per_firm_bkrw"] = safe_div(d1["sales_billion_krw"], d1["firm_count"]).round(2)
    d1["workers_per_firm"] = safe_div(d1["worker_count"], d1["firm_count"]).round(2)
    d1["assets_per_firm_bkrw"] = safe_div(d1["assets_billion_krw"], d1["firm_count"]).round(2)
    d1["op_profit_per_firm_bkrw"] = safe_div(d1["operating_profit_billion_krw"], d1["firm_count"]).round(2)
    d1["operating_margin_pct"] = (safe_div(d1["operating_profit_billion_krw"], d1["sales_billion_krw"]) * 100).round(2)
    d1["debt_ratio_pct"] = (safe_div(d1["liabilities_billion_krw"], d1["assets_billion_krw"]) * 100).round(2)
    for col in ("firm_count", "worker_count", "sales_billion_krw", "operating_profit_billion_krw", "assets_billion_krw", "liabilities_billion_krw"):
        d1[f"{col}_yoy_pct"] = (d1[col].pct_change() * 100).round(2)

    d1_out = d1.reset_index()
    # 시작·종료 값이 양수인 지표에 한해 2020~2024년 연평균 변화율을 계산한다.
    cagr_row = {"year": "CAGR_20_24(%)"}
    for col in ("firm_count", "worker_count", "sales_billion_krw", "operating_profit_billion_krw", "assets_billion_krw", "liabilities_billion_krw",
                "sales_per_firm_bkrw", "workers_per_firm", "assets_per_firm_bkrw", "op_profit_per_firm_bkrw"):
        v0, v1 = d1.loc[2020, col], d1.loc[2024, col]
        cagr_row[col] = round(((v1 / v0) ** (1 / 4) - 1) * 100, 2) if v0 > 0 and v1 > 0 else np.nan
    d1_final = pd.concat([d1_out, pd.DataFrame([cagr_row])], ignore_index=True)
    d1_final.to_csv(OUT_TABLES / "D1_overall_derived_metrics_2020_2024.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print("=== D1: OVERALL DERIVED METRICS ===")
    print(d1_final[["year", "firm_count", "sales_per_firm_bkrw", "workers_per_firm", "operating_margin_pct", "debt_ratio_pct", "firm_count_yoy_pct", "sales_billion_krw_yoy_pct"]].to_string(index=False))

    # 산업별 5개년·2024년 기술통계와 집중도를 계산한다.
    i1 = d["001"][~d["001"]["is_total"]].pivot(index=["category", "year"], columns="metric", values="value")
    i2 = d["002"][~d["002"]["is_total"]].pivot(index=["category", "year"], columns="metric", values="value")
    ind = pd.concat([i1, i2], axis=1).reset_index()
    ind24 = ind[ind["year"] == 2024]

    d2_rows = []
    metric_units = [
        ("firm_count", "개"), ("worker_count", "명"), ("avg_age_years", "년"),
        ("sales_billion_krw", "십억원"), ("operating_profit_billion_krw", "십억원"),
        ("assets_billion_krw", "십억원"), ("liabilities_billion_krw", "십억원"),
    ]
    for m, u in metric_units:
        d2_rows.append(desc_row(ind[m], m, "산업14×5년(n=70)", u))
        d2_rows.append(desc_row(ind24[m], m, "산업14_2024(n=14)", u))
    pd.DataFrame(d2_rows).to_csv(OUT_TABLES / "D2_industry_descriptive_stats.csv", index=False, encoding="utf-8-sig", lineterminator="\n")

    conc_rows = []
    for yr in (2020, 2021, 2022, 2023, 2024):
        sub = ind[ind["year"] == yr]
        for m in ("firm_count", "worker_count", "sales_billion_krw"):
            cm = concentration_metrics(sub[m])
            conc_rows.append({"scope": "산업14", "year": yr, "metric": m, **cm})
    # 제조업 중분류별 기술통계와 매출 집중도를 계산한다.
    mfg = d["003"][~d["003"]["is_total"]].pivot(index=["category", "year"], columns="metric", values="value").reset_index()
    mfg24 = mfg[mfg["year"] == 2024]
    d3_rows = []
    for m, u in (("firm_count", "개"), ("worker_count", "명"), ("sales_billion_krw", "십억원")):
        d3_rows.append(desc_row(mfg[m], m, "제조업중분류25×5년", u))
        d3_rows.append(desc_row(mfg24[m], m, "제조업중분류25_2024", u))
    pd.DataFrame(d3_rows).to_csv(OUT_TABLES / "D3_mfg_division_descriptive_stats.csv", index=False, encoding="utf-8-sig", lineterminator="\n")

    for yr in (2020, 2021, 2022, 2023, 2024):
        sub = mfg[mfg["year"] == yr]
        for m in ("firm_count", "worker_count", "sales_billion_krw"):
            cm = concentration_metrics(sub[m])
            conc_rows.append({"scope": "제조업중분류25", "year": yr, "metric": m, **cm})
    conc_df = pd.DataFrame(conc_rows)
    conc_df.to_csv(OUT_TABLES / "D2_D3_concentration_CR_HHI.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print("\n=== CONCENTRATION (2020 vs 2024) ===")
    print(conc_df[conc_df["year"].isin([2020, 2024])].to_string(index=False))

    # 규모·업력 구간과 판정기준의 2020·2024년 요약을 만든다.
    d4_rows = []
    for tno, axis_name in (("004", "매출구간"), ("005", "종사자구간"), ("006", "자산구간"), ("007", "업력구간")):
        df = d[tno][~d[tno]["is_total"]].pivot(index=["category_order", "category", "year"], columns="metric", values="value").reset_index()
        t_df = d[tno][d[tno]["is_total"]].pivot(index="year", columns="metric", values="value")
        p20 = df[df["year"] == 2020].set_index("category")
        p24 = df[df["year"] == 2024].set_index("category")
        for cat in p24.index:
            f20, f24 = p20.loc[cat, "firm_count"], p24.loc[cat, "firm_count"]
            w20, w24 = p20.loc[cat, "worker_count"], p24.loc[cat, "worker_count"]
            s20, s24 = p20.loc[cat, "sales_billion_krw"], p24.loc[cat, "sales_billion_krw"]
            sf20 = f20 / t_df.loc[2020, "firm_count"] * 100
            sf24 = f24 / t_df.loc[2024, "firm_count"] * 100
            ss24 = s24 / t_df.loc[2024, "sales_billion_krw"] * 100
            sw24 = w24 / t_df.loc[2024, "worker_count"] * 100
            d4_rows.append({
                "axis": axis_name, "category": cat,
                "firm_2020": int(f20), "firm_2024": int(f24),
                "firm_chg_pct": round((f24 / f20 - 1) * 100, 2) if f20 > 0 else np.nan,
                "share_firm_2024": round(sf24, 2),
                "share_firm_chg_pp": round(sf24 - sf20, 2),
                "share_worker_2024": round(sw24, 2),
                "share_sales_2024": round(ss24, 2),
                "gap_pp_sales_2024": round(ss24 - sf24, 2),
                "sales_per_firm_2024_bkrw": round(s24 / f24, 2) if f24 > 0 else np.nan,
                "workers_per_firm_2024": round(w24 / f24, 2) if f24 > 0 else np.nan,
            })

    c_tot = d["010"][d["010"]["is_total"]].pivot(index=["criterion", "year"], columns="metric", values="value").fillna(0)
    c20 = c_tot.xs(2020, level="year")
    c24 = c_tot.xs(2024, level="year")
    t20_f, t24_f = c20["firm_count"].sum(), c24["firm_count"].sum()
    t24_w, t24_s = c24["worker_count"].sum(), c24["sales_billion_krw"].sum()
    for crit in ("규모기준", "피출자기업", "관계기업", "공시기업"):
        f20, f24 = c20.loc[crit, "firm_count"], c24.loc[crit, "firm_count"]
        w24, s24 = c24.loc[crit, "worker_count"], c24.loc[crit, "sales_billion_krw"]
        sf20, sf24 = f20 / t20_f * 100, f24 / t24_f * 100
        sw24, ss24 = w24 / t24_w * 100, s24 / t24_s * 100
        d4_rows.append({
            "axis": "판정기준", "category": crit,
            "firm_2020": int(f20), "firm_2024": int(f24),
            "firm_chg_pct": round((f24 / f20 - 1) * 100, 2) if f20 > 0 else np.nan,
            "share_firm_2024": round(sf24, 2),
            "share_firm_chg_pp": round(sf24 - sf20, 2),
            "share_worker_2024": round(sw24, 2),
            "share_sales_2024": round(ss24, 2),
            "gap_pp_sales_2024": round(ss24 - sf24, 2),
            "sales_per_firm_2024_bkrw": round(s24 / f24, 2) if f24 > 0 else np.nan,
            "workers_per_firm_2024": round(w24 / f24, 2) if f24 > 0 else np.nan,
        })
    d4_df = pd.DataFrame(d4_rows)
    d4_df.to_csv(OUT_TABLES / "D4_buckets_and_criteria_summary_stats.csv", index=False, encoding="utf-8-sig", lineterminator="\n")
    print("\n=== D4: CRITERIA SUMMARY STATS (2024) ===")
    print(d4_df[d4_df["axis"] == "판정기준"].to_string(index=False))
    print("\n=== ALL DESCRIPTIVE STATS TABLES SAVED ===")


if __name__ == "__main__":
    main()