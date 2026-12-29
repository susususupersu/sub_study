# M1 기업구조 EDA 구현·검증 명세

> 분석 방향·질문·가설은 [`eda_plan.md`](./eda_plan.md)를 따른다. 이 문서는 실행 코드, 입력·출력 계약, 처리 기준 및 검증 기준을 정한다. 계획과 명세가 충돌하면 사용자와 확인한 분석 방향 및 저장소 공통 규칙을 우선하고, 사실·정의가 불명확하면 임의로 채우지 않는다.

## 1. 프로젝트 경로와 실행 흐름

| 목적 | 경로 | 규칙 |
| --- | --- | --- |
| KOSIS 원본 CSV | `data/original/M1_structure/csv_xlsx/` | 직접 수동 다운로드한 원본. 변경·덮어쓰기 금지 |
| 원본 표 메타데이터 | `data/original/M1_structure/metadata/` | 원문 그대로 보존 |
| 정제 CSV | `data/processed/M1_structure/` | `preprocess.py`가 생성. 원본과 분리 |
| 외부·참고 자료 | `data/reference/M1_structure/` | 공식 통계, 연구, 출처·정의 메모. 실제 확보한 자료만 기록 |
| 전처리 | `analysis/M1_structure/preprocess.py` | 원본을 `.copy(deep=True)` 한 뒤 정제 CSV 생성 |
| EDA | `analysis/M1_structure/analysis.py` | 정제본을 새로 읽어 `.copy(deep=True)` 한 데이터만 분석 |
| 보고서 작성 자료 | `analysis/M1_structure/reporting/report_materials.py` | 연도별 기초통계와 질문·산출물 연결표, 내부 관찰을 자동 생성 |
| 분석 계획·질문 | `analysis/M1_structure/eda_plan.md` | 방향·질문·로드맵·해석 범위 |
| 분석 구현 명세 | `analysis/M1_structure/eda_spec.md` | 스키마·처리 규칙·검증·산출물 기준 |
| 표·그림·보고 기록 | `outputs/M1_structure/{tables,figures,reports}/` | 원본·정제본을 대신하지 않는 재현 결과 |
| 통합 대시보드의 M1 페이지 | `dashboard/pages/M1_structure.py` | 공용 대시보드에서 M1 결과를 읽기 전용으로 표시 |
| 독립 M1 대시보드 | `analysis/M1_structure/dashboard/app.py` | Q1~Q8 개별 메뉴, 데이터·전처리 및 보조 화면 |
| 개인 포트폴리오 | `portfolio/member_01/` | 개인 기여·근거·한계를 팀 결과와 구분 |

Windows 가상환경에서 전처리와 핵심 분석을 실행한다.

```powershell
.\.venv\Scripts\python.exe analysis\M1_structure\preprocess.py
.\.venv\Scripts\python.exe analysis\M1_structure\analysis.py
```

M1 결과를 화면으로만 확인하려면 결과 파일 생성 후 대시보드만 따로 실행한다. 매번 분석을 다시 실행할 필요는 없다.

```powershell
.\.venv\Scripts\python.exe -m streamlit run analysis\M1_structure\dashboard\app.py
```

핵심 분석이 끝나면 member_01 포트폴리오가 자동 갱신된다. 분석 결과를 다시 만들 필요 없이 새 커밋만 반영할 때는 갱신 스크립트를 직접 실행할 수 있다.

```powershell
.\.venv\Scripts\python.exe scripts\update_member_portfolio.py
```

현재 팀 결정에 따라 `tests/`, CI, 자동 승인 흐름은 만들거나 복원하지 않는다. 데이터 검증은 분석 스크립트가 실행 시 명시적으로 수행하고 실패 원인을 출력한다. 분석 스크립트는 이 문서와 `eda_plan.md`가 없으면 실행을 중단한다.

## 2. 입력 원본

