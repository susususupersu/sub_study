# 중견기업 수·위탁 거래 데이터 EDA 계획 (구현용)

## 1. 목적과 진행 순서

중견기업의 수·위탁 거래 구조, 결제 조건, 거래상 문제를 파악하고 금융 수요 **가설**을 세운다. 금융상품은 미리 확정하지 않는다.

**핵심 질문:** 수·위탁 거래에서 어떤 자금·결제 문제가 나타나며, 금융회사는 어떤 상품과 서비스를 검토할 수 있는가?

진행 순서: ① 공통 로딩 → ② CSV별 기초통계·분석(7개) → ③ 통합 분석 → ④ 가설 정리

## 2. 데이터

위치: `data/original/M2_management/csv_xlsx/` (원본은 수정하지 않는다)

| 순서 | 파일 (`.csv`) | repository 함수 | 헤더 줄 수 | 내용 |
|---|---|---|---|---|
| 1 | `consignment_transcation` | `M2_consignment_transaction` | 2 | 거래 단계별 비중 |
| 2 | `consignor_status` | `M2_consignor_status` | 2 | 위탁기업 규모별 평균 거래금액 |
| 3 | `subcontract_status` | `M2_subcontract_status` | 3 | 평균 수탁기업 수·거래금액 |
| 4 | `main_consignor_unfair_trade_exp` | `M2_main_consignor_unfair_trade_exp` | 3 | 불공정 거래 경험률·유형 |
| 5 | `mc_cut_exp_rate` | `M2_mc_cut_exp_rate` | 3 | 단가 인하 요구 경험·인하율 구간 |
| 6 | `ce_pay_days` | `M2_ce_pay_days` | 3 | 평균 결제기간·결제수단 |
| 7 | `cr_coop_act` | `M2_cr_coop_act` | 3 | 동반성장·상생협력 활동 |

파일명 `transcation`은 오타처럼 보이지만 실제 파일명이므로 그대로 쓴다.

### 2.1 원본 구조

- KOSIS 가로형 표다. 앞 두 열은 `특성별(1)`, `특성별(2)`이고 나머지 열은 연도(2020~2024)와 지표의 조합이다.
- 헤더가 2~3줄이므로 `read_csv` 기본값으로 읽으면 지표명이 데이터 행이 된다.
- `status`, `sub_status` 컬럼은 **없다**. 아래의 `group`, `category`를 쓴다.
- `-`는 결측(NaN)으로 처리하고 0으로 바꾸지 않는다.
- `특성별(1)`(전체, 기업유형별, 업종별 등)은 같은 모집단을 다르게 나눈 것이다. **서로 다른 group을 합산하지 않는다.**

## 3. 공통 코드

### 3.1 파일 구성

```text
M2_management/
├── repository.py   # 로딩 + 긴 형식(long) 변환
└── analysis.py     # 파일별 분석, 통합 분석, 실행
```

`analysis.py`의 `M2_mid_firm_consignment` import는 삭제한다. 해당 함수와 파일이 없다.

### 3.2 로더 (`repository.py`)

`ROOT`는 기존 정의를 그대로 쓴다.

```python
import numpy as np
import pandas as pd

DATA_DIR = ROOT / "data" / "original" / "M2_management" / "csv_xlsx"

def load_kosis(name: str, header_rows: int) -> pd.DataFrame:
    raw = pd.read_csv(DATA_DIR / f"{name}.csv", header=None, dtype=str, encoding="utf-8-sig")
    frames = []
    for col in raw.columns[2:]:
        head = raw.iloc[:header_rows][col].tolist()
        t = raw.iloc[header_rows:, [0, 1]].copy()
        t.columns = ["group", "category"]
        t["year"] = int(head[0][:4])
        t["metric_group"] = head[1].strip()
        t["metric"] = head[-1].strip()
        value = raw.iloc[header_rows:][col].str.strip()
        t["value"] = pd.to_numeric(value.replace("-", np.nan).str.replace(",", ""))
        frames.append(t)
    return pd.concat(frames, ignore_index=True)

def M2_consignment_transaction():
    return load_kosis("consignment_transcation", 2)
```

