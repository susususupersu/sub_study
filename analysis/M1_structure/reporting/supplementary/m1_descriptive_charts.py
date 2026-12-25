"""기술통계 보조표를 읽어 M1 요약 그림 F8~F10을 생성한다.

입력 표는 m1_descriptive_stats.py가 먼저 생성해야 한다. 이 파일은 입력 표를
수정하지 않고 그림 3개만 outputs/M1_structure/figures/에 저장한다.
"""
# 실행 순서: 먼저 uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_stats.py
# 그다음 실행 (저장소 루트 PowerShell): uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_charts.py
from __future__ import annotations
# 형식 표기를 실제 계산 전에 평가하지 않도록 해 타입 힌트를 쓸 수 있게 한다.

# sys와 pathlib는 Python 기본 라이브러리라 따로 설치하지 않는다.
import sys
from pathlib import Path

# matplotlib·numpy·pandas는 외부 패키지이며 requirements.txt로 설치한다.
import matplotlib
# 화면 창을 띄우지 않고 그림 파일만 저장하는 실행 방식을 고른다.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 콘솔 출력에 한글이 깨지지 않도록 UTF-8 인코딩을 사용한다.
sys.stdout.reconfigure(encoding="utf-8")
# Windows의 한글 글꼴을 지정하고, 음수 기호가 깨지지 않게 한다.
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

# parents[4]은 reporting 폴더에서 세 단계 위인 저장소 루트다.
# 그래서 PowerShell의 현재 폴더가 달라도 입력·출력 경로를 같은 기준으로 찾는다.
ROOT = Path(__file__).resolve().parents[4]
# 기술통계 표는 읽기만 하고, 완성한 그림은 figures 폴더에 저장한다.
OUT_TABLES = ROOT / "outputs" / "M1_structure" / "tables"
OUT_FIGS = ROOT / "outputs" / "M1_structure" / "figures"
# 출력 폴더가 없으면 만들고, 이미 있으면 그대로 사용한다.
OUT_FIGS.mkdir(parents=True, exist_ok=True)


