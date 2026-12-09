# 02. Data Architecture — 데이터 저장·처리·통합 흐름

## 1. 데이터 흐름 전체도

```mermaid
flowchart TD
  A[KOSIS 공개 목록 / 통계표] --> B[목록 후보·상세 메타데이터]
  B --> C{원문·정의·권리 검수}
  C -->|미검수| D[catalog: listed_metadata_pending]
  C -->|검수 증빙 완료| E[승인된 통계표 메타데이터]
  A --> F[원본 CSV/API 응답]
  F --> G[원본 해시·다운로드 증빙]
  G --> H[data/raw 또는 승인된 격리 위치]
  E --> I[표별 mapping / dictionary]
  H --> J[data/interim 후보 변환]
  I --> J
  J --> K[스키마·값·결측·중복·기간 검증]
  K -->|실패| L[후보 보류·오류 기록]
  K -->|사람 검토 및 로컬 승인| M[로컬 PostgreSQL]
  M --> N[core 관측값 / mart 읽기 뷰]
  E --> O[approved_catalog 게이트]
  O --> P[읽기 전용 조회]
  N --> P
  P --> Q[분야별 Notebook / Streamlit]
  Q --> R[outputs 표·통계·그래프·보고서]
  R --> S[99_integration 종합 분석]
  S --> T[최종 보고서·발표·포트폴리오]
```

위 흐름은 설계와 현재 구현을 함께 표현합니다. 모든 단계가 실제 KOSIS 원자료로 완료된 상태는 아닙니다.

## 2. 데이터 계층과 책임

| 계층 | 저장 위치 | 데이터 성격 | 작성·수정 원칙 |
|---|---|---|---|
| 원본 | `data/raw/` 또는 별도 승인 격리 위치 | 기관에서 내려받은 원본 그대로 | 덮어쓰기 금지, 원본 해시·수집시점·URL 보존 |
| 참조 | `data/reference/` | 분류표·코드표·보조 정의 | 기관·버전·적용기간 기록 |
| 메타데이터 | `data/metadata/` | 표 ID, 표명, 기간, 정의, 단위, 권리, 데이터 사전, 병합계약 | 원문 근거와 검수자 기록 후 변경 |
| 중간 후보 | `data/interim/` | mapping으로 변환한 임시 CSV/JSON | 새 버전 이름, 기존 결과 덮어쓰기 금지 |
| 가공 | `data/processed/` | 재현·검증된 표준 데이터 | 원본 해시·변환 코드·매핑 버전 추적 |
| DB | PostgreSQL `meta/staging/core/analysis/mart` | 메타·적재·표준 관측·분석·조회 계층 | 로컬/CI/공동 환경 구분, 최소 권한 |
| 산출물 | `outputs/` | 표·통계·그래프·보고서 | 입력 데이터·코드·출처·단위·기간 기록 |

실제 원본 CSV를 `data/raw/`에 올릴지는 개별 표의 재배포 권리 확인 및 팀 승인 후 결정합니다. 공개 저장소에 원본을 올리는 것을 기본으로 하지 않습니다.

## 3. 핵심 메타데이터 파일

### catalog.csv — 통계표 관리대장

통계표 단위의 식별과 승인 상태를 기록합니다.

- `dataset_id`: 기관코드:통계표 ID의 canonical ID
- `org_id`, `table_id`: 기관·통계표 원 식별자
- `table_name`, `source_url`: 표명 및 KOSIS 원문 링크
- `domain`, `owner`: 분야 및 담당자
- `start_year`, `end_year`: 확인된 수록기간
- `population`, `survey_type`, `dimensions`: 모집단·조사 유형·차원
- `unit`: 표 단위 단일값으로 충분한 경우에만 사용
- `usage_rights`, `status`: 이용권리 및 검수 상태

표 안에 여러 지표가 있고 지표별 단위가 다르면 catalog.unit 하나로 표현하지 않습니다. 실제 원본 헤더·항목코드를 대조한 후 dictionary에서 지표 단위로 관리해야 합니다.

현재 기준 main catalog는 137개 표 ID가 등록되어 있으나, 목록 확보가 원문 정의·단위·모집단·권리 검수 완료를 뜻하지 않습니다. 현재 승인 게이트가 없는 행을 임의로 승인 처리하지 않습니다.

### dictionary.csv — 지표·변수 사전

원본 열/항목코드와 표준 변수명, 정의, 단위의 관계를 기록합니다. 같은 한글 표기라도 통계표·모집단·기간·분류에 따라 의미가 다를 수 있으므로 표 ID 및 원본 코드와 함께 해석합니다.

### manifest.csv — 파일 계보