모든 표의 공통 기간은 2020~2024년이다. 아래 행 수는 원본의 행 축에 총계 행을 포함한 실제 CSV 기준이다. 판정기준 표는 4개 기준이 각각 한 행이 된다.

| 표 | KOSIS ID | 원본 파일 | 헤더 행 | 행 축 | 정제 결과 행 수 |
| --- | --- | --- | --- | ---: | ---: |
| 001 | `DT_14217MBS_001` | `by_industry_firms_workers_avg_age.csv` | 2 | 15 | 75 |
| 002 | `DT_14217MBS_002` | `finance_by_industry_sales_operating_profit_assets_liabilities.csv` | 2 | 15 | 75 |
| 003 | `DT_14217MBS_003` | `by_manufacturing_division_firms_workers_sales.csv` | 2 | 26 | 130 |
| 004 | `DT_14217MBS_004` | `by_sales_firms_workers_sales.csv` | 2 | 10 | 50 |
| 005 | `DT_14217MBS_005` | `by_employee_count_firms_workers_sales.csv` | 2 | 6 | 30 |
| 006 | `DT_14217MBS_006` | `by_asset_firms_workers_sales.csv` | 2 | 7 | 35 |
| 007 | `DT_14217MBS_007` | `by_business_age_firms_workers_sales.csv` | 2 | 7 | 35 |
| 008 | `DT_14217MBS_008` | `by_sales_criteria_firms_workers_sales.csv` | 3 | 10 | 200 |
| 009 | `DT_14217MBS_009` | `by_employee_count_criteria_firms_workers_sales.csv` | 3 | 6 | 120 |
| 010 | `DT_14217MBS_010` | `by_industry_criteria_firms_workers_sales.csv` | 3 | 15 | 300 |
| 011 | `DT_14217MBS_011` | `by_manufacturing_division_criteria_firms_workers_sales.csv` | 3 | 26 | 520 |

총계 행은 원본 첫 데이터 행이다. 총계 라벨은 001·002·010 `전체`, 003·011 `제조업`, 004~009 `합계`다. 산업 표의 `기타`는 메타데이터에서 제10차 한국표준산업분류 E·P·Q·R·S의 묶음으로 설명한다. 묶음 내부 업종으로 임의 분해하지 않는다.

## 3. 정제 CSV 스키마와 파싱 규칙

### 3.1 공통 열

모든 정제 CSV는 한 행이 분류 × 연도 관측치다. 판정기준 표는 판정기준이 추가 차원이다.

`table_id, table_no, category, category_order, is_total, year`

판정기준 표에는 `eligibility_criterion, criterion_code`를 추가한다. 지표 원문값은 지표별 `<metric>_raw`, 결측 코드 확인용 `<metric>_is_dash`, `<metric>_missing_reason`에 보존한다.

| 원문 지표 | 열 | 형 |
| --- | --- | --- |
| `기업수 (개)` | `firm_count` | `Int64` |
| `종사자수 (명)` | `worker_count` | `Int64` |
| `매출액 (십억원)` | `sales_billion_krw` | `Float64` |
| `평균업력 (년)` | `avg_age_years` | `Float64` |
| `영업이익 (십억원)` | `operating_profit_billion_krw` | `Float64` |
| `자산 (십억원)` | `assets_billion_krw` | `Float64` |
| `부채 (십억원)` | `liabilities_billion_krw` | `Float64` |

| 원문 판정기준 | `criterion_code` |
| --- | --- |
| `규모기준` | `scale` |
| `피출자기업` | `invested` |
| `관계기업` | `related` |
| `공시기업` | `disclosed` |

### 3.2 헤더·값

