# M1 결과표 찾기

CSV는 UTF-8-SIG, 레코드 줄바꿈은 LF입니다. 질문별로 필요한 파일은 [R1 질문 연결표](./R1_question_output_map.csv)에서, 실행 순서는 [분석 README](../../../analysis/M1_structure/README.md)에서 확인할 수 있습니다.

## 핵심 결과 — `analysis.py`

| 파일 | 용도 |
| --- | --- |
| `B1_annual_overview.csv`, `R1_question_output_map.csv` | 연도별 개요, 질문과 결과물 연결 |
| [`T2_industry_structure.csv`](./T2_industry_structure.csv) | Q2~Q4 산업별 절대 규모, 내부 구성비, 기업당 지표, 2020→2024년 변화와 증감률 미산출 사유 |
| [`T3_size_distribution.csv`](./T3_size_distribution.csv), [`T4_business_age.csv`](./T4_business_age.csv) | Q5 규모 구간별 구성과 기간 변화, S1 업력 보조 분석 |
| `T5_eligibility_criteria.csv`, `T6_firm_count_change_decomposition.csv` | 판정기준별 구조, 2023→2024 변화 |
| [`T7_manufacturing_structure.csv`](./T7_manufacturing_structure.csv), [`T8_spike_review.csv`](./T8_spike_review.csv) | Q6 제조업 중분류 구조, S4 전년 대비 급변 후보 |
| [`Q7_published_context_2024.csv`](./Q7_published_context_2024.csv) | 2024년 전국 기업 수·종사자 수 공표치를 출처별로 나란히 제시 |
| `V_data_validation.csv` | 총계·세부합·결측표시 점검 |

## 보고서 보조표

생성 명령은 [보고서 보조 도구 안내](../../../analysis/M1_structure/reporting/README.md)에 있습니다.

- 원본 확인·판정기준: `T0_validation_summary.csv`, `T1_criteria_definition_summary.csv`
- 산업·전체 추이: `T2_industry_overview_2020_2024.csv`, `T2_overall_5yr_trend.csv`
- 규모·업력·기준별: `T3_size_buckets_2020_2024.csv`, `T4_age_buckets_2020_2024.csv`, `T5_criteria_firm_counts_2020_2024.csv`, `T6_delta_2023_2024_sales_criteria.csv`
- 제조업·급변: `T7_manufacturing_divisions_2020_2024.csv`, `T8_spike_flags_2020_2024.csv`
- 기술통계: `D1_overall_derived_metrics_2020_2024.csv`, `D2_industry_descriptive_stats.csv`, `D3_mfg_division_descriptive_stats.csv`, `D2_D3_concentration_CR_HHI.csv`, `D4_buckets_and_criteria_summary_stats.csv`

`T8_spike_flags_2020_2024.csv`와 `T8_spike_review.csv`는 포함하는 표·범위가 다릅니다. 보고서에는 파일명을 밝혀 구분합니다. 모든 결과는 집계자료이며 기업 단위 추적값이 아닙니다.