파일 경로, 버전, 원본 출처, 다운로드/생성 시점, SHA-256 등 데이터 파일을 재현하기 위한 증빙을 관리합니다. manifest에 기록되어도 파일의 통계적 타당성이 자동 승인되는 것은 아닙니다.

### merge_registry.csv — 병합 계약

두 표를 함께 쓸 수 있는지 사전 검토합니다. 모집단, 조사 방식, 기간, 산업분류 버전, 집계 수준, 단위, 분모, 조인 키, 카디널리티, 검수자와 사유를 남깁니다. 승인이 없는 임의 병합은 금지합니다.

## 4. 표준 관측 스키마

현재 코드의 표준 관측 키는 다음과 같습니다.

```text
table_id
year
population_code
classification_version
grain
dimension_key
metric_code
unit
value
missing_reason
```

- 식별 필드와 분류 차원은 원본 정의를 잃지 않게 유지합니다.
- `value`는 숫자값, `missing_reason`은 결측·비공개 등 이유입니다.
- 값이 0인 것과 값이 없거나 비공개인 것은 다릅니다.
- 단위가 다른 지표는 같은 계열로 취급하지 않습니다.
- 연도, 모집단, 산업분류 개정, 집계 수준이 다른 값은 자동 비교하지 않습니다.

## 5. 실제 코드 흐름

| 단계 | 코드 | 하는 일 |
|---|---|---|
| 목록 조회 | `src/collection/kosis.py` | 개인 KOSIS API 키를 로컬 .env에서 읽고 허용 endpoint 요청 |
| 분류 순회 | `src/collection/catalog.py` | 확인된 하위 분류 ID에서 표 ID 목록 수집 |
| 후보 생성 | `scripts/collect_catalog.py` | 기존 catalog 헤더를 사용해 interim 후보 파일 신규 생성 |
| 원본 해시 | `src/preprocessing/validation.py` | SHA-256 기록·대조 및 병합 키 검증 |
| wide 읽기 | `src/preprocessing/wide.py` | 명시된 복수 헤더·연도 열로 long 변환 |
| 표준화 | `src/preprocessing/standardize.py` | mapping/constants에 따라 표준 필드 생성 |
| 후보 실행 | `scripts/prepare_data.py` | 원본 해시 전후 확인, 신규 CSV 및 JSON 증빙 생성 |
| 로컬 적재 | `src/common/local_import.py` | 증빙·스키마·행 수·중복·충돌 확인 후 로컬 DB만 적재 |
| 승인 조회 | `src/common/reviewed_query.py` | 승인 catalog만 읽기 전용으로 조회 |
| 통합 | `src/integration/results.py` | 검증된 표준 관측값을 세로 결합 |

## 6. DB 스키마

`database/schema/001_init.sql`의 현재 초기 구조:

| 스키마 | 용도 | 현재 코드상 확인 |
|---|---|---|
| meta | 출처·통계표 메타 | source_table 테이블 |
| staging | 수집 직후 임시 적재 | 스키마만 생성 |
| core | 표준 관측값 | observation 테이블 |
| analysis | 분야별 파생 분석 | 스키마만 생성 |
| mart | 조회용 계층 | core.observation 기반 view |

실제 테이블/권한/마이그레이션 범위는 SQL 파일 및 DB 환경을 확인합니다. 설계된 스키마가 모두 운영 DB에 배포되었다고 해석하지 않습니다.

## 7. 병합 전 검수

1. 두 표의 통계적 모집단과 조사 방식이 같은지 확인
2. 수록 연도와 실제 기준연도 정의 확인
3. 산업분류·코드 개정 버전 확인
4. 집계 단위 및 관측 수준(grain) 확인
5. 지표 단위·분모·가중치 확인
6. 조인 키의 결측·중복과 1:1/1:N 관계 검증
7. `merge_registry.csv`에 근거·검수자·승인 상태 기록
8. `checked_merge` 등 검증 코드를 사용해 outer merge 및 cardinality 확인
9. 결과 행 수, 미매칭, 중복, 총계·부분합 관계 검수

모집단 또는 분류 정의가 다르면 별도 분석으로 유지합니다. 행을 늘리기 위한 임의 병합은 하지 않습니다.

## 8. 안전·재현 원칙

- API 키는 개인 로컬 `.env`에서만 사용합니다.
- 원본·후보·가공 데이터의 파일명과 버전을 분리합니다.
- 실제 공동 DB 연결·적재·삭제·마이그레이션은 별도 승인 없이는 수행하지 않습니다.
- 실제 데이터가 아닌 fixture는 파일명과 화면에 synthetic/demo라고 표시합니다.
- 출처, 수집일, 표 ID, 단위, 모집단, 분류, 결측 정의가 빠진 데이터는 분석 승인하지 않습니다.
