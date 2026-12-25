# M1 EDA 실행 기록

실행 스크립트: `analysis/M1_structure/preprocess.py`, `analysis/M1_structure/analysis.py`
기준 문서: `analysis/M1_structure/eda_plan.md`, `analysis/M1_structure/eda_spec.md`
원본은 수정하지 않았으며 통계적 결측 대치는 수행하지 않았습니다. 각 표의 총계·세부합 검증 후, 합계 대조와 표 내부 비중 산출에서만 dash 셀을 임시 0으로 계산했습니다. 가중치 적용으로 합계가 다를 수 있다는 메타데이터 주석과 실제 대조 차이를 검증 CSV에 구분해 기록했습니다. 원본 dash 표시는 정제 CSV의 `*_raw`, `*_is_dash`, `*_missing_reason`에 남아 있습니다.

## 정제 데이터 행 수
- 표 001 `DT_14217MBS_001`: 75행
- 표 002 `DT_14217MBS_002`: 75행
- 표 003 `DT_14217MBS_003`: 130행
- 표 004 `DT_14217MBS_004`: 50행
- 표 005 `DT_14217MBS_005`: 30행
- 표 006 `DT_14217MBS_006`: 35행
- 표 007 `DT_14217MBS_007`: 35행
- 표 008 `DT_14217MBS_008`: 200행
- 표 009 `DT_14217MBS_009`: 120행
- 표 010 `DT_14217MBS_010`: 300행
- 표 011 `DT_14217MBS_011`: 520행

