# KOSIS 원본 수집·메타데이터·승인 착수 가이드

## 1. 현재 기준

`data/metadata/catalog.csv`에는 KOSIS 통계표 후보 137개가 있습니다. 이는 실제 관측값이나 수집·분석 완료량이 아닙니다. 2026-12-14 원격 대장 확인 기준 137개 모두 원본 미수령, 매핑 미생성, 후보 미생성, 최신성·단위·모집단·권리 검수 대기, 최종 결정 대기입니다.

## 2. 담당자가 확인할 순서

```mermaid
flowchart TD
    A["통계표 후보 선택"] --> B["공식 KOSIS 표 ID·URL 확인"]
    B --> C["작성기관·기간·모집단·조사방법"]
    C --> D["지표·단위·분류·결측·주석"]
    D --> E["최신 수록기간 별도 확인"]
    E --> F["이용조건·재배포 권리 확인"]
    F --> G["원본 CSV 수령 + SHA256"]
    G --> H["YAML 매핑 + 동료 검수"]
    H --> I["후보 CSV/JSON 생성"]
    I --> J{"사람 승인"}
    J -->|보완| H
    J -->|승인| K["manifest 등록·분석 연결"]
```

1. 담당 직무와 분석 질문을 합의하고 실제로 사용할 표를 선택합니다.
2. KOSIS 원문에서 표 ID·공식 URL·작성기관·수록기간·조사명·모집단·조사방법·지표·단위·분류·결측·주석을 확인합니다.
3. 과거 메타데이터 스냅샷의 전송일(`transmission_date`)과 현재 최신 수록기간 확인일을 구분합니다.
4. 최신성 검수 필드(`currentness_review_status`, `latest_period_verified`, `currentness_checked_at`, `currentness_reviewer`, `currentness_evidence_url`)를 공식 KOSIS 근거와 함께 기록합니다.
5. 표별 이용조건·재배포 예외를 확인합니다. 권리가 불명확한 원본은 공개 Git에 올리지 않습니다.
6. 원본 CSV는 `data/original/<직무폴더>/<table_id>/source.csv`에 보존하고 원본을 수정하지 않습니다. 수령일과 SHA256을 기록합니다.
7. 실제 헤더를 확인한 뒤 `data/reference/<직무폴더>/<table_id>.yaml` 매핑을 완성합니다.
8. 후보 생성·동료 검수·승인·manifest 등록 후에만 분석에 연결합니다.

## 3. 최초 작업대 준비

```powershell
python scripts/setup_data_workspace.py init
python scripts/setup_data_workspace.py status
```

`init`은 최초 준비 시 실행하고, 이후에는 `status`로 확인합니다. 통계표 하나의 원본을 받은 경우 해당 ID만 갱신하며 전체 대장을 임의 초기화하지 않습니다.

## 4. 식별자 규칙

- `dataset_id` = `org_id:table_id` 형식의 프로젝트 표준 ID (예: `115:DT_14217MBS_001`).
- `table_id` = KOSIS 원문 통계표 ID (예: `DT_14217MBS_001`).
- 두 값을 혼용하지 않습니다. 원문 URL의 orgId/tableId가 관리대장과 일치해야 합니다.

## 5. API 사용 여부

API는 필수가 아닙니다. 공식 CSV 수동 수령을 기본으로 진행할 수 있습니다. API 대조가 필요하면 .env의 `KOSIS_API_KEY`를 해당 PC에만 보관하고 API 호출·호출량·수동 CSV와의 차이를 별도 검수합니다. API 키를 Issue·PR·Git·외부 AI에 올리지 않습니다.

## 6. 승인 전 공개 금지

원본·매핑·후보·권리 증거를 각각 구분합니다. 후보 CSV와 JSON 증거는 `.work/candidates/`에 두며 Git에 커밋하지 않습니다. 사람이 catalog·권리·해시·스키마를 검수한 뒤 공개 가능한 자료만 `data/processed/`에 게시하고 `manifest.csv`에 dataset_id, 상대 경로, 출처 URL, SHA256을 등록합니다.

[데이터 권리 기준](data-rights.md) · [데이터 처리·승인 흐름](data-processing.md) · [6개 직무 데이터 작업대](data-workspace.md) · [시각적 데이터 수명주기](../visuals/data-lifecycle.md)
