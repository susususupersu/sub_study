# KOSIS 137개 통계표 — 6개 직무 분류 및 원문 메타데이터 검토 대장

## 목적

기존 137개 공개 목록과 기존 137개 catalog 행을 보존하면서, 이미 저장소에 확보된 KOSIS 상세 메타데이터 증거 137건을 6개 직무 분류 후보와 연결한다. 이 대장은 팀 검토를 위한 작업 문서이며 분류·권리·실제 데이터 사용을 승인하지 않는다.

## 데이터 출처 및 결합 기준

- 분류 후보: `data/metadata/domain_assignment_candidates.csv` (137행)
- 기본현황 상세정보: `data/metadata/kosis_basic_metadata_review.csv` (11행)
- 나머지 상세정보: `data/metadata/kosis_remaining_metadata_review.csv` (126행)
- 생성 결과: `data/metadata/kosis_domain_review_register.csv` (137행)
- 생성기: `scripts/build_kosis_domain_review_register.py`

table_id를 결합키로 사용하며, 후보와 상세정보의 table_name 및 source_url이 일치하지 않으면 생성이 중단된다. 두 상세정보 파일의 ID 집합은 137개 후보의 ID 집합과 정확히 일치해야 한다.

## 현재 확인 결과 (저장된 2026-12-09 상세정보 기준)

| 점검 | 확인 결과 |
|---|---:|
| 직무 분류 후보 | 137/137 |
| 상세 메타데이터 증거 | 137/137 |
| 고유 table_id | 137 |
| 표명·원문 URL 일치 | 137/137 |
| 표본조사(가중치 적용) 표시 | 115 |
| 조사유형 상세정보 미확정 | 22 |
| 가중치 주석 표시 (126행 파일) | 107 |
| 복수응답 주석 표시 (126행 파일) | 16 |
| 모집단 관련 주석 표시 (126행 파일) | 45 |
| 단위 최종 검증 | 0/137 |
| 모집단 정의 최종 검증 | 0/137 |
| 이용권리 최종 검증 | 0/137 |
| 분류 후보 신뢰도 medium / medium_low | 103 / 34 |
| 직무 분류 팀 승인 | 0/137 |

주의:
- 11개 기본현황 상세정보 파일에는 가중치/복수응답/모집단 주석 플래그가 별도 열로 수집되지 않아 `not_recorded`로 기록했다. 이를 '미표시' 또는 '주석 없음'으로 해석하면 안 된다.
- 나머지 126개에서 '미표시'는 해당 상세정보 수집 당시 표시되지 않았다는 기록이며, 실제 표의 모든 주석·개정사항이 없음을 보장하지 않는다.
- 조사유형 미확정 22건은 원문 메타데이터에서 조사유형이 확인되지 않았다는 기존 기록을 그대로 유지한다.
- 표시 수록기간은 상세정보 수집 당시 화면 값이며, 최신 수록연도나 현재 표의 유효성을 보장하지 않는다.

## 대장 컬럼과 검토 방법

- 식별·출처: dataset_id, table_id, source_category, table_name, source_url, metadata_endpoint, metadata_observed_date
- 6개 직무 후보: proposed_area, proposed_job_function, proposed_member_slot, assignment_rule, confidence
- 원문 메타데이터: publisher, period_displayed, transmission_date, dimensions_displayed, metrics_displayed, survey_type, 주석 표시 및 note_count
- 미완료 검토: unit_verification_status, population_verification_status, rights_verification_status, reviewer, reviewed_at, review_decision, review_notes

팀 검토자는 KOSIS 원문을 열어 표 ID·작성기관·수록기간·차원·항목·조사방법·단위·모집단·주석·개정이력을 확인하고, 담당 직무에 적합한지 검토한다. 이용권리는 공식 약관과 표별 별도 표시를 확인하기 전까지 미확정으로 둔다.

분류 검토 결정값은 `approved`, `reassign`, `hold` 중 하나를 사용하고, 결정 근거와 검토자를 기록한다. 아직 사람의 검토가 없으므로 현재 생성 결과는 모든 행이 `pending`이다. 원본 CSV와 catalog는 수정하지 않는다.

## 재생성

저장소 루트에서:

    python scripts/build_kosis_domain_review_register.py
    python -m pytest -q tests/test_kosis_domain_review_register.py

기존 대장 파일을 교체하려면 먼저 diff와 원본 백업을 확인한 뒤 명시적으로 `--overwrite`를 사용한다.

    python scripts/build_kosis_domain_review_register.py --overwrite

## 승인 경계

- 분류 후보·상세 메타데이터는 관측값 CSV가 아니다.
- 이 대장만으로 catalog.domain, owner, status, usage_rights를 갱신하지 않는다.
- 실제 KOSIS 관측값 수집·적재·분석은 담당 팀원이 수행한다.
- 원문 정의·모집단·단위·권리·시계열 최신성 및 6개 직무 배정이 검토·승인되기 전까지 Issue #9는 OPEN으로 유지한다.
