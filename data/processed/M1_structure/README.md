# M1 정제 CSV

원본은 [`data/original/M1_structure/`](../../original/M1_structure/)에 보존하고, 분석용 사본만 이 폴더에 둡니다.

## 표별 원본 → 정제 파일

| 표 내용 | 원본 → 정제 |
| --- | --- |
| 산업별 기업·고용·업력 | [`by_industry_firms_workers_avg_age.csv`](../../original/M1_structure/csv_xlsx/by_industry_firms_workers_avg_age.csv) → [`by_industry_firms_workers_avg_age_clean.csv`](./by_industry_firms_workers_avg_age_clean.csv) |
| 산업별 재무 | [`finance_by_industry_sales_operating_profit_assets_liabilities.csv`](../../original/M1_structure/csv_xlsx/finance_by_industry_sales_operating_profit_assets_liabilities.csv) → [`finance_by_industry_sales_operating_profit_assets_liabilities_clean.csv`](./finance_by_industry_sales_operating_profit_assets_liabilities_clean.csv) |
| 제조업 중분류 | [`by_manufacturing_division_firms_workers_sales.csv`](../../original/M1_structure/csv_xlsx/by_manufacturing_division_firms_workers_sales.csv) → [`by_manufacturing_division_firms_workers_sales_clean.csv`](./by_manufacturing_division_firms_workers_sales_clean.csv) |
| 매출·종사자·자산 구간 | [`by_sales_firms_workers_sales.csv`](../../original/M1_structure/csv_xlsx/by_sales_firms_workers_sales.csv), [`by_employee_count_firms_workers_sales.csv`](../../original/M1_structure/csv_xlsx/by_employee_count_firms_workers_sales.csv), [`by_asset_firms_workers_sales.csv`](../../original/M1_structure/csv_xlsx/by_asset_firms_workers_sales.csv) → 각 파일명 뒤에 `_clean.csv` |
| 업력 구간 | [`by_business_age_firms_workers_sales.csv`](../../original/M1_structure/csv_xlsx/by_business_age_firms_workers_sales.csv) → [`by_business_age_firms_workers_sales_clean.csv`](./by_business_age_firms_workers_sales_clean.csv) |
| 판정기준별 매출·종사자 구간, 산업, 제조업 중분류 | 원본 파일명에 `_criteria`가 있는 4개 CSV → 같은 이름의 `_clean.csv` |

## 실제 처리

- 원본의 연도별 가로 표를 **분류 × 연도** 한 행으로 바꿉니다. 판정기준 표는 기준도 한 행에 하나씩 둡니다.
- 지표 열 이름을 영문으로 통일합니다: `기업수 (개)` → `firm_count`, `종사자수 (명)` → `worker_count`, `매출액 (십억원)` → `sales_billion_krw`. 재무·업력 지표는 `operating_profit_billion_krw`, `assets_billion_krw`, `liabilities_billion_krw`, `avg_age_years`로 저장합니다.
- `category`, `year`, `category_order`, `is_total`을 추가합니다. 판정기준 표에는 `eligibility_criterion`, `criterion_code`도 있습니다.
- 숫자 `1,234`는 숫자로 바꿉니다. `-`와 빈칸은 결측으로 두고 원문·사유를 `*_raw`, `*_is_dash`, `*_missing_reason`에 남깁니다. 0 대치·통계적 대치는 하지 않습니다.

## 다시 생성

저장소 루트 PowerShell에서 실행합니다.

```powershell
uv run --no-sync python analysis\M1_structure\preprocess.py
```

정제 CSV가 갱신됩니다. 원본은 변경되지 않습니다.
