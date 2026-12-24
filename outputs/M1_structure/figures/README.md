# M1 분석 그림

그림의 출처·분모·해석 한계는 그림 안의 주석과 연결 CSV에서 확인합니다. 실행 방법은 [분석 README](../../../analysis/M1_structure/README.md)에 있습니다.

## 핵심 그림 — `analysis.py`

| 파일 | 보여주는 내용 |
| --- | --- |
| `F1_industry_share_scatter.png` | 산업별 기업·고용·매출 비중 |
| `F2_industry_share_heatmap.png` | 산업별 연도 구성비 |
| `F3_size_share_gaps.png` | 규모별 기업 비중과 고용·매출 비중 차이 |
| `F4_criteria_firm_count_trend.png`, `F5_criteria_share_scatter.png` | 판정기준별 기업 수 추이·구성비 |
| `F6_criteria_change_2023_2024.png` | 판정기준별 기업 수 변화 |
| `F7_manufacturing_bubble.png` | 제조업 중분류별 기업·고용·매출 |
| `F8_industry_change_scatter.png` | 산업별 집계 변화 탐색 |

## 보고서 보조 그림 — `m1_*.py`

- `F1_industry_share_scatter_2024.png`, `F2_industry_sales_share_heatmap.png`, `F3_sales_bucket_gap_2024.png`: 산업·매출 구간 비중
- `F4_criteria_trend_2020_2024.png`, `F5_criteria_share_comparison_2024.png`, `F6_2023_2024_firm_change_by_criteria.png`: 판정기준별 추이·구성·변화
- `F7_manufacturing_bubble_2024.png`: 제조업 중분류 비교
- `F8_overall_5yr_trend_and_margin.png`: 전체 추이·재무비율
- `F9_concentration_hhi_cr_2020_2024.png`: 산업·제조업 매출 집중도
- `F10_criteria_per_firm_avg_2024.png`: 판정기준별 집계 기반 기업당 값

비율의 분모는 [EDA 명세](../../../analysis/M1_structure/eda_spec.md)를 따릅니다. 중견기업 내부 비중을 경제 전체 기여율로 해석하지 않습니다.