- 원본은 `utf-8-sig`, 문자열로 읽는다. 일반 표는 2행, 판정기준 표는 3행 헤더이며 헤더를 임의로 추론하지 않는다.
- 열 헤더의 연도·지표·판정기준을 명시 매핑한다. 표에 지정되지 않은 연도·지표·범주가 있으면 예외를 발생시킨다.
- `category`는 앞뒤 공백만 제거하며 원문 분류명을 유지한다. `category_order`는 원본 순서이고, 첫 데이터 행만 `is_total=True`다.
- 수치 `-`는 숫자 열에서 결측으로 두고 원문 `-`, `is_dash=True`, `missing_reason=dash_unresolved`를 보존한다. 빈칸은 별도의 `blank` 사유로 기록한다. 전처리에서 0으로 바꾸거나 통계적 대치를 하지 않는다.
- 숫자 파싱 실패는 예외로 중단한다. 음수·소수는 원문에 있는 수치로 보존한다. 원본 셀 문자열과 바이트를 바꾸지 않는다.
- 정제 CSV는 `data/processed/M1_structure/` 아래 `_clean.csv`로 저장하고 `utf-8-sig`, LF 레코드 줄바꿈을 사용한다.

### 3.3 키와 결합

- 일반 표 고유키: `(table_id, category, year)`
- 판정기준 표 고유키: `(table_id, category, year, criterion_code)`
- 표 001 × 002: `year + category`, 1:1, 총 75행. 산업별 기업 수 표와 재무 표는 같은 기간을 사용한다.
- 표 003 × 011: `year + category`, 1:4, 총 520행. 제조업 분류와 기준의 합산 가능성을 검증한 뒤 사용한다.
- 표 010 × 002: `year + category`, 4:1 비교. 재무 매출과 판정기준 매출 대조는 기업별 연결이 아니라 집계값 비교다.
- 구간표끼리 또는 구간표와 산업표 사이의 교차분포·기업 이동을 만들지 않는다. 기업 식별자가 없다.
- 모든 결합 전후에 키 누락·중복·행 수와 예상 cardinality를 확인한다. 다대다 결합은 금지한다.

## 4. 결측·대치·합계 처리 명세

각 처리에서 선택·기준·이유·영향을 결과 기록에 남긴다.

| 상황 | 규칙 |
| --- | --- |
| 결측 기호 `-` | 의미가 공식적으로 확인되기 전까지 결측으로 유지한다. 0·평균·인접값으로 대치하지 않는다. |
| 합계·내부 구성비 검증용 대시 | 정합성 기준에 따라 합계 대조 또는 내부 비중을 계산할 때만 복사본의 대시 셀을 임시 0으로 취급한다. 절대 수치와 기간 변화에 쓰는 원문 결측은 유지한다. 이는 공표 정합을 위한 제한된 계산 관례다. |
| 숫자 0·음수 | 숫자 0은 `-`와 구분해 보존한다. 영업이익 음수는 가능한 관측값으로 유지한다. |
| 다른 대치·제외 | 기본적으로 하지 않는다. 꼭 필요한 경우 질문상 이유, 방법·가정, 대상·건수, 원본 보존, 민감도와 결과 영향을 함께 문서화한다. |
| 이상값 | 크기만으로 제거·윈저화하지 않는다. 원출처 정정 등 오류 근거가 없으면 유지하고 확인 필요로 표시한다. |
| 가중치·합계 | 표본조사 가중치로 공표 총계와 세부 합계가 다를 수 있다. 비중은 표의 공표 총계를 분모로 사용한다. 세부 합계를 총계로 대체하거나 차이를 강제로 맞추지 않는다. |
| 평균 업력 | 평균은 합산 검증에 넣지 않는다. 2020~2021 산업별 값은 정밀도가 낮아 보일 수 있으므로 0.5년 이하의 작은 변화를 해석하지 않는다. |
| 증감률 | 기준값이 양수이고 종료값이 0 이상이며 두 값이 모두 있을 때만 계산한다. 그 외에는 미산출 사유를 기록하고 두 값이 있으면 절대 변화량을 표시한다. 평균 업력은 년 단위 절대 변화만 표시한다. 비중 변화는 `%p`, 상대 증감률은 `%`로 구분한다. |

