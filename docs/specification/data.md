# 데이터 처리 규격

1. 원본은 data/original/에 보존하고 직접 수정하지 않는다. 실제 원본 수집·적재·분석은 담당 팀원이 수행한다.
2. catalog.csv의 dataset_id는 org_id:table_id이며 table_id는 KOSIS 원문 통계표 ID다. 두 값을 혼용하지 않는다.
3. kosis_acquisition_register.csv는 137개 표의 원본 수령·매핑·후보·검토 상태를 추적한다. proposed_area는 최종 승인 전 잠정 분류다.
4. 각 mapping YAML은 canonical dataset_id와 constants.table_id를 각각 명시한다. 후보 생성은 .work/candidates에 CSV+JSON 증거를 새 이름으로 만든다.
5. 표준 관측 KEY: table_id, year, population_code, classification_version, grain, dimension_key, metric_code, unit. value와 missing_reason 별도.
6. 결측코드는 표별 mapping에 명시하고 0과 결측을 구분한다. 알 수 없는 숫자 표현·단위·다중 헤더는 추측하지 않는다.
7. 원본·매핑·후보 결과 SHA256, 행 수, 상태, 데이터 ID를 기록한다. 원본/매핑 변경 시 후보는 재검수한다.
8. 후보 공개·조회는 catalog 승인, 재배포 권리, manifest SHA256, 출처 URL, 수록기간이 모두 일치해야 한다.
9. 직무별 결과는 `outputs/01_structure`~`outputs/06_finance` 아래 `tables/`, `figures/`, `reports/`에 둔다. 통합 결과는 `outputs/99_integration`에 둔다. 통합은 검수된 결과만 읽는다.
10. 병합은 승인된 merge_registry.csv의 좌/우 dataset_id·키·검토증거·cardinality·검수자·사유와 정확히 일치할 때만 실행한다. many-to-many 금지.
11. 합성 fixture는 기능 테스트 전용이며 실제 중견기업 통계로 표현하지 않는다.

12. Python으로 생성하는 검수 대장·카탈로그 후보·분류 후보·표준화 후보 CSV의 레코드 줄바꿈은 LF로 고정한다. 셀 안에 CR 문자가 있으면 자동 수정하지 않고 중단한다. 담당자가 해당 필드의 의미를 확인한 뒤 LF로 명시적으로 정리하고 재검수한다. 원본 CSV의 줄바꿈과 바이트는 변경하지 않는다. 후보 SHA256은 실제 출력 파일 기준으로 기록한다.

13. 수집 대장 갱신은 담당자가 실제로 관리하는 통계표의 `dataset_id`를 명시하여 해당 행만 수행한다. `--all-local`은 모든 자료를 한 PC에서 관리하는 경우에만 사용한다. 다른 PC의 비공개 원본·후보가 현재 PC에 없다는 이유로 분실 처리하지 않는다. 갱신 직전 대장 변경을 감지하면 중단하되 이는 완전한 동시 쓰기 잠금이 아니다. 동일 표는 단일 작성자와 PR 리뷰 절차로 관리한다.