def main() -> None:
    """기술통계 CSV 3개를 읽어 보고서용 그림 F8~F10을 만든다.

    D1·D2/D3·D4 표를 입력으로 사용하며, 입력 표의 수치나 원본 CSV는
    수정하지 않는다. 분모가 없는 임의의 지표도 새로 만들지 않는다.
    """
    # F8: 전체 중견기업의 연간 금액과 재무비율을 한 그림에 정리한다.
    # D1에는 2020~2024년 행과 CAGR 요약 행이 함께 있으므로 실제 연도만 남긴다.
    d1 = pd.read_csv(OUT_TABLES / "D1_overall_derived_metrics_2020_2024.csv")
    d1 = d1[d1["year"].astype(str).str.isdigit()].copy()
    # 문자열로 읽힌 연도를 정수로 바꿔 축 눈금으로 사용한다.
    d1["year"] = d1["year"].astype(int)
    yrs = d1["year"].tolist()
    # 막대그래프에서 각 연도를 가로축의 일정한 위치로 배치한다.
    x = np.arange(len(yrs))

    # 왼쪽에는 금액, 오른쪽에는 비율을 나란히 표시할 두 축을 만든다.
    # figsize의 단위는 인치이며 dpi는 그림의 저장 해상도다.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=200)
    # 같은 연도의 두 막대가 겹치지 않도록 막대 폭과 좌우 위치를 정한다.
    w = 0.36
    # 원본 금액 단위는 십억원이다. 1,000으로 나눠 조원으로 바꾸어 표시한다.
    b1 = ax1.bar(x - w / 2, d1["sales_billion_krw"] / 1000.0, w, label="매출액 (조원)", color="#1f4e79")
    b2 = ax1.bar(x + w / 2, d1["operating_profit_billion_krw"] / 1000.0, w, label="영업이익 (조원)", color="#ed7d31")
    # 막대 위에 값을 적어 그래프만 봐도 대략적인 수치를 읽을 수 있게 한다.
    for b in b1:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 18, f"{b.get_height():.0f}", ha="center", fontsize=7.5)
    for b in b2:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 18, f"{b.get_height():.1f}", ha="center", fontsize=7.5)
    # 가로축에는 실제 연도를 표시하고, 금액 단위와 그래프 설명을 붙인다.
    ax1.set_xticks(x)
    ax1.set_xticklabels(yrs)
    ax1.set_ylim(0, 1220)
    ax1.set_ylabel("금액 (조원, 명목)")
    ax1.set_title("전체 매출액 및 영업이익 추이 (2020~2024)", fontsize=10.5, fontweight="bold")
    ax1.legend(frameon=False, loc="upper left")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # 오른쪽 축에는 총 영업이익÷총 매출액으로 계산한 영업이익률을 표시한다.
    # 개별 기업의 비율을 평균한 값이 아니라 전체 집계액으로 계산한 비율이다.
    ax2.plot(yrs, d1["operating_margin_pct"], marker="o", linewidth=2.2, color="#ed7d31", label="영업이익률 (%)")
    # 원형 점마다 실제 비율을 적어 눈금만으로 값을 추정하지 않게 한다.
    for xv, yv in zip(yrs, d1["operating_margin_pct"]):
        ax2.annotate(f"{yv:.2f}%", (xv, yv), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5, color="#c55a11")
    # 부채비율은 영업이익률과 값의 범위가 달라 별도의 오른쪽 세로축을 쓴다.
    # 부채비율도 개별 기업별 비율의 평균이 아니라 총부채÷총자산으로 계산된 집계 비율이다.
    # 따라서 두 선의 높이만 직접 비교해 크기 차이라고 해석하면 안 된다.
    ax2_r = ax2.twinx()
    ax2_r.plot(yrs, d1["debt_ratio_pct"], marker="s", linestyle="--", linewidth=2.0, color="#2e75b6", label="부채비율 (%)")
    # 네모 점마다 부채비율 값을 표시한다.
    for xv, yv in zip(yrs, d1["debt_ratio_pct"]):
        ax2_r.annotate(f"{yv:.2f}%", (xv, yv), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.5, color="#1f4e79")
    # 두 비율 축의 표시 범위는 결과를 읽기 쉽게 고정한다.
    ax2.set_xticks(yrs)
    ax2.set_ylim(3.5, 7.2)
    ax2_r.set_ylim(44.5, 51.0)
    ax2.set_ylabel("영업이익률 (%)")
    ax2_r.set_ylabel("부채비율 (%)")
    ax2.set_title("영업이익률 및 부채비율 추이 (D1)", fontsize=10.5, fontweight="bold")
    # 선 두 개가 서로 다른 축에 있으므로 범례를 모아 한곳에 표시한다.
    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2_r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, frameon=False, loc="upper right", fontsize=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("전체 중견기업 외형·수익성·재무구조 5년 추이 (DT_14217MBS_001·002)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    # 같은 파일명이 있으면 최신 그림으로 갱신하고, 사용한 그림 메모리를 해제한다.
    fig.savefig(OUT_FIGS / "F8_overall_5yr_trend_and_margin.png", dpi=200)
    plt.close(fig)

    # F9: 산업 14개와 제조업 중분류 25개의 매출 집중도 변화를 비교한다.
    conc = pd.read_csv(OUT_TABLES / "D2_D3_concentration_CR_HHI.csv")
    # 한 CSV에 기업 수·고용·매출 지표가 함께 있어 매출 지표만 선택한다.
    cs = conc[conc["metric"] == "sales_billion_krw"].copy()
    # 서로 다른 산업 분류 범위를 나눠 각각 연도순으로 정렬한다.
    ind_c = cs[cs["scope"] == "산업14"].sort_values("year")
    mfg_c = cs[cs["scope"] == "제조업중분류25"].sort_values("year")

    # 왼쪽 축은 상위 2개·5개 분류의 매출 비중, 오른쪽 축은 HHI 지수다.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5), dpi=200)
    # CR2는 상위 2개, CR5는 상위 5개 분류의 매출 비중 합이다.
    # 선 종류를 달리해 전체 산업(실선)과 제조업 중분류(점선)를 구분한다.
    ax1.plot(ind_c["year"], ind_c["cr2_pct"], marker="o", label="산업14 CR2", color="#1f4e79")
    ax1.plot(ind_c["year"], ind_c["cr5_pct"], marker="s", label="산업14 CR5", color="#2e75b6")
    ax1.plot(mfg_c["year"], mfg_c["cr2_pct"], marker="o", linestyle="--", label="제조업25 CR2", color="#c55a11")
    ax1.plot(mfg_c["year"], mfg_c["cr5_pct"], marker="s", linestyle="--", label="제조업25 CR5", color="#ed7d31")
    ax1.set_xticks(yrs)
    # 세로축을 15부터 시작해 변화 폭을 자세히 보여준다. 0부터 시작하는 축은 아니다.
    ax1.set_ylim(15, 100)
    ax1.set_ylabel("상위 집중도 (%)")
    ax1.set_title("매출액 CR2·CR5 집중도 추이", fontsize=10.5, fontweight="bold")
    ax1.legend(frameon=False, ncol=2, fontsize=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # HHI는 각 분류의 매출 비중(%)을 제곱해 더한 지수로, 이 계산 방식의 범위는 0~10,000이다.
    # 값이 클수록 매출이 상대적으로 적은 수의 분류에 집중된 상태다.
    # 산업14와 제조업중분류25는 분류 범위가 다르므로 각 선의 연도별 변화 중심으로 본다.
    ax2.plot(ind_c["year"], ind_c["hhi"], marker="o", linewidth=2.2, label="산업14 HHI", color="#1f4e79")
    ax2.plot(mfg_c["year"], mfg_c["hhi"], marker="s", linewidth=2.2, linestyle="--", label="제조업중분류25 HHI", color="#ed7d31")
    # 각 연도의 HHI 값을 선 옆에 표시한다.
    for xv, yv in zip(ind_c["year"], ind_c["hhi"]):
        ax2.annotate(f"{yv:,.0f}", (xv, yv), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5)
    for xv, yv in zip(mfg_c["year"], mfg_c["hhi"]):
        ax2.annotate(f"{yv:,.0f}", (xv, yv), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5)
    ax2.set_xticks(yrs)
    # 이 축도 0이 아닌 500부터 시작하므로 작은 차이를 볼 때 축 범위를 함께 확인한다.
    ax2.set_ylim(500, 3600)
    ax2.set_ylabel("HHI 지수 (0~10,000)")
    ax2.set_title("매출액 HHI 집중도 추이", fontsize=10.5, fontweight="bold")
    ax2.legend(frameon=False, fontsize=8.5)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("산업 14개 vs 제조업 중분류 25개 매출 집중도 추이 (2020~2024)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    # 산업 전체 집중도와 제조업 내부 집중도를 별도 범위의 지표로 저장한다.
    fig.savefig(OUT_FIGS / "F9_concentration_hhi_cr_2020_2024.png", dpi=200)
    plt.close(fig)

    # F10: 2024년 판정기준별 기업당 매출액과 종사자 수를 비교한다.
    d4 = pd.read_csv(OUT_TABLES / "D4_buckets_and_criteria_summary_stats.csv")
    # D4에는 규모·업력 구간도 있으므로 판정기준 행만 골라 비교한다.
    cr = d4[d4["axis"] == "판정기준"].copy()
    # 그래프 범주가 매번 같은 순서로 나타나도록 기준 순서를 지정한다.
    order = ["규모기준", "피출자기업", "관계기업", "공시기업"]
    cr["ord"] = cr["category"].map({k: i for i, k in enumerate(order)})
    cr = cr.sort_values("ord")

    # 왼쪽은 기업당 매출(십억원), 오른쪽은 기업당 종사자 수(명)다.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3), dpi=200)
    # 기준별 순서와 색 목록 순서를 맞춰 같은 범주는 항상 같은 색으로 표시한다.
    colors = ["#1f4e79", "#2e75b6", "#ed7d31", "#70ad47"]
    # 이 값은 개별 기업의 평균이 아니라 판정기준별 집계 총액을 집계 기업 수로 나눈 값이다.
    b1 = ax1.bar(cr["category"], cr["sales_per_firm_2024_bkrw"], color=colors, width=0.58)
    # 막대 위에 기업당 매출액을 소수점 한 자리까지 표시한다.
    for b in b1:
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 6, f"{b.get_height():.1f}", ha="center", fontsize=8.5, fontweight="bold")
    ax1.set_ylim(0, 380)
    ax1.set_ylabel("기업당 평균 매출액 (십억원)")
    ax1.set_title("판정기준별 기업당 평균 매출액 (2024)", fontsize=10.5, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # 같은 기준 순서로 기업당 종사자 수를 표시해 두 지표를 비교할 수 있게 한다.
    b2 = ax2.bar(cr["category"], cr["workers_per_firm_2024"], color=colors, width=0.58)
    # 막대 위에 기업당 종사자 수를 소수점 한 자리까지 표시한다.
    for b in b2:
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 10, f"{b.get_height():.1f}", ha="center", fontsize=8.5, fontweight="bold")
    ax2.set_ylim(0, 610)
    ax2.set_ylabel("기업당 평균 종사자 수 (명)")
    ax2.set_title("판정기준별 기업당 평균 종사자 수 (2024)", fontsize=10.5, fontweight="bold")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("2024년 판정기준 4범주별 집계 기반 기업당 규모 비교 (DT_14217MBS_010)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    # F10 그림을 저장하고 메모리를 정리한다.
    fig.savefig(OUT_FIGS / "F10_criteria_per_firm_avg_2024.png", dpi=200)
    plt.close(fig)

    print("F8_F9_F10_SAVED_OK")


if __name__ == "__main__":
    main()