계산 전 대시 외의 결측이 발견되면 스크립트는 추정으로 채우지 않고 중단한다. 결측·제외 판단이 결과 크기나 방향을 바꿀 수 있으면 처리 전후 영향 또는 계산 불가 범위를 명시한다.

## 5. 실행 시 정합성 검증

아래 검증은 `analysis.py` 실행 시 수행하고 `V_data_validation.csv`와 `eda_run_summary.md`에 기록한다. 오류가 발생하면 값에 맞추어 원본이나 허용오차를 바꾸지 말고 원인을 조사한다.

| ID | 검증 |
| --- | --- |
| V-01 | 001·004·005·006·007의 연도별 기업 수 총계가 각각 5,526 / 5,480 / 5,576 / 5,868 / 6,474인지 확인 |
| V-02~04 | 총계와 세부 합계를 지표별 대조. 기업 수는 일치해야 한다. 종사자 수는 004 2022년 차이 1명을 명시적 예외로 기록한다. 금액은 절대 차이 3십억원 이내 |
| V-05 | 002 전체 매출과 004 합계 매출, 002 제조업 매출과 003 제조업 매출을 연도별 대조 |
| V-06~07 | 008↔004, 009↔005, 010↔001, 011↔003의 판정기준 합을 범주·연도별 대조한다. 기업 수·종사자 수 차이는 허용오차로 숨기지 않고 `review_note`에 실제 값과 차이를 남긴다. 저장된 KOSIS 메타데이터는 표본조사 가중치 적용으로 합계가 다를 수 있다고 명시한다. 금액 차이는 3십억원 이내여야 하며, 범주별 차이도 검증 결과에 기록한다. 010 매출은 002와 별도 대조 |
| V-08 | 평균 업력은 합계·세부 합산 검증에서 제외 |
| V-09 | 지표별 대시 셀 수 합계: 001 0, 002 0, 003 18, 004~007 각 0, 008 153, 009 21, 010 36, 011 276 |
| V-10~11 | 판정기준별 총계와 세부 합계, 기본표와 판정기준 합계를 확인한다. 지표별 대시 셀 수와 정합성 차이를 검증 결과에 남긴 뒤 합계 대조·표 내부 비중 계산에 한해 대시를 임시 0으로 계산한다. 정제 원문 열은 변경하지 않는다. |
| V-12 | 원문 금액과 정제 수치를 대조하고, 존재하는 소수 금액과 음수 영업이익이 정수 반올림·삭제 없이 보존되는지 확인 |
| V-24 | 모든 입력 표가 2020~2024년인지 확인. 2019년 이전은 조사기반 변경으로 직접 연결하지 않음 |

검증 상태 `review_note`는 수치 차이를 성공으로 간주하거나 상쇄하지 않는 기록이다. 표본조사 가중치 관련 원문 주석이 있더라도 불일치 원인을 자동 확정하지 않는다. 값은 각 표의 공표치 그대로 사용하고, 결과 요약과 검증 CSV에서 관측값을 확인할 수 있게 한다.

사전 점검의 급변값, 판정기준별 수치, 공식 자료와의 비교는 출처·계산을 별도 확인한 뒤 해석한다. 확인되지 않은 원인(신규 편입, 분류 변경 등)은 코드가 자동 추론하지 않는다.

## 6. 지표 산식과 해석

| 지표 | 산식·규칙 |
| --- | --- |
| 중견기업 내부 구성비 | 해당 표·연도·지표의 분류값 ÷ 같은 표·연도 공표 총계 |
| 규모 구간 비중 차이 | `(해당 구간 고용/매출 구성비 − 기업 수 구성비) × 100` (%p) |
| 집계 기반 기업당 값 | `worker_count / firm_count`, `sales_billion_krw / firm_count`; 기업별 평균·생산성으로 해석 금지 |
| 2020→2024 변화 | 절대 차이와 상대 변화율을 별도로 산출. 공유 분모의 비중은 변화량을 `%p`로 표시 |
| 보조 재무비율 | 영업이익/매출, 부채/자산은 산업구조 보완에 필요할 때만 사용. M6 재무 분석을 대체하지 않음 |
| 산업 변화 탐색 | 산업별 기업 수 변화와 고용·매출 변화 산점도. 탐색적 기술이며 인과·유의성 결론 아님 |