나머지 6개 함수도 2장의 표에 맞춰 같은 방식으로 만든다. 반환 컬럼은 모두 `group, category, year, metric_group, metric, value`이다.

`metric`의 `소계`는 여러 지표에서 반복되므로 항상 `metric_group`과 함께 선택한다.

### 3.3 모든 파일에 공통 적용 (`analysis.py`)

| 함수 | 하는 일 |
|---|---|
| `check_quality(df)` | 행 수, 연도, 결측률, 키 중복 확인. 키는 `group, category, year, metric_group, metric` |
| `overall(df)` | `group=="전체"`, `category=="소계"`의 연도별 추이 |
| `compare(df, group, year)` | 한 group 안에서 category 비교 |
| `describe_segments(df, group, year)` | 지표별 count, mean, median, min, max |
| `flag_small_n(df)` | 사례수 30 미만이면 `small_n=True` (30은 이 분석의 기준) |
| `save(df, fig, name)` | 표는 `output/M2_management/tables/`, 그림은 `figures/`에 저장 |

- `describe_segments`의 평균은 **집단 간 단순 평균**이다. 전체값은 반드시 `전체/소계` 행을 쓴다.
- 사례수는 분석 변수에서 빼고 표본 크기로만 쓴다.
- 표 저장은 `encoding="utf-8-sig"`, 그래프는 `plt.rcParams["font.family"]="Malgun Gothic"`, `axes.unicode_minus=False`를 설정한다.

## 4. 파일별 분석

각 파일은 `analyze_<파일명>(df)` 함수 하나로 만들고, 품질 점검 → 기초통계 → 추이 → 기업유형·업종 비교 순서를 공통으로 수행한다. 아래는 파일별 추가 항목이다.

| 파일 | 추가 분석 | 그래프 | 검증·주의 |
|---|---|---|---|
| consignment | 연도별 거래 단계 구성, 하도급 참여율(`100 - 관계 없음`) | 누적 막대 | 단계 비중 합 ≈ 100 |
| consignor_status | 대·중견·중소 위탁기업별 금액과 구성비 | 누적 막대 | 전체 ≈ 세 항목의 합. 구성비는 금액으로 계산 |
| subcontract | 수탁기업 수와 거래금액, 대/중견 대 중소 비중 | 그룹 막대 | `metric_group`별로 분리. 전체 ≈ 두 항목의 합 |
| unfair_trade | 경험률 추이, 유형별 순위, `납품대금 결제지연` 별도 확인 | 선, 가로 막대 | 유형 합이 100이라고 가정하지 않음. 2024년에 없는 항목(기술자료 유출, 대물변제)은 NaN |
| mc_cut | 인하 요구 경험률, 인하율 구간 분포 | 선, 누적 막대 | 연도마다 구간 열이 다름. 있는 구간 합이 ≈ 100이면 없는 구간은 0. 구간 분포의 분모는 경험 기업 |
| ce_pay_days | 결제기간 추이, 현금·어음대체·어음 비중 | 선, 누적 막대 | 결제수단 합 ≈ 100. 결제기간은 평균만 있어 구간 분석 불가 |
| cr_coop | 전체 활동률, 활동 유형 순위, `자금지원`·`상생결제시스템` 추이 | 선, 히트맵 | 유형 합이 100이라고 가정하지 않음 |

인하율 **구간** 자료만 있으므로 평균 인하율은 새로 계산하지 않는다.

## 5. 통합 분석

`build_integrated(dfs)`: 파일별 핵심 지표를 뽑아 `group, category, year` 기준으로 합친다(`how="outer"`, `validate="one_to_one"`).

