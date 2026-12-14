# Data Lifecycle — KOSIS 데이터 수명주기

## 원문에서 분석까지

```mermaid
flowchart TD
    A["KOSIS 공식 통계표"] --> B["ID·작성기관·기간·모집단·조사방법"]
    B --> C["단위·분모·분류·결측·주석"]
    C --> D["최신성·권리 검수"]
    D --> E["data/original · 원본 불변"]
    E --> F["data/reference · YAML 매핑"]
    F --> G["Python 표준화"]
    G --> H[".work/candidates · CSV + JSON + SHA256"]
    H --> I["독립 동료 검수"]
    I --> J{"승인 여부"}
    J -->|보완| F
    J -->|승인| K["catalog + processed + manifest"]
    K --> L["직무별 분석"]
    L --> M["Dashboard·보고서·통합"]
```

## 반드시 구분할 상태

| 상태 | 의미 | 공개/분석 |
|---|---|---|
| 후보 메타데이터 | 통계표가 목록에 존재 | 분석 데이터 아님 |
| 원본 수령 | 원문 CSV 확보·해시 기록 | 권리·정의 검수 전 사용 금지 |
| 후보 생성 | 표준화 CSV/JSON 생성 | 비공개·미승인 |
| 승인 | 권리·정의·품질·해시 확인 | manifest 연결 후 조회 가능 |
| 통합 승인 | 모집단·단위·분모·cardinality 적합성 검수 | 승인 조합만 병합 |

## 현재 상태

2026-12-14 확인 기준 후보 137개입니다. 원본 수령·매핑·후보 생성·최신성·단위·모집단·권리 검수 및 최종 결정은 대기 상태입니다. 이는 프로젝트 준비 상태이며 실제 분석 결과가 아닙니다.

[데이터 수집 가이드](../guides/data-acquisition.md) · [처리·승인 가이드](../guides/data-processing.md) · [데이터 명세](../specification/data.md)