5개 연도의 동일 산업을 독립된 기업 관측치처럼 간주하지 않는다. 소수 산업의 상관은 탐색에 한정하며, 평균 업력과 재무 특성의 상관 분석은 하지 않는다. 표본설계·가중치·표준오차 정보가 충분하지 않으면 통계적 유의성을 단정하지 않는다.

## 7. 산출물 계약

CSV는 `outputs/M1_structure/tables/` 아래 UTF-8-SIG와 LF로 저장한다. PNG는 `outputs/M1_structure/figures/` 아래 200dpi 이상으로 저장한다. 결과마다 표 ID·기간·단위·분모·출처·해석 한계를 표나 설명에 표시한다.

| ID | 파일 | 내용 |
| --- | --- | --- |
| B1 | `B1_annual_overview.csv` | 2020~2024년 기업 수·고용·평균 업력·재무 총계 기초표 |
| R1 | `R1_question_output_map.csv` | `eda_plan.md` 질문별 표·그림·진행 상태·해석 한계·외부 근거 파일 연결표 |
| T2 | `T2_industry_structure.csv` | 001×002 산업별 수치, 내부 비중, 집계 기반 기업당 값, 2020→2024 변화 |
| T3 | `T3_size_distribution.csv` | 004~006 규모 구간별 기업 수·고용·매출 비중, 비중 차이, 기간 변화 |
| T4 | `T4_business_age.csv` | 007 업력 구간 구성·기간 변화와 001 공표 산업별 평균 업력 |
| T5 | `T5_eligibility_criteria.csv` | 008~010 판정기준별 구성·비중 |
| T6 | `T6_firm_count_change_decomposition.csv` | 004·008·010의 2023→2024 기업 수 변화 |
| T7 | `T7_manufacturing_structure.csv` | 003×011 제조업 중분류·판정기준별 집계. 기본 구성비·기간 변화는 표 003으로 계산하고 표시 시 중분류·연도당 한 번 사용 |
| T8 | `T8_spike_review.csv` | 유효한 전년 대비 변화율의 절댓값이 25% 이상인 관측. 원인 칸은 확인 전 `미확인` |
| Q7 공표치 | `Q7_published_context_2024.csv` | 2024년 전국 기업체·종사자 수를 출처와 모집단별로 병렬 제시 |
| V | `V_data_validation.csv` | 실행 시 정합성 검증 결과 |
| 요약 | `../reports/eda_run_summary.md` | 입력·검증·생성물 수와 해석 한계 |
| 보고서 작성 자료 | `../reports/analysis_report_materials.md` | 데이터 개요·전처리·기초통계·질문별 산출물·현재 관찰과 미확인 사항 |
| 최종 보고서 | `../reports/M1_structure_analysis_report.md` 및 HTML·PDF | 질문 연결표로 Markdown을 생성하고 개별 내보내기 명령으로 HTML·PDF를 갱신 |

법령상 정의 T1은 대상 연도의 법령·공식 자료를 사람이 확인해 문서화하며 분석 스크립트에서 법적 정의를 추정하지 않는다. 외부자료 비교 T9는 실제 확보 자료의 메타데이터·호환성 검토 후 추가한다. 현재 외부 CSV가 없으면 T9를 만들거나 가상 자료를 표시하지 않는다.

Q6은 한국은행 국민계정과 고용노동부 사업체노동력조사 공표를 제조업 전체의 맥락으로 사용한다. Q7 공표치 표도 출처별 범위를 유지한다. 산업 내 비중과 경제 기여율은 별도 호환성 확인을 거친 T9의 범위다.

