# Data Lifecycle — KOSIS 데이터 수집부터 분석까지

## 전체 순서

```mermaid
flowchart TD
  A["분석 질문·직무 범위 정하기"] --> B["KOSIS에서 필요한 통계표 선택"]
  B --> C["원문 확인\ntable_id · 정의 · 모집단 · 기간 · 단위 · 이용조건"]
  C --> D["CSV 직접 다운로드"]
  D --> E["data/original/직무/\n원본 불변·로컬 보존"]
  D --> F["data/metadata/dataset_register.csv\n실제 수집 표만 한 행 기록"]
  E --> G{"인코딩/헤더 형태 확인"}
  G -->|단순 CSV| H["scripts/convert_csv.py\n필요할 때 UTF-8 변환"]
  G -->|복수 헤더·가로형| I["data/reference/\n필요한 표만 YAML 매핑"]
  I --> J["직무별 Python 정제"]
  H --> J
  J --> K["data/processed/직무/\n분석용 CSV"]
  K --> L["EDA·통계·시각화"]
  L --> M["outputs/ · dashboard/"]
  M --> N["통합 결과·포트폴리오"]
```

## 데이터가 들어가는 폴더

| 위치 | 의미 | 주의 |
|---|---|---|
| data/original/NN_domain/ | KOSIS에서 받은 원본 CSV | 수정·덮어쓰기 금지, 기본 Git 제외 |
| data/metadata/dataset_register.csv | 실제 다운로드한 표의 최소 정보 | table_id·출처·날짜·기간·모집단·단위·경로·담당자·이용조건 |
| data/reference/NN_domain/ | 표 정의와 필요한 표별 매핑 | 모든 표에 YAML을 만들지 않음 |
| data/processed/NN_domain/ | 변환·정제 후 분석용 CSV | 권리 확인 전 공개 저장소 업로드 금지 |

## 최소 메타데이터 작성법

- KOSIS에서 실제로 내려받은 표만 기록합니다.
- 137개와 117개 후보 목록은 원본 대조 전까지 통합하거나 확정하지 않습니다.
- 확인하지 못한 값은 추측하지 말고 확인 필요로 둡니다.
- convert_csv.py는 인코딩 변환만 합니다. 의미·단위·모집단·분류를 자동 추정하지 않습니다.
- data/reference/mapping.template.yaml은 복수 헤더나 연도 가로형 등 구조 변환이 필요한 표에만 사용합니다.

## 품질 확인

분석 전에 행·열 수, 중복, 결측, 0과 결측의 차이, 단위, 모집단, 기간, 분모, 분류 기준, 총계 중복, 표 간 결합키를 확인합니다. 단위·모집단·기간이 맞지 않는 표는 억지로 합치지 않습니다.

[데이터 수집 가이드](../guides/data-acquisition.md) · [처리 가이드](../guides/data-processing.md) · [메타데이터 양식](../../data/metadata/README.md)
