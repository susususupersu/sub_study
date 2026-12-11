# 데이터 처리 규격
1. 원본은 `data/original/`에 보존하고 직접 수정하지 않는다. 실제 원본 수집·적재·분석은 담당 팀원이 수행한다.
2. `catalog.csv`의 `dataset_id`는 `org_id:table_id`이며 `table_id`는 KOSIS 원문 통계표 ID다. 두 값을 혼용하지 않는다.
3. 각 mapping YAML은 canonical `dataset_id`와 `constants.table_id`를 각각 명시한다. 후보 생성은 `.work/candidates`에 CSV+JSON 증거를 새 이름으로 만든다.
4. 표준 관측 KEY: table_id, year, population_code, classification_version, grain, dimension_key, metric_code, unit. value와 missing_reason 별도.
5. 결측코드는 표별 mapping에 명시하고 0과 결측을 구분한다. 알 수 없는 숫자 표현·단위·다중 헤더는 추측하지 않는다.
6. 원본·매핑·후보 결과 SHA256, 행 수, 상태, 데이터 ID를 기록한다. 원본/매핑 변경 시 후보는 재검수한다.
7. 후보 공개·조회는 catalog 승인, 재배포 권리, manifest SHA256, 출처 URL, 수록기간이 모두 일치해야 한다.
8. 직무별 결과는 `outputs/<domain>/tables/` 및 `figures/`에 둔다. 통합은 검수된 결과만 읽는다.
9. 병합은 승인된 `merge_registry.csv`의 좌/우 dataset_id·키·검토증거·cardinality·검수자·사유와 정확히 일치할 때만 실행한다. many-to-many 금지.
10. 합성 fixture는 기능 테스트 전용이며 실제 중견기업 통계로 표현하지 않는다.