## 정합성 확인
- V-01_annual_firm_totals: passed, 최대 차이 0, 허용오차 0, 메모: 001·004-007 공표 총계가 명세의 연도별 기준값과 일치
- 001_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 001_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 002_detail_vs_total_sales_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2021: 총계 852744, 세부합 852743, 차이 1; 2022: 총계 961389, 세부합 961388, 차이 1; 2023: 총계 984274, 세부합 984275, 차이 1; 2024: 총계 1.03054e+06, 세부합 1.03054e+06, 차이 1
- 002_detail_vs_total_operating_profit_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2020: 총계 37143, 세부합 37144, 차이 1; 2021: 총계 53192, 세부합 53193, 차이 1; 2023: 총계 47521, 세부합 47522, 차이 1; 2024: 총계 50341, 세부합 50340, 차이 1
- 002_detail_vs_total_assets_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2020: 총계 988863, 세부합 988862, 차이 1; 2022: 총계 1.09668e+06, 세부합 1.09668e+06, 차이 1; 2023: 총계 1.22735e+06, 세부합 1.22735e+06, 차이 1
- 002_detail_vs_total_liabilities_billion_krw: review_note, 최대 차이 2, 허용오차 3, 메모: 2020: 총계 482670, 세부합 482672, 차이 2; 2021: 총계 492574, 세부합 492575, 차이 1; 2023: 총계 575256, 세부합 575258, 차이 2
- 003_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 003_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 003_detail_vs_total_sales_billion_krw: review_note, 최대 차이 3, 허용오차 3, 메모: 2020: 총계 390023, 세부합 390021, 차이 2; 2021: 총계 428995, 세부합 428994, 차이 1; 2022: 총계 485947, 세부합 485948, 차이 1; 2024: 총계 506215, 세부합 506218, 차이 3
- 004_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 004_detail_vs_total_worker_count: review_note, 최대 차이 1, 허용오차 0, 메모: 2022: 총계 1.5869e+06, 세부합 1.5869e+06, 차이 1
- 004_detail_vs_total_sales_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2020: 총계 770029, 세부합 770030, 차이 1; 2021: 총계 852744, 세부합 852743, 차이 1; 2022: 총계 961389, 세부합 961390, 차이 1; 2023: 총계 984274, 세부합 984273, 차이 1
- 005_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 005_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 005_detail_vs_total_sales_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2022: 총계 961389, 세부합 961388, 차이 1; 2023: 총계 984274, 세부합 984273, 차이 1
- 006_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 006_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 006_detail_vs_total_sales_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2023: 총계 984274, 세부합 984273, 차이 1
- 007_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 007_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 007_detail_vs_total_sales_billion_krw: review_note, 최대 차이 1, 허용오차 3, 메모: 2020: 총계 770029, 세부합 770028, 차이 1; 2021: 총계 852744, 세부합 852745, 차이 1; 2024: 총계 1.03054e+06, 세부합 1.03054e+06, 차이 1
- V-05_002_total_sales_vs_004_total: passed, 최대 차이 0, 허용오차 3
- V-05_002_manufacturing_sales_vs_003_total: passed, 최대 차이 0, 허용오차 3
- 008_criteria_sum_vs_004_firm_count: passed, 최대 차이 0, 허용오차 0
- 008_criteria_sum_vs_004_worker_count: review_note, 최대 차이 1, 허용오차 0, 메모: KOSIS 메타데이터는 표본조사 가중치 적용으로 합계가 다를 수 있다고 명시. 관측 차이: [{'category': '100억원 미만', 'year': 2022, 'left_value': 23202.0, 'right_value': 23201, 'absolute_difference': 1.0}]
- 008_criteria_sum_vs_004_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 009_criteria_sum_vs_005_firm_count: review_note, 최대 차이 1, 허용오차 0, 메모: KOSIS 메타데이터는 표본조사 가중치 적용으로 합계가 다를 수 있다고 명시. 관측 차이: [{'category': '1,000명 이상', 'year': 2022, 'left_value': 306.0, 'right_value': 307, 'absolute_difference': 1.0}]
- 009_criteria_sum_vs_005_worker_count: passed, 최대 차이 0, 허용오차 0
- 009_criteria_sum_vs_005_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 010_criteria_sum_vs_001_firm_count: passed, 최대 차이 0, 허용오차 0
- 010_criteria_sum_vs_001_worker_count: passed, 최대 차이 0, 허용오차 0
- 011_criteria_sum_vs_003_firm_count: passed, 최대 차이 0, 허용오차 0
- 011_criteria_sum_vs_003_worker_count: passed, 최대 차이 0, 허용오차 0
- 011_criteria_sum_vs_003_sales_billion_krw: passed, 최대 차이 2, 허용오차 3
- 008_disclosed_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 008_disclosed_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 008_disclosed_detail_vs_total_sales_billion_krw: passed, 최대 차이 2, 허용오차 3
- 008_invested_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 008_invested_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 008_invested_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 008_related_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 008_related_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 008_related_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 008_scale_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 008_scale_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 008_scale_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 009_disclosed_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 009_disclosed_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 009_disclosed_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 009_invested_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 009_invested_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 009_invested_detail_vs_total_sales_billion_krw: passed, 최대 차이 2, 허용오차 3
- 009_related_detail_vs_total_firm_count: review_note, 최대 차이 1, 허용오차 0, 메모: KOSIS 메타데이터는 표본조사 가중치 적용으로 합계가 다를 수 있다고 명시. 관측 차이: [{'year': 2022, 'left_value': 1256.0, 'right_value': 1255.0, 'absolute_difference': 1.0}]
- 009_related_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 009_related_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 009_scale_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 009_scale_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 009_scale_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 010_disclosed_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 010_disclosed_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 010_disclosed_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 010_invested_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 010_invested_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 010_invested_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 010_related_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 010_related_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 010_related_detail_vs_total_sales_billion_krw: passed, 최대 차이 1, 허용오차 3
- 010_scale_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 010_scale_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 010_scale_detail_vs_total_sales_billion_krw: passed, 최대 차이 2, 허용오차 3
- 011_disclosed_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 011_disclosed_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 011_disclosed_detail_vs_total_sales_billion_krw: passed, 최대 차이 2.1, 허용오차 3
- 011_invested_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 011_invested_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 011_invested_detail_vs_total_sales_billion_krw: passed, 최대 차이 3, 허용오차 3
- 011_related_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 011_related_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 011_related_detail_vs_total_sales_billion_krw: passed, 최대 차이 3, 허용오차 3
- 011_scale_detail_vs_total_firm_count: passed, 최대 차이 0, 허용오차 0
- 011_scale_detail_vs_total_worker_count: passed, 최대 차이 0, 허용오차 0
- 011_scale_detail_vs_total_sales_billion_krw: passed, 최대 차이 2, 허용오차 3
- 010_total_criteria_sales_vs_002_total: passed, 최대 차이 1, 허용오차 3
- V-08_average_age_not_summed: not_applicable, 최대 차이 0, 허용오차 0, 메모: avg_age_years는 평균 지표이므로 총계·세부 합산 검증에서 제외
- V-09_dash_counts: passed, 최대 차이 0, 허용오차 0, 메모: 정제본의 지표별 대시 셀 수가 명세와 일치
- V-12_decimal_and_negative_amount_preservation: passed, 최대 차이 0, 허용오차 0, 메모: 원문 금액과 정제값 일치; 소수 금액 4건, 음수 영업이익 2건 보존
- V-24_analysis_period: passed, 최대 차이 0, 허용오차 0, 메모: 전체 입력 표가 2020-2024년으로 구성됨

## 생성 표
- T2: 75행
- T3: 115행
- T4: 110행
- T5: 620행
- T6: 109행
- T7: 520행
- T8: 77행
- B1_annual_overview.csv: 2020~2024년 전체 기초통계
- R1_question_output_map.csv: 분석질문·표·그림 연결표
- V_data_validation.csv: 88개 검증 항목

## 보고서 작성 자료
- `reports/analysis_report_materials.md`: 데이터 개요, 기초통계, 질문별 산출물, 내부 관찰 및 검증 메모
- 분석 그림: 18개

## 해석 한계
- 산업별 값은 집계치이며 기업 단위 추적 자료가 아닙니다.
- 명목 매출은 실질 성장률이 아닙니다.
- 산업별 고용·매출 변화 산점도는 탐색용이며 인과·유의성 검정 결과가 아닙니다.
- 외부자료를 아직 확보하지 않았다면 국가 경제 전체의 중견기업 기여율을 계산하지 않습니다.