보고서 보조 스크립트가 만드는 표는 핵심 파이프라인 표와 이름이 비슷해도 별도 산출물이다. 특히 급변 후보 수는 대상 표가 다르면 서로 비교 가능한 하나의 수치가 아니다.

| 보조 산출물 | 파일 | 범위·용도 |
| --- | --- | --- |
| 원본 검증 요약 | `T0_validation_summary.csv` | 11개 원본 표의 구조·값 점검 |
| 판정기준 정의 | `T1_criteria_definition_summary.csv` | 확인된 법령·공식 근거와 미확인 항목 |
| 산업 기초 집계 | `T2_industry_overview_2020_2024.csv` | 산업별 원자료 요약 |
| 규모·업력 구간 | `T3_size_buckets_2020_2024.csv`, `T4_age_buckets_2020_2024.csv` | 구간별 수치와 구성 |
| 판정기준 변화 | `T5_criteria_firm_counts_2020_2024.csv`, `T6_delta_2023_2024_sales_criteria.csv` | 연도별 기준 범주 수와 2023→2024 변화 |
| 제조업 세부 | `T7_manufacturing_divisions_2020_2024.csv` | 제조업 중분류별 수치 |
| 보조 급변 후보 | `T8_spike_flags_2020_2024.csv` | 표 001·002의 비총계 행(평균 업력 제외)과 표 010의 총계 행에서 전년 대비 절대 변화율 25% 이상인 셀 |
| 기술통계 | `D1_overall_derived_metrics_2020_2024.csv`, `D2_industry_descriptive_stats.csv`, `D3_mfg_division_descriptive_stats.csv`, `D2_D3_concentration_CR_HHI.csv`, `D4_buckets_and_criteria_summary_stats.csv` | 전체 추이·산업/제조업 분포·집중도·규모/기준별 요약 통계 |

`T8_spike_flags_2020_2024.csv`와 `T8_spike_review.csv`의 대상 범위가 다르므로 보고서에는 어느 파일의 결과인지 함께 적는다. 핵심 파이프라인 T8은 표 001·002·004~007의 비총계 행과 표 010의 판정기준별 총계 행을 대상으로 하며, 보조 T8은 위 표의 범위만 계산한다. 따라서 행 수 차이는 오류나 원인 규명 결과가 아니라 검토 범위 차이다.

| 그림 | 파일 | 표현 |
| --- | --- | --- |
| F1 | `F1_industry_share_scatter.png` | 2024년 산업별 기업 수 비중과 고용·매출 비중 산점도 |
| F2 | `F2_industry_share_heatmap.png` | 산업×연도 내부 구성비 히트맵 |
| F3 | `F3_size_share_gaps.png` | 규모 구간 기업 수 대비 고용·매출 비중 차이 |
| F4 | `F4_criteria_firm_count_trend.png` | 판정기준 4범주 기업 수 시계열 |
| F5 | `F5_criteria_share_scatter.png` | 판정기준별 기업 수와 고용·매출 비중 |
| F6 | `F6_criteria_change_2023_2024.png` | 판정기준별 2023→2024 기업 수 증감 |
| F7 | `F7_manufacturing_bubble.png` | 제조업 중분류별 종사자·매출·기업 수 버블 차트 |
| F8 | `F8_industry_change_scatter.png` | 산업별 2020→2024년 기업 수 변화율과 고용·매출 변화율의 탐색 비교 |

보고서 보조 그림은 `F1_industry_share_scatter_2024.png`, `F2_industry_sales_share_heatmap.png`, `F3_sales_bucket_gap_2024.png`, `F4_criteria_trend_2020_2024.png`, `F5_criteria_share_comparison_2024.png`, `F6_2023_2024_firm_change_by_criteria.png`, `F7_manufacturing_bubble_2024.png`, `F8_overall_5yr_trend_and_margin.png`, `F9_concentration_hhi_cr_2020_2024.png`, `F10_criteria_per_firm_avg_2024.png`이다. 파일명이 다른 그림은 핵심 파이프라인 산출물과 별도로 취급한다.