| 컬럼 | 원천 |
|---|---|
| `subcontract_rate` | `100 - 하도급 관계 없음` |
| `consignor_trade_amount` | consignor_status의 전체 금액 |
| `supplier_count` | subcontract의 전체 수탁기업 수 |
| `unfair_rate` | 불공정 거래 경험률 |
| `price_cut_rate` | 단가 인하 요구 경험 있음 |
| `pay_days` | 평균 결제기간 |
| `note_share` | 결제수단 중 어음 |
| `coop_rate` | 전체 활동률 |
| `funding_support`, `win_win_payment` | 자금지원, 상생결제시스템 |

각 지표와 함께 원래 표의 사례수(`n_*`)도 가져온다. `mc_cut`은 사례수가 두 개(전체 응답, 인하 경험 기업)이므로 구분한다.

분석 내용:

1. 전체 지표의 2020~2024년 추이 대시보드
2. 기업유형·업종별 지표 비교표
3. 세부업종별 히트맵(2022~2024). `소계`는 제외
4. 세부업종별 산점도와 Spearman 상관: 결제기간–어음 비중, 불공정 경험률–인하 경험률. **연도별로 따로** 계산하고 표본 30 미만은 제외
5. 관심 집단 선별: 지표가 업종 중앙값보다 높은 항목을 표시. 임의 가중치 종합점수는 만들지 않음

## 6. 해석할 때 주의할 점

- **2024년 급변:** 전체 사례수가 2023년과 크게 다르고(예: 1,772 → 1,094, 거래금액 표는 2,410), 협력 활동률(46.8 → 74.1%)과 불공정 경험률(7.9 → 17.0%)이 크게 뛰었다. 조사 방식이나 표본 변경 여부를 KOSIS 메타데이터에서 확인하기 전에는 실제 증가로 해석하지 않는다.
- **분류 변경:** 세부업종은 2022년부터 값이 있고, 매출규모 구간은 2022년에 바뀌었다. 구간이 다른 연도를 이어 그리지 않는다.
- **작은 표본:** 2024년 일부 세부업종은 사례수가 10 안팎이라 100% 같은 값이 나온다.
- **응답 기업의 위치:** 표마다 중견기업이 대금을 **받는 쪽**인지 **주는 쪽**인지 다를 수 있다. 특히 `ce_pay_days`가 중견기업이 협력사에 지급하는 조건이라면, 긴 결제기간은 협력사의 부담이지 중견기업의 회수 지연이 아니다.
- 집계 자료의 상관은 인과관계가 아니며, 개별 기업의 자금난이나 대출 수요를 뜻하지 않는다.

## 7. 가설과 금융상품 방향

| 가설 | 확인 지표 | 검토할 방향 |
|---|---|---|
| H1. 결제기간·어음 사용이 운전자금 부담을 만들 수 있다 | `pay_days`, `note_share`, 결제지연 | 매출채권 팩토링, 조기결제, B2B 결제 |
| H2. 단가 인하·불공정 거래가 수익성을 압박할 수 있다 | `price_cut_rate`, `unfair_rate` | 운전자금, 협력사 금융지원 |
| H3. 기존 협력 관계를 공급망 금융으로 확장할 수 있다 | `coop_rate`, `funding_support`, `win_win_payment`, `supplier_count` | 공급망 상생 금융 |

결과에 따라 가설은 수정하거나 기각한다. 상품 선정에는 재무제표, 매출채권·매입채무, 금융상품 이용 의향, 신용위험, 법규와 사업성 검토가 추가로 필요하다.

## 8. 산출물과 완료 기준

- [ ] 7개 CSV가 같은 긴 형식으로 로딩된다
- [ ] 파일별 품질 점검표, 기초통계표, 그래프가 저장된다
- [ ] 통합 테이블의 키 중복이 없다
- [ ] 합계 검증(4장)이 통과한다
- [ ] 가설별로 근거 지표, 한계, 추가 필요 데이터를 정리한다

실행: 프로젝트의 `analysis` 폴더에서 `uv run python -m M2_management.analysis`
