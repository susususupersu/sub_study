# KOSIS 데이터 착수 및 승인

137개 후보의 상세정보 증거는 `data/metadata`에 보존되어 있다. 모든 후보는 분석 승인 전이다.

1. catalog의 표 ID와 공식 출처, 기간, 모집단, 조사 방법, 분류, 지표, 단위, 권리 확인.
2. 최신성 검수 대장에서 현재 KOSIS 수록기간과 자료 갱신 상태를 별도로 확인한다. 기존 `period_displayed`와 `metadata_observed_date`는 과거 메타데이터 스냅샷으로 보존한다.
3. 담당 직무 및 분석 질문 합의. 공식 KOSIS CSV 다운로드 및 원본 SHA 기록. 미확인 권리 자료는 공개 Git 제외.
4. 데이터 사전과 매핑을 작성한 후 [전처리](data-processing.md) 실행. 후보 CSV/JSON 검수 및 승인.
5. 승인된 공개 가능 데이터만 processed와 manifest에 연결한다. dataset_id, source_url, path, sha256 필수. 동일 ID의 활성 manifest는 하나만 허용.
6. 직무별 Python 스크립트와 Dashboard에서 승인 데이터만 조회한다. 테스트 합성값은 자동화 테스트 안에서만 생성하며 사용자 화면에는 표시하지 않는다.

## 최신성 검수 필드

- `transmission_date`: 기존 KOSIS 상세정보에서 수집한 자료 전송일. 최신 수록기간 확인일과 동일한 의미가 아니다.
- `currentness_review_status`: 다음 상태 중 하나.
  - `pending`: 아직 최신성 검수를 하지 않음.
  - `verified`: 공식 KOSIS의 최신 수록기간을 확인했고 현재 프로젝트 범위에 추가 갱신이 필요하지 않음.
  - `update_required`: 새 수록기간 또는 표 구조 변경이 확인되어 원본 재수집이나 분석 범위 재검토가 필요함.
  - `unavailable`: 확인 시점에 공식 자료를 열람할 수 없어 최신성을 판정하지 못함.
  - `discontinued`: 작성기관 또는 공식 KOSIS가 해당 통계표의 작성·제공 중단을 확인함.
- `latest_period_verified`: 최신성 검수 시 공식 KOSIS 화면에서 실제 확인한 최신 수록기간.
- `currentness_checked_at`: 사람이 최신성을 확인한 날짜(YYYY-MM-DD).
- `currentness_reviewer`: 검수 담당자 또는 팀원 슬롯.
- `currentness_evidence_url`: 검수 대상과 orgId/table_id가 일치하는 공식 HTTPS KOSIS 통계표 URL.
- `currentness_review_notes`: 시계열 단절·갱신 지연·표 변경 등 보충 설명.

검수 상태가 `pending`이 아니면 확인일·검수자·공식 근거 URL이 필수다. `verified` 및 `update_required`는 확인한 최신 수록기간도 필수다. Python 수집 대장 검수기가 이 조건을 검사한다. 검수 대장을 재생성할 때 기존 수동 검토 필드도 보존한다.

API는 `.env`의 `KOSIS_API_KEY`를 로컬에서만 사용하고 실제 인증 및 호출은 별도 검수한다.