## 8. 재현 실행 순서

명령은 저장소 최상위 폴더에서 실행한다. 아래 `uv run --no-sync`는 이미 준비된 `.venv`를 사용하고 의존성을 다시 맞추지 않는다.

```powershell
uv run --no-sync python analysis\M1_structure\preprocess.py
uv run --no-sync python analysis\M1_structure\analysis.py
```

전처리는 M1 정제 CSV를 새로 쓰거나 갱신한다. 보고서 보조 표·그림을 새로 만들 때만 다음을 이어 실행한다. 이 단계는 M1 보고서 산출물을 갱신한다.

```powershell
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_verify_and_summarize.py
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_generate_remaining_outputs.py
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_stats.py
uv run --no-sync python analysis\M1_structure\reporting\supplementary\m1_descriptive_charts.py
uv run --no-sync python analysis\M1_structure\reporting\export\m1_export_html.py
uv run --no-sync python analysis\M1_structure\reporting\export\m1_export_pdf.py
```

원본 CSV는 읽기 전용 입력이다. 산출물을 갱신하기 전에는 Git 상태를 확인하고, 기존 결과를 보존해야 한다면 출력 파일을 별도 보관한 뒤 실행한다. 전처리와 분석은 M1 경로만 대상으로 한다.

## 9. Streamlit·포트폴리오

- `dashboard/pages/M1_structure.py`는 정제본을 수정하지 않고 `outputs/M1_structure/` 결과만 읽는다. 결과가 없으면 실행 순서를 안내하는 빈 상태를 보여준다.
- `analysis/M1_structure/dashboard/app.py`의 기본 메뉴는 요약, 데이터 비교, 보고서다. Q1~Q8은 데이터 비교의 분석 주제에서 고르고 데이터·전처리와 보조 분석은 보고서에서 연다. 기존 개별 경로도 접속할 수 있다. `dashboard/pages/M1_structure.py`는 팀 통합 앱용 화면이다.
- 테이블·그림에 기간·출처·분모를 표시한다. 누락 파일은 정상 데이터처럼 대신할 값을 만들지 않는다.
- 요약은 B1의 최근 연도 공표 총계와 첫해 대비 변화율을 표시한다. Q2의 산업 선택은 추이 그래프에 적용되고, 기간 변화표는 전체 산업을 포함한다. Q3의 점선은 두 내부 비중이 같은 경우이며 Q4의 점선은 변화율 0%다. 산점도·버블의 점 클릭은 강조 표시이며 산식에 영향을 주지 않는다.
- Q5는 구간 기준과 기준연도별 구성·차이, 선택 구간 추이를 표시한다. Q6은 중분류·연도별 기본 집계를 한 번씩 표시하며, 원의 크기는 기업 수다. Q7의 전국 공표값은 표로 제시한다. 출처와 해석 한계, 보고서용 원본 그림은 질문의 근거 영역에서 조회한다.
- 화면의 CSV 받기는 선택 또는 정렬한 화면 표를 내보낸다. 저장소 생성물은 R1에 연결된 원래 CSV를 사용한다. 보고서 화면에서는 Markdown·HTML·PDF 세 가지 형식을 받을 수 있다.
- 수치 비교는 같은 브라우저 세션에서 집계 범위와 범위별 지표·기간·분류를 복원한다. 비교 요약 CSV와 별도로 연도별 그래프 데이터 CSV를 제공한다. 그래프와 같은 값·단위·출처를 기록하며 결측은 빈 셀로 둔다.
- Q1~Q8의 결론은 R1의 `statistical_conclusion`, `practical_conclusion`, `interpretation_limit`에 구분해 저장한다. 대시보드·질의 요약·보고서에서 같은 결론을 읽는다. Q1처럼 추론통계 대상이 아닌 질문에는 자료의 성격과 확인 범위를 설명한다.
- Q1~Q8의 실행 제안은 `planning/management_actions.py`에서 관리한다. R1의 `suggested_owner`, `recommendation`, `follow_up_check`에 담당 제안·첫 조치·후속 확인을 담아 화면과 보고서에 동일하게 표시한다. 종합 화면과 보고서는 산업 변화 점검, 규모·제조업 구조 검토, 외부 비교 조건 확인 순서로 검토 과제를 제시한다.
- 대시보드 변경 검수에서는 질문 원문·분모·기간을 대조하고, 정상 및 빈 화면, 연도·지표·구간 변경, 자료 누락 안내, 클릭 강조가 설정된 그래프 명세, 다운로드와 탐색 링크를 확인한다. 브라우저 실동작 검수는 앱 실행 검수와 구분해 기록한다.
- Q1~Q8마다 유효한 결과 파일이 있으면 근거표와 그래프를 각각 한 개 이상 보여준다. Q1은 상태별 T1 검토 항목 수, Q7은 같은 연도의 중기부 중소기업 수치 ÷ 전체 공표 수치, Q8은 B1 공표 추이다. Q2~Q6의 기초통계는 총계를 제외한 관측을 집계하고 유효·결측 수, 평균, 표본 표준편차, 사분위·중앙값과 범위를 표시한다. D2·D3는 별도로 생성된 원표이며 동적 단면과 범위를 비교할 수 있다.
- Q4 상관분석은 T2의 산업당 한 쌍(2020→2024년 기업 수·고용 또는 매출 변화율)을 사용한다. 두 값이 유효한 산업이 셋 이상이고 양 지표가 모두 변동할 때만 Pearson 및 동률 평균 순위 기반 Spearman을 계산한다. 유의성·인과·예측은 평가하지 않고, 화면의 방향 필터는 상관 계산 대상에 적용하지 않는다.
- 질의 화면은 로컬 R1과 T2를 읽는다. 명시한 Q 번호는 R1의 검증된 요약으로, 단일 연도·산업·지표가 명시된 조회는 T2 공표값으로 연결한다. 2020→2024년 변화율은 양 끝 연도가 명시된 경우에만 조회한다. 모호하거나 지원하지 않는 입력에는 가능한 질문 링크 또는 입력 안내를 보여준다. 외부 LLM 호출이나 예측 모델 실행은 하지 않는다.
- 데이터 비교의 수치 비교는 T2 산업, T7 제조업 중분류, T3 규모 구간(004·005·006 중 택일) 안에서 최대 5개 분류를 비교한다. T7은 중분류·연도별 표 003 기본 집계를 한 번 사용하고 불일치하는 중복을 차단한다. T3과 T7의 비중은 해당 표의 같은 연도 공표 총계가 분모이며, 기간 차이는 %p로 표시한다. 절대 수치의 변화율은 4절을 따르고 평균 업력은 년 단위 절대 변화만 표시한다. 양 끝 값·추이·변화와 함께 결과 CSV에 집계 범위·지표·단위·출처를 기록한다. 연도 누락은 결측으로 보존한다.
- `analysis.py`는 분석 결과와 보고서 작성 자료를 생성한 뒤 `scripts/update_member_portfolio.py`를 실행해 member_01의 프로젝트 증거·커밋 로그와 README 자동 영역을 갱신한다.
- 포트폴리오 자동화는 실제 분석 산출물과 로컬 Git 작성자 이메일에 맞는 커밋만 반영한다. 개인의 판단·학습·AI 검증은 자동 추론하지 않으며, 선택 기록에 사실대로 보충한다.
- 실행하지 않은 분석 결과, 타인 기여, 측정하지 않은 성과 수치는 적지 않는다.
- 외부 게시·권한·비용이 발생하는 자동화는 만들지 않는다. GitHub Actions/CI와 `tests/`는 추가하지 않는다.
